"""Fixed Li networks. Evaluate the shipped SBML MathML in batches.

Only the expressions used in this model are supported. Light edges are
imposed externally to compare reaction dynamics on an identical schedule.
"""
from collections import defaultdict
from functools import reduce
import operator
import xml.etree.ElementTree as ET

import numpy as np
from scipy.sparse import csr_matrix

def prepare(path,count):
    model=ET.parse(path).getroot()[0]
    for node in model.iter():
        node.tag=node.tag.split('}')[-1]
    names=[item.get('id') for item in model.find('listOfSpecies')]
    assert len(names)==count and all(float(item.get('initialConcentration'))==1 for item in model.find('listOfSpecies'))
    index={k:i for i,k in enumerate(names)}
    rows,cols,weights=[],[],[]
    def linear(term,i,w=1.):
        if term.tag=='ci':
            rows.append(i)
            cols.append(index[term.text.strip()])
            weights.append(w)
        elif term.tag=='cn':
            assert float(term.text)==0
        elif term[0].tag=='plus':
            for child in term[1:]:
                linear(child,i,w)
        elif term[0].tag=='divide':
            linear(term[1],i,w/float(term[2].text))
        else:
            assert term[0].tag=='times' and term[1].tag=='cn'
            linear(term[2],i,w*float(term[1].text))
    rules=model.find('listOfRules')
    for i,rule in enumerate(rules):
        index[rule.get('variable')]=len(names)+i
        linear(rule.find('math')[0],i)
    graph=csr_matrix((weights,(rows,cols)),shape=(len(rules),len(names)))
    index['light']=len(index)
    index['hour_scale']=len(index)
    def signature(t,leaves):
        if t.tag in ('ci','cn'):
            leaves.append(index[t.text.strip()] if t.tag=='ci' else float(t.text))
            return t.tag
        return (t[0].tag,tuple(signature(x,leaves) for x in t[1:]))
    groups=defaultdict(list)
    rows,cols,weights=[],[],[]
    reactions=model.find('listOfReactions')
    for j,rx in enumerate(reactions):
        args=[]
        key=signature(rx.find('kineticLaw/math')[0],args)
        groups[key].append((j,args))
        for side,sign in [('listOfReactants',-1),('listOfProducts',1)]:
            for item in rx.findall(side+'/speciesReference'):
                rows.append(index[item.get('species')])
                cols.append(j)
                weights.append(sign*float(item.get('stoichiometry','1')))
    stoich=csr_matrix((weights,(rows,cols)),shape=(len(names),len(reactions)))
    ops=dict(plus=operator.add,minus=operator.sub,times=operator.mul,divide=operator.truediv,power=operator.pow)
    def compile_tree(node,values):
        if isinstance(node,str):
            data=np.array(next(values))
            return (lambda y:y[data]) if node=='ci' else (lambda y:data)
        op=ops[node[0]]
        terms=[compile_tree(child,values) for child in node[1]]
        return lambda y:reduce(op,(fn(y) for fn in terms))
    batches=[]
    for key,group in groups.items():
        ids,values=zip(*group)
        batches.append((np.array(ids),compile_tree(key,zip(*values))))
    def rhs(y,light):
        state=np.concatenate((y,graph@y,[light,1.]))
        flux=np.empty(stoich.shape[1])
        for ids,fn in batches:
            flux[ids]=fn(state)
        return stoich@flux
    return rhs


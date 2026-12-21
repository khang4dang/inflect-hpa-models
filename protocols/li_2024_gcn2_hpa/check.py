"""Verify Li 2024 full and reduced baseline protocols and a stress pulse in darkness.

Run from the repository root. SBML reaction rates, graph weights and event
assignments are evaluated from the XML. The reference uses direct equations,
regenerated synthetic neurons and a separate piecewise input schedule. For
the 3-neuron models both formats are also simulated with RoadRunner.
"""
import os
for var in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[var] = "1"
import sys
import hashlib
import json
import operator
from collections import defaultdict
from functools import reduce
from pathlib import Path
from types import SimpleNamespace
from xml.etree import ElementTree as ET
import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import csr_matrix
from scipy.spatial.distance import cdist

sys.path.insert(0, str(Path.cwd() / "scripts"))
import check_network_balances as checks

from scipy.stats import qmc

HERE = Path(__file__).resolve().parent
BASELINE = [(0,1,1), (12,0,1), (24,1,1), (36,0,1), (48,1,1)]
PULSE = [(0,0,1), (18,0,5), (21,0,1), (48,0,1)]
OPS = dict(plus=operator.add, minus=operator.sub, times=operator.mul,
           divide=operator.truediv, power=operator.pow, eq=operator.eq)


def load_model(xml, n):
    size = 11*n+7
    model = ET.fromstring(xml)[0]
    for t in model.iter():
        t.tag = t.tag.split('}')[-1]
    assert float(model.find('listOfCompartments/compartment').get('size')) == 1
    species = model.find('listOfSpecies')
    params = model.find('listOfParameters')
    initial = {s.get('id'): float(s.get('initialConcentration')) for s in species}
    assert len(initial) == size
    initial.update({p.get('id'): float(p.get('value', 'nan')) for p in params})
    ix = {name:i for i,name in enumerate(initial)}
    state = np.array(list(initial.values()))
    y0 = state[:size].copy()

    # Evaluate the actual assignment-rule branches. Compile each of the three
    # transmitter graphs once since only coupling_mode selects among them.
    def scalar(t, values):
        if t.tag == 'ci':
            return values[ix[t.text.strip()]]
        if t.tag == 'cn':
            return float(t.text)
        assert t.tag == 'apply'
        return reduce(OPS[t[0].tag], (scalar(c, values) for c in t[1:]))

    def linear(t, row, entries, w=1.):
        if t.tag == 'ci':
            col = ix[t.text.strip()]
            assert col < size
            entries.append((row, col, w))
        elif t.tag == 'cn':
            assert float(t.text) == 0
        elif t[0].tag == 'plus':
            for c in t[1:]:
                linear(c, row, entries, w)
        elif t[0].tag == 'divide':
            linear(t[1], row, entries, w/scalar(t[2], state))
        else:
            assert t[0].tag == 'times'
            for factor in t[1:-1]:
                if factor.tag == 'ci':
                    assert factor.text.strip().endswith('_K')
                w *= scalar(factor, state)
            linear(t[-1], row, entries, w)

    rules = model.find('listOfRules')
    target = np.array([ix[r.get('variable')] for r in rules])
    assert len(rules) == n+1 and all(r.tag == 'assignmentRule' for r in rules)
    graphs = []
    for mode in range(3):
        entries = []
        values = state.copy()
        values[ix['coupling_mode']] = mode
        for i, rule in enumerate(rules):
            expr = rule.find('math')[0]
            if expr.tag == 'piecewise':
                expr = next(piece[0] for piece in expr
                            if piece.tag == 'otherwise' or scalar(piece[1], values))
            linear(expr, i, entries)
        rows, cols, weights = zip(*entries)
        graphs.append(csr_matrix((weights, (rows, cols)), shape=(len(rules), size)))

    # Group mass-balance terms by MathML syntax and evaluate each group at once.
    def signature(t, leaves):
        if t.tag in ('ci','cn'):
            leaves.append(ix[t.text.strip()] if t.tag == 'ci' else float(t.text))
            return t.tag
        assert t.tag == 'apply'
        return (t[0].tag, tuple(signature(x, leaves) for x in t[1:]))

    groups = defaultdict(list)
    rows, cols, weights = [], [], []
    reactions = model.find('listOfReactions')
    for j, rx in enumerate(reactions):
        args = []
        key = signature(rx.find('kineticLaw/math')[0], args)
        groups[key].append((j,args))
        for side, sign in [('listOfReactants',-1), ('listOfProducts',1)]:
            for item in rx.findall(side+'/speciesReference'):
                rows.append(ix[item.get('species')])
                cols.append(j)
                weights.append(sign*float(item.get('stoichiometry','1')))
    stoich = csr_matrix((weights,(rows,cols)), shape=(size,len(reactions)))

    def compile_tree(node, values):
        if isinstance(node, str):
            data = np.array(next(values))
            return (lambda: state[data]) if node == 'ci' else (lambda: data)
        op = OPS[node[0]]
        terms = [compile_tree(child, values) for child in node[1]]
        return lambda: reduce(op, (fn() for fn in terms))

    batches = []
    for key, group in groups.items():
        ids, values = zip(*group)
        batches.append((np.array(ids), compile_tree(key, zip(*values))))

    def rhs(t,y):
        state[:size] = y
        state[target] = graphs[int(state[ix['coupling_mode']])] @ y
        flux = np.empty(stoich.shape[1])
        for ids, fn in batches:
            flux[ids] = fn()
        return stoich @ flux


    # For these models all trigger times depend only on input parameters.
    triggers = []
    for event in model.find('listOfEvents'):
        expr = event.find('trigger/math')[0]
        assert expr[0].tag == 'geq' and expr[1].tag == 'csymbol'
        assert expr[1].get('definitionURL').endswith('/time')
        assert event.find('delay') is None and event.find('priority') is None
        assignments = [(ix[e.get('variable')], e.find('math')[0])
                       for e in event.find('listOfEventAssignments')]
        triggers.append((expr[2],assignments))
    executed = []

    def apply(y, row):
        hour, light, stress = row
        state[:size] = y
        for trigger, assignments in triggers:
            threshold = scalar(trigger, state)
            if hour == threshold:
                updates = [(i, scalar(expr, state)) for i,expr in assignments]
                for i, val in updates:
                    state[i] = val
                executed.append(hour)
        assert state[ix['light_input']] == light
        assert state[ix['stress_input']] == stress
        assert state[ix['coupling_mode']] == 2
        if 'next_switch' in ix:
            assert state[ix['next_switch']] == hour+12
        return state[:size].copy()

    return initial, y0, rhs, apply, len(reactions), executed


def reference(initial, n, feedback):
    # Table S1 and independent Sobol factors. Only the pulse trial uses feedback.
    params = {name: np.full(n,value) for name,value in checks.NEURON.items()}
    params.pop('kfb')
    points = qmc.Sobol(20,scramble=False).random_base2((n-1).bit_length())[:n]
    for j,name in enumerate(k for k in params if k in checks.CLOCK):
        params[name] *= .955+.06*points[:,j]
    for i in range(n):
        checks.check_values(initial, {f'p{i}_{key}':x[i] for key,x in params.items()})
    checks.check_values(initial, {'h_'+key:x for key,x in checks.HPA.items()})
    checks.check_values(initial, dict(kfb=feedback))
    k = SimpleNamespace(**params)
    h = SimpleNamespace(**checks.HPA)
    if n == 3:
        xy = np.array([[0.,0.],[.2,0.],[1.,0.]])
    else:
        rng = np.random.default_rng(6302024)
        angle = rng.uniform(0,2*np.pi,n)
        radius = np.sqrt(rng.random(n))
        xy = np.c_[radius*np.cos(angle), radius*np.sin(angle)]
    a = cdist(xy,xy) < .5
    graph = csr_matrix(a/a.sum(axis=1)[:,None])
    y = np.ones((n,11))
    y[:,:3] = 0
    y0 = np.r_[y.ravel(), [1,1,1,25.8,540.7,0,0]]
    light, stress = 1, 1

    def apply(y,row):
        nonlocal light, stress
        _, light, stress = row
        return y.copy()

    def rhs(t,y):
        x = y[:-7].reshape(n,11)
        g, e, atf, v = x[:,:4].T
        pc, pn, cb = x[:,5], x[:,6], x[:,10]
        crh, acth, cort, rm, gr, dr, dn = y[-7:]
        signal = k.K * (graph@v)
        isr = np.column_stack((
            k.kGCN2*signal*(k.GCN2T-g)-k.kdGCN2*g,
            k.keIF*g*(k.eIFT-e)-k.kdeIF*e,
            k.kATF*e-k.kdATF*atf,
            k.kvs*(1+feedback*cort)*pc-k.kdv*v))
        act = cb+k.vc1*atf**k.c
        source = k.v1b*act/(k.k1b*(1+(pn/k.k1i)**k.p+act))+k.vl*k.lis*light
        clock = checks.clock_rates(x[:,4:],k,source,k.k4b)
        hpa = [
            h.ks*stress*h.kp1*h.Kp1/(h.Kp1+dn)-h.Vd1*crh/(h.Kd1+crh)*(1+h.vcoe*(1+v.mean())),
            h.kp2*h.Kp2*crh/(h.Kp2+dn)-h.Vd2*acth/(h.Kd2+acth),
            h.kp3*acth-h.Vd3*cort/(h.Kd3+cort),
            h.ksynRm*(1-dn/(h.IC50Rm+dn))-h.kdegRm*rm,
            h.ksynR*rm+h.rf*h.kre*dn-h.kon*cort*gr-h.kdegR*gr,
            h.kon*cort*gr-h.kT*dr,
            h.kT*dr-h.rf*h.kre*dn]
        return np.concatenate((np.column_stack((isr,clock)).ravel(),hpa))
    return y0, rhs, apply


def integrate(y, rhs, apply, tol, schedule):
    traces, edges, rates = [], [], []
    for a,b in zip(schedule,schedule[1:]):
        y = apply(y,a)
        traces.append(y)
        rates.append(rhs(a[0],y))
        result = solve_ivp(rhs,(a[0],b[0]),y,method='DOP853',rtol=tol,atol=tol*.01,
                           max_step=.1,t_eval=np.arange(a[0]+.25,b[0]+.01,.25))
        assert result.success
        traces.extend(result.y.T[:-1])
        y = result.y[:,-1]
        edges.append(y)
    traces.append(apply(y,schedule[-1]))
    rates.append(rhs(48,traces[-1]))
    return np.vstack(traces+edges), np.vstack(rates)



def small_check(path, xml, names, direct, pulse):
    import antimony
    import roadrunner
    import libsbml
    antimony.clearPreviousLoads()
    if antimony.loadAntimonyFile(str(path/'model.ant'))<1:
        raise ValueError(antimony.getLastError())
    trajectories = []
    for source in (xml, antimony.getSBMLString(None)):
        doc = libsbml.readSBMLFromString(source)
        doc.checkConsistency()
        assert all(doc.getError(i).getSeverity()<2 for i in range(doc.getNumErrors()))
        rr = roadrunner.RoadRunner(source)
        rr.integrator.absolute_tolerance = 1e-12
        rr.integrator.relative_tolerance = 1e-10
        x = np.array(rr.simulate(0,48,193,selections=['time','light_input','stress_input']+names))
        t = x[:,0]
        light = np.zeros_like(t) if pulse else (t%24<12).astype(float)
        stress = np.where((t>=18)&(t<21),5.,1.) if pulse else np.ones_like(t)
        np.testing.assert_allclose(x[:,1],light,atol=1e-10)
        np.testing.assert_allclose(x[:,2],stress,atol=1e-10)
        trajectories.append(x[:,3:])
    difference = np.max(abs(trajectories[0]-trajectories[1]))
    gap = np.max(abs(trajectories[0]-direct)/(1+abs(direct)))
    assert difference<1e-7 and gap<1e-6
    return dict(max_format_gap=float(difference), cvode_max_scaled_gap=float(gap))


def verify(protocol):
    path = HERE/protocol
    n = 500 if protocol == 'baseline' else 3
    pulse = protocol == 'dd_stress'
    schedule = PULSE if pulse else BASELINE
    feedback = .05 if pulse else 0.
    xml = (path/'model.xml').read_text()
    if '--reexport' in sys.argv and n == 500:
        import antimony
        antimony.clearPreviousLoads()
        if antimony.loadAntimonyFile(str(path/'model.ant'))<1:
            raise ValueError(antimony.getLastError())
        assert antimony.getSBMLString(None).strip() == xml.strip()
    env, y0, rhs, apply, reactions, events = load_model(xml,n)
    exported, rates = integrate(y0,rhs,apply,1e-9,schedule)
    assert events == ([18,21] if pulse else [12,24,36,48])
    direct, ref_rates = integrate(*reference(env,n,feedback),1e-11,schedule)
    rate_gap = np.max(abs(rates-ref_rates)/(1+abs(ref_rates)))
    error = abs(exported-direct)
    scaled = error/(1+abs(direct))
    assert rate_gap < 1e-6 and scaled.max() < 1e-6
    assert np.isfinite(exported).all() and np.min(exported)>=-1e-9
    assert reactions == n*26+13
    result = dict(neurons=n,states=len(y0),reactions=reactions,feedback=feedback,
                  antimony_sha256=hashlib.sha256((path/'model.ant').read_bytes()).hexdigest(),
                  sbml_sha256=hashlib.sha256(xml.encode()).hexdigest(),
                  schedule_hour_light_stress=schedule,trigger_times_h=events,
                  quarter_hour_samples=193,extra_segment_endpoints=len(schedule)-1,
                  comparisons=error.size,max_absolute_gap=float(error.max()),
                  max_scaled_gap=float(scaled.max()),max_scaled_rate_gap=float(rate_gap),
                  min_sample=float(exported.min()))
    if n == 3:
        result.update(small_check(path,xml,list(env)[:len(y0)],direct[:193],pulse))
    return result


if __name__ == '__main__':
    report = dict(hours=48,method="DOP853",sbml_rtol=1e-9,direct_rtol=1e-11,
                  output_interval_h=.25,scaled_tolerance=1e-6)
    for name in ('small_baseline','dd_stress','baseline'):
        if '--small-only' in sys.argv and name=='baseline':
            continue
        report[name] = verify(name)
    print(json.dumps(report,indent=2))

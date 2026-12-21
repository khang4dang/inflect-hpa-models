"""Compare both 500-cell reaction networks with direct equations for 48 h.

Run from the repository root with Python, NumPy and SciPy. Use --reexport
to check the Antimony conversion with libAntimony 3.3.0 and libSBML 5.21.2.
Only the MathML operations and instantaneous time events in these files
are supported. Re-exporting the two Antimony files can take several minutes.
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

N, SIZE = 500, 5507
# Hour, light, stress, coupling mode (0 none, 1 self, 2 neighboring cells).
SCHEDULE = [(0,1,1,2), (12,0,2,2), (18,0,5,2), (21,0,2,2), (24,1,1,2),
            (30,0,1,2), (36,0,2,0), (42,1,2,1), (48,1,1,1)]
OPS = dict(plus=operator.add, minus=operator.sub, times=operator.mul,
           divide=operator.truediv, power=operator.pow, eq=operator.eq)


def load_model(xml):
    model = ET.fromstring(xml)[0]
    for t in model.iter():
        t.tag = t.tag.split('}')[-1]
    assert float(model.find('listOfCompartments/compartment').get('size')) == 1
    species = model.find('listOfSpecies')
    params = model.find('listOfParameters')
    initial = {s.get('id'): float(s.get('initialConcentration')) for s in species}
    assert len(initial) == SIZE
    initial.update({p.get('id'): float(p.get('value', 'nan')) for p in params})
    ix = {name:i for i,name in enumerate(initial)}
    state = np.array(list(initial.values()))
    y0 = state[:SIZE].copy()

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
            assert col < SIZE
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
            if t[1].tag == 'ci':
                assert t[1].text.strip().endswith('_K')
            linear(t[2], row, entries, w*scalar(t[1], state))

    rules = model.find('listOfRules')
    target = np.array([ix[r.get('variable')] for r in rules])
    assert len(rules) == 501 and all(r.tag == 'assignmentRule' for r in rules)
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
        graphs.append(csr_matrix((weights, (rows, cols)), shape=(len(rules), SIZE)))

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
    stoich = csr_matrix((weights,(rows,cols)), shape=(SIZE,len(reactions)))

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
        state[:SIZE] = y
        state[target] = graphs[int(state[ix['coupling_mode']])] @ y
        flux = np.empty(stoich.shape[1])
        for ids, fn in batches:
            flux[ids] = fn()
        return stoich @ flux

    events = {}
    for event in model.find('listOfEvents'):
        trigger = event.find('trigger/math')[0]
        assert trigger[0].tag == 'geq' and trigger[1].tag == 'csymbol'
        assert trigger[1].get('definitionURL').endswith('/time')
        assert event.find('delay') is None and event.find('priority') is None
        hour = float(trigger[2].text)
        assert hour not in events
        events[hour] = [(ix[e.get('variable')], e.find('math')[0])
                        for e in event.find('listOfEventAssignments')]
    assert sorted(events) == [e[0] for e in SCHEDULE[1:]]

    def apply(y, row):
        hour, light, stress, mode = row
        state[:SIZE] = y
        # Compute all event assignments using the same pre-event state.
        updates = [(i, scalar(expr, state)) for i,expr in events.get(hour,())]
        for i, val in updates:
            state[i] = val
        assert list(state[[ix['light_input'], ix['stress_input'], ix['coupling_mode']]]) == [light,stress,mode]
        for key, value in [('GCN2T',20 if hour>=12 else 10), ('eIFT',7.5 if hour>=24 else 15),
                           ('kdATF',0 if hour>=30 else 3)]:
            assert all(state[ix[f'p{i}_{key}']] == value for i in range(N))
        return state[:SIZE].copy()
    return initial, y0, rhs, apply, len(reactions), sum(map(len,events.values()))


def reference(initial, powered):
    # Rebuild independent synthetic Sobol factors and neuronal positions.
    k = checks.gcn2_parameters(N, initial)
    h = SimpleNamespace(**checks.HPA)
    rng = np.random.default_rng(6302024)
    angle = rng.uniform(0, 2*np.pi, N)
    radius = np.sqrt(rng.random(N))
    xy = np.c_[radius*np.cos(angle), radius*np.sin(angle)]
    a = cdist(xy, xy) < .5
    graph = csr_matrix(a/a.sum(axis=1)[:,None])
    y = np.ones((N,11))
    y[:,:3] = 0
    y0 = np.r_[y.ravel(), [1,1,1,25.8,540.7,0,0]]
    light, stress, mode = 1, 1, 2

    def apply(y, row):
        nonlocal light, stress, mode
        hour, light, stress, mode = row
        z = y.copy()
        if hour == 12:
            z[:11*N:11] *= 2
            k.GCN2T[:] = 20
        if hour == 24:
            z[1:11*N:11] *= .5
            k.eIFT[:] = 7.5
        if hour == 30:
            k.kdATF[:] = 0
        return z

    def rhs(t,y):
        x = y[:-7].reshape(N,11)
        g, e, atf, v = x[:,:4].T
        pc, pn, cb = x[:,5], x[:,6], x[:,10]
        crh, acth, cort, rm, gr, dr, dn = y[-7:]
        signal = k.K * (graph@v if mode == 2 else v if mode == 1 else 0)
        isr = np.column_stack((
            k.kGCN2*signal*(k.GCN2T-g)-k.kdGCN2*g,
            k.keIF*g*(k.eIFT-e)-k.kdeIF*e,
            k.kATF*e-k.kdATF*atf,
            k.kvs*(1+k.kfb*cort)*pc-k.kdv*v))
        act = cb+k.vc1*atf**k.c
        source = k.v1b*act/(k.k1b*(1+(pn/k.k1i)**k.p+act))+k.vl*k.lis*light
        clock = checks.clock_rates(x[:,4:],k,source,k.k4b**k.r if powered else k.k4b)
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


def integrate(y, rhs, apply, tol):
    traces, edges, rates = [], [], []
    for a,b in zip(SCHEDULE,SCHEDULE[1:]):
        y = apply(y,a)
        traces.append(y)
        rates.append(rhs(a[0],y))
        result = solve_ivp(rhs,(a[0],b[0]),y,method='DOP853',rtol=tol,atol=tol*.01,
                           max_step=.1,t_eval=np.arange(a[0]+.25,b[0]+.01,.25))
        assert result.success
        traces.extend(result.y.T[:-1])
        y = result.y[:,-1]
        edges.append(y)
    traces.append(apply(y,SCHEDULE[-1]))
    rates.append(rhs(48,traces[-1]))
    return np.vstack(traces+edges), np.vstack(rates)


def verify(path, powered):
    xml = (path/'model.xml').read_text()
    if '--reexport' in sys.argv:
        import antimony
        antimony.clearPreviousLoads()
        if antimony.loadAntimonyFile(str(path/'model.ant')) < 0:
            raise RuntimeError(antimony.getLastError())
        regenerated = antimony.getSBMLString(None)
        if regenerated.strip() != xml.strip():
            raise ValueError("SBML text differs after Antimony re-export. Check library versions.")
    env, y0, rhs, apply, reactions, assignments = load_model(xml)
    exported, sbml_rates = integrate(y0, rhs, apply, 1e-9)
    direct, direct_rates = integrate(*reference(env,powered), 1e-11)
    rate_gap = np.max(abs(sbml_rates-direct_rates)/(1+abs(direct_rates)))
    assert rate_gap < 1e-6
    err = abs(exported-direct)
    scaled = err/(1+abs(direct))
    assert np.isfinite(exported).all() and np.min(exported) >= -1e-8
    assert np.max(scaled) < 1e-6
    return dict(antimony_sha256=hashlib.sha256((path/'model.ant').read_bytes()).hexdigest(),
                initial_and_post_event_rate_max_scaled_gap=float(rate_gap),
                sbml_sha256=hashlib.sha256(xml.encode()).hexdigest(),
                reactions=reactions, event_assignments=assignments,
                samples=len(exported), comparisons=err.size,
                max_absolute_gap=float(err.max()), max_scaled_gap=float(scaled.max()),
                min_sample=float(exported.min()),
                pre_event_max_scaled_gap=float(scaled[-8:].max()),
                post_event_max_scaled_gap=float(scaled[[4*r[0] for r in SCHEDULE[1:]]].max()))


if __name__ == '__main__':
    report = dict(hours=48, states=SIZE, method="DOP853", output_interval_h=.25,
                  extra_pre_event_samples=8, schedule_hour_light_stress_mode=SCHEDULE,
                  sbml_rtol=1e-9, direct_rtol=1e-11, scaled_tolerance=1e-6)
    report['inherited'] = verify(checks.LI24, True)
    report['literal'] = verify(checks.LI24/'variants/full500/literal_supplement_combined', False)
    print(json.dumps(report, indent=2))

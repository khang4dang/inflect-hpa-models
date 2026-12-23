"""Figure 7 reconstruction using only previously recorded coefficient sets.

Run python precision.py --output precision.json. The 2009 reaction files are
unchanged. The later study provides candidate scalar values, not a replacement
for the 2009 equations. No regression or optimization of coefficients is used.
"""
from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
import antimony
import numpy as np
from replay import (MODEL, REST, STATES, CASES, solve, engine, reference_rhs,
                    normalization, assess)

HERE = Path(__file__).resolve().parent
# Table 1. The absent inhibitor transcript loss is assigned its synthesis rate.
TABLE = dict(K_in_mRNA_R=.09, k_P_R=1.74, K_out_mRNA_R=.25, k_NFkB1=16.29,
             k_NFkB2=1.18, K_in_IkBa=.46, k_IkBa1=13.27, K_out_IkBa=.46,
             K_in_P=.03, k_P1=29.74, k_P2=9.05, K_out_P=.33,
             K_in_A=.09, k_A1=.01, k_A_E=5.3, K_out_A=.59,
             K_in_E=.08, k_E_P=2.21, K_out_E=.28)
# Shared scalar entries from the related autonomic model. The A path differs
# in that model. K_in_A is a sensitivity check here, not source confirmation.
RELATED = dict(K_in_mRNA_R=.091431, k_P_R=1.7402, K_out_mRNA_R=.32, k_NFkB1=16.294,
               k_NFkB2=1.1861, K_in_IkBa=.46337, k_IkBa1=13.273, K_out_IkBa=.46337,
               K_in_P=.033116, k_P1=29.741, k_P2=9.0505, K_out_P=.3255,
               K_in_A=.093073, k_A1=.01, k_A_E=5.3, K_out_A=.5636,
               K_in_E=.08, k_E_P=2.21, K_out_E=.2568)
LOSSES = ('K_out_mRNA_R', 'K_out_P', 'K_out_A', 'K_out_E')
PROFILES = ('rest', 'baseline', 'high_control', 'bolus')
GRID = np.arange(481)/20


def unit_losses(p):
    return dict(K_out_mRNA_R=p['K_in_mRNA_R']*(1+p['k_P_R']),
                K_out_P=p['K_in_P']*(1+p['k_P2']),
                K_out_A=p['K_in_A']*(1+p['k_A1'])*(1+p['k_A_E']),
                K_out_E=p['K_in_E']*(1+p['k_E_P']))


def vectors():
    changed = {key: val for key, val in RELATED.items() if key not in LOSSES}
    arms = {
        'rounded': {},
        'P_only': {'K_in_P': RELATED['K_in_P']},
        'other_than_P': {k: v for k, v in changed.items() if k != 'K_in_P'},
        'shared_except_A': {k: v for k, v in changed.items() if k != 'K_in_A'},
        'shared': changed,
    }
    for arm, updates in arms.items():
        p = {**TABLE, **updates}
        yield arm+'_published_losses', p
        yield arm+'_unit_losses', {**p, **unit_losses(p)}
    # Stored coefficients and effective equations are distinct in the later model.
    yield 'shared_stored_losses', RELATED


def balances(t, y, case, den, p):
    # Start with the independently integrated 2009 balances, then replace the
    # six affected equations. The 2009 anti-inflammatory pathway is retained.
    dy = reference_rhs(t, y, case, 0, den)
    mr, k, n, mi, i, pro, anti, energy = y[3:11]
    dy[3] = p['K_in_mRNA_R']*(1+p['k_P_R']*pro) - p['K_out_mRNA_R']*mr
    dy[5] = p['k_NFkB1']*k*(1-n)/(1+i) - p['k_NFkB2']*n*i
    signal = y[14]/den if case.target == 'IkBa' else 0.
    dy[6] = p['K_in_IkBa']*(1+p['k_IkBa1']*n)*(1+signal) - p['K_out_IkBa']*mi
    dy[8] = p['K_in_P']*(1+p['k_P1']*n)*(1+p['k_P2']*energy)/anti - p['K_out_P']*pro
    dy[9] = p['K_in_A']*(1+p['k_A1']*pro)*(1+p['k_A_E']*energy) - p['K_out_A']*anti
    dy[10] = p['K_in_E']*(1+p['k_E_P']*pro)/anti - p['K_out_E']*energy
    return dy


def simulate(name, p, rr_models):
    case = CASES[name]
    den = normalization(True, 0, 0, 0.)[0] if case.bolus else 1.
    initial = REST.copy()
    initial[[1,3,8,9,10]] = 1.
    initial[0] = case.lps
    ref = solve(lambda t,y: balances(t,y,case,den,p), (0,24), initial).sol(GRID).T
    traces = []
    for rr in rr_models:
        rr.resetToOrigin()
        for key, value in p.items():
            rr[key] = value
        rr['bolus'] = int(case.bolus)
        rr['reference_DRN'] = den
        for key, value in zip(STATES, initial, strict=True):
            rr[key] = value
        traces.append(np.array(rr.simulate(0,24,len(GRID),selections=STATES)))
    np.testing.assert_allclose(*traces, rtol=0, atol=1e-8)
    error = np.max(np.abs(np.asarray(traces)-ref)/(1+abs(ref)))
    if not np.isfinite(error) or error > 1e-6:
        raise ArithmeticError((name,error))
    if name == 'rest' and all(p[k] == v for k,v in unit_losses(p).items()):
        np.testing.assert_allclose(ref,np.broadcast_to(initial,ref.shape),atol=1e-8,rtol=0)
    trajectory = dict(zip(STATES,traces[1].T,strict=True))
    trajectory.update(time=GRID, DRNnorm=trajectory['DRN']/den)
    v = trajectory['P']
    stats = dict(P_peak=v.max(), P_13_4h=v[268], P_24h=v[-1],
                 max_scaled_error=error, between_formats=np.max(abs(traces[0]-traces[1])))
    if name == 'rest':
        stats['max_rest_drift'] = np.max(abs(traces[1]-initial))
    return trajectory, stats


def evaluate():
    antimony.clearPreviousLoads()
    if antimony.loadAntimonyString((MODEL/'model.ant').read_text()) < 1:
        raise RuntimeError(antimony.getLastError())
    rr_models = [engine(antimony.getSBMLString(None)), engine((MODEL/'model.xml').read_text())]
    for rr in rr_models:
        for k,v in TABLE.items():
            np.testing.assert_allclose(rr[k],v,rtol=0,atol=1e-12)
    figures = json.loads((HERE/'readings.json').read_text())['figures']
    differences = {k:dict(paper=TABLE[k] if k!='K_out_IkBa' else None,
                          replay=TABLE[k], related=RELATED[k], delta=RELATED[k]-TABLE[k])
                   for k in TABLE if TABLE[k] != RELATED[k]}
    tests = {}
    for arm, values in vectors():
        traces, metrics = {}, {}
        for key in PROFILES:
            traces[key], metrics[key] = simulate(key, values, rr_models)
        for key, f, branch in [('baseline',2,'model'),('high_control',7,'control'),('bolus',7,'treated')]:
            p = figures[str(f)]['P']
            metrics[key]['P_curve'] = assess(traces,f,'P',p,branch,'primary')
        scores = [assess(traces,7,k,p,b,'primary') for k,p in figures['7'].items() for b in p['readings']]
        tests[arm] = dict(losses={k:values[k] for k in LOSSES}, simulations=metrics,
                          figure7_by_curve=scores,
                          figure7_counts={s:sum(row['status']==s for row in scores)
                                          for s in ('pass','fail','insufficient')})
    files = [MODEL/'model.ant', MODEL/'model.xml', HERE/'readings.json', HERE/'replay.py', HERE/'precision.py']
    return dict(sha256={x.name:sha256(x.read_bytes()).hexdigest() for x in files},
                scope='Normalized initial values, published 2009 equations and existing schedules only.',
                sources='Foteinou et al. 2009 Table 1 and corresponding entries in a later autonomic model.',
                interpretation='The later coefficient set is a sensitivity test. Its A pathway differs. Stored losses may be overwritten by equations.',
                differences=differences, affected_losses=LOSSES,
                loss_conventions='published keeps four Table 1 losses, unit balances them at rest, stored uses the later file entries. Inhibitor transcript loss follows synthesis in every arm.',
                P_only='Change K_in_P only before choosing the loss convention. Under unit losses this also changes K_out_P.',
                n_simulations=len(tests)*len(PROFILES), tests=tests)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args = parser.parse_args()
    args.output.write_text(json.dumps(evaluate(),indent=2,allow_nan=False)+'\n')

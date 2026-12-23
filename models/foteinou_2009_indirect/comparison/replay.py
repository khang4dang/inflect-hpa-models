"""Compare paired reaction models with the reference balances and Figures 7–13.

Run from any directory. Only derived curve coordinates are needed. If supplied,
the optional archived summary is read locally and only errors are reported.
"""
import argparse
from collections import Counter
from dataclasses import asdict, dataclass
import hashlib
import json
from pathlib import Path

import antimony
import libsbml
import numpy as np
import roadrunner
from scipy.integrate import solve_ivp

HERE = Path(__file__).resolve().parent
STATES = ('LPS', 'mRNA_R', 'R', 'LPSR', 'DRstar', 'P', 'A', 'E')
T = np.arange(481)/20
GROUP_SHA = '4fd1f444b95627b124479791b6fd06753caff9f710c9474a9c47092ec91b2444'


@dataclass(frozen=True)
class Trial:
    initial: float
    clearance: float = 6.79
    signal_loss: float = .33
    at: float = 1e9
    second: float = 0
    retain: int = 1


def scenarios():
    trials = {'zero': Trial(0), **{f'dose{i}': Trial(i) for i in range(1, 5)},
              'half_lps_clearance': Trial(1, clearance=3.395),
              'half_signal_loss': Trial(1, signal_loss=.165)}
    for key, initial, at, second in [('rapid', .5, 4, 1), ('protective', 1, 4, 4),
                                     ('potentiation', 1, .5, 2)]:
        for name, first in [(key, initial), (key + '_control', 0)]:
            for retain, suffix in [(1, ''), (0, '_reset')]:
                trials[name + suffix] = Trial(first, at=at, second=second, retain=retain)
    return trials


def reference(trial, *, method='DOP853', literal_basal=False, cancel_a=False):
    # Direct balance equations, independent of the SBML reaction representation.
    basal = 13.467 if literal_basal else .2114
    r0 = basal/.2114
    y = np.array([trial.initial, r0, r0, 0., 0., 1., 1., 1.])

    def rates(t, z):
        lps, mrna, receptor, bound, signal, pro, anti, energy = z
        formation = 2*bound if cancel_a else 2*bound/anti
        return [
            lps*(4.5*(1-lps)-trial.clearance),
            basal*(1+13.467*signal) - .2114*mrna,
            .02*(mrna-receptor) + .04*bound - 3*lps*receptor,
            3*lps*receptor - 2.04*bound,
            formation - trial.signal_loss*signal + 3*signal**5/(1+signal**5),
            .0927*(1+15.717*signal)*(1+25.191*energy)/anti - 2.4279057*pro,
            .2557*(1+.0222*pro)*(1+2.2906*energy) - .860085642524*anti,
            .0503*(1+3.6441*pro)/anti - .23359823*energy]

    result = np.empty((len(T), len(y)))
    start = 0.
    for stop in ([trial.at, 24.] if trial.at < 24 else [24.]):
        sol = solve_ivp(rates, (start, stop), y, method=method, rtol=1e-10,
                        atol=1e-12, max_step=.1, dense_output=True)
        if not sol.success:
            raise RuntimeError(sol.message)
        use = (T >= start) & (T <= stop)
        result[use] = sol.sol(T[use]).T
        if stop < 24:
            y = result[use][-1].copy()
            y[0] = trial.retain*y[0] + trial.second
            start = stop
    return result


def exact_lps(trial):
    net = 4.5 - trial.clearance

    def solution(x, dt):
        return x*np.exp(net*dt)/(1 + 4.5*x*np.expm1(net*dt)/net)

    out = solution(trial.initial, T)
    if trial.at < 24:
        mask = T >= trial.at
        initial = trial.retain*solution(trial.initial, trial.at) + trial.second
        out[mask] = solution(initial, T[mask]-trial.at)
    return out


def load(s):
    doc = libsbml.readSBMLFromString(s)
    doc.checkConsistency()
    if doc.getNumErrors():
        raise ValueError(doc.getErrorLog().toString())
    m = doc.getModel()
    assert (doc.getLevel(), doc.getVersion()) == (3, 2)
    assert (m.getNumSpecies(), m.getNumReactions(), m.getNumRules(), m.getNumEvents()) == (8, 19, 3, 1)
    assert all(rule.isAssignment() for rule in m.getListOfRules())
    rr = roadrunner.RoadRunner(s)
    rr.integrator.relative_tolerance = 1e-11
    rr.integrator.absolute_tolerance = 1e-13
    return rr


def simulate(rr, trial):
    rr.resetToOrigin()
    rr['k_lps_2'] = trial.clearance
    rr['k4'] = trial.signal_loss
    rr['repeat_at'] = trial.at
    rr['repeat_input'] = trial.second
    rr['retain_LPS'] = trial.retain
    rr['LPS'] = trial.initial
    return np.array(rr.simulate(0, 24, len(T), selections=list(STATES)), copy=True)


def display(y, state, inverse=True):
    z = y[:, STATES.index(state)]
    return 1/z if state == 'E' and inverse else z


def verify():
    antimony.clearPreviousLoads()
    if antimony.loadAntimonyString((HERE.parent/'model.ant').read_text()) < 1:
        raise ValueError(antimony.getLastError())
    ant = load(antimony.getSBMLString(None))
    sbml = load((HERE.parent/'model.xml').read_text())
    trajectories, checks = {}, {}

    for name, trial in scenarios().items():
        x = simulate(ant, trial)
        y = simulate(sbml, trial)
        z = reference(trial)
        rk = reference(trial, method='RK45')
        if not all(np.isfinite(q).all() and q.min() > -1e-10 for q in (x, y, z, rk)):
            raise ValueError('Invalid state in ' + name)
        if name == 'zero':
            assert np.max(abs(y-y[0])) < 1e-9
        check = dict(formats=float(abs(x-y).max()),
                     dop853=float((abs(y-z)/(1+abs(z))).max()),
                     rk45=float((abs(y-rk)/(1+abs(rk))).max()),
                     exact_lps=float(abs(y[:, 0]-exact_lps(trial)).max()))
        assert check['formats'] < 1e-8 and check['exact_lps'] < 1e-7
        assert max(check.values()) < 1e-6, (name, check)
        trajectories[name] = y
        pro = display(y, 'P')
        post = T >= (trial.at if trial.at < 24 else 0)
        checks[name] = dict(trial=asdict(trial), max_error=check,
                            state_24h=dict(zip(STATES, y[-1])),
                            LPSR_max_3_min=float(y[:, 3].max()),
                            LPSR_max_hourly=float(y[::20, 3].max()),
                            LPSR_max_3_min_at_h=float(T[y[:, 3].argmax()]),
                            peak_P_after_last_input=float(pro[post].max()),
                            time_of_peak_P_h=float(T[post][pro[post].argmax()]))
    return trajectories, checks


def compare(data, traces, hourly=True, inverse=True, reset=False):
    out = {}
    trials = scenarios()
    for fig, packet in data.items():
        scores = {}
        for key, target in packet['traces'].items():
            case, state = key.split('/')
            if reset and int(fig) >= 11:
                case += '_reset'
            times, expected = np.array(target['readings']).T
            curve = display(traces[case], state, inverse)
            if hourly and int(fig) >= 8:
                knots = np.arange(25.)
                if trials[case].at < 24:
                    knots = np.unique(np.append(knots, trials[case].at))
                estimate = np.interp(times, knots, np.interp(knots, T, curve))
            else:
                estimate = np.interp(times, T, curve)
            err = abs(estimate-expected)
            rms = float(np.sqrt(np.mean(err**2)))
            worst = float(err.max())
            span = target['axis'][1]-target['axis'][0]
            ok = (rms <= .05*span and worst <= .10*span)
            if fig == '7' and state == 'LPS':
                ok = (rms <= .02 and worst <= .02)
            status = 'insufficient' if len(err) < 8 else ('pass' if ok else 'fail')
            scores[key] = dict(n=len(err), rmse=rms, max_abs=worst, axis_span=span, status=status)
        out[fig] = dict(counts=dict(Counter(v['status'] for v in scores.values())), traces=scores)
    return out


def summary_metrics(y, path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != GROUP_SHA:
        raise ValueError('Expected the archived six-row summary, not individual measurements')
    measured = np.loadtxt(path)
    assert measured.shape == (6, 4)
    measured[:, 3] = 1/measured[:, 3]
    out = {}
    for j, state in enumerate(('mRNA_R', 'P', 'A', 'E')):
        err = display(y, state)[np.array([0, 2, 4, 6, 9, 24])*20] - measured[:, j]
        out[state] = dict(n=6, rmse=float(np.sqrt(np.mean(err**2))), max_abs=float(abs(err).max()))
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path, help='Optional local aggregate file from the later group replay')
    parser.add_argument('--out', type=Path, default=Path.cwd(), help='Destination for results and plots')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    data = json.loads((HERE/'source_lines.json').read_text())
    traces, checks = verify()
    primary = compare(data, traces)
    alternates = {}
    for key, config in [('dense', dict(hourly=False)), ('direct_energy', dict(inverse=False)),
                        ('reset', dict(reset=True))]:
        result = compare(data, traces, **config)
        alternates[key] = {fig: r['counts'] for fig, r in result.items()}
    variants = {}
    for key, config in [('literal_basal', dict(literal_basal=True)),
                        ('cancel_inhibition', dict(cancel_a=True))]:
        alt = reference(Trial(1), **config)
        variants[key] = dict(state_24h=dict(zip(STATES, alt[-1])),
                             peak_P=float(alt[:, 5].max()), peak_DRstar=float(alt[:, 4].max()))
    packet = dict(n_trials=len(checks),
                  maxima={k: max(x['max_error'][k] for x in checks.values()) for k in checks['zero']['max_error']},
                  checks=checks, lines=primary, alternative_counts=alternates, table_interpretations=variants)
    (args.out/'results.json').write_text(json.dumps(packet, indent=2, allow_nan=False)+'\n')
    if args.archive:
        aggregate = summary_metrics(traces['dose1'], args.archive)
        (args.out/'aggregate_errors.json').write_text(json.dumps(aggregate, indent=2)+'\n')
    print('Maximum errors', packet['maxima'])
    print('Figure counts', {k: v['counts'] for k, v in primary.items()})
    from panels import render
    render(T, traces, display, args.out)


if __name__ == '__main__':
    main()

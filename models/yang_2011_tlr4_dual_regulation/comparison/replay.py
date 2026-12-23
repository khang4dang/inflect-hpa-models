"""Run the 25-state Yang model and generate the numerical panels.

Run python replay.py --output <directory>. Results are written only there.
"""
import argparse
from dataclasses import dataclass, asdict
import json
from pathlib import Path
import antimony
import libsbml
import numpy as np
import roadrunner
from scipy.interpolate import CubicSpline
from reference import integrate, STATES, SCALE

ROOT = Path(__file__).resolve().parents[1]
DELAY_HOURS = [0, .25, .5, .75, 1, 1.5, 2, 3, 6, 12, 24, 36, 48, 72, 96, 120, 144, 168, 192]


@dataclass(frozen=True)
class Run:
    initial: float = 1
    delay: float = 0
    second: float = 0
    mode: str = 'base'
    factor: int = 1
    end: float = 24


def experiments():
    runs = {'nominal': Run(), 'zero': Run(0), 'high': Run(4),
            'self': Run(mode='self'), 'complex': Run(mode='complex')}
    for label, h, amount, end in [('F4_top',13,1,48), ('F5',.5,1,24),
                                   ('F6',24,1,48), ('F7',24,4,48)]:
        runs[label+'_repeat'] = Run(1,h,amount,end=end)
        runs[label+'_control'] = Run(0,h,amount,end=end)
    runs['F5_single2'] = Run(2)
    for v in (1,4):
        for mode in ('clamp','protein'):
            runs[f'F8_dose{v}_{mode}'] = Run(1,24,v,mode,end=48)
    runs.update(F9_none=Run(1.5), F9_clamp=Run(1.5,mode='clamp'),
                F9_protein=Run(1.5,mode='protein'), F9_pi3k_loss5=Run(1.5,factor=5),
                F10_pi3k_loss10=Run(1,24,1,factor=10,end=48))
    for h in DELAY_HOURS:
        runs[f'ratio_{h}_repeat'] = Run(1,h,1,end=h+24)
        runs[f'ratio_{h}_control'] = Run(0,h,1,end=h+24)
    return runs


def models():
    antimony.clearPreviousLoads()
    if antimony.loadAntimonyString((ROOT/'model.ant').read_text()) < 1:
        raise ValueError(antimony.getLastError())
    for text in (antimony.getSBMLString(None), (ROOT/'model.xml').read_text()):
        document = libsbml.readSBMLFromString(text)
        document.checkConsistency()
        serious = [document.getError(k).getMessage() for k in range(document.getNumErrors())
                   if document.getError(k).getSeverity() >= libsbml.LIBSBML_SEV_ERROR]
        if serious:
            raise ValueError(serious)
        m = document.getModel()
        assert (document.getLevel(),document.getVersion()) == (3,2)
        assert (m.getNumSpecies(),m.getNumReactions(),m.getNumRules(),m.getNumEvents()) == (25,55,0,1)
        rr = roadrunner.RoadRunner(text)
        rr.integrator.relative_tolerance = 1e-10
        rr.integrator.absolute_tolerance = 1e-12
        rr.integrator.maximum_time_step = .1
        rr.integrator.maximum_num_steps = 200000
        yield rr


def simulate(rr, case):
    rr.resetToOrigin()
    # Two simultaneous input increments are combined before the first sample.
    rr['LPS'] = case.initial + (case.second if case.delay == 0 else 0)
    if case.delay:
        rr['challenge_hour'] = case.delay
        rr['second_input'] = case.second
    if case.mode == 'clamp':
        rr['transcript_enabled'] = 0
        rr['mRNA_IRAKM'] = 0
    if case.mode in ('clamp','protein'):
        rr['protein_enabled'] = 0
    if case.mode in ('self','complex'):
        rr['drive_IRAK'] = 0
        rr['drive_IKK' if case.mode == 'self' else 'drive_LPSR'] = 1
    rr['PI3K_loss_factor'] = case.factor
    return np.array(rr.simulate(0,case.end,int(case.end*40)+1,
                                selections=['time']+STATES),copy=True)


def peak(t, p, start):
    """Interpolate only the continuous P signal within the second response window."""
    select = (t >= start) & (t <= start+24)
    t, p = t[select], p[select]
    f = CubicSpline(t,p)
    stationary = f.derivative().roots(extrapolate=False)
    return float(max(np.r_[f(stationary),p[0],p[-1]]))


def lps(t, x):
    decay = np.exp(-2.29*t)
    return x*decay/(1+4.5*x*(1-decay)/2.29)


def simulate_all():
    ant, sbml = models()
    cache = {}
    traces, metrics = {}, {}
    for name, case in experiments().items():
        if case not in cache:
            a, b = simulate(ant,case), simulate(sbml,case)
            assert np.array_equal(a[:,0], b[:,0])
            t = b[:,0]
            y = integrate(t, case.initial, case.delay, case.second, case.mode, case.factor)
            def err(x,z):
                return float(np.max(abs(x-z)/(1+abs(z))))
            between = err(a[:,1:],b[:,1:])
            reference = max(err(a[:,1:],y),err(b[:,1:],y))
            assert np.isfinite(y).all() and between < 1e-8 and reference < 1e-6, (name,between,reference)
            values = dict(zip(['time']+STATES,b.T,strict=True))
            expected = lps(t,case.initial)
            if case.second:
                after = t >= case.delay
                expected[after] = lps(t[after]-case.delay, lps(case.delay,case.initial)+case.second)
            lps_error = float(np.max(abs(expected-values['LPS'])))
            assert lps_error < 1e-7
            assert min(np.min(values[k])+1 for k in ('IRAKM','IkBa','EPIR')) > 0
            assert min(values['A']) > 0 and min(values['FR_N']) > -26.2
            assert min(values['P']) > -1/0.2709
            if case.mode in ('clamp','protein'):
                assert max(abs(values['IRAKM'])) < 1e-10
            if case.mode == 'self':
                assert max(abs(values['IKK'])) < 1e-10
            pk = peak(t, values['P'], case.delay)
            delta_peak = abs(pk-peak(t,y[:,8],case.delay))
            assert delta_peak < 1e-6
            result = dict(schedule=asdict(case), max_scaled_formats=between,
                          max_scaled_reference=reference, max_absolute_LPS_error=lps_error,
                          max_P_in_window=pk, absolute_peak_discrepancy=delta_peak,
                          final_P=float(values['P'][-1]),
                          signed_minima={k:float(min(v)) for k,v in values.items() if min(v)<-1e-8})
            cache[case] = values,result
        traces[name],metrics[name] = cache[case]
    assert abs(max(traces['nominal']['FR_N'])-SCALE) < 1e-7
    ratio = [metrics[f'ratio_{h}_repeat']['max_P_in_window']/
             metrics[f'ratio_{h}_control']['max_P_in_window'] for h in DELAY_HOURS]
    summary = dict(unique_runs=len(cache), schedule_labels=len(metrics), delay_hours=DELAY_HOURS,
                   peak_ratios=ratio, solver_output_step_h=.025,
                   max_scaled_formats=max(v['max_scaled_formats'] for v in metrics.values()),
                   max_scaled_reference=max(v['max_scaled_reference'] for v in metrics.values()),
                   max_absolute_LPS_error=max(v['max_absolute_LPS_error'] for v in metrics.values()),
                   max_peak_error=max(v['absolute_peak_discrepancy'] for v in metrics.values()),
                   nominal_FR_N_peak=float(max(traces['nominal']['FR_N'])), cases=metrics)
    return traces,summary


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--readings',type=Path,nargs=3,metavar=('FIG2_CSV','SYMBOLS_JSON','FIG4_10_CSV'))
    args = p.parse_args()
    out = args.output
    out.mkdir(parents=True,exist_ok=True)
    traces, summary = simulate_all()
    (out/'results.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n')
    from score import evaluate
    report=evaluate(traces,summary,args.readings)
    (out/'panel_audit.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    from panels import make_plots
    make_plots(out,traces,summary)
    print(json.dumps({k:v for k,v in summary.items() if k!='cases'},indent=2))

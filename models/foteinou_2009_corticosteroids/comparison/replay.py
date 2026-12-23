"""Recompute Foteinou et al. (2009), PLOS ONE e4706, Figures 2–13.

Run with python comparison/replay.py from the model directory. Pass --output
to place generated results elsewhere. Units are model hours throughout.
"""
import argparse
from dataclasses import dataclass, asdict
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path

import antimony
import libsbml
import numpy as np
import roadrunner
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent
STATES = "LPS R LPSR mRNA_R IKK NFkBn mRNA_IkBa IkBa P A E Rm GR DR DRN".split()
REST = np.array([0, .9480583997680011, 0, .9480583997680011, 0, 0, 1, 0,
                 .9387905487994911, .9271838503737211, .9474857229871912,
                 25.8, 540.7, 0, 0])
TOL = 1e-6


@dataclass(frozen=True)
class Case:
    figure: int
    lps: float = 1.
    start: int = 0
    stop: int = 0
    plasma: float = 0.
    bolus: bool = False
    mass_number: bool = False
    target: str = "none"
    alternative_start: bool = False


CASES = {
    "rest": Case(0, 0),
    "baseline": Case(2),
    "half_clearance": Case(3),
    "induction_off": Case(4),
    "prior": Case(5),
    "receptor": Case(6, 0, bolus=True),
    "receptor_mass": Case(6, 0, bolus=True, mass_number=True),
    "high_control": Case(7, 4),
    "bolus": Case(7, 4, bolus=True, target="IkBa"),
    "concurrent": Case(8, 4, 0, 6, 20, target="IkBa"),
    "through": Case(9, 4, -6, 6, 20, target="IkBa"),
    "early": Case(10, 4, -12, -6, 20, target="IkBa"),
    "earliest": Case(11, 4, -18, -12, 20, target="IkBa"),
    "unity_rest": Case(0, 0, alternative_start=True),
    "unity_baseline": Case(2, alternative_start=True),
    "unity_high": Case(7, 4, alternative_start=True),
}
for f, target, labels in [(12, 'IkBa', [20, 100, 1000]), (13, 'A', [20, 50, 100])]:
    for label in labels:
        CASES[f'{target}_{label}'] = Case(f, 4, 1, 7, label, target=target)
        CASES[f'{target}_{label}_short'] = Case(f, 4, 1, 6, label, target=target)

MAIN = {2: 'baseline', 3: 'half_clearance', 4: 'induction_off', 5: 'prior',
        6: 'receptor', 7: 'bolus', 8: 'concurrent', 9: 'through', 10: 'early', 11: 'earliest'}


def input_drug(t, bolus, clamp):
    return clamp + bolus*(39130*np.exp(-7.54*t) + 12670*np.exp(-1.2*t))


def receptor_rates(y, concentration, mass_number=False):
    rm, gr, dr, drn = y
    bind = .00329*gr*concentration*(1 if mass_number else 1000/374.4706)
    return [2.9*(1-drn/(26.2+drn)) - (2.9/25.8)*rm,
            (540.7/25.8*.0572)*rm + .49*.57*drn - bind - .0572*gr,
            bind - .63*dr, .63*dr - .57*drn]


def reference_rhs(t, y, case, clamp, denominator):
    # Direct scalar balance equations, independent of the reaction parser.
    l, r, lr, mr, k, n, mi, i, p, a, e = y[:11]
    s = y[14]/denominator
    q = 0 if case.figure == 4 else 13.27*n
    kin = .06 if case.figure == 5 else .03
    clearance = 3.395 if case.figure == 3 else 6.79
    return [
        4.5*l*(1-l) - clearance*l,
        .02*(mr-r) + .04*lr - 3*l*r,
        3*l*r - 5.04*lr,
        .09*(1+1.74*p) - .25*mr,
        5*lr/(1+i) - 2.24*k + p*k*k/(1+k*k),
        16.29*k*(1-n)/(1+i) - 1.18*n*i,
        .46*(1+q)*(1+s*(case.target == 'IkBa')) - .46*mi,
        1.4*mi - .87*(1+k)*(1-n)*i - 1.4,
        kin*(1+29.74*n)*(1+9.05*e)/a - .33*p,
        .09*(1+.01*p)*(1+5.30*e)*(1+s*(case.target == 'A')) - .59*a,
        .08*(1+2.21*p)/a - .28*e,
    ] + receptor_rates(y[11:], input_drug(t, case.bolus, clamp), case.mass_number)


def solve(fn, interval, y):
    sol = solve_ivp(fn, interval, y, method="DOP853", dense_output=True,
                    rtol=1e-11, atol=1e-13, max_step=.1)
    if not sol.success:
        raise ArithmeticError(sol.message)
    return sol


@lru_cache(None)
def normalization(bolus, start, stop, level):
    # The receptor subsystem is upstream of the inflammatory response.
    # Integrate it first to find an independent normalization constant.
    y = REST[11:].copy()
    knots = sorted({min(0, start), start, stop, 72})
    maxima = []
    for l, r in zip(knots, knots[1:]):
        clamp = level if start <= l < stop else 0
        sol = solve(lambda t, x: receptor_rates(x, input_drug(t, bolus, clamp)), (l, r), y)
        y = sol.y[:, -1]
        grid = np.linspace(l, r, 40*(r-l)+1)
        vals = sol.sol(grid)[3]
        i = int(np.argmax(vals))
        x = minimize_scalar(lambda t: -sol.sol(t)[3], method='bounded',
                            bounds=(grid[max(i-1, 0)], grid[min(i+1, len(grid)-1)]),
                            options={'xatol': 1e-10})
        maxima.append(max((float(vals[i]), float(grid[i])), (-float(x.fun),float(x.x))))
    return max(maxima)


def engine(xml):
    doc = libsbml.readSBMLFromString(xml)
    doc.checkConsistency()
    errors = [doc.getError(i).getMessage() for i in range(doc.getNumErrors())
              if doc.getError(i).getSeverity() >= libsbml.LIBSBML_SEV_ERROR]
    if errors or (doc.getLevel(),doc.getVersion()) != (3,2):
        raise ValueError(errors)
    r = roadrunner.RoadRunner(xml)
    r.integrator.absolute_tolerance = 1e-12
    r.integrator.relative_tolerance = 1e-10
    r.integrator.maximum_num_steps = 500000
    return r


def evaluate(case, engines):
    ini = REST.copy()
    if case.alternative_start:
        ini[[1,3,8,9,10]] = 1
    den, peak_h = (normalization(case.bolus, case.start, case.stop,
                               20 if case.figure >= 12 else case.plasma)
                   if case.target != 'none' else (1., None))
    for rr in engines:
        rr.resetToOrigin()
        for key, value in zip(STATES, ini):
            if case.alternative_start or key == 'LPS':
                rr[key] = value
            else:
                np.testing.assert_allclose(rr[key], value, atol=1e-12, rtol=0)
        if case.figure == 3:
            rr['k_lps2'] = 3.395
        if case.figure == 4:
            rr['induced'] = 0
        if case.figure == 5:
            rr['K_in_P'] = .06
        rr['target_IkBa'] = int(case.target == 'IkBa')
        rr['target_A'] = int(case.target == 'A')
        rr['bolus'] = int(case.bolus)
        rr['mass_diagnostic'] = int(case.mass_number)
        rr['reference_DRN'] = den
    end = 72 if case.figure == 6 else 24
    knots = sorted({0, case.start, case.stop, end})
    origin = knots[0]
    count = 500 if case.figure in (3,6) else 20
    y = ini.copy()
    segments, check = [], []
    for left, right in zip(knots, knots[1:]):
        if left == 0:
            y[0] += case.lps
        clamp = case.plasma if case.start <= left < case.stop else 0
        grid = np.linspace(left, right, count*(right-left)+1)
        ref = solve(lambda t, z: reference_rhs(t, z, case, clamp, den), (left,right), y)
        y = ref.y[:, -1]
        expected = np.column_stack([ref.sol(grid).T, input_drug(grid, case.bolus, clamp), ref.sol(grid)[14]/den])
        actual = []
        for rr in engines:
            if left == 0:
                rr['LPS'] = rr['LPS'] + case.lps
            rr['clamp'] = clamp
            # Shift negative input times to a nonnegative simulator clock.
            # The only time-dependent bolus begins at origin zero.
            t = np.array(rr.simulate(left-origin, right-origin, len(grid),
                                     selections=STATES+['D','DRNnorm']))
            actual.append(t)
        for arr in actual:
            if not np.isfinite(arr).all() or arr.min() < -1e-7 or arr[:,5].max() > 1+1e-7:
                raise AssertionError('Check state domain for ' + str(case))
        check.append([float(np.max(abs(u-expected)/(1+abs(expected)))) for u in actual]
                     + [float(np.max(abs(actual[0]-actual[1])))])
        # Discard the left-limit duplicate at each restart.
        keep = slice(None) if right == end else slice(None, -1)
        segments.append(np.column_stack([grid,actual[1]])[keep])
    errors = np.max(check, axis=0)
    if errors.max() > TOL:
        raise AssertionError((case,errors))
    trace = dict(zip(['time'] + STATES + ['D','DRNnorm'], np.vstack(segments).T))
    summary = dict(case=asdict(case), drn_denominator=den, reference_peak_h=peak_h,
                   samples=len(trace['time']), antimony_vs_ode=errors[0], sbml_vs_ode=errors[1],
                   maximum_absolute_between_formats=errors[2],
                   final_P_over_rest=trace['P'][-1]/ini[8], peak_P_over_rest=trace['P'].max()/ini[8],
                   final_LPS=trace['LPS'][-1], final_NFkBn=trace['NFkBn'][-1],
                   peak_IKK=trace['IKK'].max(), final_IKK=trace['IKK'][-1],
                   peak_LPSR=trace['LPSR'].max(),
                   peak_LPSR_h=trace['time'][np.argmax(trace['LPSR'])],
                   peak_DRN=trace['DRN'].max(), peak_DRNnorm=trace['DRNnorm'].max())
    return trace, summary


def simulate():
    antimony.clearPreviousLoads()
    if antimony.loadAntimonyString((MODEL/'model.ant').read_text()) < 1:
        raise ValueError(antimony.getLastError())
    engines = [engine(antimony.getSBMLString(None)), engine((MODEL/'model.xml').read_text())]
    traces, summary = {}, {}
    for key, case in CASES.items():
        traces[key], summary[key] = evaluate(case, engines)
    if max(np.max(np.abs(traces['rest'][k]-v)) for k,v in zip(STATES,REST)) >= 1e-8:
        raise AssertionError('Unstimulated equilibrium drift')
    return traces, summary


def series(traces, f, state, branch, variant='primary'):
    if branch == 'control':
        name = 'high_control'
    elif f in (12, 13):
        name = ('IkBa_' if f == 12 else 'A_') + branch
        if variant == 'end6':
            name += '_short'
    else:
        name = MAIN[f]
    if variant == 'mass':
        name = 'receptor_mass'
    trace = traces[name]
    t, y = trace['time'], trace[state]
    if f not in (3, 6):
        if state == 'E':
            y = y/y[0] if variant == 'direct' else y[0]/y
        elif state in ('P','A','R','mRNA_R','mRNA_IkBa'):
            y = y/y[0]
    if f == 2 and variant != 'dense':
        t = np.arange(25.)
        y = np.interp(t, trace['time'], y)
    return t, y


def assess(traces, f, state, panel, branch, variant):
    points = panel['readings'][branch]
    result = {'state':state, 'branch':branch, 'n':len(points), 'status':'insufficient'}
    if not points:
        return result
    l, top, r, bottom = panel['frame']
    t0, t1 = panel['hours']
    low, high = panel['axis']
    x, y = np.asarray(points).T
    at = t0 + (x-l)*(t1-t0)/(r-l)
    if branch == 'symbols':
        at = np.array([0, 2, 4, 6, 9, 24])
    t, values = series(traces, f, state, branch, variant)

    def predicted_px(times):
        v = np.interp(times,t,values)
        if panel['log10']:
            v = np.log10(v)
        return bottom - (v-low)*(bottom-top)/(high-low)

    result.update(last_read_h=float(at[-1]), last_read_ordinate=float(low + (bottom-y[-1])*(high-low)/(bottom-top)),
                  last_simulated_ordinate=float(low + (bottom-predicted_px(at[-1]))*(high-low)/(bottom-top)))
    error = predicted_px(at)-y
    rms = float(np.sqrt(np.mean(error**2)))
    largest = float(abs(error).max())
    if f in (3,6):
        width = 2*(t1-t0)/(r-l)
        env = predicted_px(np.linspace(np.maximum(t0,at-width),np.minimum(t1,at+width),201))
        gap = max(0.,float(max((env.min(axis=0)-y-2).max(),(y-2-env.max(axis=0)).max())))
        result.update(rms_pixels=rms, maximum_pixels=largest, envelope_gap_pixels=gap)
        meets = rms <= 3 and largest <= 5 and gap <= 2
        minimum = 3
    else:
        rms, largest = rms/(bottom-top), largest/(bottom-top)
        result.update(rms_over_axis_span=rms, maximum_over_axis_span=largest)
        meets = rms <= .05 and largest <= .10
        minimum = 6 if branch == 'symbols' else 8
    if len(points) >= minimum:
        result['status'] = 'pass' if meets else 'fail'
    return result


def compare(traces, panels):
    measurements = {}
    for f, states in panels.items():
        modes = ['primary']
        if f == 2:
            modes.extend(['dense','direct'])
        elif f == 6:
            modes.append('mass')
        elif f in (12,13):
            modes.extend(['end6','direct'])
        elif f != 3:
            modes.append('direct')
        measurements[f] = {}
        for mode in modes:
            results = [assess(traces,f,state,panel,branch,mode)
                       for state,panel in states.items() for branch in panel['readings']]
            counts = {k:sum(row['status']==k for row in results if row['branch']!='symbols')
                      for k in ('pass','fail','insufficient')}
            measurements[f][mode] = dict(curves=counts, detail=results)
    return measurements


def plot(traces, f, panels, output):
    import matplotlib
    matplotlib.use('Agg')
    from matplotlib import pyplot as plt
    from matplotlib.ticker import MaxNLocator

    cols = 3 if f == 2 else 2
    fig, axes = plt.subplots((len(panels)+cols-1)//cols, cols,
                             figsize=(10.2,7.9) if f == 2 else (8.1,5.8))
    titles = {2:'Self-limited response', 3:'Reduced clearance', 4:'Loss of inducible IκBα transcription',
              5:'Increased basal pro-inflammatory production', 6:'Plasma drug and receptor dynamics',
              7:'Simultaneous bolus', 8:'Continuous exposure from 0 to 6 h',
              9:'Continuous exposure from −6 to 6 h', 10:'Prior exposure from −12 to −6 h',
              11:'Prior exposure from −18 to −12 h', 12:'Delayed exposure, IκBα transcript',
              13:'Delayed exposure, anti-inflammatory pathway'}
    names = {'mRNA_R':'Receptor mRNA', 'mRNA_IkBa':'IκBα mRNA', 'IkBa':'IκBα',
             'NFkBn':'Nuclear NF-κB', 'E':'E' if f == 3 else 'Energy proxy  E₀ / E',
             'DRNnorm':'Normalized nuclear complex', 'D':'Drug (ng/mL)', 'DRN':'Nuclear complex',
             'Rm':'GR mRNA', 'DR':'Cytosolic complex', 'GR':'Free receptor', 'R':'Free receptor R',
             'P':'Pro-inflammatory P', 'A':'Anti-inflammatory A'}
    palette = ['#116886','#b0522b','#7454a6']
    legends = {}
    for ax, (state, panel) in zip(axes.flat,panels.items()):
        lines = [(next(iter(panel['readings'])), 'primary', 'Simulation')]
        if f == 2:
            lines = [('model','primary','Hourly samples'),('model','dense','Three-minute samples')]
        elif f == 6:
            lines = [('model','primary','Molar conversion'),('model','mass','Without conversion')]
        elif 7 <= f <= 11:
            lines = [('treated','primary','With drug')]
            if state != 'DRNnorm':
                lines.append(('control','primary','Untreated'))
        elif f >= 12:
            lines = [(b,'primary',b+' ng/mL') for b in panel['readings']]
        for i,(b,mode,label) in enumerate(lines):
            t,y = series(traces,f,state,b,mode)
            if b == 'control' and panel['hours'][0]<0:
                t = np.r_[panel['hours'][0],t]
                y = np.r_[y[0],y]
            line, = ax.plot(t,y,color=palette[i],lw=1.85 if i!=1 else 1.5,
                            ls=['-','--',':'][i],label=label)
            legends[label] = line
        ax.set_title(names.get(state,state), fontsize=10.2, loc='left', weight='bold', color='#253c49')
        ax.set_xlim(*panel['hours'])
        ax.set_xticks(([0,12,24,36,48,60,72] if f==6 else list(range(panel['hours'][0],25,6))))
        if panel['log10']:
            ax.set_yscale('log')
            ax.set_ylim(1,1e5)
        else:
            ax.yaxis.set_major_locator(MaxNLocator(4))
            bottom, top = panel['axis']
            low,high = ax.get_ylim()
            ax.set_ylim(min(bottom,max(0,low)),max(top,high))
        if panel['hours'][0] < 0:
            ax.axvline(0, color='#81959b',lw=.8,alpha=.8)
        ax.spines[['top','right']].set_visible(False)
        ax.tick_params(labelsize=8)
        ax.grid(axis='y',alpha=.2)
    for ax in list(axes.flat)[len(panels):]:
        ax.axis('off')
    fig.suptitle(titles[f],x=.065,ha='left',fontsize=14,weight='bold',color='#18394b',y=.99)
    fig.legend(legends.values(),legends.keys(),ncol=len(legends),frameon=False,
               loc='upper left',bbox_to_anchor=(.055,.953),fontsize=9)
    fig.supxlabel('Time after model drug input (h)' if f==6 else 'Time relative to LPS input (h)',
                  fontsize=10,y=.01)
    fig.tight_layout(rect=(0,.025,1,.905),h_pad=1.05,w_pad=1.1)
    fig.savefig(output/f'simulation_fig{f}.png',dpi=130)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE)
    args = parser.parse_args()
    out = args.output
    out.mkdir(exist_ok=True, parents=True)
    panels = {int(f):p for f,p in json.loads((HERE/'readings.json').read_text())['figures'].items()}
    traces, stats = simulate()
    metrics = compare(traces,panels)
    for f,p in panels.items():
        print('Figure',f,metrics[f]['primary']['curves'])
        plot(traces, f, p, out)
    files = [MODEL/'model.ant',MODEL/'model.xml',HERE/'readings.json',HERE/'replay.py']
    totals = {status:sum(m['primary']['curves'][status] for m in metrics.values())
              for status in ('pass','fail','insufficient')}
    report = dict(verification_cases=len(stats), primary_curves=totals, sha256={p.name:sha256(p.read_bytes()).hexdigest() for p in files},
                  comparison_tolerance=TOL,verification=stats,panels=metrics)
    (out/'results.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print('Maximum scaled error against DOP853', max(r['sbml_vs_ode'] for r in stats.values()))


if __name__ == '__main__':
    main()

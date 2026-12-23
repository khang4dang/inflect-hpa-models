"""Rao 2018, Figure 6. Run beside model.ant and model.xml from any directory.

Write figure6.json and simulation_fig6b.png to the working directory.
Use --plot-only to regenerate the plot from the saved simulation results.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.signal import find_peaks

HERE = Path(__file__).resolve().parent
SELECT = ['time', 'CORT', 'GC', 'CORT_AUC']


def sample(rr, t0, t1, n):
    return np.array(rr.simulate(t0, t1, n, selections=SELECT), copy=True)


def pairs(cort, threshold=0.2):
    # As in the long-term dosing driver, only interior extrema count.
    hi = find_peaks(cort, height=threshold)[0]
    lo = find_peaks(-cort, height=-1)[0]
    n = min(len(hi), len(lo))
    if n == 0:
        raise ValueError('No peak and trough in the measurement interval')
    return hi[:n], lo[:n]


def mean_amplitude(cort, threshold=0.2):
    hi, lo = pairs(cort, threshold)
    return float(np.mean(cort[hi] - cort[lo]))


def evaluate(source):
    import roadrunner

    rr = roadrunner.RoadRunner(source)
    rr.integrator.maximum_num_steps = 2000000
    rr.integrator.relative_tolerance = 1e-10
    rr.integrator.absolute_tolerance = 1e-12
    rr['dose_time'] = 1e9
    sample(rr, 0, 480, 2)
    baseline = sample(rr, 480, 2400, 38401)
    reference = mean_amplitude(baseline[:, 1], 1.0)
    preceding = sample(rr, 2400, 2424, 481)
    control = sample(rr, 2424, 2448, 481)
    np.testing.assert_allclose(preceding[:, 1], control[:, 1], rtol=0, atol=1e-7)

    def trial(hour, state_hour=None):
        # A new untreated run prevents carryover between injection times.
        rr.resetToOrigin()
        rr['dose_time'] = 1e9
        start = 2424 + hour
        end_control = start if state_hour is None else 2424 + state_hour
        sample(rr, 0, end_control, 2)
        if rr['GC'] != 0:
            raise ValueError('Drug present before first injection')
        # The single dose has no repeating event, including at the 24 h endpoint.
        rr['GC'] = 1
        post = sample(rr, start, start + 24, 481)
        t = post[:, 0] - start
        np.testing.assert_allclose(post[:, 2], np.exp(-0.33*t), rtol=0, atol=1e-8)
        c = post[:, 1]
        hi, lo = pairs(c)
        amp = c[hi[0]] - c[lo[0]]
        auc = np.trapezoid(c, t)
        if abs(auc - (post[-1, 3] - post[0, 3])) > 0.001:
            raise ValueError('Quadrature and integrated cortisol area disagree')
        if hour == 0:
            np.testing.assert_allclose(c[0], control[0, 1], rtol=0, atol=1e-8)
            np.testing.assert_allclose(amp, np.ptp(c), rtol=0, atol=1e-10)

        # Resume on a separate daily schedule, resetting systemic drug every day.
        # Each later restart is 24 hours after the preceding restart.
        rr['GC'] = 1
        rr['dose_time'] = start + 48
        late_start = start + np.ceil((4400 - start)*20 - 1e-7)/20
        sample(rr, start + 24, late_start, 2)
        late = sample(rr, late_start, 4800 + hour, round((4800 + hour - late_start)*20) + 1)
        daily = mean_amplitude(late[:, 1])
        return dict(injection_hour=hour, peak_after_h=t[hi[0]], trough_after_h=t[lo[0]],
                    first_range=amp, first_percent=100*(amp/reference - 1),
                    first_auc=auc, daily_percent=100*(daily/reference - 1),
                    endpoint_range_percent=100*(np.ptp(c)/reference - 1)), post

    rows = []
    for h in range(24):
        row, trace = trial(h)
        rows.append(row)
        if h == 0:
            midnight = trace
    # Figure 7b has a distinct restart time for the curve labelled 15:00.
    # Keep this check separate from the 24 exact-hour runs.
    offset, _ = trial(14.92, state_hour=14.90)
    control_auc = np.trapezoid(control[:, 1], control[:, 0])
    return dict(baseline_range=reference, baseline_auc=control_auc,
                midnight_auc_percent=100*(rows[0]['first_auc']/control_auc - 1),
                hour=(midnight[:, 0] - 2424).round(5).tolist(),
                untreated=control[:, 1].tolist(), first_day=midnight[:, 1].tolist(),
                drug=midnight[:, 2].tolist(), by_hour=rows, figure7_restart_check=offset)


def replay():
    import antimony

    antimony.clearPreviousLoads()
    if antimony.loadAntimonyString((HERE/'model.ant').read_text()) < 1:
        raise RuntimeError(antimony.getLastError())
    a = evaluate(antimony.getSBMLString(None))
    b = evaluate((HERE/'model.xml').read_text())

    def check(x, y):
        if isinstance(x, dict):
            assert x.keys() == y.keys()
            for k in x:
                check(x[k], y[k])
        elif isinstance(x, list) and isinstance(x[0], dict):
            for r, s in zip(x, y, strict=True):
                check(r, s)
        else:
            np.testing.assert_allclose(x, y, rtol=0, atol=1e-8)
    check(a, b)
    np.testing.assert_allclose(b['by_hour'][0]['first_percent'], -19.7237136733, rtol=0, atol=.001)
    np.testing.assert_allclose(b['by_hour'][0]['daily_percent'], 12.1601025678, rtol=0, atol=.001)
    Path('figure6.json').write_text(json.dumps(b, allow_nan=False, indent=2)+'\n')


def plot(d):
    from matplotlib import pyplot as plt

    fig, (a, b) = plt.subplots(2, 1, figsize=(7.3, 6.9), layout='constrained')
    blue, red, dark = '#146a94', '#bb4727', '#223541'
    a.plot(d['hour'], d['untreated'], lw=2, ls='--', color='#626f76', label='Untreated')
    a.plot(d['hour'], d['first_day'], lw=2.6, color=blue, label='One IV dose at midnight')
    a.set(xlabel='Hours since injection', ylabel='Cortisol (a.u.)', ylim=(0, 3.2), xlim=(0, 24))
    a.set_title('First 24 hours after one injection', loc='left', color=dark, weight='bold')
    a.legend(frameon=False, loc='upper right')
    b.axhline(0, color='#81909a', lw=0.9)
    for field, name, color, marker in [('first_percent', 'First dose', blue, 'o'),
                                       ('daily_percent', 'Repeated daily doses', red, 's')]:
        b.plot(range(24), [r[field] for r in d['by_hour']], marker=marker, ms=4.5,
               color=color, lw=1.7, label=name)
    b.set(xlabel='Injection time on the model clock (h)', ylabel='Amplitude change (%)',
          xlim=(-.35, 23.5), ylim=(-73, 21))
    b.set_title('Independent trials at each injection hour', loc='left', color=dark, weight='bold')
    b.legend(frameon=False, loc='lower left')
    for ax in [a, b]:
        ax.set_xticks(range(0, 25 if ax is a else 24, 3))
        ax.spines[['top', 'right']].set_visible(False)
        ax.grid(axis='y', alpha=.18)
        ax.set_axisbelow(True)
    fig.savefig('simulation_fig6b.png', dpi=170)
    plt.close(fig)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--plot-only', action='store_true')
    args = p.parse_args()
    if not args.plot_only:
        replay()
    plot(json.loads(Path('figure6.json').read_text()))

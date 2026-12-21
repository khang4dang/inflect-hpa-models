"""Recompute Scherholz Figure 5 from SBML or plot checked aggregate results.

Run without arguments to redraw the packaged summaries. To resimulate,
supply a directory with male.npz and female.npz containing theta (50 x 3,
Kp1, Kp2, kp3) and the matching pre-dose CORT series cort (50 x 240).
Only aggregate results are saved. Paths for output are relative to the
working directory.
"""
import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

FOLDER = Path(__file__).resolve().parent
HOURS = np.arange(0, 24, 4)
ROUTES = {'iv': ('IV bolus', '#19754c'), 'fast': ('Fast oral', '#3154b3'),
          'slow': ('Slow oral', '#bc3032')}


def simulate(runner, triple, hour):
    runner.resetToOrigin()
    runner['Kp1'], runner['Kp2'], runner['kp3'] = triple
    runner['dose_clock'] = int(hour)
    runner.integrator.maximum_num_steps = 500000
    runner.integrator.relative_tolerance = 1e-8
    runner.integrator.absolute_tolerance = 1e-10
    day = np.arange(240) / 10
    times = np.r_[np.arange(0, 2328, 24), 2328 + day,
                  np.arange(2352, 4776, 24), 4776 + day]
    y = np.asarray(runner.simulate(times=times.tolist(),
                                  selections=['time', 'CORT', 'GC', 'remaining']))
    assert np.isfinite(y).all() and y[-1, 3] == 0
    return y[(y[:, 0] >= 2328) & (y[:, 0] < 2352), 1], y[-240:, 1]


def summarize(base, treated, reference):
    assert base.shape == treated.shape == (6, 50, 240)
    rmse = np.sqrt(np.mean((base - reference[None, :, :])**2, axis=-1))
    assert rmse.max() < .0004
    assert np.all(np.ptp(base, axis=-1) > 0)
    amplitude = 100 * (np.ptp(treated, axis=-1) / np.ptp(base, axis=-1) - 1)
    peak_steps = np.argmax(treated, axis=-1) - np.argmax(base, axis=-1)
    phase = ((peak_steps + 120) % 240 - 120) / 10
    data = {'largest_baseline_rmse': float(rmse.max())}
    for label, values in [('amplitude_percent', amplitude), ('phase_hour', phase)]:
        data[label] = {'mean': values.mean(axis=1).tolist(),
                       'sd': values.std(axis=1, ddof=0).tolist()}
    return data


def run(directory):
    import roadrunner
    result = {'dose_hours': HOURS.tolist(), 'n_per_sex': 50}
    for route in ROUTES:
        runner = roadrunner.RoadRunner((FOLDER / route/'model.xml').read_text())
        for sex in ('male', 'female'):
            with np.load(directory / (sex+'.npz')) as inputs:
                base, treated = [], []
                for hour in HOURS:
                    pairs = [simulate(runner, x, hour) for x in inputs['theta']]
                    before, after = map(np.stack, zip(*pairs))
                    base.append(before)
                    treated.append(after)
                result[route+'_'+sex] = summarize(np.stack(base), np.stack(treated),
                                                  inputs['cort'])
    Path('individual.json').write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    return result


def draw(result):
    fig, axes = plt.subplots(2, 2, figsize=(10, 6.3), layout='constrained',
                             sharex=True, sharey='row')
    for i, endpoint in enumerate(('amplitude_percent', 'phase_hour')):
        for j, sex in enumerate(('male', 'female')):
            ax = axes[i, j]
            if not i:
                ax.set_title(sex.title(), fontweight='bold')
            for x1, x2 in [(0, 7), (21, 24)]:
                ax.axvspan(x1, x2, color='#d9dce2', alpha=.55)
            ax.axhline(0, color='#646770', lw=.9, ls='--')
            for route, (name, color) in ROUTES.items():
                summary = result[route+'_'+sex][endpoint]
                mean, sd = map(np.array, (summary['mean'], summary['sd']))
                ax.fill_between(HOURS, mean-sd, mean+sd, alpha=.14, color=color)
                ax.plot(HOURS, mean, color=color, marker='o', label=name)
            ax.set(xlim=(0, 24), xticks=range(0, 25, 4))
            if j == 0:
                ax.set_ylabel(['Relative amplitude (%)', 'Peak shift (h)'][i])
            if i:
                ax.set_xlabel('Dose hour')
    fig.legend(*axes[0, 0].get_legend_handles_labels(), loc='outside upper center',
               ncol=3, frameon=False)
    fig.savefig('simulation_fig5b.png', dpi=145)
    plt.close(fig)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', nargs='?', type=Path)
    inputs = parser.parse_args().directory
    draw(run(inputs) if inputs else json.loads((FOLDER/'individual.json').read_text()))

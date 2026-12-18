"""Build standalone simulation panels and numerical tables from simulate.py outputs."""
import json
from pathlib import Path
import sys
import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import Delaunay
from scipy.special import ndtri
from scipy.stats import kruskal

folder = Path(sys.argv[1])
sexes = ['Male', 'Female']
factors = [1, 1.5, 2]
colors = ['#2161a6', '#bc3f43']
drives = ['#2074a6', '#dd8500', '#842e71']
hours = np.arange(0, 25, 4)
time = np.linspace(0, 24, 97)
groups = {(i, j): dict(np.load(folder / f'd{i}{j}.npz'))
          for i in range(2) for j in range(3)}


def area(x, cutoff):
    faces = x[Delaunay(x[:, :2]).simplices]
    edges = faces - np.roll(faces, 1, axis=1)
    keep = np.linalg.norm(edges, axis=2).max(1) <= cutoff
    return float(np.linalg.norm(np.cross(edges[keep, 0], edges[keep, 1]), axis=1).sum()/2)


def summary(x, axis=0):
    return dict(mean=x.mean(axis).tolist(), sd=x.std(axis, ddof=1).tolist())


def compare(samples):
    return [float(kruskal(*row).pvalue) for row in zip(*samples)][:6]


tables = dict(features=['mean', 'amplitude', 'peak_hour'], clock_hours=hours.tolist(),
              groups=[], p_values_hours_0_to_20={})
tests = tables['p_values_hours_0_to_20']
for (i, j), group in groups.items():
    row = dict(sex=sexes[i], drive=factors[j], n=len(group['x']),
               rhythm=summary(group['a']), stress=summary(group['stress'], 1),
               area_by_cutoff={str(c): area(group['x'], c) for c in (.25, .5, 1.)})
    if j == 0:
        row['acth'] = summary(group['acth'], 1)
        tests[sexes[i]] = compare([groups[i, h]['stress'] for h in range(3)])
    tables['groups'].append(row)
for event in ['acth', 'stress']:
    tests[event] = compare([groups[i, 0][event] for i in range(2)])
(folder / 'results.json').write_text(json.dumps(tables, indent=2, allow_nan=False)+'\n')


def panels(n):
    fig, axes = plt.subplots(n, 1, figsize=(6, 2.6*n), layout='constrained')
    return np.atleast_1d(axes)


def save(k):
    plt.savefig(folder / f'simulation_fig{k}.png', dpi=150)
    plt.close()


for k in [4, 6, 8, 'S1', 'S2']:
    axes = panels(6 if k == 6 else 2)
    j = int(k[1]) if isinstance(k, str) else 0
    for i, sex in enumerate(sexes):
        for r, z in enumerate([0, 1, 2] if k == 6 else [6 if k == 8 else 2]):
            ax = axes[i*(3 if k == 6 else 1)+r]
            y = groups[i, j]['y'][:, :-1, z]
            coeff = np.fft.rfft(y, axis=1)/96
            fit = coeff[:, 0, None].real + 2*(coeff[:, 1, None]*np.exp(2j*np.pi*time/24)).real
            u, v = fit.mean(0), fit.std(0, ddof=1)
            ax.fill_between(time, u-v, u+v, color=colors[i], alpha=.2)
            ax.plot(time, u, color=colors[i])
            ax.set(xlabel='Clock hour', xticks=hours,
                   ylabel=sex+' · '+{0:'CRH', 1:'ACTH', 2:'CORT', 6:'DR(N)'}[z])
    save(k)

axes = panels(6)
for i, sex in enumerate(sexes):
    for z, label in enumerate(['CRH', 'ACTH', 'CORT']):
        y = groups[i, 0]['y'][:, :-1, z].mean(1)*24
        ax = axes[3*i+z]
        ax.hist(y, bins=30, weights=np.full(len(y), 100/len(y)), color=colors[i])
        ax.set(xlabel=label+' · 24 h AUC', ylabel=sex+' (%)')
save(7)

for k in (9, 11, 13, 'S3'):
    split = k in (11, 'S3')
    axes = panels(4 if k == 'S3' else 2 if split else 1)
    for i, sex in enumerate(sexes):
        for j, drive in enumerate(factors if split else [1]):
            group = groups[i, j]
            y = group['acth' if k == 9 else 'stress']
            ax = axes[i if split else 0]
            ax.errorbar(hours, y.mean(1), y.std(1, ddof=1), marker='o', capsize=3,
                        color=drives[j] if split else colors[i], label=str(drive)+'×' if split else sex)
            ax.set(xlabel='Clock hour', xticks=hours, ylabel=(sex+' · ' if split else '')+'CORT ΔAUC')
            ax.legend()
            if k == 'S3':
                K = group['x'][:, 0, None]
                crh = .3819258416340674*drive*K/(K+group['y'][:, :, 6])
                axes[i+2].plot(time, crh.mean(0), color=drives[j])
                axes[i+2].set(xlabel='Clock hour', xticks=hours, ylabel=sex+' · CRH synthesis')
    save(k)

for k in (3, 5, 10, 12):
    axes = panels({3:2, 5:4, 10:4, 12:6}[k])
    for i, sex in enumerate(sexes):
        pool = np.concatenate([groups[i, j]['stress'][3] for j in range(3)])
        for j in range(3 if k in (10, 12) else 1):
            group = groups[i, j]
            x = group['x']
            for r in ([1] if k == 12 else [1, 2]):
                ax = axes[i*3+j if k == 12 else (0 if k == 3 else 2*i)+r-1]
                args = dict(color=colors[i], label=sex)
                if k == 10:
                    args = dict(color=drives[j], label=str(factors[j])+'×')
                if k == 5:
                    args = dict(c=group['y'][:, :-1, 1].mean(1), vmin=0)
                if k == 12:
                    z = (group['stress'][3]-pool.mean())/pool.std(ddof=1)
                    args = dict(c=np.searchsorted(ndtri([.2, .4, .6, .8]), z)+1, vmin=1, vmax=5)
                points = ax.scatter(x[:, 0], x[:, r], s=3, linewidths=0, **args)
                if k in (5, 12):
                    plt.colorbar(points, ax=ax, label='ACTH' if k == 5 else 'Response class')
                else:
                    ax.legend()
                ax.set(xlabel='Kp1', ylabel=('' if k == 3 else sex+' ')+
                       (str(factors[j])+'× ' if k == 12 else '')+['', 'Kp2', 'kp3'][r])
    save(k)

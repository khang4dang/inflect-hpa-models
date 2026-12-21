"""Plot simulated H4A outputs. Figure 2 is integrated separately for a unit input."""
from pathlib import Path
import json
import numpy as np
from PIL import Image
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
data = json.loads((folder / 'simulated.json').read_text())
routes = ['iv', 'fast', 'slow']
hours = np.arange(24)
daily = {r: np.asarray(data['daily'][r]) for r in routes}
strength = data['strengths']
doses = list(strength['iv'])
colors = ['#0969ab', '#c1521e', '#017f70']
amp, phase, auc = 'Amplitude change (%)', 'Peak shift (h)', '24 h AUC change (%)'


def axes(n):
    fig, aa = plt.subplots(n, 1, figsize=(6, 2.65*n+.2), layout='constrained')
    for a in np.atleast_1d(aa):
        a.grid(alpha=.16)
        a.spines[['top', 'right']].set_visible(False)
    return np.atleast_1d(aa)


def save(k):
    for a in plt.gcf().axes:
        if a.get_legend_handles_labels()[0]:
            a.legend(ncol=3, fontsize=8)
    path = folder / f'simulation_fig{k}.png'
    plt.savefig(path, dpi=135)
    plt.close()
    Image.open(path).convert('RGB').quantize(128).save(path, optimize=True)


a, = axes(1)
p = data['parameters']
ka, ke, kt = p['ka'], p['ke'], p['kt_pk']
t = np.arange(2401)/100
for r, col in zip(routes, colors):
    def rhs(t, y):
        absorption = y[5 if r == 'slow' else 0]
        return np.r_[-ka*y[0], -kt*np.diff(y[:6]), ka*absorption-ke*y[6]]
    initial = np.zeros(7)
    initial[6 if r == 'iv' else 0] = 1
    gc = solve_ivp(rhs, (0, 24), initial, t_eval=t, atol=1e-11, rtol=1e-9).y[6]
    a.plot(t, gc, label=r.upper(), color=col)
    print(r, t[np.argmax(gc)])
a.set(xlabel='Hours after dosing', ylabel='Synthetic GC (a.u.)')
save(2)

for k, cases in [(3, ['Figure3']), ('S1', ['S1_upper', 'S1_lower'])]:
    for a, case in zip(axes(len(cases)), cases):
        treated, untreated = data['transients'][case]
        t = np.arange(len(treated))*.5
        a.plot(t, untreated, color='#343434', label='Baseline')
        a.plot(t, treated, color=colors[0], label='IV')
        a.set(xlabel='Time (h)', ylabel='Cortisol (a.u.)')
    save(k)

for j, a in enumerate(axes(2)):
    for r, col in zip(routes, colors):
        a.plot(hours, daily[r][j], '.-', label=r.upper(), color=col)
    a.set(xlabel='Dose hour', ylabel=[amp, phase][j])
save(4)

for a, r in zip(axes(2), ['iv', 'slow']):
    a.scatter(*daily[r][:2], c=hours, cmap='viridis')
    for h in range(0,24,3):
        a.annotate(str(h), daily[r][:2,h], xytext=(3,2), textcoords='offset points')
    a.set(xlabel=amp, ylabel=phase, title=r.upper())
save(5)

for k, series in [(6, ['iv']), ('S2', ['fast','slow'])]:
    for r,a in zip(series, axes(len(series))):
        a.plot(hours, daily[r][0], '.-', label='Daily')
        a.plot(hours, data['single']['dose_aligned' if k==6 else r], '.-', label='Single, next 24 h')
        if k==6:
            a.plot(hours, data['single']['calendar_day'], '.-', label='Single, day 1')
        a.set(xlabel='Dose hour', ylabel=amp, title=r.upper())
    save(k)

for k, series in [(7, ['iv']), ('S3', ['fast','slow'])]:
    aa = axes(2*len(series))
    for i,r in enumerate(series):
        a, b = aa[2*i:2*i+2]
        a.scatter(daily[r][0], daily[r][2], c=hours)
        a.set(xlabel=amp, ylabel=auc, title=r.upper())
        for label, y in zip(['Baseline','01 h','09 h','15 h','22 h'], data['profiles'][r]):
            b.plot(np.arange(49)*.5, y, label=label)
        b.set(xlabel='Clock hour', ylabel='Cortisol (a.u.)')
    save(k)

for k, series in [(8, ['iv']), ('S5', ['fast','slow'])]:
    for a,r in zip(axes(len(series)),series):
        arr = np.array([strength[r][d][0] for d in doses])
        for j,(label,func) in enumerate([('Maximum',np.max),('Minimum',np.min)]):
            a.bar(np.arange(len(doses))+.34*j,func(arr,axis=1),width=.34,label=label)
        a.set(xticks=np.arange(len(doses))+.17,xticklabels=[f'{float(x):g}' for x in doses],
              xlabel='Nominal dose multiple', ylabel=amp,title=r.upper())
    save(k)

a, = axes(1)
for label, y in data['challenge'].items():
    a.plot(np.arange(0,24,2), y,'.-',label=label)
a.set(xlabel='CRH challenge hour',ylabel='4 h cortisol ΔAUC')
save(9)

for r, k, l in zip(routes, ['S4','S6','S7'], ['S8','S9','S10']):
    for j,a in enumerate(axes(2)):
        for d in doses:
            a.plot(hours, strength[r][d][j], '.-',label=f'{float(d):g}×' if j==0 else None)
        a.set(xlabel='Dose hour', ylabel=[amp,phase][j])
    save(k)
    a, = axes(1)
    for d in doses:
        x, _, y = strength[r][d]
        a.scatter(x, y, s=10, label=f'{float(d):g}×')
    a.set(xlabel=amp,ylabel=auc)
    save(l)

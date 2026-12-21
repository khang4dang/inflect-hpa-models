"""Plot numerical results from the independent Rao 2019 archive replay."""
from pathlib import Path
import json
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

folder = Path(__file__).resolve().parent
data = json.loads((folder/'simulated.json').read_text())
colors = ['#20864c', '#2556a2', '#be3637']
groups = ['nominal','inter','high']
labels = ['Nominal','Intermediate','High']
points = {g: np.array(data['points'][g]) for g in groups}


def save(k):
    path = folder/f'simulation_fig{k}.png'
    plt.savefig(path, dpi=125)
    plt.close()
    Image.open(path).convert('RGB').quantize(128).save(path, optimize=True)


def field(ax, key, label):
    x, y, z = points['nominal'].T
    values = np.array(data[key], dtype=float)
    a = ax.scatter(x, y, c=values, cmap='viridis', s=9)
    ax.set(xlabel='Kp1', ylabel='Kp2')
    plt.colorbar(a, ax=ax, label=label)


fig, axes = plt.subplots(2, 2, figsize=(8,6), layout='constrained')
a, b, c, d = axes.flat
rhythm = data['rhythm']
a.fill_between(range(25), rhythm['lower'], rhythm['upper'], color='#c7e6ce')
a.plot(rhythm['midpoint'], color=colors[0])
a.set(xlabel='Clock hour', ylabel='CORT cosinor')
for i,g in enumerate(groups):
    x,y,z = points[g].T
    b.scatter(x, y, color=colors[i], s=6, label=labels[i])
    c.plot(data['stress'][g], color=colors[i], label=labels[i])
    artist = d.scatter(x, y, c=data['symbols'][g], cmap='viridis', vmin=1, vmax=5, s=6)
b.set(xlabel='Kp1', ylabel='Kp2')
b.legend(fontsize=8)
c.set(xlabel='Pulse hour', ylabel='Mean 4 h ΔAUC')
d.set(xlabel='Kp1', ylabel='Kp2')
plt.colorbar(artist, ax=d, label='Noon class')
save(2)

fig, axes = plt.subplots(2, 1, figsize=(6,6), layout='constrained')
x, y = data['period_ratios'], data['relative_amplitudes']
for ax, ids, names, cols in zip(axes, [(7,5,2), (5,13,22)],
                               [['Row 8','Row 6','Row 3'], labels],
                               [['#bc8502','#168b9a','#252584'],colors]):
    for rep, name, color in zip(ids,names,cols):
        arr = np.array([list(r) for r in data['tongues'][str(rep)]], dtype=int)
        ax.contour(x,y,arr,levels=[.5], colors=[color])
        ax.plot([],[],color=color,label=name)
    ax.set(xlabel='Period ratio',ylabel='Relative forcing amplitude')
    ax.legend(fontsize=8)
save(3)

fig, axes = plt.subplots(2,1, figsize=(5,6), layout='constrained')
field(axes[0], 'transient_complement', 'Max. shift (h)')
field(axes[1], 'permanent_delay10', 'Recovery (days)')
save(4)

fig, axes = plt.subplots(3,1,figsize=(6,6),layout='constrained')
for ax,(label,y) in zip(axes,data['s1'].items()):
    ax.plot(np.arange(len(y))/4,y,color='#205c9a')
    ax.set(ylabel=label,xlabel='Aligned time (h)')
save('S1')

for k, key, label in [('S2','floquet','Relaxation magnitude (1/h)'), ('S3','intrinsic','CORT peak-to-trough range')]:
    fig, a = plt.subplots(figsize=(5,3.5),layout='constrained')
    field(a,key,label)
    save(k)

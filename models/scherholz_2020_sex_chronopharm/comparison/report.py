"""Regenerate the earlier male-only screening panels from simulation summaries."""
from pathlib import Path
import json
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

folder = Path(__file__).resolve().parent
data = json.loads((folder/'simulated.json').read_text())
baseline, chronic = data['P20_nominal'],data['P20_chronic']
colors = ['#186096','#cd582c','#008473']
routes = ['iv','fast','slow']
fields = ['relative_amplitude_percent','phase_difference_h']
labels = ['Amplitude change (%)','Peak shift (h)']
t = np.linspace(0,24,61)
hours = np.arange(0,24,4)


def panels(n, group=baseline):
    fig, axes = plt.subplots(n,1, figsize=(5.5,2.6*n+.4), layout='constrained')
    if group:
        fig.suptitle(f"Earlier screen · male · n = {len(group['feedback'])}")
    for a in np.atleast_1d(axes):
        a.grid(alpha=.15)
        a.spines[['top','right']].set_visible(False)
    return np.atleast_1d(axes)


def save(k):
    for a in plt.gcf().axes:
        if a.get_legend_handles_labels()[0]:
            a.legend(fontsize=8,ncol=3)
    path = folder/f'simulation_fig{k}.png'
    plt.savefig(path, dpi=130)
    plt.close()
    Image.open(path).convert('RGB').quantize(128).save(path,optimize=True)


for j,k in enumerate([2,8]):
    a, = panels(1)
    u,v = [np.array(baseline[s][j]) for s in ('mean','sd')]
    a.fill_between(t,u-v,u+v,color=colors[0],alpha=.2)
    a.plot(t,u,color=colors[0])
    a.set(xlabel='Clock hour',ylabel=['CORT','Nuclear GR complex'][j])
    save(k)

a, = panels(1,None)
for r,c in zip(routes,colors):
    a.plot(np.arange(241)/10,data[r],label=r.upper(),color=c)
a.set(xlabel='Hours after dosing',ylabel='Synthetic GC (a.u.)')
save(3)

a, = panels(1)
x = np.linspace(0,48,121)
a.plot(x,baseline['mean'][0]+baseline['mean'][0][1:],color='#263747',label='Untreated')
a.plot(x,baseline['iv04'],color=colors[0],label='Daily IV at 04 h')
a.set(xlabel='Hours',ylabel='CORT')
save(4)

for k,g in [(5,baseline),(9,chronic)]:
    for j,a in enumerate(panels(2,g)):
        for r,c in zip(routes,colors):
            u,v = np.array(g[f'{r}_1_{fields[j]}'],float).T
            a.errorbar(hours,u,v,color=c,marker='o',label=r.upper(),capsize=3)
        a.set(xlabel='Dose hour',xticks=hours,ylabel=labels[j])
    save(k)

for k,g,r,hours2 in [(6,baseline,'iv',[4,16]),('S2',baseline,'slow',[8,20]),
                      ('S5',chronic,'iv',[4,16]),('S6',chronic,'slow',[8,20])]:
    for j,a in enumerate(panels(2,g)):
        for h,c in zip(hours2,colors):
            v = np.array(g['individual'][f'{r}{h}'],float)[:,j]
            a.scatter(np.arange(1,len(v)+1),v,color=c,label=f'{h:02d} h')
        a.set(xlabel='Simulated individual',ylabel=labels[j])
    save(k)

for k,g,r in [(7,baseline,'iv'),(10,chronic,'iv'),('S3',baseline,'slow'),('S7',chronic,'slow')]:
    a, = panels(1,g)
    for j,(fn,label) in enumerate([(np.nanargmax,'Highest mean'),(np.nanargmin,'Lowest mean')]):
        values = []
        for dose in [.1,1,10]:
            ys = np.array(g[f'{r}_{dose}_{fields[0]}'],float)
            values.append(ys[fn(ys[:,0])])
        m,s = np.array(values).T
        a.bar(np.arange(3)+.35*j,m,yerr=s,width=.35,label=label,color=colors[j],capsize=3)
    a.set(xticks=np.arange(3)+.175,xticklabels=['0.1×','1×','10×'],xlabel='Dose multiple',ylabel=labels[0])
    save(k)

for k,g in [('S1',baseline),('S4',chronic)]:
    a, = panels(1,g)
    x,y,z = np.array(g['feedback']).T
    sc = a.scatter(x,y,c=z,cmap='viridis',s=50)
    plt.colorbar(sc,ax=a,label='kp3')
    a.set(xlabel='Kp1',ylabel='Kp2')
    save(k)

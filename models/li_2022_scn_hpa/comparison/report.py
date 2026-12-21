"""Replot the Li 2022 network simulations and original-procedure checks."""
import json
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
import numpy as np
from PIL import Image

folder = Path(__file__).resolve().parent


def read(name):
    return json.loads((folder/f'{name}.json').read_text())


def axes(r,c=1):
    fig, a = plt.subplots(r,c,figsize=(6.8 if c==1 else 3.3*c,2.65*r),layout='constrained')
    for ax in np.atleast_1d(a).flat:
        ax.grid(alpha=.16)
        ax.spines[['top','right']].set_visible(False)
    return np.atleast_1d(a).flatten()


def save(k):
    path = folder/f'simulation_fig{k}.png'
    plt.savefig(path,dpi=130)
    plt.close()
    Image.open(path).convert('RGB').quantize(128).save(path,optimize=True)


d = read('simulated')
blue,red = '#1e6595','#b7342e'
for ax,(name,g) in zip(axes(1,2),read('networks').items()):
    a,b = np.array(g['core']),np.array(g['shell'])
    ax.add_collection(LineCollection([(a[i],b[j]) for j,i in g['edges']],colors='grey',alpha=.26,lw=.5))
    ax.scatter(*a.T,s=4,color=blue)
    ax.scatter(*b.T,s=4,color=red)
    ax.set_title(name.title())
    ax.axis('off')
save(2)

for ax,region in zip(axes(1,2),['core','shell']):
    for topo in ['distance','probability']:
        x,y = zip(*sorted((n,r) for t,j,n,r in d['size'] if t==topo and j==region))
        ax.plot(x,y,'.-',label=topo)
    ax.set(xscale='log',xlabel='Core neurons',ylabel=region+' R')
    ax.legend(fontsize=8)
save(3)

a,b = axes(1,2)
x,y,degree = np.array(d['distance']).T
a.plot(x,y,'o-',color=blue)
a.set(xlabel='Distance / 3',ylabel='Shell R')
x,y,se = np.array(d['probability']).T
b.errorbar(x,y,se,fmt='o-',color=red)
b.set(xlabel='Connection probability',ylabel='Shell R')
save(4)

for ax,(panel,name,k,counts) in zip(axes(2,3),d['degree']):
    ax.bar(range(len(counts)),counts,color=blue if name=='distance' else red)
    ax.set(title=f'{name} · {k}',xlabel='Incoming links',ylabel='Count')
save(5)

aa = axes(4,3)
for ax,(mode,name,t,y) in zip(aa,read('darkness')):
    ax.plot(t,y)
    ax.set(title=f'{name} · {mode}',xlabel='Time (h)',ylabel='Mean signal')
for i,(region,mode,quantity,values) in enumerate(d['histograms']):
    ax = aa[6+i%6]
    ax.plot(range(1,len(values)+1),values,label=region)
    ax.set(xlabel=f'{quantity} bin',ylabel='Count',title=mode)
    ax.legend(fontsize=8)
save(6)

a,b,c = axes(3)
for pp,ax in [(0,a),(12,b)]:
    for kc in sorted({v[1] for v in d['coupling']}):
        x,y = zip(*sorted((vc,r) for h,k,vc,r in d['coupling'] if k==kc and h==pp))
        ax.plot(x,y,'.-',label=str(kc))
    ax.set(xlabel='AVP coupling',ylabel='Shell R',title=f'{pp} h daylight')
    ax.legend(fontsize=8,ncol=5)
x,y,sd = d['calibrated']
c.errorbar(x,y,sd,fmt='o-',label='Evaluation means ± SD')
c.scatter([4],[.381073248],marker='s',color=red,label='Calibration')
c.set(xlabel='AVP coupling',ylabel='Shell R',title='Fitted coefficient 0.0025')
c.legend(fontsize=8)
save(7)

for ax,(season,region,t,y) in zip(axes(2,2),read('peptides')):
    ax.plot(t,y,color=blue if region=='core' else red)
    ax.set(xlabel='Hour',ylabel='Mean VIP' if region=='core' else 'Mean AVP',title=season)
save(8)

aa = axes(3,2)
for a,metric in zip(aa[::2],['R','amplitude','phase']):
    for region in ['core','shell','hpa']:
        rows = sorted((pp,y) for r,m,pp,y in d['season'] if region==r and metric==m)
        if rows:
            a.plot(*zip(*rows),'.-',label=region)
    a.set(xlabel='Daylight (h)',ylabel=metric)
    a.legend(fontsize=7)
for a,r in zip(aa[1::2],['core','shell','hpa']):
    for region,pp,t,y in read('seasonal_profiles'):
        if region==r:
            a.plot(t,y,label=str(pp))
    a.set(xlabel='Hour',ylabel=r+' Per/Cry' if r!='hpa' else 'CORT')
    a.legend(fontsize=7,ncol=3)
save(9)

aa = axes(3,2)
for ax,h in zip(aa,[8,10,12,14,16]):
    x,lo,m,hi = np.array([row[1:] for row in d['switch'] if row[0]==h]).T
    ax.errorbar(range(len(m)),m,[m-lo,hi-m],fmt='o',capsize=3)
    ax.set(title=f'{h} h light',xticks=range(len(x)),xticklabels=x.astype(int),
           xlabel='Switching interval (h)',ylabel='R')
    ax.tick_params(axis='x',labelrotation=50,labelsize=8)
aa[-1].axis('off')
save(10)

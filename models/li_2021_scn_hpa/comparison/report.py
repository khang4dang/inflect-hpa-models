"""Regenerate the Li 2021 outputs from the source replay and independent runs."""
from pathlib import Path
import json
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

folder = Path(__file__).resolve().parent


def read(name):
    return json.loads((folder/f'{name}.json').read_text())


def panels(rows,columns=1):
    fig, axes = plt.subplots(rows,columns,figsize=(6.2,2.6*rows),layout='constrained')
    for a in np.atleast_1d(axes).flat:
        a.grid(alpha=.15)
        a.spines[['top','right']].set_visible(False)
    return np.atleast_1d(axes).flatten()


def save(k):
    path = folder/f'simulation_fig{k}.png'
    plt.savefig(path,dpi=150)
    plt.close()
    Image.open(path).convert('RGB').quantize(128).save(path,optimize=True)


def actogram(a,name,title):
    # Each pair of indices marks a contiguous active interval on the quarter-hour grid.
    ranges = read(name)
    for j,c in enumerate(colors):
        seg = [[(l/4,d),(r/4,d)] for d,row in enumerate(ranges,1)
               for l,r in zip(row[j][::2],row[j][1::2])]
        a.add_collection(LineCollection(seg,colors=c,linewidths=.8))
    a.set(xlim=(0,48),ylim=(len(ranges),1),xlabel='Clock hour, double plotted',ylabel='Day',title=title)


colors = ['#1667aa','#c64031','#1c2833']
names = ['VIP','AVP','CORT']
d = read('simulated')
vl,vc,coe,recovery,offset,pdi,shift = np.vstack([read(f'joint{j}') for j in (1,2,3)]).T
a,b,c = panels(3)
for j,(ax,title) in enumerate(zip([a,b],['Per/Cry mRNA','Bmal1 mRNA'])):
    for n,label in enumerate(['Core','Shell']):
        ax.plot(np.arange(193)/4,d['nominal'][2*j+n],label=label,color=colors[n])
    ax.set(ylabel=title,xlabel='Hour')
    ax.legend()
for i,name in enumerate(names):
    y = np.array(d['nominal'][4+i])
    c.plot(np.arange(193)/4,y/y.max(),label=name,color=colors[i])
c.set(xlabel='Hour',ylabel='Fraction of maximum')
c.legend(ncol=3)
save(2)

a, = panels(1)
a.plot(*d['prc'],'o-',ms=4)
a.axhline(0,linestyle='--',color='grey')
a.set(xlabel='Circadian time (h)',ylabel='Phase shift (h)')
save(3)

a,b = panels(2)
actogram(a,'peptide_states','VIP, AVP and CORT')
actogram(b,'transcript_states','Core and shell Per/Cry mRNA and CORT')
save(4)

a,b,c = panels(3)
for i,name in enumerate(names):
    for side in ['lower','upper']:
        rows = [r for r in d['bounds'] if r['observable']==name and r['side']==side]
        a.plot([r['independent_period_h'] for r in rows],[r['fraction'] for r in rows],
               label=name if side=='lower' else None,color=colors[i])
a.legend(ncol=3)
a.set(xlabel='Light cycle period (h)',ylabel='Light fraction')
for j,ax in enumerate([b,c]):
    for k,values in d['counts'].items():
        ax.plot(np.arange(5)*[.5,.4][j],values[5*j:5*j+5],'.-',label=k.replace('_',' '))
    ax.set(xlabel=['VIP coupling','AVP coupling'][j],ylabel='Count difference')
    ax.legend(fontsize=8)
save(5)

a,b = panels(2)
t = np.arange(193)/8
lo,mean,hi = d['envelope']
a.fill_between(t,lo,hi,color='#8396a8',alpha=.55)
a.plot(t,mean,color=colors[1])
a.set(xlabel='Zeitgeber hour',ylabel='CORT')
sc = b.scatter(vl,vc,c=coe,s=5)
b.set(xlabel='Light sensitivity',ylabel='VIP coupling')
plt.colorbar(sc,ax=b,label='AVP coupling')
save(6)

a,b = panels(2)
for j,name in enumerate(names):
    y = np.array(d['activities'])[:,j]
    for n in (0,24):
        a.scatter(y+n,np.arange(170,260),color=colors[j],s=4)
    b.plot(np.arange(170,260),(y-y[:25].mean()+12)%24-12,color=colors[j],label=name)
a.set(xlabel='Onset hour, double plotted',ylabel='Day',ylim=(260,170))
b.set(xlabel='Day',ylabel='Onset shift (h)')
b.legend(ncol=3)
save(7)

a, = panels(1)
for i,y in enumerate(np.vstack([read('recovery1'),read('recovery2')]).T):
    a.scatter(np.full(len(y),i),y,s=9,alpha=.15)
    a.scatter(i,y.mean(),color='black',s=35)
a.set(xticks=range(5),xticklabels=['Core','VIP','Shell','AVP','CORT'],ylabel='Recovery (days)')
save(8)

for k,series in [(9,[(recovery,'Recovery (days)'),(pdi,'Core PDI')]),(10,[(shift,'Displacement (h)')])]:
    for a,(v,label) in zip(panels(len(series)),series):
        sc = a.scatter(vl,vc,c=v,s=6)
        a.set(xlabel='Light sensitivity',ylabel='VIP coupling')
        plt.colorbar(sc,ax=a,label=label)
    save(k)

a,b,c = panels(3)
for ax,name in [(a,'A'),(b,'B')]:
    actogram(ax,'schedule'+name,'Group '+name)
for mask,label in [(abs(offset)>.1,'A'),(abs(offset)<=.1,'B')]:
    keep = mask & (recovery<=100)
    c.scatter(vl[keep],vc[keep],s=5,label=label)
c.set(xlabel='Light sensitivity',ylabel='VIP coupling')
c.legend()
save(11)

shown = (recovery>1)&(recovery<100)&(shift>1)
for a,x,y,xlab,ylab in zip(panels(3),[recovery,recovery,shift],[pdi,shift,pdi],
                           ['Recovery (days)','Recovery (days)','Transient shift (h)'],
                           ['Core PDI','Transient shift (h)','Core PDI']):
    for mask,label in [(abs(offset)>.05,'A'),(abs(offset)<.05,'B')]:
        keep = shown & mask
        a.scatter(x[keep],y[keep],s=4,label=label)
    a.set(xlabel=xlab,ylabel=ylab)
    a.legend()
save(12)

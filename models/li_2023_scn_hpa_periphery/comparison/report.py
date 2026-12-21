"""Plot the independent precursor runs. Run next to the eight result files."""
from pathlib import Path
import json
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

folder = Path(__file__).resolve().parent
blue, red = '#15608c', '#b24144'
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'font.size':10})

def read(name):
    return json.loads((folder / (name + '.json')).read_text())

def save(number, title):
    fig = plt.gcf()
    fig.suptitle('Precursor simulation  ·  ' + title, weight='bold', fontsize=13)
    fig.tight_layout()
    p = folder / f'simulation_fig{number}.png'
    fig.savefig(p, dpi=128)
    plt.close(fig)
    with Image.open(p) as im:
        im.convert('RGB').quantize(192).save(p, optimize=True)

fig, axes = plt.subplots(1, 2, figsize=(8,3.3))
for ax,(key,unit) in zip(axes,[('period','h'),('phase','rad')]):
    y = read('autonomous')[key]
    ax.hist(y, bins=24, color=blue, ec='white')
    ax.set(xlabel=f'{key.title()} ({unit})',ylabel='Cells',title=f'{np.mean(y):.3f} ± {np.std(y):.3f} {unit}')
save(2,'1,000 uncoupled cells')

fig, axes = plt.subplots(2,2,figsize=(8,6),sharex=True,sharey=True)
for i,(name,rows) in enumerate(read('locking').items()):
    ax = axes.flat[i]
    t,l,locked,r = np.array(rows,float).T
    m = locked == 1
    ax.scatter(t,l,c='#dfdfdf',s=8)
    kw = dict(c=r[m],vmin=0,vmax=1) if i!=1 else dict(c=blue)
    sc = ax.scatter(t[m],l[m],s=22,**kw)
    if i!=1:
        fig.colorbar(sc,ax=ax,label='Synchrony')
    axes[1,1].scatter(t[m],l[m],s=[50,24,8][i],color=['#aaa',blue,'#222'][i],label=name)
    ax.set_title(name)
axes[1,1].legend(fontsize=8)
for ax in axes[1]:
    ax.set_xlabel('Light cycle (h)')
for ax in axes[:,0]:
    ax.set_ylabel('Light intensity')
save(3,'confirmed entrainment')

seasons = read('seasonal')
for k in [4,5]:
    fig, axes = plt.subplots(1,2,figsize=(9,3.8))
    for pp,d in seasons.items():
        c = plt.cm.viridis((int(pp)-8)/9)
        if k==5:
            if pp in ['8','10','12','16']:
                axes[0].plot(np.arange(96)/4-11.875,d['phase_bins'],color=c,label=pp+' h')
        else:
            axes[0].plot(np.linspace(0,24,len(d['CORT'])),d['CORT'],color=c,label=pp+' h')
        dawn = 12-int(pp)/2
        axes[1].plot((np.linspace(0,24,len(d['CORT' if k==4 else 'PerCry']))+dawn)%24,d['CORT' if k==4 else 'PerCry'],'.',ms=3,color=c)
    axes[0].legend(fontsize=8,ncol=2)
    axes[0].set(xlabel='Zeitgeber time (h)' if k==4 else 'Peak relative to midnight (h)',ylabel='CORT' if k==4 else 'Cells per 15 min')
    axes[1].set(xlabel='Clock time (h)',ylabel='CORT' if k==4 else 'Ensemble Per/Cry',xticks=range(0,25,6))
    save(k,'photoperiods from 8 to 16 h')

trans = read('transitions')
labels = ['16 → 8 h light','8 → 16 h light','6 h delay','6 h advance']
fig, axes = plt.subplots(2,2,figsize=(8,5))
for ax,d,title in zip(axes.flat,trans.values(),labels):
    ax.imshow(np.array(d['ensemble'][:-1]).reshape(60,24),aspect='auto',extent=(0,24,60,0),cmap='viridis')
    ax.set(title=title,xlabel='Hour',ylabel='Day')
save(6,'ensemble Per/Cry, dark to bright')

for k,series in [('S1',read('restoration')),('S4',trans)]:
    fig, ax = plt.subplots(figsize=(7,3.6))
    for i,d in enumerate(series.values()):
        if k=='S1':
            ax.plot(*np.array(d).T,label=['Restored coupling','Uncoupled control'][i])
        else:
            ax.plot(range(2,61),d['rolling48h'],label=labels[i])
    ax.set(xlabel='Day',ylabel='48 h synchrony')
    ax.legend(fontsize=9)
    save(k,'peripheral synchrony')

# Initial light duration, final light duration, signed shift,
# absolute phase shift, confirmed recovery (null if unresolved).
data = np.array(read('schedules'),float)
for k,shifts in [(7,[6,-6]),('S6',[3,-3,9,-9,12])]:
    fig, axes = plt.subplots(2,len(shifts),figsize=(3.3*len(shifts),6))
    for j,shift in enumerate(shifts):
        s = data[data[:,2]==shift]
        for i,z in enumerate(['Shift (h)','Recovery (d)']):
            ax = axes[i,j]
            a = np.full((5,5),np.nan)
            for row in s:
                a[int((row[1]-8)/2),int((row[0]-8)/2)] = row[i+3]
            im = ax.imshow(a,origin='lower',vmin=0,vmax=[15,90][i])
            ax.set(xticks=range(5),yticks=range(5),xticklabels=range(8,17,2),yticklabels=range(8,17,2),
                   xlabel='Initial light (h)',ylabel='Final light (h)',title=f'{abs(shift)} h '+('crossing' if shift==12 else 'delay' if shift>0 else 'advance'))
            fig.colorbar(im,ax=ax,shrink=.75,label=z)
    save(k,'time-zone changes')

fig, axes = plt.subplots(1,2,figsize=(8,3.5))
for ax,i,title in zip(axes,[3,4],['Phase shift (h)','Recovery (days)']):
    for sign,name,c in [(-1,'Advance',red),(1,'Delay',blue)]:
        s = data[(np.sign(data[:,2])==sign)&(data[:,2]!=12)&np.isfinite(data[:,i])]
        X = np.column_stack([np.ones(len(s)),np.abs(s[:,:3])])
        b = np.linalg.lstsq(X,s[:,i],rcond=None)[0]
        print(name,title,len(s),b)
        ax.bar(np.arange(3)+sign*.18,b[1:],width=.36,label=f'{name} ({len(s)})',color=c)
    ax.axhline(0,color='black',lw=.6)
    ax.set(title=title,xticks=range(3),xticklabels=['Light before','Light after','Zone shift'],ylabel='Slope per hour')
    ax.legend(fontsize=8)
save(8,'multiple linear regression')
fig, ax = plt.subplots(figsize=(7,3.6))
for sign,name,c in [(-1,'Advance',red),(1,'Delay',blue)]:
    s = data[(np.sign(data[:,2])==sign)&(data[:,2]!=12)]
    ax.scatter(s[:,3],s[:,4],s=16,label=name,color=c,alpha=.7)
s = data[data[:,2]==12]
ax.scatter(s[:,3],s[:,4],s=16,label='12 h crossing',color='#358061',alpha=.8)
ax.axvline(10,color='#777',ls='--')
ax.set(xlabel='Phase shift (h)',ylabel='Confirmed recovery (days)')
ax.legend()
save('S7','phase shift and adaptation')

# Empirical quantiles and sliding two-hour variance ratios across 1,000 cells.
fig, axes = plt.subplots(1,2,figsize=(8,3.6))
for (pp,(q,r)),c in zip(read('daily').items(),[blue,red]):
    t = np.arange(97)/4
    axes[0].fill_between(t,q[0],q[2],color=c,alpha=.18)
    axes[0].plot(t,q[1],label=pp+' h light',color=c)
    axes[1].plot(t[4:-4],r,color=c)
axes[0].set(xlabel='Zeitgeber time (h)',ylabel='Per/Cry, median and 5–95%')
axes[0].legend()
axes[1].set(xlabel='Window midpoint (h)',ylabel='Two-hour synchrony')
save('S3','daily spread in 1,000 cells')

# One row per confirmed SCN point. Columns 2:4 are VIP/AVP ranges on
# cycle 101 and columns 4:6 are ranges over the next complete light cycle.
a = np.array(read('amplitudes'))
mask = {(t,i) for t,i,locked,_ in read('locking')['SCN'] if locked}
assert mask == set(map(tuple,a[:,:2])) and len(mask)==len(a)
fig,axes = plt.subplots(1,2,figsize=(8.5,4.1),sharey=True)
for j,(ax,name) in enumerate(zip(axes,['Core VIP','Shell AVP'])):
    y = a[:,4+j]
    scaled = y/np.max(y)
    best = a[np.argmax(y)]
    print(name,'largest cycle 102 range',np.max(y),'at',best[:2],
          'median relative cycle change',np.median(abs(y/a[:,2+j]-1)))
    im = ax.scatter(a[:,0],a[:,1],s=86,c=scaled,cmap='viridis',vmin=0,vmax=1)
    fig.colorbar(im,ax=ax,label='Normalized amplitude')
    ax.set(title=name,xlabel='Light cycle (h)',xlim=(19.6,26.9),ylim=(0,.34))
axes[0].set_ylabel('Light intensity')
save('S2','neurotransmitter amplitudes on cycle 102')

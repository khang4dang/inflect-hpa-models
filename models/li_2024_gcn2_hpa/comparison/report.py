"""Plot the results of the two 500-neuron hypotheses from five JSON files."""
from pathlib import Path
import json
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

folder = Path(__file__).resolve().parent
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'font.size':9})
names = ['literal','inherited']
labels = ['Printed equation','Powered alternative']
colors = ['#145e92','#bd4536']

def read(k):
    return json.loads((folder/(k+'.json')).read_text())

def save(k,title):
    fig = plt.gcf()
    fig.suptitle('500-neuron runs  ·  '+title,fontsize=13,weight='bold')
    fig.tight_layout()
    p = folder/f'simulation_fig{k}.png'
    fig.savefig(p,dpi=104 if k in (2,6,9) else 126)
    plt.close(fig)
    with Image.open(p) as im:
        im.convert('RGB').quantize(96).save(p,optimize=True)

curves = [read('timecourses_'+n) for n in names]
exp = read('experiments')
fig,axes = plt.subplots(2,4,figsize=(11,5))
for i,n in enumerate(names):
    cells = read('cells_'+n)
    for ax,(k,v) in zip(axes[i],cells.items()):
        ax.plot(np.arange(len(v[0]))*2,np.array(v).T,lw=.7)
        ax.set(xlabel='Time (h)',title=k)
    axes[i,0].set_ylabel(labels[i]+'\nPer/Cry mRNA')
save(2,'coupling conditions, ten cells per panel')

fig,axes = plt.subplots(1,3,figsize=(9,3.5),sharey=True)
for i,c in enumerate(curves):
    for ax,(g,v) in zip(axes,c['ld'].items()):
        ax.plot(np.arange(481)/10,v,color=colors[i],label=labels[i])
        ax.set(title='Total GCN2 = '+g,xlabel='Final 48 h')
axes[0].set_ylabel('Mean Per/Cry mRNA')
axes[2].legend(fontsize=8)
save(3,'light–dark cycles')

fig,axes = plt.subplots(2,2,figsize=(8,5.8))
for i,c in enumerate(curves):
    for r,(v,peaks,intervals) in c['dd'].items():
        axes[i,0].plot(v,label=r)
        t = np.array(peaks[1:])-2460
        axes[i,1].plot(t[t>=0],np.array(intervals)[t>=0],'.-')
    axes[i,0].set(ylabel=labels[i]+'\nMean Per/Cry',xlabel='Hours after GCN2 reduction')
    axes[i,1].set(ylabel='Peak interval (h)',xlabel='Hours after GCN2 reduction')
axes[0,0].legend(ncol=3,fontsize=7,title='Remaining fraction')
save(4,'constant darkness')

fig,axes = plt.subplots(1,2,figsize=(9,3.7))
for j,stim in enumerate(['light','stress']):
    a = np.array([row[2] for row in exp['pulses'] if row[1]==stim])
    axes[0].plot(a[1],'.-',label=stim,color=colors[j])
    axes[1].plot(np.arange(7)/10,np.abs(a).sum(axis=1),'.-',color=colors[j])
axes[0].set(xlabel='Circadian hour',ylabel='Peak shift (h)',title='Feedback = 0.1')
axes[0].legend()
axes[1].set(xlabel='Feedback coefficient',ylabel='Absolute area (h²)',title='24 hourly phases')
save(5,'pulse responses, powered alternative')

fig,axes = plt.subplots(2,2,figsize=(8,5.5))
for i,c in enumerate(curves):
    for ax,(g,v) in zip(axes[i],c['jetlag'].items()):
        ax.plot(np.arange(-120,361),v,lw=1,color=colors[i])
        ax.axvline(0,color='black',ls='--',lw=.8)
        ax.set(xlabel='Hours from shift at 1,200 h',title='Total GCN2 = '+g)
    axes[i,0].set_ylabel(labels[i]+'\nMean Per/Cry')
save(6,'response to the light shift')

fig,axes = plt.subplots(2,1,figsize=(9,5),sharex=True)
for i,n in enumerate(names):
    s = exp[n]['sensitivity']
    params = list(dict.fromkeys(r[0] for r in s))
    for j,d in enumerate(sorted(set(r[1] for r in s))):
        vals = {p:v for p,f,v in s if f==d}
        axes[i].bar(np.arange(9)+(j-2.5)*.14,[vals[p] for p in params],.14,label=f'{d:+.0%}')
    axes[i].set(title=labels[i],ylabel='Relative change',xticks=range(9),xticklabels=params)
    axes[i].axhline(0,color='black',lw=.6)
axes[0].legend(ncol=3,fontsize=7)
save(7,'sensitivity of recovery time')

fig,axes = plt.subplots(2,4,figsize=(11,5.7))
for i,n in enumerate(names):
    for j in range(4):
        stress = ['active','inactive'][j//2]
        a = np.array([r[1:] for r in exp[n]['maps'] if r[0]==stress])
        x,y = np.unique(a[:,0]),np.unique(a[:,1])
        z = a[np.lexsort((a[:,0],a[:,1])),2+j%2].reshape(len(y),len(x))
        ax = axes[i,j]
        im = ax.imshow(z,aspect='auto',origin='lower')
        ax.set(xticks=range(0,len(x),2),xticklabels=x[::2].astype(int),yticks=range(0,len(y),2),
               yticklabels=y[::2],title=['SCN','CORT'][j%2]+' · '+stress,xlabel='Total GCN2')
        fig.colorbar(im,ax=ax,shrink=.7)
    axes[i,0].set_ylabel(labels[i]+'\nFeedback')
save(8,'480 h ranges, individual color scales')

fig,axes = plt.subplots(2,3,figsize=(10,5.8))
for i,n in enumerate(names):
    a = np.array(exp[n]['cohort'])
    keys = ['Total GCN2','Stress','Feedback']
    for ax,(x,y) in zip(axes[i],[(0,1),(0,2),(1,2)]):
        im = ax.scatter(a[:,x],a[:,y],c=a[:,3],vmin=0,vmax=2.2,s=8)
        ax.set(xlabel=keys[x],ylabel=keys[y])
    axes[i,0].set_ylabel(labels[i]+'\nStress')
    fig.colorbar(im,ax=axes[i,2],label='CORT range')
save(9,'300 draws before phase screening')

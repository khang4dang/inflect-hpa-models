"""Regenerate the Pierre 2017 simulation panels from compact numerical outputs."""
import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

folder = Path(__file__).resolve().parent


def read(name):
    return json.loads((folder/f'{name}.json').read_text())


def axes(r,c):
    fig, aa = plt.subplots(r,c,figsize=(3.6*c,2.5*r),squeeze=False,layout='constrained')
    for a in aa.flat:
        a.grid(alpha=.16)
        a.spines[['top','right']].set_visible(False)
    return aa.flatten()


def save(k):
    path = folder/f'simulation_fig{k}.png'
    plt.savefig(path,dpi=125)
    plt.close()
    Image.open(path).convert('RGB').quantize(128).save(path,optimize=True)


sim = read('simulated')
pop = read('population')
seasons = ['winter','spring','summer','autumn']
colors = ['#245699','#188563','#bd3737','#d78416']
clock = np.linspace(0,24,61)
states = ['ACTH','Peripheral cortisol','Cortisone','BMAL1','HSD1','HSD2','P','Rp']
fluxes = ['Adrenal','Activation','Inactivation','Degradation']
for k in [2,3]:
    aa = axes(4,2)
    for s,c in zip(seasons,colors):
        y = sim[s]['states']
        if k == 2:
            for a,z,name in zip(aa,y,states):
                a.plot(clock,z,color=c,label=s)
                a.set(xlabel='Hour',ylabel=name)
        else:
            for i,(name,f) in enumerate(zip(fluxes,sim[s]['fluxes'])):
                for a,x,label in [(aa[2*i],y[1],'Peripheral cortisol'),(aa[2*i+1],clock,'Hour')]:
                    a.plot(x,f,color=c,label=s)
                    a.set(xlabel=label,ylabel=name)
    aa[0].legend(fontsize=7,ncol=2)
    save(k)

aa = axes(3,2)
for a,q,name in zip(aa,pop['quantiles'].values(),fluxes+['Cortisol / cortisone']):
    a.bxp([dict(zip(['whislo','q1','med','q3','whishi'],row)) for row in q],showfliers=False)
    a.set(xticks=range(1,5),xticklabels=['Win','Spr','Sum','Aut'],ylabel=name)
aa[-1].axis('off')
save(4)

labels = np.array(pop['labels'])
fold = np.array(read('fold'))
for k,data,title in [(5,np.array(read('amplitudes')),['HSD1 amplitude','HSD2 amplitude']),
                     (6,fold,['Peak KO / control','Trough KO / control'])]:
    for i,a in enumerate(axes(2,2)):
        for j,c in enumerate(colors):
            a.scatter(*data[labels==j,i].T,color=c,s=7,label=str(j+1))
        a.set(xlabel=title[0],ylabel=title[1],title=seasons[i])
        if i==0:
            a.legend(fontsize=7,ncol=2)
    save(k)

for k in [7,8,'S7']:
    for i,a in enumerate(axes(2,2)):
        if k==8:
            prefix=f'cluster{i+1}_activation_'
            m,sd = [np.array(pop[prefix+q]) for q in ['mean','sd']]
            a.fill_between(clock,m-sd,m+sd,color=colors[i],alpha=.22)
            a.plot(clock,m,color=colors[i])
        else:
            series = (read('acth')[i] if k=='S7' else
                      [pop[f'cluster{i+1}_{q}_mean'] for q in ['control','knockout']])
            a.plot(clock,series[0],color=colors[i],label='Control')
            a.plot(clock,series[1],'--',color='#243647',label='KO')
            if i==0:
                a.legend(fontsize=8)
        a.set(xlabel='Hour',ylabel={7:'Cortisol',8:'Activation','S7':'ACTH'}[k],title=f'Cluster {i+1}')
    save(k)

for a,s,c,h in zip(axes(2,2),seasons,colors,[8,12,16,10]):
    a.step([0,12-h/2,12+h/2,24],[0,1,0,0],where='post',color=c)
    a.set(title=s,xlabel='Hour',ylabel='Light',ylim=(-.1,1.1))
save('S1')

y = sim['spring']['states']
for k,enzyme,substrate,flux in [('S2',4,2,1),('S3',5,1,2)]:
    aa = axes(2,3)
    for i,sl in enumerate([slice(0,31),slice(30,None)]):
        a,b,c = aa[3*i:3*i+3]
        a.plot(y[substrate][sl],sim['spring']['fluxes'][flux][sl])
        a.set(xlabel=states[substrate],ylabel=fluxes[flux])
        for axis,j in [(b,enzyme),(c,substrate)]:
            axis.plot(clock[sl],y[j][sl])
            axis.set(xlabel='Hour',ylabel=states[j])
    save(k)

aa = axes(3,4)
for i,(x,name) in enumerate(zip(np.array(pop['parameters']).T,['k8a','k10a','k12d'])):
    for j,c in enumerate(colors):
        a = aa[4*i+j]
        a.hist(x[labels==j],bins=16,color=c)
        a.set(xlabel=name,ylabel='Count',title=f'Cluster {j+1}')
save('S4')

for i,k in enumerate(['S5','S6']):
    for j,a in enumerate(axes(2,2)):
        a.boxplot([fold[labels==g,j,i] for g in range(4)])
        a.set(xlabel='Cluster',ylabel=['Peak ratio','Trough ratio'][i],title=seasons[j])
    save(k)

for k,seas in read('sensitivity').items():
    for a,(s,values),c in zip(axes(2,2),seas.items(),colors):
        a.bar(np.arange(1,17),np.asarray(values,float),color=c)
        a.set(xlabel='Parameter number',title=s,ylabel='Sensitivity index')
    save(k)

fig, a = plt.subplots(figsize=(6,4),layout='constrained')
a.semilogy(sim['clock'],sim['timescales'],linewidth=1)
a.set(xlabel='Clock hour',ylabel='Time scale (h)')
save('S12')

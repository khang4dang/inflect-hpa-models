"""Regenerate simulation panels and refit the Table 2 regressions."""
from pathlib import Path
import json
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import t as student
from PIL import Image

folder = Path(__file__).resolve().parent
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'font.size':9})
blue,red,gray = '#146a95','#b63f34','#333840'

def read(k):
    return json.loads((folder/(k+'.json')).read_text())

def save(k,title):
    fig = plt.gcf()
    fig.suptitle('Simulation  ·  '+title,fontsize=13,weight='bold')
    fig.tight_layout()
    p = folder/f'simulation_fig{k}.png'
    fig.savefig(p,dpi=110)
    plt.close(fig)
    with Image.open(p) as im:
        im.convert('RGB').quantize(96).save(p,optimize=True)

a = np.array(read('cell'))
fig,axes = plt.subplots(2,3,figsize=(9,4.6))
for i,(ax,title) in enumerate(zip(axes.flat,['TS2','Active HSF1','Per/Cry mRNA','PER/CRY','Bmal1 mRNA','BMAL1'])):
    for start in (12,36,60):
        ax.axvspan(start,start+12,color='#e3ebf3')
    ax.plot(a[:,0],a[:,i+1],color=blue)
    ax.set(title=title,xticks=(0,24,48,72),xlabel='Hours after settling')
save(2,'nominal cell, cool intervals shaded')

fig = plt.figure(figsize=(10,5.2))
grid = fig.add_gridspec(2,3)
wave = fig.add_subplot(grid[0,:])
axes = [fig.add_subplot(grid[1,i]) for i in range(3)]
for d,color,label in zip(read('reset').values(),[blue,red],['Normal','Reversed']):
    y = d['mRNA']
    wave.plot(np.arange(len(y))/12,y,lw=.8,color=color,label=label)
    b = np.array(d['blocks'],float)
    for ax,col,title in zip(axes,[0,2,4],['Phase (h)','Period (h)','Synchrony']):
        ax.errorbar(np.arange(len(b))*3,b[:,col],b[:,col+1] if col<4 else None,fmt='.-',lw=.8,color=color)
        ax.set(xlabel='Day',ylabel=title,xlim=(0,120))
wave.set(ylabel='Mean Per/Cry mRNA',xlabel='Day',xlim=(0,120))
wave.legend(fontsize=8)
save(3,'temperature rhythm on days 10–65')

fig,axes = plt.subplots(2,3,figsize=(10,5.3))
cases = read('amplitude')
for i,(amp,d) in enumerate(cases.items()):
    for ax,j,title in zip(axes.flat,[1,0],['Active HSF1','Per/Cry mRNA']):
        ax.plot(np.arange(97)/2,d['waves'][j],ls='--' if i==0 else '-',label='HSF input off' if i==0 else amp+' °C')
        ax.set(xlabel='Hours after 2,400 h',title=title)
axes[0,0].legend(fontsize=7,ncol=2)
for ax,col,title in zip(axes.flat[2:],[0,2,4],['Phase (h)','Period (h)','Synchrony']):
    for s,name,c in [(0,'Per/Cry mRNA',red),(1,'Active HSF1',blue)]:
        b = np.array([d['long'][s] for d in cases.values()],float)
        ax.errorbar(range(7),b[:,col],b[:,col+1] if col<4 else None,fmt='.-',color=c,label=name)
    ax.set(xticks=range(7),xticklabels=['Off',0,1,2,3,4,5],xlabel='Temperature range (°C)',ylabel=title)
axes[1,2].axis('off')
axes[1,2].legend(*axes[1,1].get_legend_handles_labels(),loc='center')
save(4,'1,000 cells, mean and standard deviation')

shifts = read('shifts')
for k,cases in [(5,[(5,7),(3,7),(20,28),(12,28)]),(6,[(5,7),(3,7)])]:
    fig,axes = plt.subplots(len(cases),2,figsize=(7,2.55*len(cases)))
    for (l,r),(rev,cycle) in zip(axes,cases):
        if k==5:
            # Day by half-hour peak counts over all cells, displayed on a log scale.
            counts = np.array(read(f'peaks_{rev}'))
            l.imshow(np.log1p(counts),extent=(0,24,200,0),aspect='auto',cmap='Greys',interpolation='nearest')
        for amp,col in ([(3,red)] if k==5 else [(5,red),(1,blue)]):
            peaks,rsyn = shifts[f'{rev}_{cycle}_{amp}']
            peaks = np.asarray(peaks)
            l.scatter(peaks%24,(peaks-1200)/24,s=4,color=col,label=f'{amp} °C')
            r.scatter(rsyn,np.arange(1,201),s=4,color=col)
        l.set(ylim=(200,0),xlim=(0,24),xlabel='Peak phase (h)',ylabel='Day',title=f'{rev} reversed, {cycle-rev} normal')
        r.set(ylim=(200,0),xlim=(0,1),xlabel='Daily synchrony')
    if k==6:
        axes[0,0].legend(fontsize=7)
    save(k,'alternating schedules' if k==5 else 'temperature range on reversed days')

# Three synthetic model inputs followed by nominal and three alternating
# synchrony averages. The last column holds a separate 100-day nominal mean.
a = np.array(read('synthetic'))
fig,ax = plt.subplots(figsize=(6.5,4))
for j,col,rev in [(4,red,6),(5,gray,5),(6,blue,3)]:
    ax.scatter(a[:,3],a[:,j],s=19,color=col,label=f'{rev} reversed, {7-rev} normal',alpha=.8)
ax.set(xlabel='Nominal synchrony',ylabel='Alternating schedule synchrony')
ax.legend(fontsize=8)
save(7,'72 virtual individuals')

# Table 2. Two-sided tests for intercept, kin0, kin1 and Kin2.
X = np.column_stack([np.ones(len(a)),a[:,:3]])
df = len(a)-X.shape[1]
for name,y in zip(['Nominal','6:1','5:2','3:4'],a[:,3:7].T):
    b = np.linalg.lstsq(X,y,rcond=None)[0]
    err = y-X@b
    se = np.sqrt(np.diag(np.linalg.inv(X.T@X))*(err@err)/df)
    print(name,'coefficients',b,'p',2*student.sf(abs(b/se),df))

fig,axes = plt.subplots(3,1,figsize=(8,4.5),sharex=True)
t = np.arange(2400,2400+14*24+1)
for ax,r in zip(axes,[0,5,3]):
    flip = (t/24)%7<r
    y = 37+np.where(t%24<12,1.5,-1.5)*np.where(flip,-1,1)
    ax.step((t-2400)/24,y,where='post',color=blue)
    ax.set(ylabel='°C',title='Normal' if r==0 else f'{r} reversed, {7-r} normal')
axes[-1].set(xlabel='Days from schedule change',xticks=range(15))
save('A1','temperature inputs used by the model')

fig,axes = plt.subplots(1,2,figsize=(8,3.4))
for label,d in read('average').items():
    for ax,j,title in zip(axes,[1,0],['Active HSF1','Per/Cry mRNA']):
        ax.plot(np.arange(97)/2,d[j],label=label+' °C')
        ax.set(title=title,xlabel='Hours after 2,400 h')
axes[0].legend(fontsize=8,ncol=2)
save('S1','mean temperature')

p,g,s,h = np.array(read('locking'),float).T
fig,axes = plt.subplots(3,1,figsize=(8,6.4))
for ax,v,title in zip(axes,[s,h,h-p/2],['Synchrony','Phase (h)','Phase from cooling onset (h)']):
    im = ax.scatter(p,g,c=v,s=55)
    fig.colorbar(im,ax=ax)
    ax.set(title=title,xlabel='Period (h)',ylabel='Range (°C)',yticks=range(1,6))
save('S2','105 temperature conditions')

fig = plt.figure(figsize=(11,4))
for i,(j,title) in enumerate([(7,'Nominal'),(5,'5 reversed, 2 normal'),(6,'3 reversed, 4 normal')]):
    ax = fig.add_subplot(1,3,i+1,projection='3d')
    im = ax.scatter(*a[:,:3].T,c=a[:,j],s=21,depthshade=False)
    ax.set(title=title,xlabel='kin0',ylabel='kin1',zlabel='Kin2')
    fig.colorbar(im,ax=ax,orientation='horizontal',pad=.17,label='Mean synchrony')
save('S3','100-day means for 72 virtual individuals')

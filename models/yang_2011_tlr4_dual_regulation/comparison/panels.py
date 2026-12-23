"""Display the simulated time courses in the order of Yang et al. Figures 2 and 4–10."""
import numpy as np
from matplotlib import pyplot as plt
from reference import SCALE

# Source panel bounds. The plotted limits expand to include out-of-range predictions.
BASE = {'LPS':(0,1),'LPSR':(0,.2),'IKK':(0,.4),'mRNA_R':(1,4),
        'R':(.5,1),'NFkBn':(0,1),'mRNA_IkBa':(1,5),'IkBa':(0,6),
        'P':(1,10),'A':(1,3),'E':(0,2),'EPI':(1,3),
        'cAMP':(1,4),'F':(1,3),'FRN':(0,1.5),'IRAK':(0,.2),
        'mRNA_IRAKM':(1,10),'IRAKM':(0,40),'PI3K':(0,2),'Akt':(0,1)}
REPEAT = {'IRAK':(0,.2),'NFkBn':(0,.8),'IRAKM':(0,80),'P':(1,9)}
PANELS = {
    4:{'top_P':(1,9),'ratio_main':(0,2.5),'ratio_inset':(.5,2.5)},
    5:{'LPS':(0,1.5),'NFkBn':(0,.8),'P':(1,20),'A':(1,6)},
    6:REPEAT, 7:{'IRAK':(0,.3),'NFkBn':(0,1),'IRAKM':(0,100),'P':(1,20)},
    8:{'dose1_P':(1,9),'dose4_P':(1,20)},
    9:{'KO_mRNA_IRAKM':(1,9),'KO_P':(1,20),'inhibitor_Akt':(0,.8),'inhibitor_P':(1,20)},
    10:dict(REPEAT,IRAKM=(0,60))}
LABEL = {'mRNA_R':'TLR4 mRNA','NFkBn':'Nuclear NF-κB','mRNA_IkBa':'IκBα mRNA',
         'IkBa':'IκBα','E':'E(0) / E','FRN':'Nuclear complex / peak','IRAKM':'IRAK-M',
         'mRNA_IRAKM':'IRAK-M mRNA','top_P':'P at a 13 h interval',
         'ratio_main':'Peak ratio P₂ / Pc','ratio_inset':'First 3 h of the delay sweep',
         'dose1_P':'P, second input 1','dose4_P':'P, second input 4',
         'KO_mRNA_IRAKM':'IRAK-M mRNA','KO_P':'P with IRAK-M removed',
         'inhibitor_Akt':'Akt','inhibitor_P':'P with faster PI3K loss'}
TITLES = {2:'Single input',4:'Time between inputs',5:'Half-hour interval',
          6:'Second response after 24 hours',7:'Larger second input',
          8:'Loss of IRAK-M',9:'Single-input perturbations',10:'Tenfold PI3K loss'}
BLUE, ORANGE = '#005e75','#be5521'


def nominal(trace,key):
    if key == 'FRN':
        return trace['FR_N']/SCALE
    if key == 'E':
        return trace['E'][0]/trace['E']
    return trace[key]


def curves(figure,key):
    if figure == 4:
        return 'P','F4_top_repeat','F4_top_control'
    if figure in (5,6,7):
        return key,f'F{figure}_repeat',f'F{figure}_control'
    if figure == 8:
        return ('P','F8_dose1_clamp','F6_repeat') if key == 'dose1_P' else ('P','F8_dose4_clamp','F7_repeat')
    if figure == 9:
        return key.split('_',1)[1],('F9_clamp' if key.startswith('KO') else 'F9_pi3k_loss5'),'F9_none'
    if figure == 10:
        return key,'F10_pi3k_loss10','F6_repeat'
    raise ValueError(figure)


def build_panel(ax,title,xmax,bounds,xlabel='Time (h)'):
    ax.set_title(LABEL.get(title,title),loc='left',fontsize=10,weight='bold',color='#1a3446')
    lo,hi = bounds
    for line in ax.lines:
        x,y = line.get_data()
        v = np.asarray(y)[np.asarray(x)<=xmax]
        lo,hi = min(lo,min(v)),max(hi,max(v))
    pad = (hi-lo)*.055
    step = {2:.5,3:1,24:6,48:12,192:48}[xmax]
    ax.set(xlim=(0,xmax),ylim=(lo-pad,hi+pad),xticks=np.arange(0,xmax+.01,step),xlabel=xlabel)
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='y',color='#d3dfe2',lw=.6)
    ax.set_axisbelow(True)
    ax.tick_params(labelsize=8)


def make_plots(out,traces,summary):
    plt.rcParams.update({'font.size':9,'axes.labelsize':8,'axes.edgecolor':'#9caab0'})
    for figure,panels in [(2,BASE),*PANELS.items()]:
        if figure==4:
            fig=plt.figure(figsize=(8.4,5.4))
            grid=fig.add_gridspec(2,2)
            axes=[fig.add_subplot(grid[0,:]),fig.add_subplot(grid[1,0]),fig.add_subplot(grid[1,1])]
        else:
            rows,cols = (5,4) if figure==2 else ((1,2) if figure==8 else (2,2))
            fig,axs=plt.subplots(rows,cols,figsize=(11.4,10.8) if figure==2 else (8.4,rows*2.35+.8))
            axes=axs.ravel()
        for ax,(key,bounds) in zip(axes,panels.items(),strict=True):
            if figure==2:
                d=traces['nominal']
                ax.plot(d['time'],nominal(d,key),color=BLUE,lw=1.5)
                build_panel(ax,key,24,bounds)
            elif key.startswith('ratio'):
                xmax=192 if key=='ratio_main' else 3
                ax.plot(summary['delay_hours'],summary['peak_ratios'],'o-',color=BLUE,lw=1.5,ms=3.5)
                ax.axhline(1,ls=':',color='#6a727c',lw=1)
                build_panel(ax,key,xmax,bounds,'Delay (h)')
            else:
                state,solid,dashed=curves(figure,key)
                for name,color,ls in [(solid,BLUE,'-'),(dashed,ORANGE,'--')]:
                    d=traces[name]
                    t,y=d['time'],d[state]
                    if key=='LPS':
                        i=np.searchsorted(t,.5)
                        # Show the LPS jump at one clock time.
                        t=np.insert(t,i,.5)
                        y=np.insert(y,i,y[i]-1)
                    ax.plot(t,y,color=color,ls=ls,lw=1.7)
                build_panel(ax,key,2 if key=='LPS' else int(t[-1]),bounds)
        fig.suptitle(TITLES[figure],x=.055,y=.987,ha='left',weight='bold',size=13,color='#17324a')
        if figure!=2:
            labels={8:['IRAK-M removed','Intact model'],9:['Perturbation','Intact model'],
                    10:['Faster PI3K loss','Intact model']}.get(figure,['Paired input','Delayed input only'])
            fig.legend(axes[0].lines[:2],labels,ncol=2,loc='upper center',frameon=False,
                       bbox_to_anchor=(.5,.92 if figure!=8 else .89),fontsize=9)
        fig.tight_layout(rect=(.02,.01,.99,{2:.966,8:.77}.get(figure,.865)),h_pad=1.45,w_pad=1.35)
        fig.savefig(out/f'simulation_fig{figure}.png',dpi=130)
        plt.close(fig)

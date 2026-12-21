"""Recompute fast oral runs for Rao 2018 Figures 2 and 4.

Put this script beside model.ant and model.xml or pass the model directory
as an argument. With --plot-only, read the saved JSON from the working directory.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.signal import find_peaks

def amplitude(trace,threshold):
    maxima = find_peaks(trace,height=threshold)[0]
    minima = find_peaks(-trace,height=-1)[0]
    n = min(len(maxima),len(minima))
    assert n
    return float(np.mean(trace[maxima[:n]]-trace[minima[:n]]))

def run(xml):
    import roadrunner
    rr = roadrunner.RoadRunner(xml)
    rr.integrator.relative_tolerance = 1e-10
    rr.integrator.absolute_tolerance = 1e-12
    rr.integrator.maximum_num_steps = 2000000
    rr['dose_time'] = 1e9
    rr.simulate(0,480,2)
    control = np.asarray(rr.simulate(480,2400,38401,selections=['time','CORT']))
    ref = amplitude(control[:,1],1.)
    response = []
    for clock in range(24):
        rr.resetToOrigin()
        rr['dose_time'] = 2424+clock
        rr.simulate(0,4400,2)
        v = np.asarray(rr.simulate(4400,4800+clock,8001+20*clock,selections=['time','CORT']))
        response.append(100*(amplitude(v[:,1],.2)/ref-1))
    rr.resetToOrigin()
    rr['dose_time'] = 2424
    rr.simulate(0,2424,2)
    gc = np.asarray(rr.simulate(2424,2448,481,selections=['time','GC']))[:,1]
    t = np.arange(481)/20
    ka,ke = .42,.33
    exact = ka*(np.exp(-ke*t)-np.exp(-ka*t))/(ka-ke)
    np.testing.assert_allclose(gc,exact,rtol=0,atol=1e-7)
    return dict(control_amplitude=ref,gc=gc.tolist(),amplitude_percent=response)

def replay(folder):
    import antimony
    antimony.clearPreviousLoads()
    assert antimony.loadAntimonyString((folder/'model.ant').read_text())>0
    a = run(antimony.getSBMLString(None))
    b = run((folder/'model.xml').read_text())
    for k in a:
        np.testing.assert_allclose(a[k],b[k],rtol=0,atol=1e-8)
    Path('oral_response.json').write_text(json.dumps(a,allow_nan=False)+'\n')

def plot(d):
    from matplotlib import pyplot as plt
    for n,y,xlabel,ylabel in [(2,d['gc'],'Hours after first dose','Circulating GC'),
                               (4,d['amplitude_percent'],'Dose hour','Cortisol amplitude change (%)')]:
        fig,ax = plt.subplots(figsize=(6,3.2),layout='constrained')
        x = np.arange(len(y))/(20 if n==2 else 1)
        ax.plot(x,y,'-' if n==2 else 'o-',lw=1.8,ms=4,color='#176782')
        ax.set(xlabel=xlabel,ylabel=ylabel,xticks=range(0,25,4),title='Fast oral · daily unit dose')
        ax.axhline(0,lw=.65,color='#444')
        ax.spines[['top','right']].set_visible(False)
        fig.savefig(f'simulation_fig{n}_oral.png',dpi=120)
        plt.close(fig)

if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path,nargs='?',default=Path(__file__).resolve().parent)
    p.add_argument('--plot-only',action='store_true')
    args = p.parse_args()
    if not args.plot_only:
        replay(args.folder)
    plot(json.loads(Path('oral_response.json').read_text()))

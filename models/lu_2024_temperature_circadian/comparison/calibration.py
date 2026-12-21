"""Replay Lu 2024 nominal calibration observables in both reaction exports.

Uses the original 6,000 h simulation length and measurement windows.
The uniform output mesh replaces MATLAB's internal adaptive time grid.
"""
from pathlib import Path
import antimony
import roadrunner
import json
import numpy as np

model = Path(__file__).resolve().parents[1]
species = 'mPerCry PerCry nucPerCry mBmal1 Bmal1 nucBmal1 ClockBmal1 actHSF1 indHSP TS1 TS2'.split()

def evaluate(source, dt):
    r = roadrunner.RoadRunner(source)
    r.integrator.absolute_tolerance = 1e-11
    r.integrator.relative_tolerance = 1e-10
    r.integrator.maximum_num_steps = 1000000
    r.timeCourseSelections = ['time'] + species
    r.simulate(0,4800,401)
    values = np.array(r.simulate(4800,6000,1+round(1200/dt)))
    assert np.isfinite(values).all() and values[:,1:].min() >= 0
    t = values[:,0]
    ix = t < 4825
    peak = t[ix][values[ix,2].argmax()]-4800
    hsf = values[(t>=4806)&(t<=4830),8]
    center = (hsf.max()+hsf.min())/2
    extent = np.ptp(hsf)/center
    periods = {}
    for j,k in enumerate(species[:7], start=1):
        y = values[:,j]
        peaks = t[1:-1][(y[1:-1]>y[2:]) & (y[1:-1]>y[:-2]) & (y[1:-1]>(y.min()+y.max())/2)]
        assert len(peaks)>=2
        periods[k] = np.diff(peaks).mean()
    constraint = sum((v-24)**2 for v in periods.values())
    return values, dict(step_h=dt, per_cry_peak_after_4800_h=peak, active_hsf1_midrange=center,
        active_hsf1_relative_range=extent, weighted_objective=(peak-18.)**2+50*((extent-.6)**2+(center-1)**2), hsf1_objective=50*((extent-.6)**2+(center-1)**2),
        mean_peak_intervals_h=periods, period_penalty=constraint, period_pass=bool(constraint<=.001))

if __name__ == '__main__':
    if antimony.loadAntimonyFile(str(model/'model.ant'))<1:
        raise ValueError(antimony.getLastError())
    converted = antimony.getSBMLString(None)
    checks=[]
    for dt in [.05, .01]:
        a,sa = evaluate(converted,dt)
        b,sb = evaluate(str(model/'model.xml'),dt)
        gap = np.max(np.abs(a[:,1:]-b[:,1:])/(1+abs(b[:,1:])))
        assert gap < 1e-6
        checks.append(dict(antimony=sa, sbml=sb, max_scaled_difference=gap))
    print(json.dumps(checks,indent=2))

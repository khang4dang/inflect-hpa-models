"""Compare two entrainment mechanisms in the October 2017 working equations."""
from pathlib import Path
import antimony
import roadrunner
import numpy as np
from scipy.signal import find_peaks

source=Path(__file__).resolve().parents[1]/'variants/stress/periodic_g1_literal0_a0.1'
model=(source/'model.ant').read_text()
# Preserve archived nuclear turnover to isolate the coupling.
for coupling in ('addition','clearance','constant'):
    text=model
    if coupling=='clearance':
        text=text.replace('k2*CRH/(k3+CRH)','k2*CRH*(1+0.1*(1+sin(2*pi*time/24)))/(k3+CRH)')
        text=text.replace('CRH_external_drive: => CRH; 0.1*(1+sin(2*pi*time/24));','')
    elif coupling=='constant':
        text=text.replace('pi*time/24','pi*1/24')
    antimony.clearPreviousLoads()
    assert antimony.loadAntimonyString(text)>0
    runner=roadrunner.RoadRunner(antimony.getSBMLString(None))
    runner.integrator.relative_tolerance=1e-9
    runner.integrator.absolute_tolerance=1e-11
    result=np.asarray(runner.simulate(0,2400,120001,selections=['time','CORT']))
    assert np.isfinite(result).all()
    peaks=find_peaks(result[:,1],prominence=.001)[0]
    intervals=np.diff(result[peaks[-9:],0])
    passed=len(intervals)==8 and np.max(abs(intervals-24))<.05
    print(coupling,len(peaks),np.ptp(result[-1200:,1]),intervals,passed)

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
        pair=source.parents[4]/'protocols'/source.parents[2].name/'periodic_clearance'
        text=(pair/'model.ant').read_text()
    elif coupling=='constant':
        text=text.replace('pi*time/24','pi*1/24')
    antimony.clearPreviousLoads()
    assert antimony.loadAntimonyString(text)>0
    runner=roadrunner.RoadRunner(antimony.getSBMLString(None))
    runner.integrator.relative_tolerance=1e-9
    runner.integrator.absolute_tolerance=1e-11
    result=np.asarray(runner.simulate(0,2400,120001,selections=['time','CORT']))
    assert np.isfinite(result).all()
    if coupling=='clearance':
        exported=roadrunner.RoadRunner(str(pair/'model.xml'))
        exported.integrator.relative_tolerance=1e-9
        exported.integrator.absolute_tolerance=1e-11
        check=np.asarray(exported.simulate(0,2400,120001,selections=['time','CORT']))
        np.testing.assert_allclose(result,check,atol=1e-9,rtol=1e-9)
    peaks=find_peaks(result[:,1],prominence=.001)[0]
    intervals=np.diff(result[peaks[-9:],0])
    passed=len(intervals)==8 and np.max(abs(intervals-24))<.05
    print(coupling,len(peaks),np.ptp(result[-1200:,1]),intervals,passed)

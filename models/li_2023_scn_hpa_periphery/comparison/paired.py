"""Join Table A6 (see audit_jetlag.py) to the precursor simulation summaries."""
from pathlib import Path
import json
import sys
import numpy as np
from audit_jetlag import analyse

def compare(table):
    analyse(table)  # Validate all 175 combinations.
    paper = {(a,b,(12 if abs(s)==12 else -s)): (abs(phase),days) for a,b,s,phase,days in table}
    simulated = json.loads(Path(__file__).with_name('schedules.json').read_text())
    assert len(simulated) == len(set(tuple(row[:3]) for row in simulated)) == 175
    report = {}
    for sign,key in [(-1,'advance'), (1,'delay'), (0,'twelve_hour')]:
        matches = [((phase,days),paper[a,b,s]) for a,b,s,phase,days in simulated if (s == 12 if sign == 0 else sign*s>0 and s!=12)]
        assert len(matches)==(25 if sign == 0 else 75)
        differences = np.diff(np.asarray(matches, float),axis=1)[:,0,:]
        for j,outcome in enumerate(['phase_h','recovery_days']):
            gap = differences[:,j]
            gap = gap[np.isfinite(gap)]
            report[key+'_'+outcome] = dict(pairs=len(gap),mae=float(abs(gap).mean()),
                                            rmse=float(np.mean(gap**2)**.5))
    return report

if __name__ == '__main__':
    print(json.dumps(compare(np.loadtxt(sys.argv[1], delimiter=',', skiprows=1)),indent=2))

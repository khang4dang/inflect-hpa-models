"""Compare the exported equations after independent seasonal warm-ups."""
from pathlib import Path
import numpy as np
import json
import antimony, roadrunner
here=Path(__file__).resolve().parent
folder=here.parent
antimony.clearPreviousLoads()
assert antimony.loadAntimonyString((folder/'model.ant').read_text())>0
runners=[roadrunner.RoadRunner(x) for x in (antimony.getSBMLString(None),str(folder/'model.xml'))]
out=[]
for season,on,off,n in [('winter',8,16,1.5),('spring',6,18,1),('summer',4,20,.75),('autumn',7,17,1.2)]:
    for branch in [0,1]:
        for initial in [.15,.30,.60]:
            traces=[]
            for r in runners:
                r.resetToOrigin()
                r['next_light_on']=on
                r['next_light_off']=off
                r['nseason']=n
                r['nuclear_loss']=branch
                r['Fcentral']=r['Fperiphery']=initial
                r.integrator.maximum_num_steps=1000000
                r.integrator.absolute_tolerance=1e-11
                r.integrator.relative_tolerance=1e-9
                times=np.r_[np.arange(0,2352,24),2352+np.arange(576)/12]
                a=np.array(r.simulate(times=times.tolist(),selections=['time','Fperiphery']))[-576:,1]
                assert np.isfinite(a).all()
                traces.append(a)
            np.testing.assert_allclose(*traces,rtol=1e-6,atol=1e-8)
            x=traces[0][-288:]
            out.append(dict(season=season,nuclear_loss=branch,start=initial,peak_hour=float(x.argmax()/12),
                            daily_range=float(np.ptp(x)),day_gap=float(max(abs(x-traces[0][:288]))),
                            format_gap=float(max(abs(traces[0]-traces[1])))))
Path('seasonal.json').write_text(json.dumps(out,indent=2)+'\n')

"""Check the 23-state model under a six-hour advance and two shift schedules."""
import json,sys
from pathlib import Path
import numpy as np
import roadrunner,antimony,libsbml

here=Path(__file__).resolve().parent
result={}
for mode in ['advance','transient','weekly','day200']:
    antimony.clearPreviousLoads()
    assert antimony.loadAntimonyString((here/mode/'model.ant').read_text())>0
    stop=7200 if mode=='day200' else 2880
    xs=[]
    for xml in [antimony.getSBMLString(None),(here/mode/'model.xml').read_text()]:
        doc=libsbml.readSBMLFromString(xml)
        doc.checkConsistency()
        assert not any(doc.getError(i).getSeverity()>=2 for i in range(doc.getNumErrors()))
        rr=roadrunner.RoadRunner(xml)
        rr.integrator.absolute_tolerance=1e-12
        rr.integrator.relative_tolerance=1e-10
        names=rr.model.getFloatingSpeciesIds()
        assert len(names)==23
        xs.append(np.array(rr.simulate(0,stop,stop*4+1,selections=['time','light']+list(names))))
    a,b=xs
    np.testing.assert_allclose(a,b,atol=1e-7)
    t=a[:,0]
    shift=np.zeros_like(t)
    if mode=='advance':shift[t>=2400]=6
    if mode=='day200':shift[t>=4800]=6
    if mode=='transient':shift[(t>=2400)&(t<2592)]=12
    if mode=='weekly':shift[(t>=1800)&((t-1800)%168<48)]=12
    np.testing.assert_allclose(a[:,1],.04*((t+shift)%24<12))
    daily=a[:-1,2+list(names).index('CORT')].reshape(-1,96)
    rec=dict(max_format_gap=float(np.max(abs(a-b))),peak_hours=(daily[-21:].argmax(1)/4).tolist())
    if len(sys.argv)>1:
        ref=np.load(Path(sys.argv[1])/(mode+'.npz'))
        np.testing.assert_allclose(t,ref['time'])
        rec['max_scaled_gap']=float(np.max(abs(a[:,2:]-ref['states'])/(1+abs(ref['states']))))
    result[mode]=rec
print(json.dumps(result,indent=2))

"""Run archived treatment equations for provided baseline triples. Only summaries are written."""
import antimony,roadrunner,json,sys
from pathlib import Path
import numpy as np
folder=Path(__file__).resolve().parent

def run(rr,x,clock):
    rr.resetToOrigin()
    rr['Kp1'],rr['Kp2'],rr['kp3']=x
    rr['dose_clock']=clock
    rr.integrator.maximum_num_steps=500000
    rr.integrator.relative_tolerance=1e-8
    rr.integrator.absolute_tolerance=1e-10
    t=np.r_[np.arange(0,2328,24),2328+np.arange(240)/10,np.arange(2352,4776,24),4776+np.arange(240)/10]
    y=np.array(rr.simulate(times=t.tolist(),selections=['time','CORT','GC','remaining']))
    assert np.isfinite(y).all() and y[-1,3]==0
    return y[(y[:,0]>=2328)&(y[:,0]<2352),1],y[-240:,1:3]

out={}
for route in ['iv','fast','slow']:
    antimony.clearPreviousLoads()
    assert antimony.loadAntimonyString((folder/route/'model.ant').read_text())>0
    rr=roadrunner.RoadRunner(antimony.getSBMLString(None))
    xml=roadrunner.RoadRunner((folder/route/'model.xml').read_text())
    for clock in (8,20):
        for a,b in zip(run(rr,[1.5,5,.375],clock),run(xml,[1.5,5,.375],clock)):
            np.testing.assert_allclose(a,b,atol=1e-8,rtol=1e-8)
    print(route,'both formats passed',flush=True)
    if len(sys.argv)==1:continue
    for sex in ['male','female']:
        data=np.load(Path(sys.argv[1])/(sex+'.npz'))
        vals={}
        for hour in [8,20]:
            baseline,treated=map(np.stack,zip(*(run(rr,x,hour) for x in data['theta'])))
            rmse=np.sqrt(np.mean((baseline-data['cort'])**2,axis=1))
            print(route,sex,hour,rmse.max(),flush=True)
            assert rmse.max()<.0004
            vals[str(hour)]=treated[:,:,0].mean(0).round(6).tolist()
        vals['baseline']=baseline.mean(0).round(6).tolist()
        vals['max_baseline_rmse']=float(max(rmse))
        out[route+'_'+sex]=vals
if out:Path('population.json').write_text(json.dumps(out)+'\n')

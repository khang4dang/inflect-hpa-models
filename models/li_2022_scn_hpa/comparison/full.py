"""Check 49 hours of the full fixed Li network with external light edges."""
from pathlib import Path
import json, sys
import numpy as np
from scipy.integrate import solve_ivp

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parents[2]/'reference/li2022'))
from reference import load_inputs, simulate

sys.path.insert(0,str(here.parents[2]/'scripts'))
from fixed_network import prepare

if __name__=='__main__':
    rhs=prepare(here.parent/'model.xml',6407)
    grid,reference=simulate(load_inputs())
    initial=np.ones(6407)
    out=np.empty_like(reference)
    for start,stop in [(0,12),(12,24),(24,36),(36,48),(48,49)]:
        keep=(grid>=start)&(grid<=stop)
        sol=solve_ivp(lambda t,y:rhs(y,float(start%24==0)),(start,stop),initial,
                      method='DOP853',rtol=1e-10,atol=1e-12,max_step=.1,t_eval=grid[keep])
        assert sol.success
        out[keep]=sol.y.T
        initial=sol.y[:,-1]
    scaled=abs(out-reference)/(1+abs(reference))
    assert scaled.max()<1e-7
    print(json.dumps(dict(states=out.shape[1],samples=len(grid),hours=49,
                          max_scaled_error=float(scaled.max()),
                          max_absolute_error=float(abs(out-reference).max())),indent=2))

"""Li 2023 precursor, full 13,411-state model. Fixed LD 12:12 for 61 h."""
import sys,json
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp

model=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(model.parents[1]/'scripts'))
import check_network_balances as eq
from fixed_network import prepare

# Use the independent derivative check with the drive at each light edge.
eq.scn_graph=lru_cache(None)(eq.scn_graph)
points=eq.sobol_points()
def independent(y,light):
    # The two folders select the normal cycle or constant darkness.
    path=eq.LI23/'model.xml'
    env=dict(light=1.,light_intensity=1.,period=24,photoperiod=12,next_switch=12,is_day=1,hour_scale=1)
    rates=eq.precursor_rates(path,env,y,points)
    if not light:
        rates[:1600:8]-=.25*.04/2.04
    return rates

def trajectory(rhs):
    state=np.ones(13411)
    z=[state]
    for a,b in [(0,12),(12,24),(24,36),(36,48),(48,60),(60,61)]:
        result=solve_ivp(lambda t,y:rhs(y,float(a%24==0)),(a,b),state,method='DOP853',
                         rtol=1e-9,atol=1e-11,t_eval=np.arange(a+.25,b+.01,.25),max_step=.1)
        assert result.success
        state=result.y[:,-1]
        z.extend(result.y.T)
    return np.array(z)

if __name__=='__main__':
    a=trajectory(prepare(model/'model.xml',13411))
    b=trajectory(independent)
    delta=abs(a-b)
    assert np.isfinite(a).all() and np.min(a)>=-1e-9
    assert (delta/(1+abs(b))).max()<1e-6
    print(json.dumps(dict(hours=61,states=13411,samples=len(a),
                          max_scaled_gap=float((delta/(1+abs(b))).max()),
                          max_absolute_gap=float(delta.max())),indent=2))

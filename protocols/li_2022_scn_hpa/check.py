"""Compare both dark networks with the independent Li 2022 equations."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.integrate import solve_ivp

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0,str(ROOT/'reference/li2022'))
from reference import load_inputs, rhs
sys.path.insert(0,str(ROOT/'scripts'))
from fixed_network import prepare


def check(label, size, count):
    source = HERE/label/'model.xml'
    xml = source.read_text()
    for name in ('light','light_intensity'):
        assert f'parameter id="{name}" value="0"' in xml
    rates = prepare(source,count)
    inputs = load_inputs(size)
    times = np.arange(197)*.25
    def integrate(f):
        result = solve_ivp(f,(0,49),np.ones(count),method='DOP853',
                           t_eval=times,rtol=1e-10,atol=1e-12,max_step=.1)
        assert result.success and np.isfinite(result.y).all() and result.y.min()>=0
        return result.y
    computed = integrate(lambda t,y:rates(y,0.))
    reference = integrate(lambda t,y:rhs(inputs,y,0.))
    difference = abs(computed-reference)
    gap = float(np.max(difference/(1+abs(reference))))
    assert gap < 1e-7
    return dict(states=count, hours=49, samples=len(times), max_scaled_error=gap,
                max_absolute_error=float(difference.max()))


if __name__ == '__main__':
    print(json.dumps({'darkness':check('darkness','full',6407),
                      'small_darkness':check('small_darkness','small',71)},indent=2))

"""Check the Li 2023 exponent-9 protocol from the repository root.

Run with --small-only to limit the test to the three peripheral clocks.
The 61-hour trajectory uses external 12 h light edges in both DOP853 runs.
RoadRunner additionally exercises the reduced pair's own recurring event.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
import sys
import json
import hashlib
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import csr_matrix

sys.path.insert(0,str(Path.cwd()/'scripts'))
import check_network_balances as eq
from fixed_network import prepare
from generate import HERE, SOURCES, transformed

GRID = np.arange(0,61.01,.25)
POINTS = eq.sobol_points()


def neighbors(matrix, offset):
    return csr_matrix(matrix/(offset+matrix.sum(axis=1))[:,None])


def direct_equations(n, count, exponent):
    """Rebuild the precursor, with peripheral inhibition explicitly varied."""
    core_mask, shell_mask, cross_mask = eq.scn_graph(n,.01*(16/12)**4)
    core_graph = neighbors(core_mask,0)
    shell_graph = neighbors(shell_mask,1)
    cross_graph = neighbors(cross_mask,1)
    k = SimpleNamespace(q=2,r=3)
    for i,(name,base) in enumerate(eq.CLOCK.items()):
        setattr(k,name,base*(.955+.06*POINTS[:count,i]))

    def rhs(y,light):
        core = y[:8*n].reshape(n,8)
        shell = y[8*n:32*n].reshape(3*n,8)
        hpa = y[32*n:32*n+7]
        hormone, receptor, bound, nuclear = y[32*n+7:32*n+11]
        clocks = y[32*n+11:].reshape(count,7)
        vip, avp = core[:,7], shell[:,7]
        transport = [
            (hpa[2]-hormone)/.25,
            1.18*(1+15*hormone/(30+hormone))*(1.81-receptor)/(.74+1.81-receptor)
            -1.52*receptor/(1.05+receptor)-.00329*hormone*receptor+nuclear,
            hormone*receptor-bound, bound-nuclear]
        pn, cb = clocks[:,2], clocks[:,6]
        source = k.v1b*(cb+.01)*(1+1.8*nuclear)/(k.k1b*(1+(pn/.56)**exponent)+cb+.01)
        return np.concatenate((
            eq.scn_rates(core,POINTS,'core',.25*light/(50+light), core_graph@vip),
            eq.scn_rates(shell,POINTS,'shell',(cross_graph@vip)/150, shell_graph@avp),
            eq.central_hpa(hpa,avp.mean()), transport,
            eq.clock_rates(clocks,k,source,k.k4b).ravel()))
    return rhs


def integrate(rhs,size,rtol):
    state = np.ones(size)
    output = [state]
    for a,b in [(0,12),(12,24),(24,36),(36,48),(48,60),(60,61)]:
        light = float(a%24==0)
        result = solve_ivp(lambda t,y:rhs(y,light),(a,b),state,method='DOP853',
                           rtol=rtol,atol=.01*rtol,max_step=.1,
                           t_eval=GRID[(GRID>a)&(GRID<=b)])
        assert result.success
        state = result.y[:,-1]
        output.extend(result.y.T)
    out = np.asarray(output)
    assert np.isfinite(out).all() and out.min()>=-1e-9
    return out


def scaled_gap(a,b):
    return float(np.max(abs(a-b)/(1+abs(b))))


def reduced_pair(directory,reference):
    import antimony
    import roadrunner
    import libsbml
    antimony.clearPreviousLoads()
    if antimony.loadAntimonyFile(str(directory/'model.ant'))<1:
        raise RuntimeError(antimony.getLastError())
    outputs = []
    for xml in [(directory/'model.xml').read_text(),antimony.getSBMLString(None)]:
        doc = libsbml.readSBMLFromString(xml)
        doc.checkConsistency()
        assert all(doc.getError(i).getSeverity()<2 for i in range(doc.getNumErrors()))
        rr = roadrunner.RoadRunner(xml)
        rr.integrator.absolute_tolerance = 1e-12
        rr.integrator.relative_tolerance = 1e-10
        names = list(rr.model.getFloatingSpeciesIds())
        assert len(names)==96
        a = np.array(rr.simulate(0,61,len(GRID),selections=['time','light']+names))
        np.testing.assert_allclose(a[:,0],GRID)
        np.testing.assert_allclose(a[:,1],(GRID%24<12).astype(float))
        outputs.append(a[:,2:])
    gap = scaled_gap(outputs[0],reference)
    fmt = float(np.max(abs(outputs[0]-outputs[1])))
    assert gap<1e-6 and fmt<1e-7
    return dict(cvode_max_scaled_gap=gap,max_format_gap=fmt)


def verify(name):
    directory = HERE/name
    origin,count = SOURCES[name]
    n = 200 if count==1000 else 2
    size = 32*n+11+count*7
    files = {}
    for ext in ('ant','xml'):
        path = directory/f'model.{ext}'
        source = (origin/path.name).read_bytes()
        variant = path.read_bytes()
        assert transformed(name,ext).encode()==variant
        a = np.frombuffer(source, dtype=np.uint8)
        b = np.frombuffer(variant, dtype=np.uint8)
        delta = a!=b
        assert delta.sum()==count and (a[delta]==ord('8')).all() and (b[delta]==ord('9')).all()
        files[ext] = dict(changed_digits=count,sha256=hashlib.sha256(variant).hexdigest())
    emitted = integrate(prepare(directory/'model.xml',size),size,1e-9)
    reference = integrate(direct_equations(n,count,9),size,1e-10)
    precursor = integrate(direct_equations(n,count,8),size,1e-10)
    gap = scaled_gap(emitted,reference)
    assert gap<1e-6
    start = 32*n+11
    # This is a finite-window sensitivity comparison, not a steady-state fit.
    upstream = float(abs(precursor[:,:start]-reference[:,:start]).max())
    ensemble = abs(precursor[:,start::7].mean(axis=1)-reference[:,start::7].mean(axis=1))
    assert upstream<1e-6 and ensemble.max()>1e-6
    result = dict(files=files,states=size,samples=len(GRID),comparisons=emitted.size,
                  max_scaled_gap=gap,max_absolute_gap=float(abs(emitted-reference).max()),
                  exponent8_vs_9_upstream_max_abs_gap=upstream,
                  exponent8_vs_9_max_abs_ensemble_mRNA_gap=float(ensemble.max()),
                  time_h_at_max_ensemble_gap=float(GRID[ensemble.argmax()]))
    if n==2:
        result.update(reduced_pair(directory,reference))
    return result


if __name__=='__main__':
    report = dict(hours=61,interval_h=.25,method='DOP853',sbml_rtol=1e-9,
                  direct_rtol=1e-10,scaled_tolerance=1e-6)
    for name in ('small_hill9','hill9'):
        if name=='hill9' and '--small-only' in sys.argv:
            continue
        report[name] = verify(name)
    print(json.dumps(report,indent=2))

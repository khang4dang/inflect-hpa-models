"""Test whether the unit-baseline convention of the indirect model explains Figure 7.

Run with python baseline.py --output <file.json>. No parameter is fitted to a curve.
"""
from argparse import ArgumentParser
from pathlib import Path
import json

import antimony
import numpy as np
import roadrunner
from replay import MODEL, STATES, REST, CASES, reference_rhs, solve


# Calculate all four basal losses algebraically, holding production and gains fixed.
LOSS = {"K_out_mRNA_R": .09*(1+1.74), "K_out_P": .03*(1+9.05),
        "K_out_A": .09*(1+.01)*(1+5.3), "K_out_E": .08*(1+2.21)}
ORIGINAL = [.25, .33, .59, .28]
INDEX = [STATES.index(x) for x in ("mRNA_R", "P", "A", "E")]


def evaluate():
    antimony.clearPreviousLoads()
    if antimony.loadAntimonyString((MODEL/'model.ant').read_text()) < 1:
        raise RuntimeError(antimony.getLastError())
    models = [roadrunner.RoadRunner(s) for s in (antimony.getSBMLString(None), str(MODEL/'model.xml'))]
    t = np.linspace(0, 24, 481)
    results = {}
    for name in ("rest", "baseline", "high_control"):
        case = CASES[name]
        y0 = REST.copy()
        y0[0] = case.lps
        y0[[1, *INDEX]] = 1
        def balance(time, y):
            dy = np.array(reference_rhs(time, y, case, 0, 1))
            dy[INDEX] += (np.array(ORIGINAL)-list(LOSS.values()))*y[INDEX]
            return dy
        reference = solve(balance, (0,24), y0).sol(t).T
        traces = []
        for rr in models:
            rr.resetToOrigin()
            rr.integrator.relative_tolerance = 1e-10
            rr.integrator.absolute_tolerance = 1e-12
            for k, v in LOSS.items():
                rr[k] = v
            for key, v in zip(STATES, y0, strict=True):
                rr[key] = v
            traces.append(np.array(rr.simulate(0,24,len(t),selections=STATES)))
        e = float(np.max(np.abs(np.array(traces)-reference)/(1+abs(reference))))
        np.testing.assert_allclose(traces[0], traces[1], rtol=0, atol=1e-8)
        if not np.isfinite(e) or e > 1e-6:
            raise ArithmeticError(e)
        if name == "rest":
            np.testing.assert_allclose(reference,np.broadcast_to(y0, reference.shape),rtol=0,atol=1e-8)
        p = traces[1][:, STATES.index('P')]
        results[name] = dict(P_peak=float(p.max()),P_24h=float(p[-1]),max_scaled_error=e)
    return dict(derived_losses=LOSS, simulations=results)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(evaluate(),indent=2,allow_nan=False)+'\n')

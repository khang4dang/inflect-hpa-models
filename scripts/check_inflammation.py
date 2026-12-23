"""Compare every state in the six inflammation exports against SciPy DOP853.

Coefficients for the default and named contrast are transcribed directly.
For other study schedules see the individual comparison/replay.py scripts.
"""
from hashlib import sha256
import json
from pathlib import Path

import antimony
import numpy as np
import roadrunner
from scipy.integrate import solve_ivp

from inflammation import CONTRASTS, INDIRECT, STEROID, TLR4, OUTPUTS, ROOT, contrast_source

T = np.linspace(0, 24, 481)
RTOL, ATOL = 1e-10, 1e-12
LIMIT = 1e-6


def indirect(y, alternate):
    # Foteinou, Math Biosci 2009. Turnover maintains unit baselines.
    l, m, r, b, z, p, a, e = y
    return [
        l*(4.5*(1-l) - (3.395 if alternate else 6.79)),
        .2114*(1+13.467*z-m),
        .02*(m-r) + .04*b - 3*l*r, 3*l*r - 2.04*b,
        2*b/a - .33*z + 3*z**5/(1+z**5),
        .0927*((1+15.717*z)*(1+25.191*e)/a - 26.191*p),
        .2557*((1+.0222*p)*(1+2.2906*e) - 1.0222*3.2906*a),
        .0503*((1+3.6441*p)/a - 4.6441*e),
    ]


def steroid(y, alternate):
    # Foteinou, PLOS ONE 2009. Drug input is off in Figures 2 and 3.
    l, r, b, m, i, n, u, j, p, a, e, rm, gr, dr, dn = y
    return [
        l*(4.5*(1-l) - (3.395 if alternate else 6.79)),
        .02*(m-r)+.04*b-3*l*r, 3*l*r-5.04*b, .09*(1+1.74*p)-.25*m,
        5*b/(1+j) + p*i*i/(1+i*i) - 2.24*i,
        16.29*i*(1-n)/(1+j) - 1.18*n*j,
        .46*((1+13.27*n)*(1+dn)-u), 1.4*(u-1) - .87*(1+i)*(1-n)*j,
        .03*(1+29.74*n)*(1+9.05*e)/a - .33*p,
        .09*(1+.01*p)*(1+5.3*e) - .59*a, .08*(1+2.21*p)/a - .28*e,
        2.90*(26.2/(26.2+dn)-rm/25.8),
        .0572*(540.7*rm/25.8-gr) + .49*.57*dn, -.63*dr, .63*dr-.57*dn,
    ]


def yang(y, alternate):
    # Yang, Math Biosci 2011. Only the Eq. 3 input changes in the contrast.
    l, r, b, m, i, n, u, j, p, a, e, f, rm, gr, dr, dn, ep, re, er, c, ir, mm, im, pi, akt = y
    binding = .00329*(f-1)*gr
    adrenergic = 3.005*(1+.845*ep)*re
    return [
        l*(4.5*(1-l)-6.79),
        .02*(m-r)+.04*b-3*l*r, 3*l*r-5.04*b, .09*(1+1.74*p)-.25*m,
        5*(i if alternate else ir)/(1+j)+p*i*i/(1+i*i)-2.24*i,
        16.29*i*(1-n)/(1+j)-1.18*n*j,
        .46*(1+13.27*n)-.4634*u, 1.4*(u*(1+.403*akt)-1)-.87*(1+i)*(1-n)*j,
        .03*(1+29.75*n)*(1+9.05*e)/a-.33*p,
        .461*(1+.145*c)*(1+.534*e)*(1+.401*dn/1.7400938771705472)-.809*a,
        .08*(1+2.216*p)/a-.28*e, .842*(1+.256*p)-1.058*f,
        2.9*(26.2/(26.2+dn)-rm/25.8),
        1.1987612403100776*rm-.0572*gr-binding+.49*.57*dn,
        binding-.63*dr, .63*dr-.57*dn,
        5.921*(1+.231*p)-7.286*ep, 11.011-5.465*re-adrenergic,
        adrenergic-5.546*(1+er), ((1+er)**5.509-c)/.053,
        5*b/(1+im)-3.1568*ir, .901*(1+27.9706*akt)/(1+.2709*p)-.7089*mm,
        1.1571*(mm-1)-.0499*im, 16.822*b-.6506*pi, (pi-akt)/.6475,
    ]


def gap(candidate, ref):
    if not np.isfinite(candidate).all() or not np.isfinite(ref).all():
        raise ValueError("Nonfinite state or rate")
    return float(np.max(abs(candidate-ref)/(1+abs(ref))))


def verify(key, alternate):
    name = CONTRASTS[key][0]
    path = ROOT/'protocols'/key/name if alternate else ROOT/'models'/key
    ids = OUTPUTS[key]
    source = (path/'model.ant').read_text()
    if alternate and source != contrast_source(key):
        raise ValueError(f"Protocol has unexpected changes in {path}")
    antimony.clearPreviousLoads()
    if antimony.loadAntimonyString(source) < 1:
        raise RuntimeError(antimony.getLastError())
    models = [roadrunner.RoadRunner(x) for x in
              [antimony.getSBMLString(None), str(path/'model.xml')]]
    rhs = {INDIRECT:indirect, STEROID:steroid, TLR4:yang}[key]
    init = np.array([models[1][n] for n in ids])
    oracle = solve_ivp(lambda _, y: rhs(y, alternate), (0,24), init, t_eval=T,
                       rtol=RTOL, atol=ATOL, method="DOP853")
    if not oracle.success or oracle.y.shape != (len(ids),len(T)):
        raise ValueError(oracle.message)
    rng = np.random.default_rng(20261222)
    points = [init, *rng.uniform(.05, .95, (3, len(ids)))]
    traces = []
    errors = []
    for model in models:
        assert set(model.model.getFloatingSpeciesIds()) == set(ids)
        for y in points:
            for symbol, value in zip(ids, y, strict=True):
                model[symbol] = value
            rates = np.array([model[symbol+"'"] for symbol in ids])
            errors.append(gap(rates, np.asarray(rhs(y, alternate))))
        model.resetToOrigin()
        model.integrator.relative_tolerance = RTOL
        model.integrator.absolute_tolerance = ATOL
        model.integrator.maximum_num_steps = 1000000
        traces.append(np.array(model.simulate(0,24,len(T),selections=ids)))
    rates = max(errors)
    formats = gap(traces[0], traces[1])
    reference = max(gap(trace, oracle.y.T) for trace in traces)
    if rates > 1e-10 or formats > 1e-7 or reference > LIMIT:
        raise ValueError((key, rates, formats, reference))
    # The autonomous signal has a closed form for a unit initial value.
    alpha = 4.5 - (3.395 if alternate and key != TLR4 else 6.79)
    exact = alpha / (4.5 + (alpha-4.5)*np.exp(-alpha*T))
    np.testing.assert_allclose(traces[1][:,0], exact, rtol=0, atol=1e-7)
    if key == TLR4 and alternate:
        np.testing.assert_allclose(traces[1][:,[ids.index(x) for x in ('IKK','NFkBn')]],0,atol=1e-12)
    if key == INDIRECT:
        np.testing.assert_allclose(rhs([0,1,1,0,0,1,1,1], alternate),0,atol=1e-12)
    p = traces[1][:,ids.index("P")]
    return dict(path=path.relative_to(ROOT).as_posix(), states=len(ids),
                sha256={f:sha256((path/f).read_bytes()).hexdigest() for f in ('model.ant','model.xml')},
                samples=len(T), probes=len(points), max_scaled_rate_error=rates,
                max_scaled_format_error=formats, max_scaled_reference_error=reference,
                peak_P=float(p.max()), peak_P_hour=float(T[p.argmax()]), P_at_24h=float(p[-1]),
                status="pass")


def main():
    rows = [verify(key, alternate) for key in CONTRASTS for alternate in (False,True)]
    report = dict(status="pass", cases=rows, hours=24, rate_tolerance=1e-10,
                  format_tolerance=1e-7, reference_tolerance=LIMIT,
                  solvers=["RoadRunner CVODE", "SciPy DOP853"], rtol=RTOL, atol=ATOL,
                  script_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    (ROOT/"docs/inflammation_checks.json").write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
    for r in rows:
        print(r["path"], r["max_scaled_rate_error"], r["max_scaled_reference_error"], r["peak_P"], r["P_at_24h"])


if __name__ == "__main__":
    main()

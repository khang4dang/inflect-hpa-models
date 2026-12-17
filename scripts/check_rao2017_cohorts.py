#!/usr/bin/env python3
"""Check Rao 2017 S1/S2 female cohorts against supplied independent replay data.

Pass --s1 FILE and --s2 FILE. Each file is a NumPy NPZ without object arrays.
N is 836 for S1 and 1530 for S2, ordered as in the female Figure 12 panels.
All individual arrays must share that order. Arrays and columns are:

  theta      (N,3)    Kp1, Kp2, kp3
  initial    (N,7)    seven core states at 4776 h, in CORE order
  untreated  (N,97)   independent CORT every 15 min at 4800..4824 h
  states     (N,25,7) independent hourly core states in the same window
  cosinor    (N,3)    mean, half-range, peak hour for the first daily harmonic
  delta_auc  (N,)     independent four-hour CORT area difference after stress
                      at 4812 h, subtracting the matched untreated control
  band       (M,3)    digitized clock hours, band centers and half-widths
                      of the simulated female CORT curve in S1 or S2
  noon       (2,)     Figure 11 female noon mean and error-bar half-width

Inputs are supplied separately. Output is aggregate JSON on stdout.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path

import antimony
import numpy as np
import roadrunner
from scipy.integrate import simpson, solve_ivp

MODEL = Path(__file__).resolve().parents[1] / "models" / "rao_2017_hpa_variability"
CORE = "CRH ACTH CORT GRmRNA GR DR DRN".split()
STATES = CORE + "light1 light2 light3 light4 dark1 dark2 dark3 dark4 light_effect stressor".split()
TOL, RTOL, ATOL = 1e-6, 1e-10, 1e-12
# Hour 4776 is midnight. Continue for two days with a noon event on day two.
WINDOW = np.linspace(36, 40, 513)
GRID = np.r_[np.arange(0, 36, .25), WINDOW, np.arange(40.25, 48.25, .25)]
DAY = np.searchsorted(GRID, np.arange(24, 48.25, .25))
PULSE = np.searchsorted(GRID, WINDOW)


def read_cohort(path, n):
    shapes = dict(theta=(n, 3), initial=(n, 7), untreated=(n, 97), states=(n, 25, 7),
                  cosinor=(n, 3), delta_auc=(n,), noon=(2,))
    with np.load(path, allow_pickle=False) as raw:
        d = {k: np.asarray(raw[k], dtype=float) for k in [*shapes, "band"]}
    for k, shape in shapes.items():
        if d[k].shape != shape:
            raise ValueError(f"Expected {k} with shape {shape}")
    band = d["band"]
    if (band.ndim != 2 or band.shape[1] != 3 or len(band) < 3
            or np.any(np.diff(band[:, 0]) <= 0) or np.any(band[:, 2] < 0)):
        raise ValueError("Provide ordered time, center, and half-width columns")
    if any(not np.isfinite(x).all() for x in d.values()):
        raise ValueError("Non-finite input")
    np.testing.assert_allclose(d["states"][:, :, 2], d["untreated"][:, ::4], atol=1e-9, rtol=0)
    return d


def midnight():
    """Compute the periodic light state independently, splitting at each light switch."""
    y = np.array([0., 0., 0., 0., 0., 1., 1., 1., 1., 0.])
    for _ in range(6):
        last = y.copy()
        for on, hours in ((0., 7), (1., 14), (0., 3)):
            def rhs(t, x):
                light, dark = x[:4], x[4:8]
                return np.r_[.92*(on-light[0]), -.92*np.diff(light),
                             .92*(1-on-dark[0]), -.92*np.diff(dark),
                             light[3]**2/(.01+light[3]**2)-.92*x[8]*(1+25*dark[3]**2), 0.]
            v = solve_ivp(rhs, (0, hours), y, rtol=2e-12, atol=1e-14, method="DOP853")
            if not v.success:
                raise RuntimeError(v.message)
            y = v.y[:, -1]
    np.testing.assert_allclose(y, last, atol=1e-10, rtol=0)
    return y


def compare(a, b, scaled=False, tol=TOL):
    gap = np.abs(a-b)
    if scaled:
        gap = gap / (1+np.abs(b))
    maximum = float(gap.max())
    if not np.isfinite(maximum) or maximum > tol:
        raise ValueError(f"Error {maximum} exceeds {tol}")
    return maximum


def design(t):
    phase = np.pi*t/12
    return np.vstack([np.ones(len(t)), np.cos(phase), np.sin(phase)])


def run(runner, d, factor, forcing):
    ids = list(runner.model.getFloatingSpeciesIds())
    if set(ids) != set(STATES):
        raise ValueError("Expected the 17 Rao 2017 reaction species")
    order = [STATES.index(s) for s in ids]
    runner.integrator.relative_tolerance = RTOL
    runner.integrator.absolute_tolerance = ATOL
    runner.integrator.maximum_num_steps = 100000
    n = len(d["theta"])
    cort, states = np.empty((n, 97)), np.empty((n, 25, 7))
    response = np.empty((n, len(WINDOW)))
    prior_error = decay_error = gain_error = 0.
    selections = ["time", *CORE, "stressor", "CRH_production", "CRH_stress_production"]
    times = GRID.tolist()
    for i, theta in enumerate(d["theta"]):
        x = np.r_[d["initial"][i], forcing]
        pair = []
        for pulse in (False, True):
            runner.resetToOrigin()
            runner["chronic_factor"] = factor
            runner["Kp1"], runner["Kp2"], runner["kp3"] = theta
            if pulse:
                runner["stress_time1"] = 36
            runner.model.setFloatingSpeciesConcentrations(x[order])
            trace = np.array(runner.simulate(times=times, selections=selections))
            compare(trace[:, 0], GRID, tol=1e-9)
            compare(trace[0, 1:8], x[:7], tol=1e-10)
            if not np.isfinite(trace).all() or trace[:, 1:].min() < -1e-8:
                raise ValueError("Invalid trajectory")
            pair.append(trace)
        control, treated = pair
        prior_error = max(prior_error, compare(treated[:PULSE[0]], control[:PULSE[0]]))
        decay_error = max(decay_error, compare(treated[PULSE, 8], np.exp(-6.79*(WINDOW-36))))
        gain = treated[PULSE[0], 9:].sum() / control[PULSE[0], 9:].sum()
        gain_error = max(gain_error, compare(gain, 41.))
        cort[i] = control[DAY, 3]
        states[i] = control[DAY[::4], 1:8]
        response[i] = treated[PULSE, 3] - control[PULSE, 3]

    area = simpson(response, x=WINDOW, axis=1)
    coeff = np.linalg.lstsq(design(np.arange(96)*.25).T, cort[:, :-1].T, rcond=None)[0].T
    mesor, cosine, sine = coeff.T
    features = np.column_stack([mesor, np.hypot(cosine, sine), np.arctan2(sine, cosine)*12/np.pi % 24])
    hour, center, width = d["band"].T
    curves = coeff @ design(hour)
    errors = dict(pre_event_max_abs=prior_error, stress_exp_max_abs=decay_error,
                  crh_fold_change_max_abs=gain_error,
                  cort_max_scaled=compare(cort, d["untreated"], scaled=True),
                  core_states_max_scaled=compare(states, d["states"], scaled=True),
                  features_max_abs=compare(features, d["cosinor"]),
                  noon_delta_auc_max_abs=compare(area, d["delta_auc"]))
    outputs = dict(cort=cort, core=states, features=features, area=area, response=response)
    metrics = dict(digitized_columns=len(hour),
                   mean_curve_rmse=float(np.sqrt(np.mean((curves.mean(0)-center)**2))),
                   spread_curve_rmse=float(np.sqrt(np.mean((curves.std(0, ddof=1)-width)**2))),
                   noon_delta_auc_mean=float(area.mean()), noon_delta_auc_sd=float(area.std(ddof=1)),
                   published_noon_mean=float(d["noon"][0]), published_noon_bar=float(d["noon"][1]))
    return errors, metrics, outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--s1", type=Path, required=True)
    parser.add_argument("--s2", type=Path, required=True)
    parser.add_argument("--model", type=Path, default=MODEL, help="Directory with model.ant and model.xml")
    args = parser.parse_args()
    source = {name: (args.model/name).read_bytes() for name in ("model.ant", "model.xml")}
    antimony.clearPreviousLoads()
    if antimony.loadAntimonyString(source["model.ant"].decode()) < 0:
        raise ValueError(antimony.getLastError())
    engines = {
        "antimony": roadrunner.RoadRunner(antimony.getSBMLString(antimony.getMainModuleName())),
        "sbml": roadrunner.RoadRunner(source["model.xml"].decode()),
    }
    forcing = midnight()
    groups = []
    for panel, path, factor, n in [("S1", args.s1, 1.5, 836), ("S2", args.s2, 2., 1530)]:
        d = read_cohort(path, n)
        err_a, metrics, ant = run(engines["antimony"], d, factor, forcing)
        err_b, metrics_b, sbml = run(engines["sbml"], d, factor, forcing)
        gap = {key: compare(ant[key], sbml[key], tol=1e-10) for key in ant}
        compare(np.array(list(metrics.values())), np.array(list(metrics_b.values())), tol=1e-10)
        groups.append(dict(figure=panel, chronic_factor=factor, individuals=n,
                           antimony=err_a, sbml=err_b, format_max_abs=gap, comparison=metrics))
    print(json.dumps(dict(
        status="pass", sha256={name: sha256(content).hexdigest() for name, content in source.items()},
        cohort="Figure 12 stressed female individuals",
        protocol="Continue 48 h from supplied core states at 4776 h with periodic midnight light. "
                 "Use 96 quarter-hour samples for a daily cosine fit, pulse stress +1 at 4812 h "
                 "and integrate CORT differences from matched controls over four hours by Simpson's rule.",
        reference="Independent RK4 replay. Scale CORT and core-state errors by 1 + |reference|.",
        simulation="CVODE", rtol=RTOL, atol=ATOL, reference_tolerance=TOL, format_tolerance=1e-10,
        groups=groups), indent=2, allow_nan=False))


if __name__ == "__main__":
    main()

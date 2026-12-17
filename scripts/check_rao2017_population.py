#!/usr/bin/env python3
"""Compare both Rao 2017 formats across the Figure 10 parameter surfaces.

--series DIR contains male_1.npz, male_15.npz, male_2.npz and the corresponding
female files. For each of N points provide theta (N,3) in Kp1,Kp2,kp3 order,
init (N,7) at hour 4776, cort (N,97) sampled every 15 minutes from 4800 through
4824 h and states (N,25,7) sampled hourly over the same day. The seven columns
are CRH, ACTH, CORT, GRmRNA, GR, DR, DRN. All reference trajectories are from
a separate RK4 replay. Supply --figure7 CSV with sex and cort_auc columns in
the corresponding order for each sex at baseline. Only aggregates are printed.
"""
import argparse
import csv
from hashlib import sha256
import json
from multiprocessing import get_context
from pathlib import Path

import antimony
import numpy as np
import roadrunner
from check_rao2017_cohorts import ATOL, CORE, MODEL, RTOL, STATES, TOL, compare, midnight

GROUPS = [("male", 1, 15803), ("male", 1.5, 3598), ("male", 2, 1029),
          ("female", 1, 4440), ("female", 1.5, 3956), ("female", 2, 8546)]


def replay(runner, theta, initial, factor):
    order = [STATES.index(s) for s in runner.model.getFloatingSpeciesIds()]
    if sorted(order) != list(range(len(STATES))):
        raise ValueError("Unexpected set of reaction species")
    runner.integrator.relative_tolerance = RTOL
    runner.integrator.absolute_tolerance = ATOL
    runner.integrator.maximum_num_steps = 100000
    forcing = midnight()
    cort = np.empty((len(theta), 97))
    hourly = np.empty((len(theta), 25, 7))
    for i, row in enumerate(theta):
        runner.resetToOrigin()
        runner["chronic_factor"] = factor
        runner["Kp1"], runner["Kp2"], runner["kp3"] = row
        runner.model.setFloatingSpeciesConcentrations(np.r_[initial[i], forcing][order])
        trace = np.array(runner.simulate(0, 48, 193, selections=CORE))
        compare(trace[0], initial[i], tol=1e-10)
        if not np.isfinite(trace).all() or trace.min() < -1e-8:
            raise ValueError("Invalid HPA trajectory")
        cort[i] = trace[96:, 2]
        hourly[i] = trace[96::4]
    return cort, hourly


def check_group(job):
    args, sex, factor, n = job
    suffix = {1: "1", 1.5: "15", 2: "2"}[factor]
    with np.load(args.series / f"{sex}_{suffix}.npz", allow_pickle=False) as z:
        theta, initial, cort, states = (z[k] for k in ("theta", "init", "cort", "states"))
    for array, shape in [(theta, (n, 3)), (initial, (n, 7)), (cort, (n, 97)), (states, (n, 25, 7))]:
        if array.shape != shape or not np.isfinite(array).all():
            raise ValueError(f"Expected finite data of shape {shape}")
    compare(cort[:, ::4], states[:, :, 2], tol=1e-9)
    antimony.clearPreviousLoads()
    if antimony.loadAntimonyFile(str(args.model / "model.ant")) < 0:
        raise ValueError(antimony.getLastError())
    ant = roadrunner.RoadRunner(antimony.getSBMLString(antimony.getMainModuleName()))
    sbml = roadrunner.RoadRunner(str(args.model / "model.xml"))
    a, b = [replay(engine, theta, initial, factor) for engine in (ant, sbml)]
    result = dict(sex=sex, chronic_factor=factor, n=n,
                  format_max_abs=max(compare(x, y, tol=1e-10) for x, y in zip(a, b)),
                  daily_cort_max_scaled=max(compare(x[0], cort, scaled=True) for x in (a, b)),
                  hourly_states_max_scaled=max(compare(x[1], states, scaled=True) for x in (a, b)),
                  end_states_max_scaled=max(compare(x[1][:, -1], states[:, -1], scaled=True) for x in (a, b)))
    if factor == 1:
        with args.figure7.open(newline="") as src:
            target = np.array([float(r["cort_auc"])/24 for r in csv.DictReader(src) if r["sex"] == sex])
        if len(target) != n:
            raise ValueError(f"Expected {n} {sex} Figure 7 entries")
        result["figure7_daily_mean_max_abs"] = max(
            compare(x[0][:, :-1].mean(axis=1), target, tol=0.00074) for x in (a, b))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--series", required=True, type=Path)
    parser.add_argument("--figure7", required=True, type=Path)
    parser.add_argument("--model", type=Path, default=MODEL)
    parser.add_argument("--workers", type=int, default=1, choices=range(1, 7))
    args = parser.parse_args()
    hashes = {name: sha256((args.model / name).read_bytes()).hexdigest() for name in ("model.ant", "model.xml")}
    jobs = [(args, *group) for group in GROUPS]
    if args.workers == 1:
        results = list(map(check_group, jobs))
    else:
        with get_context("spawn").Pool(args.workers) as pool:
            results = pool.map(check_group, jobs)
    print(json.dumps(dict(
        status="pass", sha256=hashes, model_xml_sha256=hashes["model.xml"],
        protocol="RoadRunner CVODE from supplied hour-4776 HPA states with periodic light. "
                 "Compare 97 quarter-hour CORT values and 25 hourly HPA states over 4800–4824 h "
                 "against independent RK4. Report the larger error across Antimony and SBML.",
        relative_tolerance=RTOL, absolute_tolerance=ATOL, format_tolerance=1e-10,
        scaled_error="abs(test - reference) / (1 + abs(reference))", scaled_tolerance=TOL,
        figure7_comparison="Equal-weight mean of 96 quarter-hour CORT values over a half-open day "
                           "compared with each stored Figure 7 CORT area divided by 24.",
        groups=results), indent=2, ensure_ascii=False, allow_nan=False))


if __name__ == "__main__":
    main()

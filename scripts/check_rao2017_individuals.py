#!/usr/bin/env python3
"""Compare both Rao2017 exports to unperturbed individuals from the later dosing study.

Supply --male and --female NPZ files. In each, theta (50,3) contains Kp1, Kp2,
kp3 in the order of the selected baseline points in the April 2019 parameter
plot. cort (50,240) contains the corresponding CORT lines in plotting order,
excluding the first reference curve. hour (240,) contains the local times 0 to
23.9 h at six-minute intervals. Inputs are external. Only summaries are printed.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path

import antimony
import numpy as np
import roadrunner
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist

from check_rao2017_cohorts import ATOL, MODEL, RTOL

# The plotting script uses a three-day offset from hour 2400.
START = 2400 - 3*24
HOUR = np.arange(240)*0.1
TIMES = np.r_[np.arange(0., START, 24.), START + HOUR]
FORMAT_TOL = 1e-7
RMSE_TOL = 3e-4


def read(path):
    with np.load(path, allow_pickle=False) as data:
        theta, cort, hour = (np.asarray(data[k], dtype=float) for k in ("theta", "cort", "hour"))
    if theta.shape != (50, 3) or cort.shape != (50, 240) or hour.shape != HOUR.shape:
        raise ValueError("Expected 50 parameter triples and 50 curves of 240 samples")
    if not np.allclose(hour, HOUR, atol=1e-9, rtol=0):
        raise ValueError("Unexpected clock grid")
    if (not np.isfinite(theta).all() or np.any(theta <= 0) or len(np.unique(theta, axis=0)) != 50
            or not np.isfinite(cort).all() or np.any(cort < 0)):
        raise ValueError("Invalid baseline parameters or traces")
    return theta, cort


def simulate(rr, theta):
    rr.integrator.relative_tolerance = RTOL
    rr.integrator.absolute_tolerance = ATOL
    rr.integrator.maximum_num_steps = 100000
    curves = []
    for triple in theta:
        rr.resetToOrigin()
        rr["Kp1"], rr["Kp2"], rr["kp3"] = triple
        if rr["chronic_factor"] != 1 or any(rr[k] <= TIMES[-1] for k in
                ("ACTH_time1", "ACTH_time2", "stress_time1", "stress_time2")):
            raise ValueError("Expected the untreated baseline protocol")
        trace = np.array(rr.simulate(times=TIMES.tolist(), selections=["time", "CORT"]))
        np.testing.assert_allclose(trace[:, 0], TIMES, rtol=0, atol=1e-9)
        if not np.isfinite(trace).all() or np.min(trace[:, 1]) < 0:
            raise ValueError("Invalid CORT trajectory")
        curves.append(trace[-len(HOUR):, 1])
    return np.stack(curves)


def compare(simulated, target):
    # Score in original order. The assignment is only a diagnostic.
    error = simulated - target
    rmse = float(np.sqrt(np.mean(error**2)))
    _, index = linear_sum_assignment(cdist(simulated, target, metric="sqeuclidean"))
    if rmse > RMSE_TOL or not np.array_equal(index, np.arange(len(index))):
        raise ValueError("Unexpected baseline RMSE or individual ordering")
    return dict(rmse=rmse, max_abs=float(np.abs(error).max()), original_order_optimal=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--male", required=True, type=Path)
    parser.add_argument("--female", required=True, type=Path)
    args = parser.parse_args()
    source = {name: (MODEL / name).read_bytes() for name in ("model.ant", "model.xml")}
    antimony.clearPreviousLoads()
    if antimony.loadAntimonyString(source["model.ant"].decode()) < 0:
        raise ValueError(antimony.getLastError())
    ant = roadrunner.RoadRunner(antimony.getSBMLString(antimony.getMainModuleName()))
    sbml = roadrunner.RoadRunner(source["model.xml"].decode())
    groups = []
    for sex, path in [("male", args.male), ("female", args.female)]:
        theta, observed = read(path)
        a, b = [simulate(rr, theta) for rr in (ant, sbml)]
        gap = float(np.max(np.abs(a-b)))
        if gap > FORMAT_TOL:
            raise ValueError("Different CORT values between formats")
        groups.append(dict(sex=sex, individuals=len(theta), samples=observed.size,
                           antimony=compare(a, observed), sbml=compare(b, observed), format_max_abs=gap))
    print(json.dumps(dict(
        status="pass", sha256={k: sha256(v).hexdigest() for k, v in source.items()},
        comparison="Archived April 2019 baseline curves for the later Scherholz et al. dosing study",
        study_doi="10.1080/07420528.2019.1660357",
        protocol="Simulate from the exported state at hour zero. Compare CORT at 2328.0 through "
                 "2351.9 h every 0.1 h in original plot order, without fitting, scaling or interpolation.",
        solver="CVODE", rtol=RTOL, atol=ATOL, format_tolerance=FORMAT_TOL,
        group_rmse_tolerance=RMSE_TOL, groups=groups), indent=2, allow_nan=False))


if __name__ == "__main__":
    main()

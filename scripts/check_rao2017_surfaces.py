#!/usr/bin/env python3
"""Test the relationship between Figures 12 and 10 for each stressed female group.

Provide two NumPy NPZ files with keys female_15 and female_2. Each array holds
the corresponding figure's distinct coordinates in columns Kp1, Kp2, kp3.
No simulation or hormone data enter the regression.
"""
import argparse
import json
import numpy as np


def design(xy):
    x, y = xy.T
    return np.column_stack((np.ones_like(x), x, y, x*x, x*y, y*y, x*x*y, x*y*y, y**3))


def check_group(individuals, surface):
    pairs = set(map(tuple, individuals[:, :2]))
    shared = sum(tuple(pair) in pairs for pair in surface[:, :2])
    if shared:
        raise ValueError("Expected distinct Figure 12 and Figure 10 predictor pairs")
    xy = individuals[:, :2]
    center, scale = xy.mean(0), xy.std(0)
    if np.any(scale == 0):
        raise ValueError("Constant predictor in Figure 12")
    train = design((xy-center)/scale)
    test = design((surface[:, :2]-center)/scale)

    def predict_error(target):
        beta, _, rank, _ = np.linalg.lstsq(train, target, rcond=None)
        if rank != train.shape[1]:
            raise ValueError("Figure 12 fit is rank deficient")
        return float(np.max(np.abs(test @ beta - surface[:, 2])))

    error = predict_error(individuals[:, 2])
    control = predict_error(np.roll(individuals[:, 2], 1))
    if not (error < 1e-10 and control > 1e-3):
        raise ValueError(f"Unexpected prediction errors, fitted {error}, control {control}")
    return dict(figure12_count=len(individuals), figure10_count=len(surface),
                shared_predictor_pairs=shared, max_abs_kp3_error=error,
                shifted_kp3_control_max_abs_error=control)


def read(data, key, rows):
    points = np.asarray(data[key], dtype=float)
    if points.shape != (rows, 3) or not np.isfinite(points).all():
        raise ValueError(f"Expected {rows} finite triples in {key}")
    if len(np.unique(points, axis=0)) != rows:
        raise ValueError(f"Duplicate triples in {key}")
    return points


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figure10", required=True)
    parser.add_argument("--figure12", required=True)
    args = parser.parse_args()
    results = []
    with np.load(args.figure10, allow_pickle=False) as mesh, np.load(args.figure12, allow_pickle=False) as people:
        for key, factor, n, m in [("female_15", 1.5, 836, 3956), ("female_2", 2., 1530, 8546)]:
            result = check_group(read(people, key, n), read(mesh, key, m))
            results.append(dict(chronic_factor=factor, **result))
    print(json.dumps(dict(
        status="pass", population="Female under chronic stress",
        protocol="Fit kp3 by least squares on Figure 12 and predict Figure 10. Standardize "
                 "Kp1 and Kp2 with Figure 12 means and population SDs separately at each drive.",
        basis=["1", "x", "y", "x^2", "xy", "y^2", "x^2 y", "x y^2", "y^3"],
        control="Shift Figure 12 kp3 down one row cyclically and refit.",
        max_error_threshold=1e-10, min_control_error=1e-3, groups=results), indent=2, allow_nan=False))


if __name__ == "__main__":
    main()

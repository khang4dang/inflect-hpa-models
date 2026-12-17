#!/usr/bin/env python3
"""Test a reconstructed Sobol design on the saved Figure 10 and 12 coordinates.

Supply two NPZs containing N x 3 arrays (Kp1, Kp2, kp3) in archived order.
Figure 10 keys are male_1, male_15, male_2 and their female equivalents.
Figure 12 requires female_15 and female_2. Boundaries, ranks and scaling were
identified using the full plots. This is an internal consistency test of that
hypothesis. It cannot recover counts of proposals or biological acceptances.
"""
import argparse
import json
from math import comb
from pathlib import Path

import numpy as np

# (figure, group, candidate Kp1 upper bound, [(block size, binary rank), ...])
GROUPS = [
    (10, "male_1", 20, [(2523, 23), (3348, 24), (6708, 25), (3224, 24)]),
    (10, "male_15", 9, [(3598, 23)]),
    (10, "male_2", 5, [(1029, 22)]),
    (10, "female_1", 20, [(4440, 24)]),
    (10, "female_15", 20, [(3956, 24)]),
    (10, "female_2", 20, [(8546, 24)]),
    (12, "female_15", 20, [(836, 21)]),
    (12, "female_2", 20, [(1530, 23)]),
]
STEP, REMAINDER = 101, 91
BITS = 30


def solve(x, y):
    """Solve X B = Y over binary digits, checking all rows for consistency."""
    m = np.column_stack((x, y))
    n = x.shape[1]
    for i in range(n):
        pivots = np.flatnonzero(m[i:, i])
        if not len(pivots):
            raise ValueError("Insufficient binary rank")
        j = i + pivots[0]
        m[[i, j]] = m[[j, i]]
        rows = np.flatnonzero(m[:, i])
        m[rows[rows != i]] ^= m[i]
    if np.any(m[n:]):
        raise ValueError("Inconsistent coordinate digits")
    return m[:n, n:]


def upper(a):
    """Upper factor after reversing column order, with unit diagonal."""
    u = a[:, ::-1].copy()
    for i in range(len(a)):
        if not u[i, i]:
            raise ValueError("Incompatible Sobol projection")
        u[i+1:] ^= np.outer(u[i+1:, i], u[i])
    return u


def differences(points, maximum, rank):
    """Infer index differences for the first two linearly scrambled Sobol dimensions."""
    xy = (points[:, :2] - .1) / [maximum - .1, 5.9]
    if np.any((xy < 0) | (xy >= 1)):
        raise ValueError("Point outside candidate interval")
    # XOR with the first point removes the digital shift.
    raw = (xy * 2**BITS).astype(np.int64)
    bits = ((raw ^ raw[0])[:, :, None] >> np.arange(BITS-1, -1, -1) & 1).astype(np.uint8)
    x, y = bits[:, 0], bits[:, 1]
    c, d = [int(a[::3].any(axis=0).argmax()) for a in (x, y)]
    if max(c, d) + rank > BITS or d > 1:
        raise ValueError("Unsupported leading digits")
    u = x[:, c:c+rank]
    transform = solve(u[::3], y[::3])
    if not np.array_equal(u @ transform % 2, y):
        raise ValueError("Failed to predict the second coordinate on withheld rows")

    # Standard directions are identity and Pascal modulo two. Remove fixed
    # leading digits. A fixed first y digit forces even parity of index changes.
    pascal = np.array([[comb(j, i) % 2 for j in range(c, c+rank+d)]
                       for i in range(rank+d)], dtype=np.uint8)
    if d:
        pascal = pascal[1:, :rank] ^ pascal[1:, rank:]
    # The two scrambles are unit lower triangular. Comparing upper factors
    # eliminates the second scramble and isolates the inverse of the first.
    actual = transform[:, d:d+rank].T
    inverse = solve(upper(pascal), upper(actual))[::-1, ::-1]
    delta = u @ inverse.T % 2
    if d:
        delta = np.column_stack((delta, delta.sum(axis=1) % 2))
    return (delta.astype(np.int64) @ (1 << np.arange(rank+d))) << c


def span(delta):
    """Find the shift consistent with retained point order and hypothesized spacing."""
    training = delta[::3]
    changed = training[1:] ^ training[:-1]
    signs = np.sign(np.diff(training))
    masks = [0]
    for bit in range(int(delta.max()).bit_length()):
        # At the highest differing bit, increasing indices must go from 0 to 1.
        s = signs[(changed >> bit) == 1]
        if not len(s):
            if len(masks) >= 32768:
                raise ValueError("Too few constraints on order")
            masks += [m | (1 << bit) for m in masks]
        elif np.all(s < 0):
            masks = [m | (1 << bit) for m in masks]
        elif not np.all(s > 0):
            raise ValueError("Inconsistent ordering")
    candidates = [m for m in masks if np.all((training ^ m) % STEP == REMAINDER)]
    if len(candidates) != 1:
        raise ValueError("Expected a single compatible shift")
    indices = delta ^ candidates[0]
    if np.any(np.diff(indices) <= 0) or np.any(indices % STEP != REMAINDER):
        raise ValueError("Order or spacing failed on withheld rows")
    return int((indices[-1] - indices[0]) // STEP + 1)


def degree(points):
    """Lowest degree through five predicting kp3 on alternate rows to within 1e-10."""
    xy = points[:, :2]
    x, y = ((xy - xy.mean(axis=0)) / xy.std(axis=0)).T
    for order in range(1, 6):
        design = np.column_stack([x**i * y**j for i in range(order+1) for j in range(order+1-i)])
        beta = np.linalg.lstsq(design[::2], points[::2, 2], rcond=None)[0]
        if np.max(np.abs(design[1::2] @ beta - points[1::2, 2])) < 1e-10:
            return order
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--figure10", required=True, type=Path)
    parser.add_argument("--figure12", required=True, type=Path)
    args = parser.parse_args()
    blocks = []
    with np.load(args.figure10, allow_pickle=False) as f10, np.load(args.figure12, allow_pickle=False) as f12:
        for fig, group, maximum, layout in GROUPS:
            points = np.asarray((f10 if fig == 10 else f12)[group], dtype=float)
            if points.shape != (sum(n for n, _ in layout), 3) or not np.isfinite(points).all():
                raise ValueError(f"Unexpected input for Figure {fig}, {group}")
            start = 0
            for n, rank in layout:
                p = points[start:start+n]
                delta = differences(p, maximum, rank)
                blocks.append(dict(figure=fig, group=group, first_row=start+1, rows=n,
                                   Kp1_interval=[.1, maximum], Kp2_interval=[.1, 6],
                                   withheld_rows=n-len(p[::3]), position_span=span(delta),
                                   minimum_kp3_polynomial_degree=degree(p)))
                start += n
    print(json.dumps(dict(
        status="pass", scope="Test of candidate sampling intervals and ordered plot blocks. "
        "Position spans are conditional on the reconstructed design.",
        index_step=STEP, index_remainder=REMAINDER, predicted_Kp2_digits=BITS,
        rows=sum(b["rows"] for b in blocks), withheld_rows=sum(b["withheld_rows"] for b in blocks),
        blocks=blocks), indent=2, allow_nan=False))


if __name__ == "__main__":
    main()

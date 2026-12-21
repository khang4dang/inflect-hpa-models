"""Reanalyse origin and destination effects in the 175-row Table A6.

Supply a CSV with columns for origin and destination day lengths, signed
hours of phase advance (delay negative), phase shift and transition days.
Use the seven blocks of Table A6, Li dissertation (2023), page 180.
Only 3, 6 and 9 h crossings distinguish direction for Figure 8 regressions.
"""
import argparse
import json
import numpy as np
from scipy.stats import t


def analyse(table):
    if table.shape != (175, 5) or not np.isfinite(table).all():
        raise ValueError("Expected 175 complete schedule rows")
    expected = {(a,b,c) for a in range(8,17,2) for b in range(8,17,2)
                for c in (-9,-6,-3,3,6,9,12)}
    grid = table[:, :3].copy()
    grid[abs(grid[:, 2]) == 12, 2] = 12
    if set(map(tuple, grid)) != expected:
        raise ValueError("Incomplete photoperiod grid")
    results = {}
    for direction, name in [(1, 'advance'), (-1, 'delay')]:
        rows = table[np.isin(direction*table[:, 2], (3,6,9))]
        x = np.column_stack([rows[:, :2], np.abs(rows[:, 2]), np.ones(len(rows))])
        for col, outcome in [(3, 'phase_h'), (4, 'days')]:
            y = abs(rows[:, col])
            beta = np.linalg.lstsq(x,y,rcond=None)[0]
            df = len(y) - x.shape[1]
            rss = np.sum((y - x @ beta)**2)
            se = np.sqrt(np.diag(np.linalg.inv(x.T @ x))*rss/df)
            p = t.sf(abs(beta/se), df)*2
            results[name + '_' + outcome] = {
                'n': len(y), 'r_squared': float(1-rss / np.sum((y-y.mean())**2)),
                'terms': dict(zip(['origin_h','destination_h','crossing_h','intercept'],
                                  [dict(slope=float(b), p=float(q)) for b,q in zip(beta,p)]))}
    return results


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv')
    args = parser.parse_args()
    print(json.dumps(analyse(np.loadtxt(args.csv, delimiter=',', skiprows=1)), indent=2))

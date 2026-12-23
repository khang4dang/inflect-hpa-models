"""Compare the saved simulations with two original MATLAB figure files.

Pass the archived Figures 6 and 7 as positional arguments. The files remain
local and are read as data. The stored offsets apply only to this Figure 6.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path

import numpy as np
from scipy.io import loadmat

HERE = Path(__file__).resolve().parent
FIG6 = 'a98c74186873be6192a7bc59e57032dfaba41461702b1df9c1ac162e4f3dd352'
FIG7 = '4c8aa5cf7da6ffcc8856b93c42ddb6c85c91704b4d3e98119af24cc659ca029e'


def read(path, expected):
    if sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f'Unexpected figure version for {path.name}')
    return loadmat(path, simplify_cells=True)


def values(workspace, offset):
    # MATLAB array dimensions [1,24], including 192 bytes of double data.
    tag = np.frombuffer(workspace, '<i4', count=10, offset=offset-40)
    np.testing.assert_array_equal(tag, [6, 0, 5, 8, 1, 24, 1, 0, 9, 192])
    x = np.frombuffer(workspace, '<f8', count=24, offset=offset-248)
    np.testing.assert_array_equal(x, np.arange(24))
    return np.frombuffer(workspace, '<f8', count=24, offset=offset)


def traces(node):
    if not isinstance(node, dict):
        return
    p = node.get('properties', {})
    y = p.get('YData')
    if isinstance(y, np.ndarray) and y.size > 48000:
        # Cortisol is continuous at a drug restart. A repeated value marks the join.
        j = np.flatnonzero(np.diff(y) == 0) + 1
        if j.size == 99:
            x = p['XData'] - p['XData'][0]
            np.testing.assert_allclose(np.diff(x[j]), 24, rtol=0, atol=1e-8)
            yield x[j[0]-1], x[j[0]], y[j[0]:j[0]+481]
    children = node.get('children', [])
    for child in ([children] if isinstance(children, dict) else children):
        yield from traces(child)


def compare(figure6, figure7):
    d = json.loads((HERE/'figure6.json').read_text())
    original = read(figure6, FIG6)
    w = original['__function_workspace__'].ravel().tobytes()
    first, daily = values(w, 42544), values(w, 39464)
    baseline = original['hgS_070000']['children'][0]['children'][0]['properties']['YData']
    r = np.array([row['first_percent'] for row in d['by_hour']])
    c = np.array([row['daily_percent'] for row in d['by_hour']])
    h = np.arange(24)
    errors = {'first_as_labelled': r-first, 'first_reversed': r-first[-h],
              'daily_as_labelled': c-daily}
    report = {}
    for key, e in errors.items():
        report[key] = dict(rms_pp=float(np.sqrt(np.mean(e**2))),
                           within_0_01_pp=int((abs(e) <= .01).sum()),
                           midnight_error_pp=float(e[0]))
    report['figure7_hours'] = []
    for previous, restart, trace in traces(read(figure7, FIG7)['hgS_070000']):
        hour = round(restart-24)
        response = 100*(np.ptp(trace)/np.ptp(baseline) - 1)
        report['figure7_hours'].append(dict(
            label=hour, prior_state_hour=round(previous-24, 4),
            restart_hour=round(restart-24, 4), first_percent=float(response),
            distance_from_reverse_label_pp=float(abs(first[-hour]-response))))
    assert sorted(t['label'] for t in report['figure7_hours']) == [1, 9, 15, 22]
    return report


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('figure6', type=Path)
    p.add_argument('figure7', type=Path)
    args = p.parse_args()
    print(json.dumps(compare(args.figure6, args.figure7), indent=2, allow_nan=False))

"""Independent RK4 population simulation for Rao and Androulakis (2017).
Run on Linux with GCC, OpenMP, NumPy and SciPy. Outputs stay outside the module.
"""
import argparse, ctypes as ct, re, subprocess
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from scipy.stats import qmc
parser = argparse.ArgumentParser()
parser.add_argument('directory', type=Path)
parser.add_argument('--accepted', action='store_true', help='Use previously generated group CSVs')
args = parser.parse_args()
d = args.directory.resolve()
d.mkdir(parents=True, exist_ok=True)
here = Path(__file__).resolve().parent
params = dict(((k, float(v)) for k, v in re.findall('\\b(\\w+) = ([0-9.e+-]+);', (here.parent / 'model.ant').read_text())))

def values(names):
    return np.array([params[k] for k in names.split()], float)
p = values('kp1 Kp1 Vd1 Kd1 kp2 Vd2 Kd2 kp3 Vd3 Kd3 kt ksyn_mrna IC50 kdeg_mrna ksyn_receptor rf kre kon kdeg_receptor kT')
start = values('CRH ACTH CORT GRmRNA GR DR DRN')
subprocess.run(['gcc', '-shared', '-fPIC', '-O3', '-march=native', '-fopenmp', str(here / 'rk4.c'), '-o', str(d / 'rk4.so')], check=True)
lib = ct.CDLL(str(d / 'rk4.so'))
arr = np.ctypeslib.ndpointer(dtype=np.float64, flags='C_CONTIGUOUS')
lib.solve.argtypes = [ct.c_int] * 5 + [arr] * 5 + [ct.c_double, arr]
lib.solve.restype = None

@lru_cache(None)
def light(sph, alternate=False, branch='archive'):
    y = values('light1 light2 light3 light4 light_effect dark1 dark2 dark3 dark4 dark4')
    if alternate:
        y = np.array([0.5] * 10)
    out = [y.copy()]
    i = 3 if branch != 'three' else 2
    for t in range(120):
        on = float(7 <= t % 24 < 21)

        def rhs(t, z):
            a, b, c = values('kt kt kus')
            return np.r_[a * (on - z[0]), -b * np.diff(z[:4]), c * z[i] ** 2 / (0.01 + z[i] ** 2) - b * z[4] * (1 + 25 * z[5 + i] ** (2 if branch == 'archive' else 1)), b * (1 - on - z[5]), -b * np.diff(z[5:])]
        result = solve_ivp(rhs, (0, 1), y, method='DOP853', t_eval=np.arange(1, 2 * sph + 1) / (2 * sph), rtol=1e-11, atol=1e-13)
        assert result.success
        y = result.y[:, -1]
        out.extend(result.y.T)
    a = np.asarray(out)
    assert np.max(abs(a[-1] - a[-1 - 48 * sph])) < 1e-10
    return 1 + a[:, 4] / (1 + a[:, 4])

def run(th, f, init, sph, hours, skip=0, every=None, t=0, extra=0, frac=1.0, alt=False, branch='archive'):
    every = every or sph
    if th.shape != (len(th), 3) or init.shape != (len(th), 7) or (not len(th)):
        raise ValueError('Expected matched N x 3 triples and N x 7 starts')
    if any((type(i) is not int for i in (sph, hours, skip, every, t))) or not (t >= 0 and hours >= skip >= 0 and (sph > 0) and (every > 0)):
        raise ValueError('Require integral times and valid output stride')
    if branch not in ('three', 'four', 'archive'):
        raise ValueError('Unknown light function')
    steps = hours * sph
    indices = np.arange(steps * 2 + 1) + t * sph * 2
    clr = light(sph, alt, branch)[np.where(indices >= 240 * sph, 192 * sph + indices % (48 * sph), indices)]
    drive = np.full(len(indices), f, float)
    if extra:
        drive += extra * np.exp(-6.79 * np.arange(len(indices)) / (sph * 2))
    out = np.empty((len(th), 1 + (steps - skip * sph) // every, 8))
    lib.solve(len(th), steps, sph, skip * sph, every, p, np.ascontiguousarray(th), np.ascontiguousarray(init), clr, drive, frac, out)
    if not np.isfinite(out).all() or np.min(out[:, :, :7]) < -1e-08:
        raise ValueError('trajectory failed')
    return out

def features(profiles):
    n = profiles.shape[1]
    c = np.fft.rfft(profiles, axis=1)[:, :2] / n
    return np.column_stack([c[:, 0].real, 2 * abs(c[:, 1]), -np.angle(c[:, 1]) * 12 / np.pi % 24])
bands = np.array([[[0.8, 0.82, 21], [1.2, 1.2, 21.6]], [[2.26, 1.78, 19.8], [2.54, 2.62, 21.6]]])

def fit(x, f, h, sp):
    out = run(x, f, np.tile(start, (len(x), 1)), sp, h + 24, skip=h, every=sp // 4)
    return (features(out[:, :-1, 2]), abs(out[:, 0, :7] - out[:, -1, :7]).max(1))

def ok(a, i, w=1):
    l, u = bands[i]
    return (abs(a - (u + l) / 2) <= w * (u - l) / 2).all(1)
if not args.accepted:
    for j, f in enumerate([1.0, 1.5, 2.0]):
        x = qmc.Sobol(3, seed=177).random_base2(15) * [19.9, 5.9, 1.5] + [0.1, 0.1, 0]
        a, _ = fit(x, f, 480, 12)
        print(f, [ok(a, i).sum() for i in range(2)], flush=True)
        np.savez(d / f'seed{j}.npz', x=x, a=a)
if not args.accepted:
    for j, f in enumerate([1.0, 1.5, 2.0]):
        z = np.load(d / f'seed{j}.npz')
        for i in range(2):
            rng = np.random.default_rng(916 + 2 * j + i)
            x, a = (z['x'], z['a'])
            for b in range(2):
                pool = x[ok(a, i, [2.3, 1.25][b])]
                y = pool[rng.integers(len(pool), size=24576)] * np.exp(rng.normal(size=(24576, 3)) * ([0.23, 0.2, 0.105] if b == 0 else [0.105, 0.09, 0.046]))
                y = y[((y > [0.1, 0.1, 0]) & (y < [20, 6, 1.5])).all(1)]
                aa, _ = fit(y, f, 480, 12)
                x = np.vstack([x, y])
                a = np.vstack([a, aa])
            y = x[ok(a, i)]
            if len(y) > 2100:
                y = y[rng.choice(len(y), 2100, replace=False)]
            print(i, j, len(y), flush=True)
            np.save(d / f'cand{i}{j}.npy', y)
if not args.accepted:
    for j, f in enumerate([1.0, 1.5, 2.0]):
        for i in range(2):
            y = np.load(d / f'cand{i}{j}.npy')
            a, e = fit(y, f, 4800, 20)
            mask = ok(a, i) & (e < 0.001)
            print(i, j, len(y), mask.sum(), y[mask].min(0), y[mask].max(0), flush=True)
            np.savetxt(d / f'group{i}{j}.csv', np.c_[y[mask], a[mask], e[mask]], delimiter=',', header='Kp1,Kp2,kp3,mean,A,peak_hour,cycle_error', comments='')
for i in range(2):
    for j, f in enumerate((1.0, 1.5, 2.0)):
        data = np.loadtxt(d / f'group{i}{j}.csv', delimiter=',', skiprows=1)
        x = data[:, :3].copy()
        y = run(x, f, np.tile(start, (len(x), 1)), 20, 4824, skip=4800, every=5)
        a = features(y[:, :-1, 2])
        np.testing.assert_allclose(a, data[:, 3:6], atol=1e-09)
        assert ok(a, i).all()

        def auc(h, acth=0, stress=0):
            initial = y[:, 4 * h, :7].copy()
            initial[:, 1] += acth
            return run(x, f, initial, 80, 4, skip=4, t=4800 + h, extra=stress * params['ks'] * f)[:, 0, 7]
        base = np.stack([auc(h) for h in range(0, 25, 4)])
        st = np.stack([auc(h, stress=params['stress_amount']) for h in range(0, 25, 4)]) - base
        inj = np.stack([auc(h, acth=params['ACTH_amount']) for h in range(0, 25, 4)]) - base if j == 0 else np.empty(0)
        np.savez(d / f'd{i}{j}', x=x, y=y[:, :, :7], a=a, stress=st, acth=inj)
        print(i, j, len(x), a.mean(0), a.std(0, ddof=1), st[3].mean(), flush=True)

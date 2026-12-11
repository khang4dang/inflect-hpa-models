"""Independent NumPy equations for the fixed Li2022 author-equation module.

This local implementation reads only the public, frozen numeric input fixture.
No author MATLAB code or replication-workspace dependency is required.
"""
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy import sparse
from scipy.integrate import solve_ivp


def load_inputs(size="full"):
    if size not in ("full", "small"):
        raise ValueError("size must be full or small")
    with np.load(Path(__file__).with_name(size + "_inputs.npz")) as values:
        result = SimpleNamespace(n_core=int(values["n_core"]),
                                 n_shell=int(values["n_shell"]), kc=float(values["kc"]))
        result.state_count = 8 * (result.n_core + result.n_shell) + 7
        for side in ("core", "shell"):
            prefix = side + "_p_"
            setattr(result, side + "_parameters",
                    {key[len(prefix):]: values[key].copy() for key in values.files
                     if key.startswith(prefix)})
        for key in ("core_links", "shell_links", "core_shell_links"):
            setattr(result, key, sparse.csr_matrix(
                (values[key + "_data"], values[key + "_indices"], values[key + "_indptr"]),
                shape=tuple(values[key + "_shape"])))
        return result


def _cell_derivatives(state, parameters, signal, external):
    m, p, pn, bm, b, bn, cb, transmitter = state.T
    k = parameters
    result = np.empty_like(state)
    result[:, 0] = (k["v1b"] * (cb + k["vc"] * (signal / 2.) ** k["c"])
                    / (k["k1b"] * (1. + (pn / k["k1i"]) ** k["p"])
                       + cb + k["vc"] * signal ** k["c"])
                    - k["k1d"] * m + external)
    result[:, 1] = k["k2b"] * m ** k["q"] - (k["k2d"] + k["k2t"]) * p + k["k3t"] * pn
    result[:, 2] = k["k2t"] * p - (k["k3t"] + k["k3d"]) * pn
    result[:, 3] = k["v4b"] * pn ** k["r"] / (k["k4b"] + pn ** k["r"]) - k["k4d"] * bm
    result[:, 4] = k["k5b"] * bm - (k["k5d"] + k["k5t"]) * b + k["k6t"] * bn
    result[:, 5] = k["k5t"] * b - (k["k6t"] + k["k6d"] + k["k6p"]) * bn + k["k7p"] * cb
    result[:, 6] = k["k6p"] * bn - (k["k7p"] + k["k7d"]) * cb
    result[:, 7] = k["kvs"] * p - k["kdv"] * transmitter
    return result


def rhs(network, state, light):
    y = np.asarray(state, dtype=float)
    if y.shape != (network.state_count,) or not np.isfinite(y).all() or y.min() < -1e-9:
        raise ValueError("Expected finite, nonnegative source-coordinate states")
    y = np.maximum(y, 0.)
    n, m = network.n_core, network.n_shell
    core, shell = y[:8*n].reshape(n, 8), y[8*n:-7].reshape(m, 8)
    p = network.core_parameters
    core_rates = _cell_derivatives(core, p, network.core_links @ core[:, 7],
                                   p["vl"] * light / (light + p["Kl"]))
    shell_rates = _cell_derivatives(shell, network.shell_parameters,
                                    network.shell_links @ shell[:, 7],
                                    network.kc * (network.core_shell_links @ core[:, 7]))
    crh, acth, cort, grm, gr, dr, drn = y[-7:]
    avp = shell[:, 7].mean()
    hpa = np.array([
        .381925841634067 * 6.53671910362268 / (6.53671910362268 + drn)
        - .349160115657042 * crh * (1 + 8*avp) / (4.38751198002070 + crh),
        .456119328338128 * 1.62794580266537 * crh / (1.62794580266537 + drn)
        - 1.00149445116453 * acth / (.848751479345601 + acth),
        .728122863970910 * acth - .724499581144526 * cort / (.180743285128964 + cort),
        2.9 * (1 - drn / (26.2 + drn)) - .112403101 * grm,
        1.19876124 * grm + .49 * .57 * drn - .00329 * cort * gr - .0572 * gr,
        .00329 * cort * gr - .63 * dr,
        .63 * dr - .57 * drn,
    ])
    return np.concatenate((core_rates.ravel(), shell_rates.ravel(), hpa))


def simulate(network, hours=49., dt=.25):
    """Independent DOP853 trajectory, integrated separately at every light edge."""
    grid = np.unique(np.append(np.arange(0., hours, dt), hours))
    edges = sorted({0., float(hours), *(float(t) for t in np.arange(12., hours, 12.))})
    initial = np.ones(network.state_count)
    output = np.empty((len(grid), network.state_count))
    for start, stop in zip(edges[:-1], edges[1:]):
        light = float(((start + stop) / 2.) % 24. < 12.)
        result = solve_ivp(lambda t, y: rhs(network, y, light), (start, stop), initial,
                           method="DOP853", rtol=1e-10, atol=1e-12,
                           max_step=.1, dense_output=True)
        if not result.success:
            raise RuntimeError(result.message)
        selected = (grid >= start) & (grid <= stop)
        output[selected] = result.sol(grid[selected]).T
        initial = result.y[:, -1]
    return grid, output

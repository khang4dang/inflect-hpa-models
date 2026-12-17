#!/usr/bin/env python3
"""Check Rao2017 against independent balances, daily rhythms and single-pulse responses.

Run with the dependencies in requirements.txt. Output is JSON on stdout.
"""
from hashlib import sha256
import json
from pathlib import Path

import antimony
import numpy as np
import roadrunner
from scipy.integrate import simpson, solve_ivp


MODEL = Path(__file__).resolve().parents[1] / "models" / "rao_2017_hpa_variability"
STATES = ("CRH ACTH CORT GRmRNA GR DR DRN light1 light2 light3 light4 "
          "dark1 dark2 dark3 dark4 light_effect stressor").split()
INITIAL = [0, 0, 0, 25.8, 540.7, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0]
# Individual example coordinates on the six Figure 10 surfaces, in Kp1, Kp2, kp3 order.
EXAMPLES = {
    ("male", 1): (1.7963767976167269, 2.5892834337377693, .3184818533359743),
    ("male", 1.5): (.6318464664783997, 3.50421262227421, .38903657106482115),
    ("male", 2): (.32544169686819713, 5.205644613359467, .4865351619107514),
    ("female", 1): (11.548079902617612, .8173074359033992, .5129300186880926),
    ("female", 1.5): (3.3032522024862305, .8259947273741403, .4758167568816674),
    ("female", 2): (1.4177969667973251, 2.032884513303194, .9559713475215621),
}
BANDS = {"male": ([.8, .82, 21], [1.2, 1.20, 21.6]),
         "female": ([2.26, 1.78, 19.8], [2.54, 2.62, 21.6])}
NOON = 4812
TOL = 1e-6


def balances(t, y, light, factor, k1, k2, k3):
    """Seventeen active balances, evaluated independently of either model file."""
    h, a, c, m, g, p, n, l1, l2, l3, l4, d1, d2, d3, d4, u, s = y
    binding = .00329 * c * g
    return [
        .3819258416340674 * factor * (1 + 40*s) * k1 / (k1+n)
        - .34916011565704164 * h * (1 + u/(1+u)) / (4.3875119800207045+h),
        .4561193283381277 * k2 * h / (k2+n) - 1.0014944511645296 * a / (.8487514793456011+a),
        k3 * a - .7244995811445261 * c / (.1807432851289637+c),
        2.9 * 26.2 / (26.2+n) - .112403101 * m,
        1.19876124 * m + .49 * .57 * n - binding - .0572 * g,
        binding - .63 * p, .63 * p - .57 * n,
        .92 * (light-l1), .92 * (l1-l2), .92 * (l2-l3), .92 * (l3-l4),
        .92 * (1-light-d1), .92 * (d1-d2), .92 * (d2-d3), .92 * (d3-d4),
        l4**2 / (.01+l4**2) - .92 * u * (1+25*d4**2), -6.79 * s,
    ]


def reference(times, settings, initial=INITIAL):
    """Split at each light transition and bolus, recording the post-event state."""
    args = [settings.get("chronic_factor", 1)]
    for name, default in zip(("Kp1", "Kp2", "kp3"), EXAMPLES["male", 1]):
        args.append(settings.get(name, default))
    cuts = {d + h for d in range(0, int(times[-1])+1, 24) for h in (7, 21)}
    pulses = [(settings.get(prefix + "_time" + i, np.inf), index,
               settings.get(prefix + "_amount", amount))
              for prefix, index, amount in (("ACTH", 1, .5), ("stress", 16, 1)) for i in "12"]
    cuts.update(t for t, _, _ in pulses)
    edges = [times[0], *sorted(t for t in cuts if times[0] < t < times[-1]), times[-1]]
    y = np.array(initial, dtype=float)
    values = np.empty((len(times), len(STATES)))
    for start, end in zip(edges, edges[1:]):
        for time, index, dose in pulses:
            if time == start:
                y[index] += dose
        i, j = times.searchsorted([start, end])
        # Integrate in local time so absolute simulation time cannot degrade event resolution.
        grid = np.append(times[i:j], end) - start
        light = int(7 <= start % 24 < 21)
        sol = solve_ivp(balances, (0, end-start), y, t_eval=grid, method="LSODA",
                        args=(light, *args), rtol=1e-10, atol=1e-12)
        if not sol.success:
            raise RuntimeError(sol.message)
        values[i:j] = sol.y[:, :-1].T
        y = sol.y[:, -1].copy()
    for time, index, dose in pulses:
        if time == times[-1]:
            y[index] += dose
    values[-1] = y
    return values


def reference_trace(hours, selections, parameters=None):
    """Quarter-hour reference for the collection's short protocol checks."""
    times = np.arange(hours * 4 + 1) / 4
    states = reference(times, parameters or {})
    fields = {"time": times, **dict(zip(STATES, states.T))}
    return np.column_stack([fields[name] for name in selections])


def simulate(runner, times, settings):
    runner.resetToOrigin()
    for name, value in settings.items():
        runner[name] = value
    runner.integrator.relative_tolerance = 1e-10
    runner.integrator.absolute_tolerance = 1e-12
    runner.integrator.maximum_num_steps = 100000
    trace = np.array(runner.simulate(times=times.tolist(), selections=["time", *STATES]))
    np.testing.assert_allclose(trace[:, 0], times, rtol=0, atol=1e-9)
    if not np.isfinite(trace).all() or trace[:, 1:].min() < -1e-8:
        raise ValueError("Nonfinite or negative state")
    return trace[:, 1:]


def features(cort):
    coeff = np.fft.rfft(cort) / len(cort)
    return np.array([coeff[0].real, 2*abs(coeff[1]), (-np.angle(coeff[1])*12/np.pi) % 24])


def error(observed, expected, scaled=False):
    delta = abs(observed - expected)
    if scaled:
        delta = delta / (1 + abs(expected))
    worst = float(np.max(delta))
    if not np.isfinite(worst) or worst > TOL:
        raise ValueError(f"Comparison error {worst} exceeds {TOL}")
    return worst


def check(runners, sex, factor, triple):
    settings = dict(zip(("Kp1", "Kp2", "kp3"), triple), chronic_factor=factor)
    # Exercise the shipped default directly, without overriding its coefficients.
    overrides = {} if (sex, factor) == ("male", 1) else settings
    window = np.linspace(NOON, NOON + 4, 513)
    times = np.r_[np.arange(0, NOON, .25), window, np.arange(NOON + 4.25, 4824.25, .25)]
    day = times.searchsorted(np.arange(4800, 4824, .25))
    pulse = times.searchsorted(window)
    base = reference(times, settings)
    predicted = features(base[day, 2])
    lo, hi = BANDS[sex]
    result = {"sex": sex, **settings, "reference_cort": dict(zip(("mean", "A", "peak_h"), predicted)),
              "within_table_1": bool(np.all((lo <= predicted) & (predicted <= hi)))}
    controls = {}
    for label, runner in runners.items():
        controls[label] = control = simulate(runner, times, overrides)
        result[label] = {"baseline_max_scaled_error": error(control, base, True),
                         "feature_max_abs_error": error(features(control[day, 2]), predicted)}
    for name in ("ACTH", "stress"):
        event = {name + "_time1": NOON}
        treated = reference(window, {**settings, **event}, base[pulse[0]])
        delta = simpson(treated[:, 2] - base[pulse, 2], x=window)
        result[name + "_reference_delta_auc"] = delta
        for label, runner in runners.items():
            trial = simulate(runner, times, {**overrides, **event})
            control = controls[label]
            area = simpson(trial[pulse, 2] - control[pulse, 2], x=window)
            result[label][name] = {
                "pre_event_max_scaled_error": error(trial[:pulse[0]], control[:pulse[0]], True),
                "response_max_scaled_error": error(trial[pulse], treated, True),
                "delta_auc_abs_error": error(area, delta),
            }
    return result


def main():
    antimony.clearPreviousLoads()
    if antimony.loadAntimonyFile(str(MODEL / "model.ant")) < 0:
        raise RuntimeError(antimony.getLastError())
    converted = antimony.getSBMLString(antimony.getMainModuleName())
    runners = {"antimony": roadrunner.RoadRunner(converted),
               "sbml": roadrunner.RoadRunner(str(MODEL / "model.xml"))}
    for runner in runners.values():
        if set(runner.model.getFloatingSpeciesIds()) != set(STATES):
            raise ValueError("Expected exactly 17 dynamic reaction species")
    cases = [check(runners, sex, factor, triple) for (sex, factor), triple in EXAMPLES.items()]
    print(json.dumps({
        "status": "pass", "sha256": {name: sha256((MODEL / name).read_bytes()).hexdigest()
                                     for name in ("model.ant", "model.xml")},
        "reference": "Independent LSODA balances with exact switch and pulse segmentation",
        "test": "CVODE for Antimony converted to SBML and for packaged SBML",
        "states": len(STATES), "rtol": 1e-10, "atol": 1e-12,
        "tolerance": TOL, "scaled_error": "abs(test-reference)/(1+abs(reference))",
        "protocol": "0 to 4824 h. 96 quarter-hour CORT samples starting at 4800 h. "
                    "Independent ACTH +0.5 and stress +1 at 4812 h. Matched 4 h delta AUC "
                    "by Simpson integration at 128 intervals per hour.",
        "examples": cases,
    }, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()

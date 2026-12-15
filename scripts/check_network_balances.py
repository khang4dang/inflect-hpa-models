#!/usr/bin/env python3
"""Check the Li network SBML balances at a seeded state under each initial input.

The reference rates use the Li2022 MATLAB interpretation, the related Li2023
precursor and the two explicit Li2024 clock hypotheses. The test covers
initialization and instantaneous rates. Events and trajectories are separate
checks. All inputs needed for this test are distributed with the models.

Li2022, doi:10.3389/fendo.2022.960351, equations 1–34 and the author scripts
at https://github.com/IPAndroulakis/SCN_HPA_photoperiod/tree/be22e68
Li2023, doi:10.1177/07487304231188541, Methods and the precursor in that
repository (Probability_dependent_prob_Rsyn.m, lines 123–178, 251–302).
Li2024, doi:10.1152/physiolgenomics.00030.2024, revised supplement
doi:10.6084/m9.figshare.25805098.v1, equations 1–22 and Table S1.
"""
import argparse
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.spatial.distance import cdist
from scipy.stats import qmc

from compare_processes import ROOT, defined, evaluate, read, values

SEED = 20261215
TOLERANCE = 1e-12
LI22 = ROOT / "models/li_2022_scn_hpa"
LI23 = ROOT / "models/li_2023_scn_hpa_periphery"
LI24 = ROOT / "models/li_2024_gcn2_hpa"

# The order is the column order of the Sobol design in the Li2022 scripts.
CLOCK = dict(v1b=9., k1b=1., k1i=.56, k1d=.12, k2b=.3, k2d=.05, k3d=.12,
             k2t=.24, k3t=.02, v4b=3.6, k4b=2.16, k4d=.75, k5b=.24, k5d=.06,
             k6d=.12, k5t=.45, k6t=.06, k6p=.09, k7p=.003, k7d=.009)

# Li2024 Table S1 rows 1–40 and 41–64 in the exported identifiers.
NEURON = dict(kGCN2=3., GCN2T=10., kdGCN2=4., keIF=.25, eIFT=15., kdeIF=10.,
              kATF=3., kdATF=3., K=1.3, d=.5, kvs=1., kdv=4., kfb=0., lis=.0325,
              v1b=9., k1b=1., k1i=.56, vc1=1., c=2., p=3., k1d=.18, vl=1.,
              k2b=.33, q=2., k2d=.1, k2t=.36, k3t=.02, k3d=.18, v4b=1., k4b=2.16,
              r=3., k4d=1.1, k5b=.24, k5d=.09, k5t=.45, k6t=.06, k6d=.18,
              k6p=.09, k7p=.003, k7d=.13)
HPA = dict(ks=.6, kp1=.38, Kp1=6.54, Vd1=.35, Kd1=4.39, vcoe=3., kp2=.46,
           Kp2=1.63, Vd2=1., Kd2=.85, kp3=.73, Vd3=.72, Kd3=.18, R0=540.7,
           Rm0=25.8, ksynRm=2.9, IC50Rm=26.2, ksynR=1.2, rf=.49, kre=.57,
           kon=.003, kdegR=.06, kdegRm=.11, kT=.63)


def check_values(env, expected):
    for name, target in expected.items():
        if name not in env or not abs(env[name] - target) <= TOLERANCE:
            raise ValueError(f"{name}: expected {target}, got {env.get(name)}")


def sobol_points():
    """Recover 1,024 original points from the 600-cell shell input fixture.

    Each power-of-two index selects one binary direction vector. Undo the
    coefficient scaling on the 10-bit grid, then XOR those vectors according
    to the index bits. This preserves the source ordering across both models.
    """
    with np.load(ROOT / "reference/li2022/full_inputs.npz") as data:
        coefficients = np.column_stack([data["shell_p_" + key] for key in CLOCK])
    nominal = np.array(list(CLOCK.values()))
    factors = coefficients[1 << np.arange(10)] / nominal / 1.036
    directions = np.rint((factors - .955) * 1024 / .06).astype(np.int32)
    grid = np.zeros((1024, len(CLOCK)), dtype=np.int32)
    for bit, direction in enumerate(directions):
        size = 1 << bit
        grid[size:2*size] = grid[:size] ^ direction
    points = grid / 1024.
    # Archive digest of the full 1,024 x 20 array, row-major little-endian doubles.
    digest = hashlib.sha256(points.astype("<f8").tobytes()).hexdigest()
    if digest != "8135099d49a425f057e3dcce347e06823dfc555c8839f9c209a09d948fd12443":
        raise ValueError("Reconstructed Sobol points differ from the archived design")
    return points


def scn_graph(n, probability):
    """Regenerate the seeded core and shell coordinates and directed edges."""
    rng = np.random.RandomState(n)
    theta = 2 * np.pi * rng.rand(n)
    radius = .5 * np.sqrt(rng.rand(n))
    core = np.c_[1 + radius*np.cos(theta), 1 + radius*np.sin(theta)]
    rng = np.random.RandomState(9)
    theta = 2 * np.pi * rng.rand(5*n)
    radius = .75 * np.sqrt(rng.rand(5*n))
    shell = np.c_[1 + radius*np.cos(theta), .5 + 1/.75 + radius/.75**2*np.sin(theta)]
    shell = shell[np.linalg.norm(shell - 1, axis=1) > .5][:3*n]
    cross = (rng.rand(n, 3*n) < probability).T
    return cdist(core, core) < .5, cdist(shell, shell) < .5, cross


def clock_rates(cells, k, transcription, half_saturation):
    """Seven intracellular clock balances, with model-specific transcription."""
    m, pc, pn, bm, b, bn, cb = cells.T
    return np.column_stack((
        transcription - k.k1d*m,
        k.k2b*m**k.q - (k.k2d+k.k2t)*pc + k.k3t*pn,
        k.k2t*pc - (k.k3t+k.k3d)*pn,
        k.v4b*pn**k.r/(half_saturation + pn**k.r) - k.k4d*bm,
        k.k5b*bm - (k.k5d+k.k5t)*b + k.k6t*bn,
        k.k5t*b - (k.k6t+k.k6d+k.k6p)*bn + k.k7p*cb,
        k.k6p*bn - (k.k7p+k.k7d)*cb,
    ))


def scn_rates(cells, points, region, drive, signal=None):
    scale = {"core": 1.02, "shell": 1.036, "peripheral": 1.}[region]
    k = SimpleNamespace(q=2, r=3)
    for i, (name, base) in enumerate(CLOCK.items()):
        setattr(k, name, base * scale * (.955 + .06*points[:len(cells), i]))
    pc, pn, cb = cells[:, 1], cells[:, 2], cells[:, 6]
    if region == "peripheral":
        # The precursor uses fixed inhibition (0.56) and the nuclear receptor.
        source = k.v1b*(cb+.01)*(1+1.8*drive)/(k.k1b*(1+(pn/.56)**8)+cb+.01)
        return clock_rates(cells, k, source, k.k4b).ravel()
    power = 8 if region == "core" else 6
    source = (k.v1b*(cb+5*(signal/2)**power) /
              (k.k1b*(1+(pn/k.k1i)**8)+cb+5*signal**power) + drive)
    clock = clock_rates(cells[:, :7], k, source, k.k4b)
    return np.column_stack((clock, 1.5*(pc-cells[:, 7]))).ravel()


def central_hpa(state, avp):
    """Li2022 code branch, also used upstream of the Li2023 periphery."""
    crh, acth, cort, rm, gr, dr, dn = state
    return np.array([
        .381925841634067*6.53671910362268/(6.53671910362268+dn)
        - .349160115657042*crh*(1+8*avp)/(4.38751198002070+crh),
        .456119328338128*1.62794580266537*crh/(1.62794580266537+dn)
        - 1.00149445116453*acth/(.848751479345601+acth),
        .728122863970910*acth - .724499581144526*cort/(.180743285128964+cort),
        2.9*(1-dn/(26.2+dn)) - .112403101*rm,
        1.19876124*rm + .49*.57*dn - .00329*cort*gr - .0572*gr,
        .00329*cort*gr - .63*dr,
        .63*dr - .57*dn,
    ])


def precursor_rates(path, env, state, points):
    """Rebuild Li2022 and Li2023 initial forcing, topology and rate vectors."""
    has_periphery = LI23 in path.parents
    n = 200 if path.parent in (LI22, LI23) else 2
    light = float(path.parent.name != "dark")
    period, photo = (30, 10) if path.parent.name == "period30_light10" else (24, 12)
    check_values(env, dict(light=light, light_intensity=light, period=period,
                           photoperiod=photo, next_switch=photo, is_day=1, hour_scale=1))
    core = state[:8*n].reshape(n, 8)
    shell = state[8*n:32*n].reshape(3*n, 8)
    hpa = state[32*n:32*n+7]
    intra_core, intra_shell, cross = scn_graph(n, .01*(16/12)**4 if has_periphery else .3)
    vip, avp = core[:, 7], shell[:, 7]
    # Both means entering the shell use degree + 1 in the author scripts.
    rates = [
        scn_rates(core, points, "core", .25*.04*light/(.04*light+2),
                  (intra_core @ vip)/intra_core.sum(axis=1)),
        scn_rates(shell, points, "shell", (cross @ vip)/(1+cross.sum(axis=1))/150,
                  (intra_shell @ avp)/(1+intra_shell.sum(axis=1))),
        central_hpa(hpa, avp.mean()),
    ]
    if has_periphery:
        f, gr, bound, nuclear = state[32*n+7:32*n+11]
        rates.append(np.array([
            (hpa[2]-f)/.25,
            1.18*(1+15*f/(30+f))*(1.81-gr)/(.74+1.81-gr)
            - 1.52*gr/(1.05+gr) - .00329*f*gr + nuclear,
            f*gr - bound,
            bound - nuclear,
        ]))
        clocks = state[32*n+11:].reshape(1000 if n == 200 else 3, 7)
        rates.append(scn_rates(clocks, points, "peripheral", nuclear))
    return np.concatenate(rates)


def gcn2_parameters(n, env):
    """Apply the declared heterogeneity and feedback override to Table S1."""
    params = {key: np.full(n, value) for key, value in NEURON.items()}
    params["kfb"][:] = .05  # Combined and reduced tests use feedback, row 13 gives zero.
    points = qmc.Sobol(20, scramble=False).random_base2((n-1).bit_length())[:n]
    kinetics = [key for key in NEURON if key in CLOCK]
    for i, key in enumerate(kinetics):
        params[key] *= .955 + .06*points[:, i]
    for i in range(n):
        check_values(env, {f"p{i}_{key}": column[i] for key, column in params.items()})
    check_values(env, {"h_" + key: value for key, value in HPA.items()})
    return SimpleNamespace(**params)


def gcn2_signal(v, protocol):
    """Li2024 supplement equations 5–7 on the test population's fixed disk."""
    if "_uncoupled_" in protocol:
        return np.zeros_like(v)
    if "_self_" in protocol:
        return v
    if len(v) == 3:
        xy = np.array([[0., 0.], [.2, 0.], [1., 0.]])
    else:
        rng = np.random.default_rng(6302024)
        angle = rng.uniform(0., 2*np.pi, len(v))
        radius = np.sqrt(rng.random(len(v)))
        xy = np.c_[radius*np.cos(angle), radius*np.sin(angle)]
    adjacent = cdist(xy, xy) < NEURON["d"]
    return (adjacent @ v)/adjacent.sum(axis=1)


def gcn2_rates(path, env, state):
    """Li2024 supplement equations 1–22 under the indicated protocol."""
    if path.parent == LI24:
        metadata = json.loads((LI24 / "metadata.json").read_text())
        protocol = metadata["canonical_protocol"]["variant"].split("/")[-1]
    else:
        protocol = path.parent.name
    powered = protocol.startswith("inherited_clock_hypothesis_")
    if not powered and not protocol.startswith("literal_supplement_"):
        raise ValueError(f"Unknown clock interpretation: {protocol}")
    n = 500 if protocol.endswith("_combined") else 3
    inactive = protocol.endswith("_DD_inactive")
    light = float(not inactive and not protocol.endswith("_light_pulse"))
    stress = 2. if inactive else 1.
    check_values(env, dict(light_input=light, stress_input=stress))
    if "coupling_mode" in env:
        check_values(env, dict(coupling_mode=2))
    k = gcn2_parameters(n, env)
    cells = state[:-7].reshape(n, 11)
    gcn2, eif, atf, v = cells[:, :4].T
    pc, pn, cb = cells[:, 5], cells[:, 6], cells[:, 10]
    crh, acth, cort, rm, gr, dr, dn = state[-7:]
    signal = k.K*gcn2_signal(v, protocol)
    isr = np.column_stack((
        k.kGCN2*signal*(k.GCN2T-gcn2) - k.kdGCN2*gcn2,
        k.keIF*gcn2*(k.eIFT-eif) - k.kdeIF*eif,
        k.kATF*eif - k.kdATF*atf,
        k.kvs*(1+k.kfb*cort)*pc - k.kdv*v,
    ))
    activation = cb + k.vc1*atf**k.c
    source = k.v1b*activation/(k.k1b*(1+(pn/k.k1i)**k.p+activation)) + k.vl*k.lis*light
    # Eq. 12 prints k4b. Raising it to r is an alternative hypothesis.
    clock = clock_rates(cells[:, 4:], k, source, k.k4b**k.r if powered else k.k4b)
    h = SimpleNamespace(**HPA)
    hpa = [
        h.ks*stress*h.kp1*h.Kp1/(h.Kp1+dn) - h.Vd1*crh/(h.Kd1+crh)*(1+h.vcoe*(1+v.mean())),
        h.kp2*h.Kp2*crh/(h.Kp2+dn) - h.Vd2*acth/(h.Kd2+acth),
        h.kp3*acth - h.Vd3*cort/(h.Kd3+cort),
        h.ksynRm*(1-dn/(h.IC50Rm+dn)) - h.kdegRm*rm,
        h.ksynR*rm + h.rf*h.kre*dn - h.kon*cort*gr - h.kdegR*gr,
        h.kon*cort*gr - h.kT*dr,
        h.kT*dr - h.rf*h.kre*dn,
    ]
    return np.concatenate((np.column_stack((isr, clock)).ravel(), hpa))


def sbml_balances(model, env, names):
    """Accumulate the SBML stoichiometric changes in fixed unit volumes."""
    if defined(model, "rateRule") or model.find("listOfInitialAssignments") is not None:
        raise ValueError("Unexpected rate rule or initial assignment")
    for compartment in model.findall("listOfCompartments/compartment"):
        if float(compartment.get("size")) != 1 or compartment.get("constant") != "true":
            raise ValueError("Expected a fixed unit compartment")
    # All assignment rules in these networks depend only on states and parameters.
    for name, expr in defined(model, "assignmentRule").items():
        env[name] = evaluate(expr, env)
    balances = dict.fromkeys(names, 0.)
    for reaction in model.findall("listOfReactions/reaction"):
        rate = evaluate(reaction.find("kineticLaw/math"), env)
        for side, sign in (("listOfReactants", -1), ("listOfProducts", 1)):
            for ref in reaction.findall(side + "/speciesReference"):
                balances[ref.get("species")] += sign*float(ref.get("stoichiometry"))*rate
    return np.array(list(balances.values()))


def check_model(path, points):
    model = read(path)
    species = model.findall("listOfSpecies/species")
    names = [node.get("id") for node in species]
    if not names or len(set(names)) != len(names) or any(
        node.get("constant") != "false" or node.get("boundaryCondition") != "false" for node in species
    ):
        raise ValueError(f"Expected distinct dynamic species in {path}")
    env = values(model)
    initial = np.ones(len(names))
    if LI24 in path.parents:
        initial[:-7].reshape(-1, 11)[:, :3] = 0.
        initial[-4:] = [HPA["Rm0"], HPA["R0"], 0., 0.]
    check_values(env, dict(zip(names, initial)))
    # Match the source state order in the exported listOfSpecies.
    vector = np.random.default_rng(SEED).uniform(.2, 1.4, len(names))
    if LI24 in path.parents:
        expected = gcn2_rates(path, env, vector)
    else:
        expected = precursor_rates(path, env, vector, points)
    env.update(zip(names, vector))
    env["time"] = 0.
    actual = sbml_balances(model, env, names)
    error = np.abs(actual - expected)
    worst = int(error.argmax())
    if not error[worst] <= TOLERANCE:
        raise ValueError(f"{path}, {names[worst]}: expected {expected[worst]}, got {actual[worst]}")
    return {"path": str(path.relative_to(ROOT)), "states": len(names),
            "max_absolute_difference": float(error[worst]),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Optional JSON report")
    args = parser.parse_args()
    points = sobol_points()
    results = []
    for folder, count in ((LI22, 2), (LI23, 4), (LI24, 24)):
        files = sorted(folder.rglob("*.xml"))
        if len(files) != count:
            raise ValueError(f"Expected {count} exports under {folder}, got {len(files)}")
        for path in files:
            row = check_model(path, points)
            print(row["path"], row["states"], row["max_absolute_difference"], flush=True)
            results.append(row)
    report = {"status": "pass", "seed": SEED, "absolute_tolerance": TOLERANCE,
              "probe": "One uniform [0.2, 1.4) vector per file in SBML species order, initial forcing",
              "files": len(results), "balances_checked": sum(row["states"] for row in results),
              "max_absolute_difference": max(row["max_absolute_difference"] for row in results),
              "models": results}
    print(f"Passed {report['balances_checked']} balances in {len(results)} files")
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()


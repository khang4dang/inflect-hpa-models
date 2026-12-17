#!/usr/bin/env python3
"""Check source numbers, instantaneous balances and isolated drug profiles.

Run from the repository root with the dependencies in requirements.txt.
Pass --archive PATH to include Rao2019 using the published RR_Allostasis_HPA
repository ZIP or the unmodified RR_Allostasis_minimal_workspace.mat inside it.
"""
import argparse
import hashlib
import io
import json
import math
from pathlib import Path
import re
import zipfile

import libsbml as sb
import numpy as np
from scipy.io import loadmat
from scipy.linalg import expm
from scipy.optimize import minimize_scalar


DEFAULTS = {
    "rao_2017": "archive_four_stage",
    "rao_2018": "H3R_iv_zero",
    "rao_2019": "grid1_author_nominal",
    "scherholz_2020": "B3_iv_zero",
}
COUNTS = {"rao_2017": 3, "rao_2018": 27, "rao_2019": 44, "scherholz_2020": 18}
STATES = ("CRH ACTH CORT GRmRNA GR DR DRN light1 light2 light3 light4 "
          "light_effect dark1 dark2 dark3 dark4 dark5").split()
# Rounded Table 2 values used by the earlier interpretations.
HPA = dict(kp1=.3819, Vd1=.3492, Kd1=4.3875, kp2=.4561, Vd2=1.0015,
           Kd2=.8488, Vd3=.7245, Kd3=.1807)
GR = dict(receptor0=540.7, mrna0=25.8, ksyn_mrna=2.9, rf=.49, kre=.57,
          kon=.00329, kdeg_receptor=.0572, kT=.63)
LIGHT = dict(kt=.92, kus=1, hill=2, kdeg_effect=.92, keff=25)
PK = dict(ka=.42, ke=.33)
MAT_SHA256 = "839add82ceee6dce52cecc574d6923a82371f03c60e4f010b3951191f3a067b2"


def workspace(path):
    if path is None:
        return None
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            member, = [p for p in z.namelist()
                       if Path(p).name.lower() == "rr_allostasis_minimal_workspace.mat"]
            data = z.read(member)
    else:
        data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != MAT_SHA256:
        raise ValueError("Unexpected Rao2019 workspace checksum")
    return loadmat(io.BytesIO(data))


def numbers(key, name, archive):
    if key == "rao_2017" and name == DEFAULTS[key]:
        # Full-precision common rates and the first male baseline example.
        from check_rao2017 import INITIAL, STATES as species, EXAMPLES
        return dict(**dict(zip(species, INITIAL)), **LIGHT,
                    kp1=.3819258416340674, Vd1=.34916011565704164, Kd1=4.3875119800207045,
                    kp2=.4561193283381277, Vd2=1.0014944511645296, Kd2=.8487514793456011,
                    Vd3=.7244995811445261, Kd3=.1807432851289637,
                    ksyn_mrna=2.9, kdeg_mrna=.112403101, ksyn_receptor=1.19876124,
                    kdeg_receptor=.0572, kon=.00329, rf=.49, kre=.57, kT=.63,
                    IC50=26.2, KM=.1, chronic_factor=1, kstress_out=6.79, ks=40,
                    ACTH_amount=.5, stress_amount=1, light_signal=0, next_on=7, next_off=21,
                    **dict(zip(("Kp1","Kp2","kp3"),EXAMPLES["male",1])))
    if key == "rao_2017":
        return dict(**HPA, **GR, **LIGHT, kimp=.5, kstress_out=6.79, ks=40)
    if key == "rao_2018":
        # Supplement, pp. 1–2, including two initial values.
        return {**HPA, **GR, **PK, "kp1": .28643, "Kp1": 1.4911,
                "kp2": .4333, "Kp2": 4.7662, "kp3": .557, "kt_pk": 1,
                "GR": 540.7, "GR_mRNA": 25.8}
    if key == "scherholz_2020":
        # Supplementary Table 1, pp. 1–2.
        params = {**HPA, **GR, **PK, **LIGHT, "keff": 24, "kt_drug": 1}
        for old, new in [("receptor0", "GR0"), ("mrna0", "GRmRNA0"),
                         ("hill", "n"), ("kdeg_receptor", "kdeg_GR")]:
            params[new] = params.pop(old)
        return params
    # Archive arrays include unused coefficients retained with the protocols.
    row = int("grid2" in name or "_g2_" in name)
    arrays = [archive["k"].ravel(), archive["h1"].ravel(), archive["ksq"].ravel(),
              archive["nominal_grid"][row]]
    params = {k + str(i): v for k, arr in zip("khlf", arrays) for i, v in enumerate(arr)}
    states = STATES[:7] if "periodic" in name else STATES
    params.update(zip(states, archive["y0"].ravel()))
    return params


def expected(key, name, p, y, light, time):
    """Reference balances under the indicated publication or archive choices."""
    if key == "rao_2017" and name == DEFAULTS[key]:
        from check_rao2017 import STATES as species, balances
        return dict(zip(species, balances(time, [y[s] for s in species], light,
                                          p["chronic_factor"], p["Kp1"], p["Kp2"], p["kp3"])))
    r19 = key == "rao_2019"
    r18 = key == "rao_2018"
    sch = key == "scherholz_2020"
    mrna, cyt, nuc = ("GRmRNA", "DR", "DRN")
    if r18:
        mrna, cyt, nuc = "GR_mRNA", "GR_bound", "GR_bound_N"
    if sch:
        cyt, nuc = "GRbound", "GRboundN"

    if r19:
        kp1, vd1, kd1, kp2, vd2, kd2, vd3, kd3 = (
            p["k" + str(i)] for i in (0, 2, 3, 4, 5, 6, 8, 9))
        k1, k2, kp3 = p["f0"], p["f1"], p["f2"]
        translation, mrna_loss = p["h13"], p["h12"]
        nuclear_loss = .57 * (.49 if "_printed_" in name else 1)
    else:
        kp1, vd1, kd1, kp2, vd2, kd2, vd3, kd3 = (
            p[k] for k in ("kp1", "Vd1", "Kd1", "kp2", "Vd2", "Kd2", "Vd3", "Kd3"))
        k1, k2, kp3 = (p["Kp1"], p["Kp2"], p["kp3"]) if r18 else (1.5, 5, .375)
        translation, mrna_loss = .0572 * 540.7 / 25.8, 2.9 / 25.8
        nuclear_loss = .57 * (1 if name.startswith("H4A") else .49)

    effect = y.get("light_effect", 0)
    stress, forcing = 1 + 40 * y.get("stressor", 0), 0
    if "acute" in name:
        chronic = 2 if "_c2_" in name else 1
        active = float(name[-1])
        pulse = 40 * active * math.exp(-6.79 * time)
        stress = chronic + pulse * (chronic if "multiplicative" in name else 1)
    if "periodic" in name:
        arg = 1 if "_literal1_" in name else time
        forcing = float(name.rsplit("_a", 1)[1]) * (1 + math.sin(2 * math.pi * arg / 24))

    crh, acth, cort = y["CRH"], y["ACTH"], y["CORT"]
    bound = y[nuc]
    bind = .00329 * (cort + y.get("GC", 0)) * y["GR"]
    factor = 1 + (-1 if r18 else 1) * effect / (1 + effect)
    result = {
        "CRH": stress * kp1 * k1 / (k1 + bound) - vd1 * crh * factor / (kd1 + crh) + forcing,
        "ACTH": kp2 * k2 * crh / (k2 + bound) - vd2 * acth / (kd2 + acth),
        "CORT": kp3 * acth - vd3 * cort / (kd3 + cort),
        "GR": translation * y[mrna] + .49 * .57 * bound - bind - .0572 * y["GR"],
        mrna: 2.9 * (1 - bound / (26.2 + bound)) - mrna_loss * y[mrna],
        cyt: bind - .63 * y[cyt],
        nuc: .63 * y[cyt] - nuclear_loss * bound,
    }
    if key == "rao_2017":
        result["stressor"] = -6.79 * y["stressor"]
    if "acute" in name:
        result["CORT_integral"] = cort
    if "periodic" not in name:
        stages = 4 if r19 or "four_stage" in name or name.startswith(("H4", "B4")) else 3
        for chain, prev in [("light", light), ("dark", 1 - light)]:
            count = stages + int(r19 and chain == "dark")
            for i in range(1, count + 1):
                target = chain + str(i)
                result[target] = .92 * (prev - y[target])
                prev = y[target]
        bright, dark = y["light" + str(stages)], y["dark" + str(stages)]
        factor = 1 + (24 if sch else 25) * dark ** (2 if r19 else 1)
        result["light_effect"] = bright**2 / (.01 + bright**2) - .92 * effect * factor
    if r18 or sch:
        slow = "_slow_" in name
        oral = slow or "_fast_" in name
        gut = "GIT" if r18 else "GC_GIT"
        if gut in y:
            result[gut] = -.42 * y[gut] if oral else 0
        incoming = y.get(gut, 0)
        if slow or r18:
            for i in range(1, 6):
                target = "TC" + str(i)
                result[target] = incoming - y[target] if slow else 0
                if slow:
                    incoming = y[target]
        result["GC"] = -.33 * y["GC"] + (.42 * incoming if oral else 0)
    return result


def evaluate(node, variables):
    """Evaluate the subset of SBML used by the four model families."""
    kind = node.getType()
    if node.isNumber():
        return node.getValue()
    if kind == sb.AST_CONSTANT_PI:
        return math.pi
    if kind == sb.AST_NAME_TIME:
        return variables["time"]
    if node.isName():
        return variables[node.getName()]
    args = [evaluate(node.getChild(i), variables) for i in range(node.getNumChildren())]
    if kind == sb.AST_PLUS:
        return sum(args)
    if kind == sb.AST_TIMES:
        return math.prod(args)
    if kind == sb.AST_MINUS:
        return -args[0] if len(args) == 1 else args[0] - args[1]
    if kind == sb.AST_DIVIDE:
        return args[0] / args[1]
    if kind in (sb.AST_POWER, sb.AST_FUNCTION_POWER):
        return args[0] ** args[1]
    if kind == sb.AST_FUNCTION_SIN:
        return math.sin(args[0])
    if kind == sb.AST_FUNCTION_EXP:
        return math.exp(args[0])
    raise ValueError(sb.formulaToL3String(node))


def check(key, archive, rng):
    directory, = (Path(__file__).resolve().parents[1] / "models").glob(key + "_*")
    models = sorted(directory.rglob("model.ant"))
    if len(models) != COUNTS[key]:
        raise ValueError(f"Unexpected model count in {directory}")
    parameters = balances = 0
    parameter_max = derivative_max = 0.
    for path in models:
        name = path.parent.name if path.parent != directory else DEFAULTS[key]
        doc = sb.readSBML(str(path.with_suffix(".xml")))
        model = doc.getModel()
        xml = {v.id: v.value for v in model.getListOfParameters()}
        xml.update({v.id: v.initial_concentration for v in model.getListOfSpecies()})
        pattern = r"\b([A-Za-z_][A-Za-z_0-9]*)\s*=\s*([0-9e.E\-+]+)\s*;"
        ant = {k: float(v) for k, v in re.findall(pattern, path.read_text())}
        source = numbers(key, name, archive)
        for k, v in source.items():
            for actual in (ant[k], xml[k]):
                if not math.isclose(actual, v, rel_tol=1e-13, abs_tol=1e-14):
                    raise ValueError(f"{name} {k} has {actual}, expected {v}")
                parameter_max = max(parameter_max, abs(float(v) - actual))
            parameters += 1

        ids = [v.id for v in model.getListOfSpecies()]
        ids.extend(r.getVariable() for r in model.getListOfRules())
        for light, time in [(0, 0.), (1, .25), (0, 5.5), (1, 15.4)]:
            state = dict(zip(ids, rng.uniform(.02, 3, len(ids))))
            state["GR"] *= 170
            state["GR_mRNA" if key == "rao_2018" else "GRmRNA"] *= 10
            state[{"rao_2018": "GR_bound_N", "scherholz_2020": "GRboundN"}.get(key, "DRN")] *= 4
            context = {**xml, **state, "time": time, "illumination": light,
                       "light_signal": light, "light_input": light}
            if key == "rao_2017" and name == DEFAULTS[key]:
                # Check both chronic levels as well as baseline.
                context["chronic_factor"] = 1 if time < 1 else (1.5 if time < 10 else 2)
                source = dict(source, chronic_factor=context["chronic_factor"])
            rates = dict.fromkeys(ids, 0.)
            for reaction in model.getListOfReactions():
                rate = evaluate(reaction.getKineticLaw().getMath(), context)
                for part in reaction.getListOfReactants():
                    rates[part.species] -= part.stoichiometry * rate
                for part in reaction.getListOfProducts():
                    rates[part.species] += part.stoichiometry * rate
            for rule in model.getListOfRules():
                rates[rule.getVariable()] = evaluate(rule.getMath(), context)
            rhs = expected(key, name, source, state, light, time)
            if rates.keys() != rhs.keys():
                raise ValueError(f"{name} differing state sets")
            for k, v in rhs.items():
                gap = abs(float(v) - rates[k])
                if not math.isfinite(gap) or gap > 1.e-10:
                    raise ValueError(f"{name} {k} derivative error {gap}")
                derivative_max = max(derivative_max, gap)
                balances += 1
    return dict(files_per_format=len(models), source_values_per_format=parameters,
                maximum_absolute_source_difference=parameter_max,
                sbml_balance_checks=balances, maximum_absolute_balance_difference=derivative_max)


def oral_peaks(transit_count):
    """Unit dose in the gut at time zero. All remaining coordinates start at zero."""
    matrix = np.zeros((transit_count + 2, transit_count + 2))
    matrix[0, 0] = -.42
    for i in range(1, transit_count + 1):
        matrix[i, i - 1], matrix[i, i] = 1, -1
    matrix[-1, -2], matrix[-1, -1] = .42, -.33
    peak = minimize_scalar(lambda t: -expm(matrix * t)[-1, 0],
                           bounds=(0, 24), method="bounded")
    if not peak.success:
        raise RuntimeError(peak.message)
    return dict(peak_time_h=peak.x, peak_level=-peak.fun,
                auc_to_infinity=-np.linalg.inv(matrix)[-1, 0])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path)
    args = parser.parse_args()
    archive = workspace(args.archive)
    rng = np.random.default_rng(17081920)
    report = {}
    for key in DEFAULTS:
        if key == "rao_2019" and archive is None:
            report[key] = {"skipped": "Supply the published workspace with --archive"}
        else:
            report[key] = check(key, archive, rng)
    report["isolated_pk"] = {"fast": oral_peaks(0), "slow": oral_peaks(5)}
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()


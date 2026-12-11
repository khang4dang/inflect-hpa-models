#!/usr/bin/env python3
"""Rebuild fixed-graph Li2022 Antimony/SBML using bundled numeric inputs.

Run from any directory: python scripts/export_li2022.py [--size full|small|both].
Requires NumPy, SciPy, Antimony and python-libsbml. No source workspace required.
"""
import argparse
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "reference" / "li2022"))
from reference import load_inputs

CLOCK = ("PerCry_mRNA", "PERCRY", "nucPERCRY", "Bmal1_mRNA", "BMAL1", "nucBMAL1", "CLOCKBMAL1")
HPA = ("CRH", "ACTH", "CORT", "GR_mRNA", "GR", "DR", "DRN")


def state_ids(network):
    return ([f"core_{i}_{s}" for i in range(network.n_core) for s in (*CLOCK, "VIP")]
            + [f"shell_{i}_{s}" for i in range(network.n_shell) for s in (*CLOCK, "AVP")]
            + ["hpa_" + s for s in HPA])


def number(value):
    if not np.isfinite(value):
        raise ValueError("Finite coefficient required")
    return format(float(value), ".17g")


def weighted_signal(matrix, row, names):
    start, stop = matrix.indptr[row:row+2]
    return "+".join(f"{number(w)}*{names[j]}" for j, w in
                    zip(matrix.indices[start:stop], matrix.data[start:stop])) or "0"


def antimony_source(network, model_id):
    """Freeze every heterogeneous coefficient and directed coupling weight."""
    names = state_ids(network)
    lines = ["// Li and Androulakis 2022, DOI 10.3389/fendo.2022.960351.",
             "// Independent author-equation branch; fixed graph; LD12; all states initially 1.",
             "// Concentration carriers are dimensionless, NOT calibrated physiological units.",
             f"model {model_id}()", "unit hour = 3600 second;",
             "time_unit=hour; substance=dimensionless; extent=dimensionless;",
             "compartment system=1; system has dimensionless;",
             "hour_scale=1; hour_scale has hour;",
             "light_intensity=1; light_intensity has dimensionless;",
             "light=1; light has dimensionless;",
             "period=24; period has hour; photoperiod=12; photoperiod has hour;",
             "next_switch=12; next_switch has hour; is_day=1; is_day has dimensionless;"]
    lines += [f"species {s} in system; {s}=1; {s} has dimensionless;" for s in names]
    vip = [f"core_{i}_VIP" for i in range(network.n_core)]
    avp = [f"shell_{i}_AVP" for i in range(network.n_shell)]
    rates = {}
    for side, count, parameters, links, transmitter in (
            ("core", network.n_core, network.core_parameters, network.core_links, vip),
            ("shell", network.n_shell, network.shell_parameters, network.shell_links, avp)):
        for i in range(count):
            p = {key: number(value[i]) for key, value in parameters.items()}
            cell = [f"{side}_{i}_{s}" for s in CLOCK]
            m, pc, pn, bm, b, bn, cb = cell
            signal = f"{side}_{i}_intra"
            lines += [f"{signal}:={weighted_signal(links, i, transmitter)};", f"{signal} has dimensionless;"]
            if side == "core":
                external = f"{p['vl']}*light/(light+{p['Kl']})"
            else:
                inter = f"shell_{i}_core_signal"
                lines += [f"{inter}:={weighted_signal(network.core_shell_links, i, vip)};", f"{inter} has dimensionless;"]
                external = f"{number(network.kc)}*{inter}"
            equations = [
                f"{p['v1b']}*({cb}+{p['vc']}*({signal}/2)^{p['c']})/({p['k1b']}*(1+({pn}/{p['k1i']})^{p['p']})+{cb}+{p['vc']}*{signal}^{p['c']})-{p['k1d']}*{m}+{external}",
                f"{p['k2b']}*{m}^{p['q']}-({p['k2d']}+{p['k2t']})*{pc}+{p['k3t']}*{pn}",
                f"{p['k2t']}*{pc}-({p['k3t']}+{p['k3d']})*{pn}",
                f"{p['v4b']}*{pn}^{p['r']}/({p['k4b']}+{pn}^{p['r']})-{p['k4d']}*{bm}",
                f"{p['k5b']}*{bm}-({p['k5d']}+{p['k5t']})*{b}+{p['k6t']}*{bn}",
                f"{p['k5t']}*{b}-({p['k6t']}+{p['k6d']}+{p['k6p']})*{bn}+{p['k7p']}*{cb}",
                f"{p['k6p']}*{bn}-({p['k7p']}+{p['k7d']})*{cb}"]
            rates.update(zip(cell, equations))
            rates[transmitter[i]] = f"{p['kvs']}*{pc}-{p['kdv']}*{transmitter[i]}"
    lines += ["mean_shell_AVP:=(" + "+".join(avp) + f")/{network.n_shell};", "mean_shell_AVP has dimensionless;"]
    crh, acth, cort, grm, gr, dr, drn = ["hpa_" + s for s in HPA]
    rates.update(zip(["hpa_" + s for s in HPA], [
        f"0.381925841634067*6.53671910362268/(6.53671910362268+{drn})-0.349160115657042*{crh}*(1+8*mean_shell_AVP)/(4.38751198002070+{crh})",
        f"0.456119328338128*1.62794580266537*{crh}/(1.62794580266537+{drn})-1.00149445116453*{acth}/(0.848751479345601+{acth})",
        f"0.728122863970910*{acth}-0.724499581144526*{cort}/(0.180743285128964+{cort})",
        f"2.9*(1-{drn}/(26.2+{drn}))-0.112403101*{grm}",
        f"1.19876124*{grm}+0.49*0.57*{drn}-0.00329*{cort}*{gr}-0.0572*{gr}",
        f"0.00329*{cort}*{gr}-0.63*{dr}", f"0.63*{dr}-0.57*{drn}"]))
    if set(rates) != set(names):
        raise AssertionError("Incomplete state equations")
    lines += [f"{s}'=({rates[s]})/hour_scale;" for s in names]
    lines += ["light_switch: at (time>=next_switch), t0=false: "
              "light=piecewise(0,is_day>0,light_intensity), "
              "next_switch=next_switch+piecewise(period-photoperiod,is_day>0,photoperiod), "
              "is_day=1-is_day;", "end"]
    return "\n".join(lines) + "\n"


def export(size):
    import antimony
    import libsbml
    network = load_inputs(size)
    model_id = "li2022_scn_hpa_fixed_ld12" + ("_small" if size == "small" else "")
    source = antimony_source(network, model_id)
    antimony.clearPreviousLoads()
    if antimony.loadAntimonyString(source) < 0:
        raise ValueError(antimony.getLastError())
    document = libsbml.readSBMLFromString(antimony.getSBMLString(model_id))
    model = document.getModel()
    model.setTimeUnits("hour")
    model.setSubstanceUnits("dimensionless")
    model.setExtentUnits("dimensionless")
    def annotate(node):
        if node.isNumber():
            node.setUnits("dimensionless")
        for index in range(node.getNumChildren()):
            annotate(node.getChild(index))
    for rule in model.getListOfRules():
        annotate(rule.getMath())
    for event in model.getListOfEvents():
        annotate(event.getTrigger().getMath())
        for assignment in event.getListOfEventAssignments():
            annotate(assignment.getMath())
    destination = ROOT / "models" / "li_2022_scn_hpa"
    stem = "model"
    if size == "small":
        destination /= "examples"
        stem = "small"
    destination.mkdir(parents=True, exist_ok=True)
    (destination / (stem + ".ant")).write_text(source)
    (destination / (stem + ".xml")).write_text(libsbml.writeSBMLToString(document))
    print(f"Exported {network.state_count} states to {destination / stem}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", choices=("full", "small", "both"), default="both")
    args = parser.parse_args()
    for size in (("small", "full") if args.size == "both" else (args.size,)):
        export(size)

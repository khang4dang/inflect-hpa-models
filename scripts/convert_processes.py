#!/usr/bin/env python3
"""Build process models from the rate-rule reference revision of this collection."""
import argparse
import hashlib
import json
from pathlib import Path
import re

import antimony

from inflammation import CONTRASTS

ROOT = Path(__file__).resolve().parents[1]
REFERENCE = "dc571b4bda1428f08ae628699222a7a0134e0bdf"
RAO17 = "rao_2017_hpa_variability"
EARLIER_RAO17 = RAO17 + "/variants/hpa/source_three_stage"


def reference_path(path):
    """Map the former Rao2017 default to its original location in the pinned checkout."""
    return RAO17 if path == EARLIER_RAO17 else path


RATE = re.compile(r"^\s*(\w+)'\s*=\s*(.+?)\s*;\s*$")


def process_source(model_id, source):
    """Only transform the reviewed rate-rule dialect used in the reference exports."""
    if model_id.startswith(("rao_", "scherholz_")):
        from hpa_processes import processes
    elif model_id.startswith(("li_2022", "li_2023", "li_2024")):
        from network_processes import processes
    else:
        from clock_processes import processes

    lines = source.splitlines()
    rates = {}
    for line in lines:
        match = RATE.fullmatch(line)
        if match:
            name, rhs = match.groups()
            if name in rates:
                raise ValueError(f"Duplicate state {name}")
            rates[name] = rhs
    if not rates or "=>" in source:
        raise ValueError("Expected a rate-rule reference file")
    reactions = list(processes(model_id, rates))
    if model_id == "pierre_2017_hepato_hpa_renal":
        # Direct references expose the regulating species as SBML modifiers.
        aliases = dict(re.findall(r"(?m)^\s*(\w+)\s*:=\s*([^;]+);", source))
        def expand(law):
            return re.sub(r"\b\w+\b", lambda m: "(" + aliases[m[0]] + ")" if m[0] in aliases else m[0], law)
        reactions = [(name, left, right, expand(law)) for name, left, right, law in reactions]
    ids = set()
    species = set()
    for rid, left, right, law in reactions:
        if rid in ids or left == right or not law:
            raise ValueError(f"Invalid process {rid}")
        ids.add(rid)
        species.update(x for x in (left, right) if x)
    if not species or species - rates.keys():
        raise ValueError(f"Unexpected process participants {species - rates.keys()}")
    retained = rates.keys() - species
    for name in retained:
        if not (re.fullmatch(r"light\d+|dark\d+|light_effect|stressor|CORT_integral|TS[12]", name)
                or rates[name] in ("0", "0.0")):
            raise ValueError(f"Unmapped state {name} in {model_id}")
    output = []
    emitted = False
    for line in lines:
        match = RATE.fullmatch(line)
        if not match:
            output.append(line)
            if line.strip().startswith("model ") and not re.search(r"\bspecies\s+", source):
                output.append("  compartment system = 1;")
                output.extend(f"  species {name} in system;" for name in rates if name in species)
            continue
        if emitted:
            continue
        emitted = True
        output.append("\n  // Biological processes")
        for rid, left, right, law in reactions:
            arrow = f"{left} => {right}".strip()
            output.append(f"  {rid}: {arrow}; {law};")
        if retained:
            output.append("\n  // Signal dynamics and inactive protocol states")
            output.extend(f"  {name}' = {rhs};" for name, rhs in rates.items() if name in retained)
        output.append("")
    if model_id == RAO17:
        output[0] = "// Earlier paper interpretation. See MODEL_CARD.md in the Rao2017 module."
    return "\n".join(output) + "\n"


def compile_sbml(source, annotate_units=False):
    antimony.clearPreviousLoads()
    if antimony.loadAntimonyString(source) < 0:
        raise ValueError(antimony.getLastError())
    text = antimony.getSBMLString(antimony.getMainModuleName())
    if not text or "<listOfReactions>" not in text:
        raise ValueError(antimony.getLastError() or "Missing reaction network")
    return finalize_sbml(text, annotate_units)


def finalize_sbml(text, annotate_units):
    if annotate_units:
        # Preserve the dimensionless numeric coefficients of Li2022 and Li2023, including
        # those moved from rate rules to kinetic laws.
        import libsbml
        doc = libsbml.readSBMLFromString(text)
        model = doc.getModel()

        def annotate(node):
            if node.isNumber():
                node.setUnits("dimensionless")
            for i in range(node.getNumChildren()):
                annotate(node.getChild(i))

        for r in model.getListOfRules():
            annotate(r.getMath())
        for r in model.getListOfReactions():
            annotate(r.getKineticLaw().getMath())
        for event in model.getListOfEvents():
            annotate(event.getTrigger().getMath())
            for assignment in event.getListOfEventAssignments():
                annotate(assignment.getMath())
        text = libsbml.writeSBMLToString(doc)
    # Compact the indentation of large networks for repository transfer.
    if len(text) > 42_000_000:
        text = re.sub(r"(?m)^ +(?=<)", lambda m: " " * (len(m[0]) // 4), text)
    return text


def file_info(path):
    return {"sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "bytes": path.stat().st_size}


def update_provenance(folder):
    p = folder / "provenance.json"
    data = json.loads(p.read_text())
    if folder.name != RAO17:
        data["representation"] = "named reactions with protocol rules and events"
    data["rate_rule_reference_commit"] = REFERENCE
    data.pop("copied_without_equation_changes", None)
    if "exporter" in data:
        data["exporter"].update(file_info(ROOT / data["exporter"]["path"]))
    for variant in data["variants"]:
        for item in variant["files"].values():
            item.update(file_info(folder / item["path"]))
            if "serialization_adjustments" in item:
                item["serialization_adjustments"] = [
                    "Biological rates mapped to named reactions. SBML generated from process Antimony."
                ]
    p.write_text(json.dumps(data, indent=2) + "\n")


def convert(reference, model_id):
    src = reference / "models" / model_id
    dest = ROOT / "models" / model_id
    if not src.is_dir() or src.resolve() == dest.resolve():
        raise ValueError("Provide a separate checkout of the reference revision")
    if model_id == RAO17:
        # The updated default has a different biological reference from the two paper variants.
        canonical = dest / "model.ant"
        canonical.with_suffix(".xml").write_text(compile_sbml(canonical.read_text()))
    for ant in sorted(src.rglob("*.ant")):
        output = dest / ant.relative_to(src)
        if model_id == RAO17 and ant.parent == src:
            output = ROOT / "models" / EARLIER_RAO17 / "model.ant"
        source = process_source(model_id, ant.read_text())
        xml = compile_sbml(source, model_id.startswith(("li_2022", "li_2023")))
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(source)
        output.with_suffix(".xml").write_text(xml)
        print(output.relative_to(ROOT), xml.count("<reaction "), flush=True)
    update_provenance(dest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", required=True, type=Path)
    parser.add_argument("--module", action="append")
    args = parser.parse_args()
    for model_id in args.module or [p.name for p in sorted((ROOT / "models").iterdir()) if p.is_dir()]:
        if model_id in CONTRASTS:
            print(model_id, "is maintained in reaction Antimony. See scripts/inflammation.py.")
        else:
            convert(args.reference, model_id)

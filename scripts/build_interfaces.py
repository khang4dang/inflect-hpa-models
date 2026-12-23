#!/usr/bin/env python3
"""Build the same module/interface schema from each shipped SBML document."""
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

from inflammation import OUTPUTS as INFLAMMATION

ROOT = Path(__file__).resolve().parents[1]

OUTPUTS = {
    "rao_2017_hpa_variability": ["CRH", "ACTH", "CORT", "DRN"],
    "rao_2018_chronopharmacology": ["CRH", "ACTH", "CORT", "GR_bound_N", "GC"],
    "rao_2019_allostatic_hpa": ["CRH", "ACTH", "CORT", "DRN"],
    "scherholz_2020_sex_chronopharm": ["CRH", "ACTH", "CORT", "GRboundN", "GC"],
    "pierre_2017_hepato_hpa_renal": ["CRH", "ACTH", "Fcentral", "Fperiphery", "FRNcentral"],
    "li_2021_scn_hpa": ["CRH", "ACTH", "CORT", "DRN", "VIP", "AVP"],
    "li_2022_scn_hpa": ["hpa_CRH", "hpa_ACTH", "hpa_CORT", "hpa_DRN"],
    "li_2023_scn_hpa_periphery": ["hpa_CRH", "hpa_ACTH", "hpa_CORT", "hpa_FGRN", "periphery_F"],
    "lu_2024_temperature_circadian": ["mPerCry", "mBmal1", "actHSF1", "indHSP", "TS2"],
    "li_2024_gcn2_hpa": ["CRH", "ACTH", "CORT", "DRN"],
    **INFLAMMATION,
}
FINITE_SCHEDULES = {"rao_2018_chronopharmacology": 72, "rao_2019_allostatic_hpa": 120, "li_2024_gcn2_hpa": 48}


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def build_one(folder):
    model_id = folder.name
    xml = folder / "model.xml"
    root = ET.parse(xml).getroot()
    ns = {"s": root.tag.split("}")[0][1:]}
    model = root.find("s:model", ns)
    rates = [r.attrib["variable"] for r in model.findall("s:listOfRules/s:rateRule", ns)]
    assignments = [r.attrib["variable"] for r in model.findall("s:listOfRules/s:assignmentRule", ns)]
    targets = sorted({a.attrib["variable"] for a in model.findall("s:listOfEvents/s:event/s:listOfEventAssignments/s:eventAssignment", ns)})
    records = {}
    for category, child in (("parameter", "listOfParameters/parameter"), ("species", "listOfSpecies/species"), ("compartment", "listOfCompartments/compartment")):
        for node in model.findall("s:" + child.replace("/", "/s:"), ns):
            sid = node.attrib["id"]
            records[sid] = {"id": sid, "sbml_type": category, "attributes": dict(node.attrib), "event_managed": sid in targets}
    reactions = model.findall("s:listOfReactions/s:reaction", ns)
    participants = {ref.get("species") for reaction in reactions
                    for side in ("listOfReactants", "listOfProducts")
                    for ref in reaction.findall(f"s:{side}/s:speciesReference", ns)}
    if not reactions or participants.intersection(rates + assignments):
        raise ValueError(f"Invalid process states in {model_id}")
    reaction_states = [key for key in records if key in participants]
    states = reaction_states + rates
    for sid in states + assignments + OUTPUTS[model_id]:
        if sid not in records:
            raise ValueError(f"Unknown declared symbol {model_id}: {sid}")
    dynamic_ids = set(states + assignments)
    interface = {"schema_version": "1.0", "model_id": model_id, "sbml_model_id": model.attrib["id"], "time": {"source_unit": "hour", "sbml_declared_unit": model.get("timeUnits")}, "states": [records[x] for x in states], "assignment_variables": [records[x] for x in assignments], "parameters": [v for k, v in records.items() if k not in dynamic_ids], "event_targets": targets, "event_count": len(model.findall("s:listOfEvents/s:event", ns)), "units_note": "SBML attributes and initial values are preserved for the exported protocol, using the source model’s numerical scales."}
    interface.update(reaction_count=len(reactions), rate_rule_targets=rates)
    write_json(folder / "interface.json", interface)
    metadata = json.loads((folder / "metadata.json").read_text())
    provenance_path = folder / "provenance.json"
    provenance = json.loads(provenance_path.read_text()) if provenance_path.exists() else {}
    unit_note = metadata["units"]["physical_mapping"]
    outputs = [{"id": sid, "units": records[sid]["attributes"].get("units", records[sid]["attributes"].get("substanceUnits", "not_declared")), "interpretation": "Model state; see MODEL_CARD.md for its biological meaning and numerical scale."} for sid in OUTPUTS[model_id]]
    for output in outputs:
        if output["id"] in ("CORT", "hpa_CORT"):
            output["interpretation"] = metadata["cort_identity"]
    module = {"schema_version": "1.0", "model_id": model_id, "name": metadata.get("short_name", model_id), "files": {"antimony": "model.ant", "sbml": "model.xml", "interface": "interface.json", "model_card": "MODEL_CARD.md", "metadata": "metadata.json"}, "sha256": {name: hashlib.sha256((folder / name).read_bytes()).hexdigest() for name in ("model.ant", "model.xml")}, "sbml": {"level": int(root.get("level")), "version": int(root.get("version")), "model_id": model.attrib["id"]}, "state_count": len(states), "time_unit": "hour", "outputs": outputs, "initialization": "Use the shipped initial values at time 0. They are protocol-specific.", "schedule": {"type": "finite" if model_id in FINITE_SCHEDULES else "recurring_or_static", "max_supported_time_hours": FINITE_SCHEDULES.get(model_id), "note": "The runner checks requested duration against finite event schedules. Simulation test durations are recorded in the verification reports."}, "scope": provenance.get("canonical_scope", metadata["implementation_scope"]), "units_note": unit_note, "status": {"full_paper_replication": False, "clinical_validation": False, "scientific_status": metadata["scientific_status"], "packaging_validation": "See ../../docs/validation_report.json and model-specific validation.json where present."}, "composition": {"independent_module": True, "automatic_physiological_coupling_supported": False, "namespace": model_id, "note": "Modules retain original internal identifiers. Use separate simulator instances; explicit unit, hormone-identity and feedback mappings are required before composition."}}
    protocol_dir = ROOT / "protocols" / model_id
    schedules = sorted(p.parent.name for p in protocol_dir.glob("*/model.ant"))
    module["files"].update(comparison="COMPARISON.md", study_protocols=f"../../protocols/{model_id}/README.md")
    module["study_protocols"] = schedules
    module.update(reaction_count=len(reactions), reaction_species_count=len(reaction_states),
                  rate_rule_count=len(rates))
    if model_id in INFLAMMATION:
        module["files"]["verification"] = "../../docs/inflammation_checks.json"
        module["files"]["replication"] = "comparison/replay.py"
        module["composition"]["note"] = "Use each study's own reference state and normalization."
        for output in outputs:
            output["interpretation"] = metadata["output_meanings"][output["id"]]
    write_json(folder / "module.json", module)
    return {"id": model_id, "collection": "inflammation" if model_id in INFLAMMATION else "hpa", "name": module["name"], "path": "models/" + model_id, "module": "models/" + model_id + "/module.json", "states": len(states), "reactions": len(reactions), "rate_rules": len(rates), "formats": ["Antimony", "SBML"], "scope": module["scope"], "study_protocols": schedules, "comparison": f"models/{model_id}/COMPARISON.md"}


if __name__ == "__main__":
    modules = []
    for model_id in OUTPUTS:
        folder = ROOT / "models" / model_id
        if not (folder / "model.xml").is_file():
            raise FileNotFoundError(f"Missing export for {model_id}")
        modules.append(build_one(folder))
    write_json(ROOT / "catalog.json", {"schema_version": "1.0", "snapshot_date": json.loads((ROOT/"docs/model_status.json").read_text())["snapshot_date"], "models": modules})
    print(f"Built interfaces for {len(modules)} modules")

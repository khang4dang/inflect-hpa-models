#!/usr/bin/env python3
"""Build a local, checksummed upload archive; never contacts GitHub."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

from inflammation import CONTRASTS

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED_PARTS = {".git", ".venv", "venv", "__pycache__", ".pytest_cache", "outputs", "output", "results_local", "build", "dist", "local_inputs", "source_pdfs_private", "logs"}
ALLOWED_EXTENSIONS = {".ant", ".xml", ".json", ".md", ".py", ".txt"}
SYNTHETIC_ARRAYS = {"reference/li2022/" + n + ".npz" for n in ("full_inputs", "full_reference_rhs", "small_inputs", "small_reference_rhs")}
SECRET_MARKERS = re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{50,}")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


RAO_PANELS = {"models/rao_2017_hpa_variability/comparison/simulation_fig" + str(n) + ".png"
              for n in (*range(3, 14), "S1", "S2", "S3")}
RAO_PANELS.update(f"models/rao_2017_hpa_variability/comparison/original_figS{i}.png" for i in range(1, 4))
RAO_PANELS.add("models/rao_2017_hpa_variability/comparison/rk4.c")


def collect():
    paths = []
    for p in sorted(ROOT.rglob("*")):
        rel = p.relative_to(ROOT)
        if any(part in EXCLUDED_PARTS for part in rel.parts):
            continue
        if p.is_symlink():
            raise ValueError(f"Symlinks are not allowed in the release: {rel}")
        if not p.is_file() or p.name in {".gitkeep", "AGENTS.md", "release_manifest.json"}:
            continue
        if rel.as_posix() not in {".gitignore", "LICENSE"} and p.suffix not in ALLOWED_EXTENSIONS and rel.as_posix() not in SYNTHETIC_ARRAYS | RAO_PANELS and not re.fullmatch(r"models/[a-z0-9_]+/comparison/(?:original|simulation)_fig[SA]?[0-9]+[a-z]?\.png", rel.as_posix()):
            raise ValueError(f"Unreviewed file type: {rel}")
        if SECRET_MARKERS.search(p.read_bytes()):
            raise ValueError(f"Credential marker found; inspect locally: {rel}")
        paths.append(p)
    return paths


def check_study_files():
    """Require every protocol to have matching documentation and reproducible checks."""
    from check_comparisons import main as check_comparisons

    check_comparisons()
    index = json.loads((ROOT/"catalog.json").read_text())["models"]
    report = json.loads((ROOT/"docs/study_protocols.json").read_text())
    checked = {r["module"]: r for r in report["protocols"]}
    files = set()
    for model in index:
        folder = ROOT / model["path"]
        module = json.loads((folder/"module.json").read_text())
        sub = ROOT / "protocols" / model["id"]
        if (not model["study_protocols"] or model["study_protocols"] != module["study_protocols"]
                or not (sub/"README.md").is_file()
                or (folder/module["files"]["study_protocols"]).resolve() != sub/"README.md"):
            raise ValueError(f"Missing study links for {folder}")
        for slug in model["study_protocols"]:
            key = model["id"] + "/" + slug
            files.add(key)
            row = checked[key]
            if row["status"] != "pass" or not row["counts"]["reactions"]:
                raise ValueError(f"Unverified study protocol {key}")
            for fmt,ext in [("antimony","ant"),("sbml","xml")]:
                if sha(sub/slug/("model."+ext)) != row["sha256"][fmt]:
                    raise ValueError(f"Stale study check {key}/{fmt}")
            if "trajectory" in row:
                if row["trajectory"]["max_scaled_difference"] > report["trajectory_tolerance"]:
                    raise ValueError(f"Study trajectory failed {key}")
            else:
                stats = json.loads((ROOT/"protocols"/row["full_network_check"]).read_text())[slug]
                error = stats.get("max_scaled_gap",stats.get("max_scaled_error"))
                if stats["states"] != row["states"] or error is None or error > 1e-6:
                    raise ValueError(f"Full trajectory failed {key}")
    if report["status"] != "pass" or files != set(checked) or len(files) != report["pairs"]:
        raise ValueError("Incomplete study protocol coverage")
    for ext in ("ant","xml"):
        if {str(p.parent.relative_to(ROOT/"protocols")) for p in (ROOT/"protocols").rglob("*."+ext)} != files:
            raise ValueError(f"Unregistered study export: {ext}")
    example = json.loads((ROOT/"docs/example_check.json").read_text())
    for kind,ext in [("antimony","ant"),("sbml","xml")]:
        path = ROOT/"models/li_2022_scn_hpa/examples"/("small."+ext)
        if example["status"] != "pass" or example["sha256"][kind] != sha(path):
            raise ValueError(f"Stale example verification: {path}")


def check_modules():
    if not (ROOT / "LICENSE").is_file():
        raise ValueError("Missing repository LICENSE")
    catalog = json.loads((ROOT / "catalog.json").read_text())
    ids = [model["id"] for model in catalog["models"]]
    if (len(ids) != len(set(ids)) or not set(CONTRASTS).issubset(ids) or
            set(ids) != {p.parent.name for p in (ROOT/"models").glob("*/model.ant")}):
        raise ValueError("The model catalog and exported modules differ")
    for model in catalog["models"]:
        folder = ROOT / model["path"]
        module = json.loads((folder / "module.json").read_text())
        for name in ("model.ant", "model.xml"):
            if sha(folder / name) != module["sha256"][name]:
                raise ValueError(f"Stale module hash: {folder.name}/{name}")
        for name in ("MODEL_CARD.md", "metadata.json", "interface.json"):
            if not (folder / name).is_file():
                raise ValueError(f"Missing module component: {folder.name}/{name}")
    for name in ("docs/process_comparison.json", "docs/validation_report.json", "docs/smoke_report.json", "models/li_2022_scn_hpa/validation.json"):
        report = json.loads((ROOT / name).read_text())
        if report.get("status") != "pass":
            raise ValueError(f"Required check not passing: {name}")
    validation = json.loads((ROOT / "docs/validation_report.json").read_text())
    expected_pairs = {p.parent.relative_to(ROOT / "models").as_posix() for p in (ROOT / "models").rglob("model.ant")}
    if {r["module"] for r in validation["modules"]} != expected_pairs:
        raise ValueError("Export validation coverage does not match the packaged pairs")
    for record in validation["modules"]:
        folder = ROOT / "models" / record["module"]
        for key, name in (("antimony", "model.ant"), ("sbml", "model.xml")):
            if sha(folder / name) != record["sha256"][key]:
                raise ValueError(f"Stale export validation: {record['module']}/{name}")
    balances = json.loads((ROOT / "docs/process_comparison.json").read_text())
    replays = json.loads((ROOT/"docs/inflammation_replays.json").read_text())
    if (replays["status"] != "pass" or set(replays["studies"]) != set(CONTRASTS)
            or replays["script_sha256"] != sha(ROOT/"scripts/check_inflammation_replays.py")):
        raise ValueError("Refresh the inflammation figure comparisons")
    for key, record in replays["studies"].items():
        if record["status"] != "pass" or not record["plots"]:
            raise ValueError(f"Unverified figures for {key}")
        for name, expected_hash in record["sha256"].items():
            if sha(ROOT / name) != expected_hash:
                raise ValueError(f"Stale replication files for {name}")
    current = json.loads((ROOT/"docs/inflammation_checks.json").read_text())
    expected = {f"models/{key}" for key in CONTRASTS}
    expected.update(f"protocols/{key}/{name}" for key, (name, _) in CONTRASTS.items())
    if (current["status"] != "pass" or {r["path"] for r in current["cases"]} != expected or
            current["script_sha256"] != sha(ROOT/"scripts/check_inflammation.py")):
        raise ValueError("Incomplete or outdated inflammation checks")
    for row in current["cases"]:
        if row["status"] != "pass" or set(row["sha256"]) != {"model.ant","model.xml"}:
            raise ValueError("Invalid inflammation check")
        for name, digest in row["sha256"].items():
            if sha(ROOT / row["path"] / name) != digest:
                raise ValueError(f"Stale inflammation check for {row['path']}")
    covered = {ROOT / entry["path"] for entry in balances["models"]}
    covered.update(ROOT/"models"/key/"model.xml" for key in CONTRASTS)
    if covered != set((ROOT / "models").rglob("*.xml")):
        raise ValueError("Process comparison coverage does not match the packaged exports")
    for result in balances["models"]:
        if not result["reactions"] or sha(ROOT / result["path"]) != result["sha256"]:
            raise ValueError(f"Missing or stale process comparison: {result['path']}")
    smoke = json.loads((ROOT / "docs/smoke_report.json").read_text())
    for record in smoke["models"]:
        for name in ("model.ant", "model.xml"):
            if sha(ROOT / "models" / record["model_id"] / name) != record["sha256"][name]:
                raise ValueError(f"Stale trajectory smoke check: {record['model_id']}/{name}")
    network = json.loads((ROOT / "docs/network_balances.json").read_text())
    checked = {row["path"]: row["sha256"] for row in network["models"]}
    required = {row["path"]: row["sha256"] for row in balances["models"]
                if row["path"].startswith(("models/li_2022_", "models/li_2023_", "models/li_2024_"))}
    if network["status"] != "pass" or checked != required:
        raise ValueError("Stale network balance checks")
    extended = json.loads((ROOT / "docs/protocol_checks.json").read_text())
    selected = {str(Path(row["path"]).parent.relative_to("models")): row for row in balances["models"]
                if row["states"] < 100 and Path(row["path"]).name == "model.xml"}
    tested = {r["model_id"] for r in extended["models"] if not r.get("overrides")}
    if (tested != selected.keys() or extended["status"] != "pass"
            or extended["reference_commit"] != balances["reference_commit"]):
        raise ValueError("Incomplete protocol coverage or inconsistent reference")
    for row in extended["models"]:
        key = row["model_id"]
        if row["status"] != "pass" or row.get("rate_rule_sha256", row.get("reference_sha256")) != selected[key]["reference_sha256"]:
            raise ValueError(f"Unverified protocol scenario for {key}")
        for name in ("model.ant", "model.xml"):
            if sha(ROOT / "models" / key / name) != row["sha256"][name]:
                raise ValueError(f"Stale protocol evidence for {key}/{name}")
    rao = json.loads((ROOT / "docs/rao2017_checks.json").read_text())
    rao_id = "rao_2017_hpa_variability"
    if (rao["status"] != "pass" or len(rao["examples"]) != 6 or
            selected[rao_id]["reference_sha256"] != sha(ROOT / "scripts/check_rao2017.py")):
        raise ValueError("Missing or stale Rao2017 reference checks")
    for name in ("model.ant", "model.xml"):
        if rao["sha256"][name] != sha(ROOT / "models" / rao_id / name):
            raise ValueError(f"Stale Rao2017 verification for {name}")
    population = json.loads((ROOT / "docs/rao2017_population.json").read_text())
    if (population["status"] != "pass" or population["sha256"] != rao["sha256"]
            or sum(row["n"] for row in population["groups"]) != 37372):
        raise ValueError("Missing or stale Rao2017 population comparison")
    cohorts = json.loads((ROOT / "docs/rao2017_cohorts.json").read_text())
    surfaces = json.loads((ROOT / "docs/rao2017_surfaces.json").read_text())
    if (cohorts["status"] != "pass" or cohorts["sha256"] != rao["sha256"]
            or [(g["chronic_factor"], g["individuals"]) for g in cohorts["groups"]]
            != [(1.5, 836), (2, 1530)]):
        raise ValueError("Missing or stale Rao2017 Figure 12 comparison")
    if (surfaces["status"] != "pass"
            or [(g["chronic_factor"], g["figure12_count"], g["figure10_count"]) for g in surfaces["groups"]]
            != [(1.5, 836, 3956), (2, 1530, 8546)]):
        raise ValueError("Missing Rao2017 Figure 12 to Figure 10 surface check")
    individuals = json.loads((ROOT / "docs/rao2017_individuals.json").read_text())
    if (individuals["status"] != "pass" or individuals["sha256"] != rao["sha256"]
            or [(g["sex"], g["individuals"], g["samples"]) for g in individuals["groups"]]
            != [("male", 50, 12000), ("female", 50, 12000)]):
        raise ValueError("Missing or stale Rao2017 untreated individual comparison")
    sampling = json.loads((ROOT / "docs/rao2017_sampling.json").read_text())
    if (sampling["status"] != "pass" or len(sampling["blocks"]) != 11
            or sampling["rows"] != 39738 or sampling["withheld_rows"] != 26490):
        raise ValueError("Incomplete Rao2017 sampling reconstruction")
    li2022 = json.loads((ROOT / "models/li_2022_scn_hpa/validation.json").read_text())
    for name, expected in li2022["files"].items():
        if sha(ROOT / name) != expected:
            raise ValueError(f"Stale Li2022 validation: {name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    destination = args.output.resolve()
    if ROOT == destination.parent or ROOT in destination.parents:
        parser.error("Write the archive outside the repository to avoid recursive packaging")
    check_modules()
    check_study_files()
    paths = collect()
    catalog = json.loads((ROOT / "catalog.json").read_text())
    manifest = {"schema_version": "1.0", "snapshot_date": catalog["snapshot_date"], "intended_repository": "khang4dang/inflect-mechanistic-models", "model_count": len(catalog["models"]), "paired_exports": len([f for f in paths if f.suffix==".ant"]), "scope": "Systemic inflammation, HPA and circadian models in reaction-based Antimony and SBML with protocol variants, figure and table comparisons, simulation summaries, reproducibility checks and reviewed synthetic Li2022 fixtures", "files": [{"path": p.relative_to(ROOT).as_posix(), "bytes": p.stat().st_size, "sha256": sha(p)} for p in paths]}
    manifest_path = ROOT / "release_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destination, "x", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for p in paths + [manifest_path]:
            archive.write(p, "inflect-mechanistic-models/" + p.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(destination) as archive:
        bad = archive.testzip()
        if bad:
            raise ValueError(f"Corrupted archive member: {bad}")
        for record in manifest["files"]:
            data = archive.read("inflect-mechanistic-models/" + record["path"])
            if hashlib.sha256(data).hexdigest() != record["sha256"]:
                raise ValueError(f"Archive hash mismatch: {record['path']}")
    receipt = {"archive": str(destination), "bytes": destination.stat().st_size, "sha256": sha(destination), "files": len(paths) + 1, "models": manifest["model_count"], "zip_crc_and_all_file_hashes": "pass"}
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Refresh the SBML inventories and verification tables in the model cards."""
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

from inflammation import CONTRASTS

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
INDEX = re.compile(r"^(core_|shell_|peripheral_|cell)(\d+)_")
GROUPS = {"core_": "SCN core", "shell_": "SCN shell", "peripheral_": "Peripheral clocks",
          "cell": "Neurons", "": "Shared"}
BEGIN = "<!-- begin generated inventory -->"
END = "<!-- end generated inventory -->"


def read(path):
    return json.loads(path.read_text())


def table(headers, rows):
    def line(fields):
        return "| " + " | ".join(map(str, fields)) + " |"
    return "\n".join([line(headers), line(["---"] * len(headers)), *map(line, rows)])


def ids(names):
    return ", ".join(f"`{name}`" for name in names) or "—"


def verify_hash(path, expected):
    if sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"Stale evidence for {path}")


def inventory(folder):
    model = ET.parse(folder / "model.xml").find("{*}model")
    symbols = {}
    for tag, field in (("Species", "species"), ("Parameters", "parameter")):
        for element in model.findall(f"{{*}}listOf{tag}/{{*}}{field}"):
            symbols[element.get("id")] = element.attrib
    rules = [r.get("variable") for r in model.findall("{*}listOfRules/{*}rateRule")]
    reactions, participants = {}, set()
    for r in model.findall("{*}listOfReactions/{*}reaction"):
        roles = []
        for part in ("Reactants", "Products", "Modifiers"):
            refs = r.findall(f"{{*}}listOf{part}/*")
            if any(float(node.get("stoichiometry", "1")) != 1 for node in refs):
                raise ValueError(f"Unexpected stoichiometry in {r.get('id')}")
            names = tuple(node.get("species") for node in refs)
            if part != "Modifiers":
                participants.update(names)
            roles.append(names)
        reactions[r.get("id")] = roles
    initial = {}
    for key in [k for k in symbols if k in participants] + rules:
        attr = symbols[key]
        initial[key] = next(attr[field] for field in ("initialConcentration", "initialAmount", "value")
                            if field in attr)
    ant = (folder / "model.ant").read_text()
    expressions = dict(re.findall(r"(?m)^\s*(\w+)'\s*=\s*([^;]+);", ant))
    if set(rules) != expressions.keys() or participants.intersection(rules):
        raise ValueError(f"Inconsistent rule targets in {folder.name}")
    if set(re.findall(r"(?m)^\s*(\w+):[^;\n]*=>", ant)) != reactions.keys():
        raise ValueError(f"Inconsistent reaction identifiers in {folder.name}")
    return initial, reactions, expressions


def group_keys(names):
    groups = defaultdict(lambda: defaultdict(list))
    for name in names:
        match = INDEX.match(name)
        key = (match[1], int(match[2])) if match else ("", 0)
        groups[key[0]][key[1]].append(name)
    return groups


def indexed(name):
    return INDEX.sub(r"\1{i}_", name)


def summarize(states, reactions, rules):
    """Only collapse identical cell layouts. Preserve the full identifiers on linked pages."""
    cells, fluxes = group_keys(states), group_keys(reactions)
    if cells.keys() != fluxes.keys():
        raise ValueError("Unexpected cell groups")
    for group in sorted(cells, key=lambda name: list(GROUPS).index(name)):
        indices = sorted(cells[group])
        if indices != list(range(len(indices))) or indices != sorted(fluxes[group]):
            raise ValueError(f"Unexpected {group} cell range")
        for i in indices:
            state_rows = [(indexed(key), states[key], "Rate rule" if key in rules else "Reactions")
                          for key in cells[group][i]]
            reaction_rows = [(indexed(key), *(ids(indexed(n) for n in role) for role in reactions[key]))
                             for key in fluxes[group][i]]
            if i == 0:
                first = state_rows, reaction_rows
            elif first != (state_rows, reaction_rows):
                raise ValueError(f"Cell {group}{i} needs its own inventory")
        yield group, indices, cells[group], fluxes[group], first


def pages(folder, group, indices, state_ids, reaction_ids):
    directory = folder / "inventory"
    directory.mkdir(exist_ok=True)
    links = []
    for start in range(0, len(indices), 200):
        block = indices[start:start+200]
        label = f"{block[0]}–{block[-1]}"
        path = directory / f"{group.rstrip('_')}-{block[0]}-{block[-1]}.md"
        links.append(f"[{label}]({path.relative_to(folder)})")
        text = [f"# {read(folder / 'module.json')['name']} · {GROUPS[group]} {label}",
                "[Model card](../MODEL_CARD.md) · [Antimony](../model.ant) · [SBML](../model.xml)",
                "Each cell is listed with its complete state and reaction identifiers. "
                "The initial values, reaction participants and modifiers are given in the model card."]
        for i in block:
            text.append(f"## {group}{i}")
            for title, names in (("States", state_ids[i]), ("Reactions", reaction_ids[i])):
                text.append(f"**{title}**\n\n~~~text\n" + "\n".join(names) + "\n~~~")
        path.write_text("\n\n".join(text) + "\n")
    return " · ".join(links)


def inventory_text(folder, entry, data):
    states, reactions, rules = data
    if tuple(map(len, (states, reactions, rules))) != tuple(entry[k] for k in ("states", "reactions", "rate_rules")):
        raise ValueError(f"Catalog mismatch in {folder}")
    interface = read(folder / "interface.json")
    if {s["id"] for s in interface["states"]} != states.keys():
        raise ValueError(f"State mismatch in {folder}")
    groups = list(summarize(states, reactions, rules))
    parts = ["## Default model inventory",
             table(["States", "Reaction species", "Reactions", "Rate rules", "Assignment rules", "Events"],
                   [[f"{n:,}" for n in (len(states), len(states)-len(rules), len(reactions),
                                        len(rules), len(interface["assignment_variables"]), interface["event_count"])]]),
             "Each state is counted once. Rate-rule targets are included in the state count. "
             "Assignment rules compute derived quantities, and events apply scheduled changes."]
    if len(groups) > 1:
        parts.append("### Cell index")
        parts.append("Replace `{i}` with any integer in the inclusive range shown. "
                     "For example, `" + indexed(next(iter(states))) + "` starts with `" +
                     next(iter(states)) + "`. Each link opens a complete list of individual identifiers.")
        rows = []
        for group, indices, cell_states, cell_rx, (ss, rr) in groups:
            if group:
                rows.append([GROUPS[group], f"{len(indices):,}", len(ss), len(rr),
                             pages(folder, group, indices, cell_states, cell_rx)])
        parts.append(table(["Population", "Cells", "States per cell", "Reactions per cell",
                            "All IDs by cell index"], rows))
    for title, headers, pos in (("States", ["State ID", "Initial value", "Updated by"], 0),
                                ("Reactions", ["Reaction ID", "Reactant", "Product", "SBML modifiers"], 1)):
        parts.append("### " + title)
        if title == "Reactions":
            parts.append("A dash marks an empty role. Modifiers influence the rate without being consumed. "
                         "Kinetic laws are listed by reaction ID in [model.ant](model.ant).")
        for group, indices, _, _, data in groups:
            if len(groups) > 1:
                span = f" · i = 0–{indices[-1]}" if group else ""
                parts.append(f"#### {GROUPS[group]} {title.lower()}{span}")
            parts.append(table(headers, [[f"`{key}`", *rest] for key, *rest in data[pos]]))
    parts.append("### Rate rules")
    parts.append(table(["State ID", "Derivative per hour"], [[f"`{k}`", f"`{v}`"] for k,v in rules.items()])
                 if rules else "None. All state derivatives are determined by reaction stoichiometry and kinetic laws.")
    return parts


def variants(folder, rows, default):
    """List variant counts and identify changes in states, reactions and rate-rule targets."""
    baseline = [set(default[0]), set(default[1]), set(default[2])]
    groups = defaultdict(list)
    for row in rows:
        path = (ROOT / row["path"]).relative_to(folder)
        if path == Path("model.xml"):
            continue
        ant = (folder / path.with_suffix(".ant")).read_text()
        rates = set(re.findall(r"(?m)^\s*(\w+)'\s*=", ant))
        reactions = re.findall(r"(?m)^\s*(\w+):\s*(\w*)\s*=>\s*(\w*)\s*;", ant)
        ids_rx = {rid for rid, _, _ in reactions}
        states = rates | {key for _, left, right in reactions for key in (left, right) if key}
        counts = (row["states"], row["reactions"], row["retained_rate_rules"])
        if tuple(map(len, (states, ids_rx, rates))) != counts:
            raise ValueError(f"Variant inventory mismatch in {path}")
        notes = []
        if len(baseline[0]) > 100 and states != baseline[0]:
            if not states <= baseline[0] or not ids_rx <= baseline[1] or rates:
                raise ValueError(f"Unexpected reduced model in {path}")
            population = group_keys(states)
            for group in GROUPS:
                mapping = population.get(group)
                if not mapping:
                    continue
                if group:
                    if set(mapping) != set(range(len(mapping))):
                        raise ValueError(f"Nonconsecutive cell indices in {path}")
                    notes.append(f"{GROUPS[group]} 0–{len(mapping)-1}")
            for original, included in zip(baseline, (states, ids_rx, rates)):
                keep = {k for k in original if not INDEX.match(k) or
                        int(INDEX.match(k)[2]) < len(population[INDEX.match(k)[1]])}
                if keep != included:
                    raise ValueError(f"Unlisted reduced-network IDs in {path}")
            notes.append("Shared IDs are retained")
        else:
            for category, original, included in zip(("states", "reactions", "rule targets"), baseline,
                                                    (states, ids_rx, rates)):
                if included - original:
                    notes.append(f"Added {category} {ids(sorted(included-original))}")
                if original - included:
                    notes.append(f"Removed {category} {ids(sorted(original-included))}")
        label = str(path.parent).removeprefix("variants/") if path.stem == "model" else "Small example"
        groups[counts, tuple(notes)].append(f"[{label}]({path.with_suffix('.ant')})")
    if not groups:
        return []
    lines = ["### Other protocols", "<details>", "<summary>Show protocol files and inventory differences</summary>",
             "Counts are per file. Protocols with the same state IDs, reaction IDs and rate-rule targets are grouped. "
             "Each link opens the corresponding Antimony file for the exact rate laws, inputs and events."]
    for (counts, notes), links in groups.items():
        lines.append(f"**{counts[0]:,} states · {counts[1]:,} reactions · {counts[2]:,} rate rules**")
        lines.append(". ".join(notes) + "." if notes else "Identifiers match the default model.")
        lines.append(" · ".join(links))
    return lines + ["</details>"]


def reference_error(record):
    key = "max_scaled_reference_difference" if "reference" in record else "max_scaled_rate_rule_difference"
    return record[key]


def rao2017_examples(folder):
    report = read(DOCS / "rao2017_checks.json")
    if report["status"] != "pass" or len(report["examples"]) != 6:
        raise ValueError("Missing Rao2017 example checks")
    for name in ("model.ant", "model.xml"):
        verify_hash(folder / name, report["sha256"][name])
    rows = []
    scores = []
    for case in report["examples"]:
        curve = case["reference_cort"]
        rows.append([case["sex"].title(), f"{case['chronic_factor']}×",
                     *(f"{curve[k]:.5f}" for k in ("mean", "A", "peak_h")),
                     "Yes" if case["within_table_1"] else "No",
                     *(f"{case[k+'_reference_delta_auc']:.5f}" for k in ("ACTH", "stress"))])
        scores.extend([case["antimony"], case["sbml"]])
    metrics = [
        ("Untreated trajectory", "Scaled", max(x["baseline_max_scaled_error"] for x in scores)),
        ("Fitted CORT features", "Absolute", max(x["feature_max_abs_error"] for x in scores)),
        ("Pre-pulse agreement with control", "Scaled", max(x[k]["pre_event_max_scaled_error"] for x in scores for k in ("ACTH", "stress"))),
        ("Post-pulse trajectory", "Scaled", max(x[k]["response_max_scaled_error"] for x in scores for k in ("ACTH", "stress"))),
        ("Four-hour CORT ΔAUC", "Absolute", max(x[k]["delta_auc_abs_error"] for x in scores for k in ("ACTH", "stress")))]
    if any(value > report["tolerance"] for _, _, value in metrics):
        raise ValueError("Rao2017 comparison outside tolerance")
    return ["### Long-run and challenge checks",
            "The first archived example for each sex and chronic condition was run in both formats. "
            "For each example, an untreated run and two independent noon challenges were simulated through hour 4,824. "
            "All 36 CVODE runs agreed with [independent LSODA calculations](../../scripts/check_rao2017.py) "
            "within the 1e-6 tolerance. [Inputs and per-run errors](../../docs/rao2017_checks.json)",
            table(["Comparison", "Error measure", "Maximum difference"],
                  [[name, metric, f"{v:.4g}"] for name, metric, v in metrics]),
            "Each row is one example. A fixed 24-hour cosine was fitted to 96 quarter-hour CORT samples "
            "starting at hour 4,800. The table shows the reference values. The Table 1 column tests "
            "the three rhythm criteria. The last two columns give the four-hour CORT response to each pulse.",
            table(["Sex", "CRH factor", "Mean", "A", "Peak (h)", "Table 1", "ACTH ΔAUC", "Stress ΔAUC"], rows)]


def check_text(folder, entries, balances, smoke, reference, tolerance, protocols):
    """Publish only checks that match the files currently in the collection."""
    for row in entries:
        for ext, key in (("ant", "antimony"), ("xml", "sbml")):
            verify_hash(ROOT / "models" / row["module"] / f"model.{ext}", row["sha256"][key])
        if row["status"] != "pass" or row["issues"] or row["warnings"]:
            raise ValueError(f"Review export evidence for {row['module']}")
    for row in balances:
        verify_hash(ROOT / row["path"], row["sha256"])
    n = len(entries)
    default = next(row for row in balances if ROOT / row["path"] == folder / "model.xml")
    maximum = max(row["max_scaled_difference"] for row in balances)
    count = sum(row["states"] for row in balances) * 4
    coverage = f"all {n} pairs" if n > 1 else "the default pair"
    parts = ["## Verification", "### Current reaction files",
             f"**Format checks passed for {coverage}.** "
             "Antimony was compiled and compared with the paired SBML. The [export report](../../docs/validation_report.json) "
             "covers species, reaction participants, modifiers, kinetic laws, initial values, rules and events. "
             "No errors or warnings were recorded in these checks.",
             f"**All {count:,} derivative comparisons passed.** Reaction balances were compared with the "
             f"[original rate rules](https://github.com/khang4dang/inflect-mechanistic-models/tree/{reference}/models/{folder.name}) "
             "at the initial state and three seeded test states. The [balance report](../../docs/process_comparison.json) "
             "uses the absolute difference divided by one plus the absolute reference value."]
    archive = folder.name == "rao_2017_hpa_variability"
    if archive:
        verify_hash(ROOT / default["reference"], default["reference_sha256"])
        parts[-1] = (f"**All {count:,} derivative comparisons passed.** The default was checked against "
                     "[independent balances](../../scripts/check_rao2017.py). Both earlier formulations were "
                     f"checked against their [original rate rules](https://github.com/khang4dang/inflect-mechanistic-models/tree/{reference}/models/{folder.name}). "
                     "The initial state and three seeded states were tested. The [balance report](../../docs/process_comparison.json) "
                     "scales each absolute difference by one plus the absolute reference value.")
    metrics = [["Default model", default["states"] * 4, default["max_scaled_difference"]]]
    if len(balances) > 1:
        metrics.append([f"Default and {len(balances)-1} additional " + ("export" if len(balances) == 2 else "exports"), count, maximum])
    parts.append(table(["Scope", "Comparisons", "Largest scaled difference", "Tolerance"],
                       [[name, f"{number:,}", f"{error:.4g}", f"{tolerance:g}"] for name, number, error in metrics]))
    if smoke:
        rows = []
        for item in smoke:
            path = (ROOT / "models" / item["model_id"]).relative_to(folder)
            for name, digest in item["sha256"].items():
                verify_hash(folder / path / name, digest)
            if item["status"] != "pass":
                raise ValueError(f"Review trajectory evidence for {path}")
            label = "Default model" if path == Path(".") else f"[{path.name}]({path}/model.ant)"
            rows.append([label, item["states"], item["horizon_hours"], item["samples"],
                         f"{item['max_scaled_format_difference']:.4g}", f"{reference_error(item):.4g}"])
        source = "independent LSODA" if archive else "original rate-rule"
        parts += ["**Trajectory comparisons passed.** All states were sampled every 15 minutes in CVODE. "
                  "The [trajectory report](../../docs/smoke_report.json) records the largest scaled differences "
                  f"between formats (tolerance 1e-7) and against the {source} trajectories (tolerance 1e-6).",
                  table(["Protocol", "States", "Hours", "Samples", "Between formats", "Against reference" if archive else "Against original"], rows)]
    if protocols:
        unique = {row["model_id"] for row in protocols}
        for row in protocols:
            for name, digest in row["sha256"].items():
                verify_hash(ROOT / "models" / row["model_id"] / name, digest)
        fmt = max(r["max_scaled_format_difference"] for r in protocols)
        original = max(reference_error(r) for r in protocols)
        hours = ", ".join(f"{h:,}" for h in sorted({r["horizon_hours"] for r in protocols}))
        parts.extend(["### Extended protocol checks",
                      "The [extended comparison](../../docs/protocol_checks.json) used the same sampling "
                      "interval and tolerances. Each scenario includes all dynamic states.",
                      table(["Exports", "Scenarios", "Duration (h)", "Between formats", "Against reference" if archive else "Against original"],
                            [[len(unique), len(protocols), hours, f"{fmt:.4g}", f"{original:.4g}"]])])
    if archive:
        parts.extend(rao2017_examples(folder))
    if (folder / "validation.json").exists():
        evidence = read(folder / "validation.json")
        for path, digest in evidence["files"].items():
            verify_hash(ROOT / path, digest)
        if evidence["status"] != "pass":
            raise ValueError("Review Li2022 verification")
        full, small = evidence["full"], evidence["small_trajectory"]
        parts += [f"**Independent Li2022 checks passed.** For all {full['states']:,} states, "
                  f"the {full['rhs_comparisons']} independent derivative fixtures gave a maximum absolute difference "
                  f"of {full['sbml_vs_archival_rhs_max_abs']:.4g}. Internal SBML consistency was checked on the full network. "
                  "The [71-state example](examples/small.ant) passed all libSBML consistency categories. "
                  f"Over {small['hours']} hours and {small['sample_count']} samples, the maximum normalized difference "
                  f"between RoadRunner CVODE and SciPy DOP853 was {small['max_normalized_error']:.4g}. "
                  "Light transitions were checked at hours 12, 24, 36 and 48. "
                  "[Test results](validation.json) · [Reference inputs](../../reference/li2022/README.md)"]
    return parts


def write_inflammation_inventory(entry):
    folder = ROOT / entry["path"]
    card = folder / "MODEL_CARD.md"
    text = card.read_text()
    if BEGIN not in text:
        text = text.rstrip() + "\n\n" + BEGIN + END + "\n"
    first, rest = text.split(BEGIN)
    _, last = rest.split(END)
    data = inventory_text(folder, entry, inventory(folder))
    report = read(DOCS / "inflammation_checks.json")
    case = next(row for row in report["cases"] if row["path"] == entry["path"])
    for name, digest in case["sha256"].items():
        verify_hash(folder / name, digest)
    data.append("### Numerical agreement between implementations")
    data.append(f"All {case['states']} states were compared at {case['samples']} times over 24 hours. "
                f"The largest scaled difference between Antimony and SBML was {case['max_scaled_format_error']:.3g}. "
                f"Against separately coded balances integrated with DOP853, the maximum was "
                f"{case['max_scaled_reference_error']:.3g}. [Numerical checks](../../docs/inflammation_checks.json) "
                "· [Comparison with the paper](COMPARISON.md)")
    card.write_text(first + BEGIN + "\n\n" + "\n\n".join(data) + "\n\n" + END + last)


def main():
    exports = read(DOCS / "validation_report.json")
    balances = read(DOCS / "process_comparison.json")
    smoke = read(DOCS / "smoke_report.json")
    extended = read(DOCS / "protocol_checks.json")
    if any(report["status"] != "pass" for report in (exports, balances, smoke, extended)):
        raise ValueError("Resolve failed verification checks before refreshing the cards")
    for entry in read(ROOT / "catalog.json")["models"]:
        folder = ROOT / entry["path"]
        if entry["id"] in CONTRASTS:
            write_inflammation_inventory(entry)
            continue
        files = [r for r in balances["models"] if r["path"].startswith(entry["path"] + "/")]
        checks = [r for r in exports["modules"] if r["module"].split("/")[0] == entry["id"]]
        runs = [r for r in smoke["models"] if r["model_id"].split("/")[0] == entry["id"]]
        if {ROOT / r["path"] for r in files} != set(folder.rglob("*.xml")) or not checks:
            raise ValueError(f"Missing evidence for {folder}")
        card = folder / "MODEL_CARD.md"
        before, rest = card.read_text().split(BEGIN)
        _, after = rest.split(END)
        data = inventory(folder)
        parts = inventory_text(folder, entry, data)
        parts += variants(folder, files, data)
        protocols = [r for r in extended["models"] if r["model_id"].split("/")[0] == entry["id"]]
        parts += check_text(folder, checks, files, runs, balances["reference_commit"],
                            balances["tolerance"], protocols)
        card.write_text(before + BEGIN + "\n\n" + "\n\n".join(parts) + "\n\n" + END + after)
        print(entry["name"], *(len(items) for items in data), flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Check SBML against pinned equations or the independent Rao2017 balances."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import random
import xml.etree.ElementTree as ET

from inflammation import CONTRASTS
from convert_processes import ROOT, REFERENCE, EARLIER_RAO17, RAO17

TOLERANCE = 1e-11
TIMES = (0., 4.25, 11.5, 18.75)


def evaluate(node, values):
    """Evaluate the MathML subset in this collection, without executing model text."""
    tag = node.tag
    if tag == "ci":
        return values[node.text.strip()]
    if tag == "cn":
        if node.get("type") == "e-notation":
            return float(node.text.strip() + "e" + node[0].tail.strip())
        return float(node.text)
    if tag == "csymbol" and node.get("definitionURL", "").endswith("/time"):
        return values["time"]
    if tag == "pi":
        return math.pi
    if tag == "math":
        return evaluate(node[0], values)
    if tag == "piecewise":
        for piece in node:
            if piece.tag == "otherwise" or evaluate(piece[1], values):
                return evaluate(piece[0], values)
    if tag == "apply":
        op = node[0].tag
        args = [evaluate(c, values) for c in node[1:]]
        if op == "plus":
            return sum(args)
        if op == "minus":
            return -args[0] if len(args) == 1 else args[0] - args[1]
        if op == "times":
            return math.prod(args)
        if op == "power":
            return args[0] ** args[1]
        if op == "divide":
            return args[0] / args[1]
        if op == "sin":
            return math.sin(args[0])
        if op == "exp":
            return math.exp(args[0])
        if op == "gt":
            return args[0] > args[1]
        if op == "eq":
            return args[0] == args[1]
    raise ValueError(f"Unsupported expression {ET.tostring(node, encoding='unicode')[:150]}")


def read(path):
    doc = ET.parse(path)
    for el in doc.iter():
        el.tag = el.tag.split("}")[-1]
        if el.text:
            el.text = el.text.strip()
        el.tail = None
    return doc.find("model")


def values(model):
    result = {}
    for node in model.findall("listOfParameters/parameter"):
        if "value" in node.attrib:
            result[node.get("id")] = float(node.get("value"))
    for node in model.findall("listOfSpecies/species"):
        result[node.get("id")] = float(node.get("initialConcentration", node.get("initialAmount")))
    return result


def defined(model, path):
    return {node.get("variable"): node.find("math") for node in model.findall("listOfRules/" + path)}


def signature(node):
    return ET.tostring(node) if node is not None else None


def compare(old_file, new_file):
    old, new = read(old_file), read(new_file)
    if old.get("id") != new.get("id"):
        raise ValueError("Model identifier changed")
    for tag in ("listOfEvents", "listOfInitialAssignments", "listOfUnitDefinitions"):
        if signature(old.find(tag)) != signature(new.find(tag)):
            raise ValueError(f"{tag} changed: {new_file}")
    for attr in ("timeUnits", "substanceUnits", "extentUnits"):
        if old.get(attr) != new.get(attr):
            raise ValueError(f"{attr} changed")
    old_init, new_init = values(old), values(new)
    if old_init.keys() != new_init.keys():
        raise ValueError(f"Changed initialization targets: {old_init.keys() ^ new_init.keys()}")
    for name, value in old_init.items():
        if not math.isclose(new_init[name], value, rel_tol=1e-12, abs_tol=1e-14):
            raise ValueError(f"Changed initial value for {name}")
    for c in new.findall("listOfCompartments/compartment"):
        if float(c.get("size")) != 1 or c.get("constant") != "true":
            raise ValueError("Expected fixed unit-size compartments")
    assignments = defined(old, "assignmentRule")
    actual = defined(new, "assignmentRule")
    if assignments.keys() != actual.keys() or any(signature(v) != signature(actual[k]) for k, v in assignments.items()):
        raise ValueError(f"Assignment rules changed: {new_file}")
    expected = defined(old, "rateRule")
    rules = defined(new, "rateRule")
    fluxes = []
    involved = set()
    for reaction in new.findall("listOfReactions/reaction"):
        changes = []
        for label, sign in (("listOfReactants", -1), ("listOfProducts", 1)):
            for ref in reaction.findall(label + "/speciesReference"):
                name = ref.get("species")
                involved.add(name)
                changes.append((name, sign * float(ref.get("stoichiometry"))))
        fluxes.append((changes, reaction.find("kineticLaw/math")))
    if not fluxes or involved & rules.keys() or (involved | rules.keys()) != expected.keys():
        raise ValueError(f"State coverage changed: {new_file}")
    for species in new.findall("listOfSpecies/species"):
        if species.get("id") in involved and (species.get("boundaryCondition") != "false"
                                              or species.get("constant") != "false"):
            raise ValueError("Reaction species cannot be fixed")
    worst = 0.
    rng = random.Random(20261215)
    for t in TIMES:
        env = dict(old_init, time=t)
        if t:
            for name in expected:
                env[name] = rng.uniform(0.15, 1.25)
        # Assignment rules are identical. Resolve their dependencies by identifier.
        remaining = assignments.copy()
        while remaining:
            count = len(remaining)
            for name, mathml in list(remaining.items()):
                try:
                    env[name] = evaluate(mathml, env)
                except KeyError:
                    continue
                del remaining[name]
            if len(remaining) == count:
                raise ValueError(f"Unresolved assignments: {list(remaining)[:3]}")
        result = dict.fromkeys(involved, 0.)
        result.update({key: evaluate(expr, env) for key, expr in rules.items()})
        for changes, law in fluxes:
            rate = evaluate(law, env)
            for name, coeff in changes:
                result[name] += coeff * rate
        for name, expr in expected.items():
            base = evaluate(expr, env)
            error = abs(result[name] - base) / (1 + abs(base))
            if not math.isfinite(error) or error > TOLERANCE:
                raise ValueError(f"Balance mismatch in {new_file}: {name} at {t}: {base} vs {result[name]}")
            worst = max(worst, error)
    return {"path": str(new_file.relative_to(ROOT)), "states": len(expected), "reactions": len(fluxes),
            "retained_rate_rules": len(rules), "max_scaled_difference": worst,
            "reference_sha256": hashlib.sha256(old_file.read_bytes()).hexdigest(),
            "sha256": hashlib.sha256(new_file.read_bytes()).hexdigest()}


def archive_comparison(path):
    """The new default differs intentionally from both paper interpretations."""
    import check_rao2017 as ref
    model = read(path)
    initial = values(model)
    species = [s.get("id") for s in model.findall("listOfSpecies/species")]
    if set(species) != set(ref.STATES) or defined(model, "rateRule"):
        raise ValueError("Unexpected Rao2017 species or rules")
    reactions = model.findall("listOfReactions/reaction")
    rng = random.Random(20261215)
    worst = 0.
    for t in TIMES:
        env = dict(initial, time=t)
        if t:
            env.update({name: rng.uniform(.15, 1.25) for name in species})
        env["light_signal"] = int(7 <= t < 21)
        expected = ref.balances(t, [env[k] for k in ref.STATES], env["light_signal"],
                                1, *ref.EXAMPLES["male", 1])
        actual = dict.fromkeys(species, 0.)
        for reaction in reactions:
            rate = evaluate(reaction.find("kineticLaw/math"), env)
            for group, sign in (("listOfReactants", -1), ("listOfProducts", 1)):
                for part in reaction.findall(group + "/speciesReference"):
                    actual[part.get("species")] += sign * rate * float(part.get("stoichiometry"))
        for key, base in zip(ref.STATES, expected):
            gap = abs(actual[key] - base) / (1 + abs(base))
            if not math.isfinite(gap) or gap > TOLERANCE:
                raise ValueError(f"Rao2017 balance mismatch for {key} at {t}")
            worst = max(worst, gap)
    return {"path": str(path.relative_to(ROOT)), "states": len(species),
            "reactions": len(reactions), "retained_rate_rules": 0, "max_scaled_difference": worst,
            "reference": "scripts/check_rao2017.py",
            "reference_sha256": hashlib.sha256(Path(ref.__file__).read_bytes()).hexdigest(),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    reference = args.reference.resolve()
    before = sorted(p.relative_to(reference) for p in (reference / "models").rglob("*.xml"))
    after = sorted(p.relative_to(ROOT) for p in (ROOT / "models").rglob("*.xml")
                   if p.relative_to(ROOT / "models").parts[0] not in CONTRASTS)
    current = Path("models") / RAO17 / "model.xml"
    earlier = Path("models") / EARLIER_RAO17 / "model.xml"
    if sorted([earlier, *before]) != after or current not in before:
        raise ValueError("Different export sets")
    results = [archive_comparison(ROOT / current)]
    for path in before:
        results.append(compare(reference / path, ROOT / (earlier if path == current else path)))
        print(path, results[-1]["max_scaled_difference"], flush=True)
    write_report(results, args.output)


def write_report(results, output):
    # Use repository path order for reproducible variant tables on every platform.
    results = sorted(results, key=lambda row: row["path"])
    report = {"status": "pass", "reference_commit": REFERENCE, "pairs_including_example": len(results),
              "probes": "Initial state and three seeded positive state vectors at varying times",
              "balances_checked": sum(m["states"] for m in results) * len(TIMES),
              "tolerance": TOLERANCE, "metric": "abs(reaction balance - reference) / (1 + abs(reference))",
              "max_scaled_difference": max(m["max_scaled_difference"] for m in results), "models": results}
    output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

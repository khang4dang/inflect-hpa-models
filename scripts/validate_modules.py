#!/usr/bin/env python3
"""Check packaged Antimony/SBML agreement without running simulations.

Requires antimony and python-libsbml.  This is an export consistency check,
not a test of biological validity, source-paper replication, or units.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import sys

import antimony
import libsbml


INITIAL_REL_TOL = 1e-12
INITIAL_ABS_TOL = 1e-14


def ast_signature(node):
    """Normalize serialization details, not algebraically different laws."""
    if node is None:
        return None
    if node.isNumber():
        if node.isInteger():
            value = float(node.getInteger())
        elif node.isRational():
            value = node.getNumerator() / node.getDenominator()
        else:
            value = node.getReal()
        return ("number", value.hex())
    kind = node.getType()
    if kind == libsbml.AST_FUNCTION_POWER:
        kind = libsbml.AST_POWER
    children = [ast_signature(node.getChild(i)) for i in range(node.getNumChildren())]
    if kind in (libsbml.AST_PLUS, libsbml.AST_TIMES,
                libsbml.AST_LOGICAL_AND, libsbml.AST_LOGICAL_OR):
        flattened = []
        for child in children:
            if child is not None and child[0] == kind and child[1] == node.getName():
                flattened.extend(child[2])
            else:
                flattened.append(child)
        children = flattened
    return (kind, node.getName(), tuple(children))


def _initial(item, value_getter, is_set_getter):
    return getattr(item, value_getter)() if getattr(item, is_set_getter)() else None


def _species_initial(item):
    if item.isSetInitialConcentration():
        return ("concentration", item.getInitialConcentration())
    if item.isSetInitialAmount():
        return ("amount", item.getInitialAmount())
    return ("unset", None)


def _formula(node):
    return libsbml.formulaToL3String(node) if node is not None else None


def semantic_inventory(model):
    """Extract simulation-relevant core SBML definitions for comparison."""
    exact, initial, formulas = {}, {}, {}

    def put_math(key, node):
        exact[key] = ast_signature(node)
        formulas[key] = _formula(node)

    exact["model.id"] = model.getId()
    for label, items in (
        ("compartments", model.getListOfCompartments()),
        ("species", model.getListOfSpecies()),
        ("parameters", model.getListOfParameters()),
        ("functions", model.getListOfFunctionDefinitions()),
        ("events", model.getListOfEvents()),
        ("reactions", model.getListOfReactions()),
        ("unit_definitions", model.getListOfUnitDefinitions()),
    ):
        exact[f"ids.{label}"] = tuple(sorted(item.getId() for item in items))
    for c in model.getListOfCompartments():
        key = f"compartment.{c.getId()}"
        exact[key] = (c.getConstant(), c.getSpatialDimensions(), c.getUnits())
        initial[key] = _initial(c, "getSize", "isSetSize")
    for s in model.getListOfSpecies():
        key = f"species.{s.getId()}"
        kind, value = _species_initial(s)
        exact[key] = (s.getCompartment(), s.getBoundaryCondition(), s.getConstant(),
                      s.getHasOnlySubstanceUnits(), s.getSubstanceUnits(),
                      s.getConversionFactor(), kind)
        initial[key] = value
    for p in model.getListOfParameters():
        key = f"parameter.{p.getId()}"
        exact[key] = (p.getConstant(), p.getUnits())
        initial[key] = _initial(p, "getValue", "isSetValue")
    for u in model.getListOfUnitDefinitions():
        exact[f"unit_definition.{u.getId()}"] = tuple(sorted(
            (v.getKind(), v.getExponent(), v.getScale(), v.getMultiplier())
            for v in u.getListOfUnits()))
    for f in model.getListOfFunctionDefinitions():
        put_math(f"function.{f.getId()}", f.getMath())
    rule_keys = Counter()
    for r in model.getListOfRules():
        key = f"rule.{r.getElementName()}.{r.getVariable()}"
        rule_keys[key] += 1
        put_math(f"{key}.{rule_keys[key]}", r.getMath())
    exact["rule.targets"] = tuple(sorted(rule_keys.items()))
    for a in model.getListOfInitialAssignments():
        put_math(f"initial_assignment.{a.getSymbol()}", a.getMath())
    exact["initial_assignment.targets"] = tuple(sorted(
        a.getSymbol() for a in model.getListOfInitialAssignments()))
    for i, c in enumerate(model.getListOfConstraints()):
        put_math(f"constraint.{i}", c.getMath())
    for e in model.getListOfEvents():
        key = f"event.{e.getId()}"
        exact[key] = e.getUseValuesFromTriggerTime()
        trigger = e.getTrigger()
        exact[f"{key}.trigger_flags"] = (
            (trigger.getInitialValue(), trigger.getPersistent()) if trigger else None)
        put_math(f"{key}.trigger", trigger.getMath() if trigger else None)
        for part in ("Delay", "Priority"):
            value = getattr(e, "get" + part)()
            put_math(f"{key}.{part.lower()}", value.getMath() if value else None)
        exact[f"{key}.assignment_targets"] = tuple(sorted(
            a.getVariable() for a in e.getListOfEventAssignments()))
        for a in e.getListOfEventAssignments():
            put_math(f"{key}.assignment.{a.getVariable()}", a.getMath())
    for r in model.getListOfReactions():
        key = f"reaction.{r.getId()}"
        exact[key] = (r.getReversible(), r.getFast(), r.getCompartment())
        for label, refs in (("reactants", r.getListOfReactants()),
                            ("products", r.getListOfProducts())):
            exact[f"{key}.{label}"] = tuple(sorted(
                (v.getId(), v.getSpecies(), v.getStoichiometry(), v.getConstant(),
                 repr(ast_signature(v.getStoichiometryMath().getMath()))
                 if v.isSetStoichiometryMath() else None) for v in refs))
        exact[f"{key}.modifiers"] = tuple(sorted(
            (v.getId(), v.getSpecies()) for v in r.getListOfModifiers()))
        law = r.getKineticLaw()
        put_math(f"{key}.kinetic_law", law.getMath() if law else None)
        if law:
            params = list(law.getListOfLocalParameters()) + list(law.getListOfParameters())
            exact[f"{key}.local_parameter_ids"] = tuple(sorted(p.getId() for p in params))
            for p in params:
                name = f"{key}.local_parameter.{p.getId()}"
                exact[name] = p.getUnits()
                initial[name] = _initial(p, "getValue", "isSetValue")
    return exact, initial, formulas


def _same_initial(a, b):
    if a is None or b is None:
        return a is b
    return math.isfinite(a) and math.isfinite(b) and math.isclose(
        a, b, rel_tol=INITIAL_REL_TOL, abs_tol=INITIAL_ABS_TOL)


def compare_models(compiled, shipped):
    left, left_initial, left_formula = semantic_inventory(compiled)
    right, right_initial, right_formula = semantic_inventory(shipped)
    issues = []
    for key in sorted(set(left) | set(right)):
        if left.get(key) != right.get(key):
            issue = {"code": "definition_mismatch", "location": key}
            if key in left_formula or key in right_formula:
                issue.update(antimony=left_formula.get(key), sbml=right_formula.get(key))
            else:
                issue.update(antimony=left.get(key), sbml=right.get(key))
            issues.append(issue)
    for key in sorted(set(left_initial) | set(right_initial)):
        if not _same_initial(left_initial.get(key), right_initial.get(key)):
            issues.append({"code": "initial_value_mismatch", "location": key,
                           "antimony": left_initial.get(key), "sbml": right_initial.get(key)})
    warnings = []
    for attribute in ("TimeUnits", "SubstanceUnits", "ExtentUnits", "LengthUnits",
                      "AreaUnits", "VolumeUnits", "ConversionFactor"):
        a, b = getattr(compiled, "get" + attribute)(), getattr(shipped, "get" + attribute)()
        if a != b:
            record = {"code": "model_attribute_mismatch", "location": attribute,
                      "antimony": a, "sbml": b}
            # Earlier exporters added global units to SBML after translation.
            # Record this omission explicitly rather than claiming unit equivalence.
            if not a and b and attribute.endswith("Units"):
                warnings.append(record)
            else:
                issues.append(record)
    return issues, warnings


def _sbml_diagnostics(doc):
    diagnostics = []
    for index in range(doc.getNumErrors()):
        error = doc.getError(index)
        diagnostics.append({"id": error.getErrorId(), "severity": error.getSeverityAsString(),
                            "message": error.getMessage().strip()})
    return diagnostics


def _metadata_output_ids(metadata):
    outputs = metadata.get("outputs", [])
    if isinstance(outputs, dict):
        outputs = [dict(value, id=key) if isinstance(value, dict) else key
                   for key, value in outputs.items()]
    result = []
    for output in outputs:
        if isinstance(output, str):
            result.append(output)
        elif isinstance(output, dict):
            result.append(output.get("sbml_id", output.get("id", output.get("symbol"))))
        else:
            result.append(None)
    return result


def _json_safe(value):
    """Keep failure reports valid JSON even when malformed inputs contain NaN."""
    if isinstance(value, float) and not math.isfinite(value):
        return str(value)
    if isinstance(value, dict):
        return {key: _json_safe(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_safe(item) for item in value]
    return value


def validate_module(directory, *, label=None, require_metadata=True):
    directory = Path(directory)
    result = {"module": label or directory.name, "status": "fail", "issues": [], "warnings": []}
    paths = {"antimony": directory / "model.ant", "sbml": directory / "model.xml"}
    for kind, path in paths.items():
        if not path.is_file():
            result["issues"].append({"code": "missing_file", "file": path.name})
    if result["issues"]:
        return result
    result["sha256"] = {kind: hashlib.sha256(path.read_bytes()).hexdigest()
                        for kind, path in paths.items()}
    try:
        antimony.clearPreviousLoads()
        if antimony.loadAntimonyString(paths["antimony"].read_text()) < 0:
            result["issues"].append({"code": "antimony_compile_error",
                                     "message": antimony.getLastError()})
            return result
        main_id = antimony.getMainModuleName()
        compiled_text = antimony.getSBMLString(main_id)
        if not compiled_text:
            raise ValueError("Antimony compilation returned no SBML")
        docs = {"antimony": libsbml.readSBMLFromString(compiled_text),
                "sbml": libsbml.readSBMLFromFile(str(paths["sbml"]))}
        result["sbml_diagnostics"] = {}
        for kind, doc in docs.items():
            doc.checkInternalConsistency()
            diagnostics = _sbml_diagnostics(doc)
            result["sbml_diagnostics"][kind] = diagnostics
            for error in diagnostics:
                if error["severity"] in ("Error", "Fatal"):
                    result["issues"].append({"code": "sbml_error", "source": kind, **error})
            if doc.getModel() is None:
                raise ValueError(f"{kind}: missing SBML model")
        compiled, shipped = docs["antimony"].getModel(), docs["sbml"].getModel()
        issues, warnings = compare_models(compiled, shipped)
        result["issues"].extend(issues)
        result["warnings"].extend(warnings)
        result["model_id"] = shipped.getId()
        result["counts"] = {"species": shipped.getNumSpecies(),
                            "parameters": shipped.getNumParameters(),
                            "rules": shipped.getNumRules(), "events": shipped.getNumEvents(),
                            "reactions": shipped.getNumReactions()}
        metadata_path = directory / "module.json"
        if metadata_path.exists():
            metadata = json.loads(metadata_path.read_text())
            outputs = _metadata_output_ids(metadata)
            for output in outputs:
                if not isinstance(output, str) or shipped.getElementBySId(output) is None:
                    result["issues"].append({"code": "unknown_metadata_output", "output": output})
            result["metadata_outputs_checked"] = outputs
        elif require_metadata:
            result["warnings"].append({"code": "module_metadata_missing"})
        result["status"] = "pass" if not result["issues"] else "fail"
    except Exception as error:
        result["issues"].append({"code": "validation_exception",
                                 "type": type(error).__name__, "message": str(error)})
    finally:
        antimony.clearPreviousLoads()
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--module", action="append", help="Validate selected folder name; repeatable")
    parser.add_argument("--all-variants", action="store_true",
                        help="Also check every model.ant/model.xml pair under each variants/ folder")
    parser.add_argument("--output", type=Path, help="Write the JSON report to this path")
    args = parser.parse_args(argv)
    model_root = args.root / "models"
    directories = ([model_root / name for name in args.module] if args.module else
                   sorted(p for p in model_root.iterdir() if p.is_dir() and not p.name.startswith(".")))
    results = []
    for directory in directories:
        print(f"Checking {directory.name}", file=sys.stderr, flush=True)
        result = validate_module(directory)
        results.append(result)
        print(f"  {result['status']}: {len(result['issues'])} issues, "
              f"{len(result['warnings'])} warnings", file=sys.stderr, flush=True)
        if args.all_variants and (directory / "variants").exists():
            variants = sorted({path.parent for pattern in ("model.ant", "model.xml")
                               for path in (directory / "variants").rglob(pattern)})
            for variant in variants:
                label = variant.relative_to(model_root).as_posix()
                print(f"Checking {label}", file=sys.stderr, flush=True)
                result = validate_module(variant, label=label, require_metadata=False)
                results.append(result)
                print(f"  {result['status']}: {len(result['issues'])} issues, "
                      f"{len(result['warnings'])} warnings", file=sys.stderr, flush=True)
    passed = sum(result["status"] == "pass" for result in results)
    report = {
        "check": "antimony_sbml_export_consistency",
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "status": "pass" if results and passed == len(results) else "fail",
        "passed": passed, "total": len(results),
        "canonical_modules": len(directories),
        "variants_checked": len(results) - len(directories),
        "versions": {"antimony": getattr(antimony, "__version__", "unknown"),
                     "libsbml": libsbml.getLibSBMLDottedVersion()},
        "scope": "Compile Antimony; SBML parsing/internal consistency; identifiers, initial values, equations, rules, reactions, events and declared output IDs.",
        "not_checked": ["ODE trajectories", "biological validity", "paper replication",
                        "physical unit consistency", "scientific equivalence of different protocols",
                        "publication permissions"],
        "initial_value_tolerance": {"relative": INITIAL_REL_TOL, "absolute": INITIAL_ABS_TOL},
        "modules": results,
    }
    content = json.dumps(_json_safe(report), indent=2, allow_nan=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(content)
    else:
        print(content, end="")
    return 0 if report["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Compare all-state trajectories from both formats and the rate-rule reference."""
import argparse
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

import antimony
import numpy as np
import roadrunner

from inflammation import CONTRASTS
from convert_processes import REFERENCE, ROOT, RAO17, reference_path

# Exercise protocol transitions that are absent from the baseline runs.
VARIANTS = {
    "rao_2018_chronopharmacology/variants/protocols/H4R_fast_daily": 72,
    "rao_2018_chronopharmacology/variants/protocols/H3R_slow_cessation": 72,
    "scherholz_2020_sex_chronopharm/variants/protocols/B3_slow_daily4": 48,
    "li_2023_scn_hpa_periphery/variants/small_verified/LD12": 49,
    "li_2024_gcn2_hpa/variants/small_events/inherited_clock_hypothesis_pool_changes": 48,
}


def simulate(source, hours, selections, parameters=None):
    runner = roadrunner.RoadRunner(source)
    for name, value in (parameters or {}).items():
        runner[name] = value
    runner.integrator.relative_tolerance = 1e-9
    runner.integrator.absolute_tolerance = 1e-11
    runner.integrator.maximum_num_steps = 100000
    trace = np.asarray(runner.simulate(0, hours, hours * 4 + 1, selections=selections))
    if trace.shape != (hours * 4 + 1, len(selections)) or not np.isfinite(trace).all():
        raise ValueError("Incomplete or non-finite trajectory")
    np.testing.assert_allclose(trace[:, 0], np.arange(hours * 4 + 1) / 4, rtol=0, atol=1e-8)
    return trace


def check(path, hours, reference, parameters=None, verify=None, signals=()):
    folder = ROOT / "models" / path
    if (folder / "interface.json").exists():
        interface = json.loads((folder / "interface.json").read_text())
        states = [s["id"] for s in interface["states"]]
    else:
        doc = ET.parse(folder / "model.xml")
        states = [s.get("id") for s in doc.findall(".//{*}species")
                  if s.get("boundaryCondition") == "false"]
        states += [s.get("variable") for s in doc.findall(".//{*}rateRule")]
    selections = ["time", *states, *signals]
    antimony.clearPreviousLoads()
    if antimony.loadAntimonyFile(str(folder / "model.ant")) < 0:
        raise RuntimeError(antimony.getLastError())
    converted = antimony.getSBMLString(antimony.getMainModuleName())
    def run(source):
        data = simulate(source, hours, selections, parameters)
        if verify:
            verify({key: data[:, i] for i, key in enumerate(selections)})
        return data

    ant = run(converted)
    sbml = run(str(folder / "model.xml"))
    error = float(np.max(np.abs(ant - sbml) / (1 + np.abs(sbml))))
    passed = bool(np.isfinite(error) and error <= 1e-7)
    result = {"model_id": path, "states": len(states), "horizon_hours": hours,
              "samples": len(sbml), "max_scaled_format_difference": error, "tolerance": 1e-7,
              "sha256": {name: hashlib.sha256((folder / name).read_bytes()).hexdigest()
                         for name in ("model.ant", "model.xml")}}
    if signals:
        result["additional_signals"] = list(signals)
    if parameters:
        result["overrides"] = parameters
    if reference and path not in CONTRASTS:
        if path == RAO17:
            import check_rao2017 as ref
            baseline = Path(ref.__file__)
            before = ref.reference_trace(hours, selections, parameters)
            result["reference"] = "scripts/check_rao2017.py"
            metric, digest = "max_scaled_reference_difference", "reference_sha256"
        else:
            baseline = reference / "models" / reference_path(path) / "model.xml"
            before = run(str(baseline))
            metric, digest = "max_scaled_rate_rule_difference", "rate_rule_sha256"
        difference = float(np.max(np.abs(sbml - before) / (1 + np.abs(before))))
        result[metric] = difference
        result[digest] = hashlib.sha256(baseline.read_bytes()).hexdigest()
        passed = passed and np.isfinite(difference) and difference <= 1e-6
    result["status"] = "pass" if passed else "fail"
    print(path, result["status"], error, result.get("max_scaled_rate_rule_difference", result.get("max_scaled_reference_difference")), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, help="Original rate-rule checkout")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    models = json.loads((ROOT / "catalog.json").read_text())["models"]
    cases = [(m["id"], 24) for m in models if m["states"] <= 32] + list(VARIANTS.items())
    results = [check(path, hours, args.reference) for path, hours in cases]
    passed = sum(item["status"] == "pass" for item in results)
    report = {"check": "all_state_trajectory_comparison",
              "scope": "CVODE at 15-minute intervals for defaults up to 32 states and selected event protocols",
              "status": "pass" if passed == len(results) else "fail",
              "passed": passed, "total": len(results), "models": results}
    if args.reference:
        report.update(rate_rule_reference=REFERENCE, rate_rule_tolerance=1e-6)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    return 0 if report["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())

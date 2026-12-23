#!/usr/bin/env python3
"""Exercise every small export plus challenge, seasonal and temperature schedules."""
import argparse
import json
from pathlib import Path

import numpy as np

from inflammation import CONTRASTS
from smoke_models import ROOT, REFERENCE, check

# Windows are in hours. The acute stress exports use time relative to onset.
WINDOWS = {"Rao2017": 48, "Rao2018": 72, "Rao2019": 120, "Scherholz2020": 48,
           "Pierre2017": 72, "Li2021": 72, "Li2023": 61, "Lu2024": 4872, "Li2024": 48}
# Photoperiod (hours), adrenal response exponent. Noon is the midpoint of light.
SEASONS = {"winter": (8, 1.5), "spring": (12, 1), "summer": (16, 0.75), "autumn": (10, 1.2)}
PULSES = {"ACTH_time1": 6, "ACTH_time2": 30, "stress_time1": 12, "stress_time2": 36}


def verify_pulses(trace):
    if trace["ACTH"][24] - trace["ACTH"][23] < 0.3:
        raise ValueError("First ACTH pulse missing at hour 6")
    if trace["ACTH"][120] - trace["ACTH"][119] < 0.3:
        raise ValueError("Second ACTH pulse missing at hour 30")
    for hour in (12, 36):
        # Check decay one sample after the jump, independent of endpoint convention.
        np.testing.assert_allclose(trace["stressor"][4 * hour + 1], np.exp(-6.79 / 4),
                                   atol=1e-8, rtol=1e-6)


def verify_temperature(trace):
    hours = trace["time"]
    sample = (hours % 12 == 1)
    np.testing.assert_equal(trace["T"][sample], np.where(hours[sample] % 24 < 12, 38.5, 35.5))


def seasonal_check(dawn, dusk):
    def verify(trace):
        hour = trace["time"] % 24
        sample = (hour != dawn) & (hour != dusk)
        expected = (hour[sample] >= dawn) & (hour[sample] < dusk)
        np.testing.assert_equal(trace["light_input"][sample], expected.astype(float))
    return verify


def run(reference):
    # Select by the measured state count for each variant, including reduced networks.
    counts = {r["path"]: r["states"] for r in
              json.loads((ROOT / "docs/process_comparison.json").read_text())["models"]}
    for model in json.loads((ROOT / "catalog.json").read_text())["models"]:
        if model["id"] in CONTRASTS:
            continue  # Verified by check_inflammation.py
        name = model["name"]
        for file in sorted((ROOT / model["path"]).rglob("model.xml")):
            path = file.parent.relative_to(ROOT / "models").as_posix()
            if counts[file.relative_to(ROOT).as_posix()] >= 100:
                continue
            hours = 4 if "/acute_" in path else WINDOWS[name]
            if name == "Pierre2017":
                for season, (length, exponent) in SEASONS.items():
                    dawn, dusk = 12 - length / 2, 12 + length / 2
                    settings = {"next_light_on": dawn, "next_light_off": dusk, "nseason": exponent}
                    entry = check(path, hours, reference, None if season == "spring" else settings,
                                  seasonal_check(dawn, dusk), ("light_input",))
                    yield dict(entry, scenario=season)
            elif name == "Lu2024":
                yield check(path, hours, reference, verify=verify_temperature, signals=("T",))
            else:
                yield check(path, hours, reference)
                if name == "Rao2017":
                    entry = check(path, hours, reference, PULSES, verify_pulses)
                    yield dict(entry, scenario="paired ACTH and stress pulses")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    results = list(run(args.reference))
    baseline = json.loads((ROOT / "docs/process_comparison.json").read_text())
    hashes = {row["path"]: row["reference_sha256"] for row in baseline["models"]}
    for row in results:
        key = "models/" + row["model_id"] + "/model.xml"
        if row.get("rate_rule_sha256", row.get("reference_sha256")) != hashes[key]:
            raise ValueError("Mismatched reference for " + key)
    passed = sum(row["status"] == "pass" for row in results)
    report = {"check": "extended_protocol_comparison", "reference_commit": REFERENCE,
              "scope": "All paired model.ant/model.xml exports under 100 states. All states at 15-minute intervals.",
              "solver": "CVODE", "relative_tolerance": 1e-9, "absolute_tolerance": 1e-11,
              "metric": "max(abs(test - reference) / (1 + abs(reference)))",
              "format_tolerance": 1e-7, "rate_rule_tolerance": 1e-6,
              "distinct_exports": len({r["model_id"] for r in results}),
              "status": "pass" if passed == len(results) and passed else "fail",
              "passed": passed, "total": len(results), "models": results}
    args.output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    return 0 if report["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())

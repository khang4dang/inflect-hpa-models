#!/usr/bin/env python3
"""Compare short all-state trajectories through both file formats for small modules.

Large network compilation is intentionally excluded from this quick check;
their model cards and dedicated checks retain their actual validation scope.
"""
import argparse
import hashlib
import json
from pathlib import Path

import antimony
import numpy as np
import roadrunner

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    results = []
    for entry in json.loads((ROOT / "catalog.json").read_text())["models"]:
        if entry["states"] > 32:
            continue
        folder = ROOT / entry["path"]
        interface = json.loads((folder / "interface.json").read_text())
        selections = ["time"] + [s["id"] for s in interface["states"]]
        antimony.clearPreviousLoads()
        if antimony.loadAntimonyFile(str(folder / "model.ant")) < 0:
            raise RuntimeError(antimony.getLastError())
        converted = antimony.getSBMLString(antimony.getMainModuleName())
        traces = []
        for source in (converted, str(folder / "model.xml")):
            r = roadrunner.RoadRunner(source)
            r.integrator.relative_tolerance = 1e-9
            r.integrator.absolute_tolerance = 1e-11
            traces.append(np.asarray(r.simulate(0, 24, 97, selections=selections)))
        a, b = traces
        error = float(np.max(np.abs(a - b) / (1 + np.abs(b))))
        passed = bool(np.isfinite(a).all() and np.isfinite(b).all() and error <= 1e-7)
        results.append({"model_id": entry["id"], "status": "pass" if passed else "fail", "states": entry["states"], "horizon_hours": 24, "samples": 97, "max_scaled_format_difference": error, "tolerance": 1e-7, "sha256": {name: hashlib.sha256((folder / name).read_bytes()).hexdigest() for name in ("model.ant", "model.xml")}})
        print(entry["id"], results[-1]["status"], error, flush=True)
    report = {"check": "short_all_state_format_smoke", "status": "pass" if results and all(r["status"] == "pass" for r in results) else "fail", "passed": sum(r["status"] == "pass" for r in results), "total": len(results), "scope": "Same CVODE engine, 24 hours, all states of canonical modules with <=32 states. This checks file-format agreement, not independent-solver or biological validation.", "excluded": "Li2022, Li2023 and Li2024 full network trajectories; see their dedicated evidence and limitations.", "models": results}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    return 0 if report["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())

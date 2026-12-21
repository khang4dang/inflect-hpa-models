#!/usr/bin/env python3
"""Run a default model or a named study protocol using the same CLI for Antimony and SBML."""
import argparse
import csv
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model_id", help="An id in catalog.json")
    parser.add_argument("--protocol", help="A study protocol listed for this model in catalog.json")
    parser.add_argument("--format", choices=["antimony", "sbml"], default="sbml")
    parser.add_argument("--duration", type=float, default=24, help="Hours from the exported initial state at time zero")
    parser.add_argument("--points", type=int, default=97)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    known = {m["id"] for m in json.loads((ROOT / "catalog.json").read_text())["models"]}
    if args.model_id not in known:
        parser.error("Unknown model id; see catalog.json")
    if not math.isfinite(args.duration) or args.duration <= 0 or args.points < 2:
        parser.error("Duration must be finite and positive; points must be at least 2")
    folder = ROOT / "models" / args.model_id
    module = json.loads((folder / "module.json").read_text())
    maximum = module["schedule"]["max_supported_time_hours"]
    if args.protocol is not None:
        if args.protocol not in module["study_protocols"]:
            parser.error("Unknown study protocol for this model. See catalog.json")
        folder = ROOT / "protocols" / args.model_id / args.protocol
        # The finite intervention lists belong to the original defaults.
        maximum = None
    if maximum is not None and args.duration > maximum:
        parser.error(f"This export supports events only through {maximum} h; regenerate its schedule first")
    import roadrunner
    if args.format == "antimony":
        import antimony
        antimony.clearPreviousLoads()
        if antimony.loadAntimonyFile(str(folder / "model.ant")) < 0:
            raise RuntimeError(antimony.getLastError())
        source = antimony.getSBMLString(antimony.getMainModuleName())
    else:
        source = str(folder / "model.xml")
    simulator = roadrunner.RoadRunner(source)
    simulator.integrator.maximum_num_steps = 1000000
    simulator.integrator.relative_tolerance = 1e-8
    simulator.integrator.absolute_tolerance = 1e-10
    selections = ["time"] + [p["id"] for p in module["outputs"]]
    result = simulator.simulate(0, args.duration, args.points, selections=selections)
    if not all(math.isfinite(float(x)) for row in result for x in row):
        raise RuntimeError("Simulation produced non-finite values")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(selections)
        writer.writerows(result)
    print(f"Wrote {len(result)} rows to {args.output}")


if __name__ == "__main__":
    main()

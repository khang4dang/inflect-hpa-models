"""Run the three papers in temporary directories and verify the saved outputs.

Byte comparison uses the package versions in requirements.txt, including
the rendering library. No downloads or private study inputs are required.
"""
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from inflammation import ROOT, INDIRECT, STEROID, TLR4

PAPERS = {
    INDIRECT: (range(7, 14), ["results.json"], ["source_lines.json"]),
    STEROID: (range(2, 14), ["results.json", "baseline.json", "precision.json"], ["readings.json"]),
    TLR4: ([2, *range(4, 11)], ["results.json", "panel_audit.json", "inheritance.json"], ["readings.json"]),
}


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def check(key, workdir):
    numbers, reports, inputs = PAPERS[key]
    folder = ROOT / "models" / key
    comp = folder / "comparison"
    out = workdir / key
    flag = "--out" if key == INDIRECT else "--output"
    env = dict(os.environ, MPLBACKEND="Agg", OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
               PYTHONDONTWRITEBYTECODE="1")
    commands = [[comp/"replay.py", flag, out]]
    if key == STEROID:
        commands.append([comp/"baseline.py", "--output", out/"baseline.json"])
        commands.append([comp/"precision.py", "--output", out/"precision.json"])
    if key == TLR4:
        commands.append([comp/"inheritance.py", "--output", out/"inheritance.json"])
    for args in commands:
        subprocess.run([sys.executable, *args], cwd=workdir, env=env, check=True)
    outputs = [*reports, *(f"simulation_fig{n}.png" for n in numbers)]
    for filename in outputs:
        if digest(out/filename) != digest(comp/filename):
            raise ValueError(f"Regenerated file differs from {key}/comparison/{filename}")
    paths = [folder/"model.ant", folder/"model.xml", *sorted(comp.glob("*.py")),
             *(comp/f for f in inputs+outputs)]
    return dict(status="pass", plots=len(numbers), reports=reports,
                sha256={p.relative_to(ROOT).as_posix():digest(p) for p in paths})


def main():
    with TemporaryDirectory() as directory:
        data = {key:check(key, Path(directory)) for key in PAPERS}
    report = {"status":"pass", "comparison":"byte equality of regenerated plots and numerical reports",
              "studies":data, "script_sha256":digest(Path(__file__))}
    (ROOT/"docs/inflammation_replays.json").write_text(json.dumps(report,indent=2)+"\n")
    print(sum(row["plots"] for row in data.values()), "plots verified")


if __name__ == "__main__":
    main()

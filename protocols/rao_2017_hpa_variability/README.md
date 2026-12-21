# Rao 2017 study protocols

[Model card](../../models/rao_2017_hpa_variability/MODEL_CARD.md) · [Figures and tables](../../models/rao_2017_hpa_variability/COMPARISON.md) · [All protocols](../README.md) · [Remaining questions and checks](../../models/rao_2017_hpa_variability/REMAINING_CHECKS.md)

**Does the corticosterone response depend on where the challenge enters the HPA axis?**

Both experiments start with the same baseline male parameter set and 14 hours of light each day, from 07:00 to 21:00. After 200 untreated days, a single challenge is given at noon on the next day (hour 4,812). A separate [control run](../../models/rao_2017_hpa_variability/model.ant) continues without either challenge.

## Protocols

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| [`noon_acth`](#noon_acth) | [model.ant](noon_acth/model.ant) | [model.xml](noon_acth/model.xml) | 17 | 28 | 0 | 6 | 4,824 |
| [`noon_stress`](#noon_stress) | [model.ant](noon_stress/model.ant) | [model.xml](noon_stress/model.xml) | 17 | 28 | 0 | 6 | 4,824 |

### `noon_acth`

**How strongly does the adrenal gland respond to an ACTH injection?** At hour 4,812, 0.5 model units are added to the current ACTH concentration. The other states are unchanged at that instant. ACTH directly stimulates adrenal corticosterone production, bypassing the need for an initial rise in CRH. The ensuing hormonal feedback remains active. This is the noon case of the [Figure 9](../../models/rao_2017_hpa_variability/COMPARISON.md#figure-9) experiment.

### `noon_stress`

**How does the whole axis respond to acute stress?** At the same noon in a separate run, `stressor` rises from 0 to 1. The total CRH synthesis rate is immediately multiplied by `1 + 40 × stressor`, initially 41. The signal then decays at 6.79 per hour, with a half-life of about 6.1 minutes. CRH stimulates ACTH, which stimulates corticosterone production. The factor of 41 applies to the initial synthesis rate. The hormone concentrations change over time.

[Figures 11–13](../../models/rao_2017_hpa_variability/COMPARISON.md#figure-11) and [Figure S3](../../models/rao_2017_hpa_variability/COMPARISON.md#figure-s3) extend this comparison across individuals and conditions. For each challenge and its control, the same feedback and adrenal parameters (`Kp1`, `Kp2`, `kp3`) and the same chronic multiplier (`chronic_factor` of 1, 1.5 or 2) are used. At high chronic stress, for example, the control also has a multiplier of 2.

## Worked example for one individual

The four-hour response is the area under the corticosterone curve from noon to 16:00 minus the area over the same hours without a challenge. Subtracting the matched control accounts for the natural afternoon rise. The three runs below use the baseline chronic multiplier of 1.

| Run | ACTH at noon after the event | Corticosterone area, hours 4,812–4,816 | Excess area over control |
|---|---:|---:|---:|
| No challenge | 1.9282 | 3.0289 | 0.0000 |
| `noon_acth` | 2.4282 | 3.9440 | +0.9151 |
| `noon_stress` | 1.9282 | 4.4755 | +1.4466 |

ACTH jumps immediately only in the injection run. The larger four-hour response in this stress run develops through the upstream CRH signal. The areas are in model concentration units × hours. Each value was calculated with the trapezoidal rule on 17 samples spaced 15 minutes apart, including both endpoints. Population averages and the [Figure 10 parameter surface areas](../../models/rao_2017_hpa_variability/COMPARISON.md#figure-10) are calculated separately.

<details>
<summary>Run the three simulations and calculate the excess areas</summary>

After [installation](../../README.md#run-a-model), run from the repository root with new output filenames. The same commands can be run with `--format antimony` in place of `--format sbml`.

```bash
.venv/bin/python scripts/run_model.py rao_2017_hpa_variability --format sbml --duration 4824 --points 19297 --output outputs/control.csv
.venv/bin/python scripts/run_model.py rao_2017_hpa_variability --protocol noon_acth --format sbml --duration 4824 --points 19297 --output outputs/noon_acth.csv
.venv/bin/python scripts/run_model.py rao_2017_hpa_variability --protocol noon_stress --format sbml --duration 4824 --points 19297 --output outputs/noon_stress.csv
```

```python
import csv

def area(name):
    with open(f"outputs/{name}.csv", newline="") as stream:
        samples = [(float(row["time"]), float(row["CORT"]))
                   for row in csv.DictReader(stream) if 4812 <= float(row["time"]) <= 4816]
    assert len(samples) == 17
    return sum((t1 - t0) * (y0 + y1) / 2
               for (t0, y0), (t1, y1) in zip(samples, samples[1:]))

control = area("control")
for name in ("noon_acth", "noon_stress"):
    print(name, round(area(name) - control, 4))
```

</details>

## Verification

The control and both challenges were run in Antimony and SBML through hour 4,824. All 19,297 output rows matched between formats for each run. The three corticosterone traces were identical up to the challenge.

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

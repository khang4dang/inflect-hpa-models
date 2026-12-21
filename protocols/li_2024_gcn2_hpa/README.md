# Li 2024 study protocols

[Model card](../../models/li_2024_gcn2_hpa/MODEL_CARD.md) · [Figures and tables](../../models/li_2024_gcn2_hpa/COMPARISON.md) · [All protocols](../README.md)

The unpowered constant in Eq. 12 is used in these protocols. The nominal value of kfb is zero in Table S1. The darkness pulse is an illustrative feedback experiment. The synthetic neuronal draws are the same as in the corresponding published-equation variants.

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| `baseline` | [model.ant](baseline/model.ant) | [model.xml](baseline/model.xml) | 5,507 | 13,013 | 0 | 1 | 48 |
| `small_baseline` | [model.ant](small_baseline/model.ant) | [model.xml](small_baseline/model.xml) | 40 | 91 | 0 | 1 | 48 |
| `dd_stress` | [model.ant](dd_stress/model.ant) | [model.xml](dd_stress/model.xml) | 40 | 91 | 0 | 2 | 48 |

- **baseline** — 500 neurons, kfb = 0, stress = 1 and recurring 12 h light and dark intervals. No test interventions.
- **small_baseline** — Three-neuron version of the baseline protocol.
- **dd_stress** — Three neurons in constant darkness with kfb = 0.05. Stress rises from 1 to 5 at hour 18 for 3 h. The pulse timing and strength are editable test inputs.

## Verification

Both baseline sizes and the dark pulse were checked against independently evaluated equations through hour 48. The full network uses a direct evaluation of SBML events and kinetic laws. The reduced files were also integrated with RoadRunner.

[Study check](check.py) · [Numerical results](checks.json)

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

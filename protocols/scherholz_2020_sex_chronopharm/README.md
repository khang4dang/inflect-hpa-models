# Scherholz 2020 study protocols

[Model card](../../models/scherholz_2020_sex_chronopharm/MODEL_CARD.md) · [Figures and tables](../../models/scherholz_2020_sex_chronopharm/COMPARISON.md) · [All protocols](../README.md)

The recovered driver schedules 100 daily administrations after 2,400 h. Dose and clock hour can be set separately. The light and dark delay chains are explicit reactions, including the fifth dark stage. Stage four controls the light effect. Each file starts with the same example parameter triple.

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| `iv` | [model.ant](iv/model.ant) | [model.xml](iv/model.xml) | 18 | 29 | 0 | 3 | 4,800 |
| `fast` | [model.ant](fast/model.ant) | [model.xml](fast/model.xml) | 19 | 30 | 0 | 3 | 4,800 |
| `slow` | [model.ant](slow/model.ant) | [model.xml](slow/model.xml) | 24 | 37 | 0 | 3 | 4,800 |

- **iv** — Replace circulating drug at each administration.
- **fast** — Replace the oral depot. Transfer absorbed drug directly to circulation.
- **slow** — Replace the oral depot. Use five transit stages with the archived 1.005 factor on delayed absorption.

## Verification

The [light balances](light_balances.json) were checked against the earlier signal equations. All three routes were rerun in both formats for 100 individuals and six dosing times. The 1,800 trajectories in each format gave identical summaries. Both Figure 5 criteria were met at 28 of 36 settings.

[Route checks](replay.py) · [Individual replay](individual.py) · [Mean curves](population.json) · [Individual summaries](individual.json)

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

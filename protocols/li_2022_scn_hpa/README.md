# Li 2022 study protocols

[Model card](../../models/li_2022_scn_hpa/MODEL_CARD.md) · [Figures and tables](../../models/li_2022_scn_hpa/COMPARISON.md) · [All protocols](../README.md)

The fixed connectivity, heterogeneity and initial states are retained. Initial illumination and every subsequent dawn intensity are zero. The dark protocol isolates the effect of light. The full verification uses the SBML reaction expressions under zero light, with a separate reference integration. The smaller network also tests the recurring events in both formats.

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| `darkness` | [model.ant](darkness/model.ant) | [model.xml](darkness/model.xml) | 6,407 | 16,014 | 0 | 1 | 49 |
| `small_darkness` | [model.ant](small_darkness/model.ant) | [model.xml](small_darkness/model.xml) | 71 | 174 | 0 | 1 | 49 |

- **darkness** — Constant darkness, 200 core and 600 shell neurons.
- **small_darkness** — Constant darkness, two core and six shell neurons.

## Verification

[Study check](check.py) · [Numerical results](checks.json)

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

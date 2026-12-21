# Rao 2017 study protocols

[Model card](../../models/rao_2017_hpa_variability/MODEL_CARD.md) · [Figures and tables](../../models/rao_2017_hpa_variability/COMPARISON.md) · [All protocols](../README.md)

Two separate noon challenges use the default male example. The first 200 days are untreated. The control is the same default model with no challenge. For a different sex or chronic condition, use the corresponding feedback and adrenal parameters in both arms.

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| `noon_acth` | [model.ant](noon_acth/model.ant) | [model.xml](noon_acth/model.xml) | 17 | 28 | 0 | 6 | 4,824 |
| `noon_stress` | [model.ant](noon_stress/model.ant) | [model.xml](noon_stress/model.xml) | 17 | 28 | 0 | 6 | 4,824 |

- **noon_acth** — Add 0.5 to ACTH at hour 4,812.
- **noon_stress** — Add 1 to the acute stress signal at hour 4,812. The signal decays at 6.79 per hour.

## Verification

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

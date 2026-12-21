# Pierre 2017 study protocols

[Model card](../../models/pierre_2017_hepato_hpa_renal/MODEL_CARD.md) · [Figures and tables](../../models/pierre_2017_hepato_hpa_renal/COMPARISON.md) · [All protocols](../README.md)

The [spring reference](../../models/pierre_2017_hepato_hpa_renal/model.ant) uses dawn at 06:00, dusk at 18:00 and an ACTH exponent of 1. Each seasonal run starts from the exported initial state. The HSD1 experiment disables transcription from the beginning. The knockout timing used to screen the final population is unresolved.

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| `winter` | [model.ant](winter/model.ant) | [model.xml](winter/model.xml) | 32 | 71 | 0 | 2 | 72 |
| `summer` | [model.ant](summer/model.ant) | [model.xml](summer/model.xml) | 32 | 71 | 0 | 2 | 72 |
| `autumn` | [model.ant](autumn/model.ant) | [model.xml](autumn/model.xml) | 32 | 71 | 0 | 2 | 72 |
| `spring_hsd1_off` | [model.ant](spring_hsd1_off/model.ant) | [model.xml](spring_hsd1_off/model.xml) | 32 | 71 | 0 | 2 | 72 |

- **winter** — Light from 08:00 to 16:00. ACTH exponent 1.5.
- **summer** — Light from 04:00 to 20:00. ACTH exponent 0.75.
- **autumn** — Light from 07:00 to 17:00. ACTH exponent 1.2.
- **spring_hsd1_off** — Spring timing with k8a = 0. Initial transcript and protein remain present and can decay.

## Verification

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

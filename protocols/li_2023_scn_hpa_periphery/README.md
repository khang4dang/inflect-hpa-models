# Li 2023 study protocols

[Model card](../../models/li_2023_scn_hpa_periphery/MODEL_CARD.md) · [Figures and tables](../../models/li_2023_scn_hpa_periphery/COMPARISON.md) · [All protocols](../README.md)

Supplementary Table 1 and dissertation Table A5 give peripheral inhibition exponent 9. The sensitivity tests change only this exponent from 8. Cell-local feedback and precursor HPA kinetics are retained. The mapping of the core signal in Eq. 38 and the saturation constant in Eq. 29 remain unspecified. The Figure S1 timing experiment is run separately with the precursor exponent of 8.

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| `hill9` | [model.ant](hill9/model.ant) | [model.xml](hill9/model.xml) | 13,411 | 33,022 | 0 | 1 | 61 |
| `small_hill9` | [model.ant](small_hill9/model.ant) | [model.xml](small_hill9/model.xml) | 96 | 233 | 0 | 1 | 61 |
| `small_restoration` | [model.ant](small_restoration/model.ant) | [model.xml](small_restoration/model.xml) | 96 | 233 | 0 | 3 | 1,704 |

- **hill9** — Change the exponent to 9 in all 1,000 peripheral transcription reactions.
- **small_hill9** — Repeat the exponent change in the three peripheral cells of the reduced network.
- **small_restoration** — Start uncoupled. Restore glucocorticoid coupling to 1.8 at hour 400 and remove it at hour 1,600.

## Verification

During the first 61 h, the largest change in the peripheral ensemble mean Per/Cry mRNA was 0.6413 at hour 39.75. The upstream state differences stayed below 5.13 × 10⁻¹³. The full-network comparison used external light edges. The three-cell restoration protocol was checked separately through hour 1,704.

[Study check](check.py) · [Numerical results](checks.json)

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

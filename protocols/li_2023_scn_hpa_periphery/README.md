# Li 2023 study protocols

[Model card](../../models/li_2023_scn_hpa_periphery/MODEL_CARD.md) · [Figures and tables](../../models/li_2023_scn_hpa_periphery/COMPARISON.md) · [All protocols](../README.md) · [Remaining questions and checks](../../models/li_2023_scn_hpa_periphery/REMAINING_CHECKS.md)

**How do local clock feedback and circulating glucocorticoids affect peripheral rhythms?**

Each peripheral cell has a clock. Nuclear PER–CRY inhibits transcription of the cell’s own Per/Cry genes. A shared glucocorticoid signal can also drive transcription, helping different cells peak together. The first two experiments test the steepness of local inhibition. The third switches the shared signal on and off. All three retain 12 hours of light and 12 hours of darkness.

## Protocols

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| [`hill9`](#hill9) | [model.ant](hill9/model.ant) | [model.xml](hill9/model.xml) | 13,411 | 33,022 | 0 | 1 | 61 |
| [`small_hill9`](#small_hill9) | [model.ant](small_hill9/model.ant) | [model.xml](small_hill9/model.xml) | 96 | 233 | 0 | 1 | 61 |
| [`small_restoration`](#small_restoration) | [model.ant](small_restoration/model.ant) | [model.xml](small_restoration/model.xml) | 96 | 233 | 0 | 3 | 1,704 |

### `hill9`

**How sensitive is the full network to the exponent reported in the paper?** The [reference implementation](../../models/li_2023_scn_hpa_periphery/model.ant) uses a Hill exponent of 8. Supplementary Table 1 and dissertation Table A5 give 9. The exponent is set to 9 from the start in all 1,000 peripheral cells. This makes inhibition change more sharply near its threshold. The brain clock and HPA parameters are held fixed.

The mean Per/Cry mRNA across the 1,000 cells is compared at matching times with the exponent-8 run. Over 61 hours the largest absolute difference was 0.6413 at hour 39.75. Upstream states differed by less than 5.13 × 10⁻¹³. This isolates a change in the downstream clocks.

### `small_hill9`

**Can the same change be traced in individual cells?** Only three peripheral clocks are included in this reduced network. Their exponent is changed from 8 to 9, using the [reduced 12-hour light control](../../models/li_2023_scn_hpa_periphery/variants/small_verified/LD12/model.ant) for comparison. Over the same 61 hours, the largest absolute gap in their mean transcript level was 0.5210 at hour 40. Each network has its own exponent-8 control.

### `small_restoration`

**Do peripheral clocks come into step when a common hormone signal returns?** The three-cell experiment keeps the exponent at 8. The coupling coefficient `kv` controls how strongly the nuclear glucocorticoid–receptor complex increases transcription through `1 + kv × periphery_FGRN`.

| Elapsed hours | `kv` | Interpretation |
|---|---:|---|
| 0 to 400 | 0 | Each peripheral clock runs without the common hormone input. |
| 400 to 1,600 | 1.8 | The hormone input is restored for 50 days. |
| 1,600 to 1,704 | 0 | The input is removed again. The clocks continue to run. |

The spread of peak times across `peripheral_0_PerCry_mRNA`, `peripheral_1_PerCry_mRNA` and `peripheral_2_PerCry_mRNA` measures alignment. The amplitude of their mean also depends on the size of each cell’s oscillation. A parallel run with `kv` kept at zero provides an uncoupled comparison. The [Figure S1 simulation panel](../../models/li_2023_scn_hpa_periphery/COMPARISON.md#figure-s1) follows sustained coupling from restoration. The three-cell protocol includes both switches.

## Verification

The [exponent checks](check.py) compare each network with its matched reference. The full-network calculation applies the light switches externally. The [protocol checks](../../scripts/check_study_protocols.py) cover the separate restoration schedule through hour 1,704. The [source comparison](../../models/li_2023_scn_hpa_periphery/COMPARISON.md) explains the retained cell-local feedback in Eq. 38 and the unresolved saturation constant in Eq. 29.

[Exponent results](checks.json)

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

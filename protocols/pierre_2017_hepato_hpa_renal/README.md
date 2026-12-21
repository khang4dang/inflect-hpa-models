# Pierre 2017 study protocols

[Model card](../../models/pierre_2017_hepato_hpa_renal/MODEL_CARD.md) · [Figures and tables](../../models/pierre_2017_hepato_hpa_renal/COMPARISON.md) · [All protocols](../README.md) · [Remaining questions and checks](../../models/pierre_2017_hepato_hpa_renal/REMAINING_CHECKS.md)

**How do the seasons and local cortisol regeneration affect the daily cortisol rhythm?**

The [spring reference](../../models/pierre_2017_hepato_hpa_renal/model.ant) has light from 06:00 to 18:00 and an ACTH response exponent (`nseason`) of 1. Light affects CRH clearance. The exponent sets the steepness of the relationship between ACTH and cortisol production near its midpoint. Both settings change together in the three seasonal runs, so their differences reflect the combined seasonal conditions.

Each simulation starts from the same initial state. The daily ranges and peak times of peripheral cortisol (`Fperiphery`) and central cortisol (`Fcentral`) can be compared with spring. Cortisone (`E`) and the two 11β-HSD enzymes provide additional information on local metabolism.

## Protocols

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| [`winter`](#winter) | [model.ant](winter/model.ant) | [model.xml](winter/model.xml) | 32 | 71 | 0 | 2 | 72 |
| [`summer`](#summer) | [model.ant](summer/model.ant) | [model.xml](summer/model.xml) | 32 | 71 | 0 | 2 | 72 |
| [`autumn`](#autumn) | [model.ant](autumn/model.ant) | [model.xml](autumn/model.xml) | 32 | 71 | 0 | 2 | 72 |
| [`spring_hsd1_off`](#spring_hsd1_off) | [model.ant](spring_hsd1_off/model.ant) | [model.xml](spring_hsd1_off/model.xml) | 32 | 71 | 0 | 2 | 72 |

### `winter`

**What happens under the shortest day?** Light is on from 08:00 to 16:00 (8 hours), and `nseason` is 1.5. The ACTH response is steeper around the midpoint than in spring. Comparing ACTH and peripheral cortisol peaks with spring shows how the altered hormone input and adrenal response combine.

### `summer`

**What happens under the longest day?** Light is on from 04:00 to 20:00 (16 hours), and `nseason` is 0.75. The response to ACTH is shallower around its midpoint. The resulting cortisol range and peak time can be compared with both the spring reference and the opposite seasonal setting in winter.

### `autumn`

**Does a moderate shortening of daylight produce an intermediate response?** Light is on from 07:00 to 17:00 (10 hours), and `nseason` is 1.2. Comparing the daily peaks against spring and winter tests whether the output changes progressively. In the [Figure 2 comparison](../../models/pierre_2017_hepato_hpa_renal/COMPARISON.md#figure-2), all eight autumn peak times fell outside the 0.75-hour tolerance.

### `spring_hsd1_off`

**How much cortisol is regenerated locally from cortisone?** Spring light and ACTH sensitivity are retained. Setting `k8a` to zero at hour zero stops new transcription of 11β-HSD1. Existing transcript and enzyme remain initially and turn over, so the conversion of cortisone back to cortisol can continue briefly. The opposing conversion by 11β-HSD2 remains active. The appropriate comparison is spring with normal transcription. The divergence of `Fperiphery` and `E` between runs shows the effect of losing regeneration over time.

## Verification

The 72-hour checks cover the first three days from the exported initial state. The [population analysis](../../models/pierre_2017_hepato_hpa_renal/COMPARISON.md#population-and-sensitivity-analysis) separately screens individuals for rhythm and knockout responses. The original timing of transcription shutdown in that screen remains unresolved.

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

# Rao 2019 study protocols

[Model card](../../models/rao_2019_allostatic_hpa/MODEL_CARD.md) · [Figures and tables](../../models/rao_2019_allostatic_hpa/COMPARISON.md) · [All protocols](../README.md) · [Remaining questions and checks](../../models/rao_2019_allostatic_hpa/REMAINING_CHECKS.md)

**Can a daily change in CRH removal set the timing of the corticosterone rhythm?**

A rhythm is considered entrained here when its peaks recur at the period of an external signal. The October 2017 study records describe two places where that signal can act, CRH production and CRH clearance. Both simulations use the same receptor turnover equations.

## Protocols

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| [`periodic_clearance`](#periodic_clearance) | [model.ant](periodic_clearance/model.ant) | [model.xml](periodic_clearance/model.xml) | 7 | 15 | 0 | 0 | 2,400 |

### `periodic_clearance`

**How does a daily change in clearance propagate through the HPA axis?** From hour zero, a second CRH removal reaction adds a fraction of the basal clearance rate. The total rate at a given CRH level is multiplied by `1 + 0.1 × (1 + sin(2πt / 24))`. It ranges from 1.0 to 1.2 times the basal rate. The period and strength can be adjusted through `forcing_period` and `forcing_amplitude`. As CRH removal varies, ACTH stimulation and corticosterone production vary in turn.

The [comparison script](../../models/rao_2019_allostatic_hpa/comparison/forcing.py) evaluates this mechanism alongside a [periodic input to CRH synthesis](../../models/rao_2019_allostatic_hpa/variants/stress/periodic_g1_literal0_a0.1/model.ant) and a control that holds the synthesis input at its hour-one value. The control retains a constant input throughout.

At the end of 2,400 hours, the last nine corticosterone peaks provide eight intervals. Each interval must differ from 24 hours by less than 0.05 hours (three minutes). The final daily peak-to-trough range measures the size of the rhythm separately from its timing.

## Verification

Both periodic inputs produced eight 24-hour intervals. The final daily range was 2.76295 with periodic clearance and 0.60958 with periodic production. The constant input produced only three peaks in the entire run. The two mechanisms therefore gave the same period and different amplitudes in this example.

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

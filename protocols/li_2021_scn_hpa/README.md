# Li 2021 study protocols

[Model card](../../models/li_2021_scn_hpa/MODEL_CARD.md) · [Figures and tables](../../models/li_2021_scn_hpa/COMPARISON.md) · [All protocols](../README.md)

The four lighting experiments preserve the 23-state equations. The weekly schedule and the transient inversion use different onset times. The time of the light switch is recorded explicitly for each protocol.

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| `advance` | [model.ant](advance/model.ant) | [model.xml](advance/model.xml) | 23 | 59 | 0 | 1 | 2,880 |
| `day200` | [model.ant](day200/model.ant) | [model.xml](day200/model.xml) | 23 | 59 | 0 | 1 | 7,200 |
| `transient` | [model.ant](transient/model.ant) | [model.xml](transient/model.xml) | 23 | 59 | 0 | 1 | 2,880 |
| `weekly` | [model.ant](weekly/model.ant) | [model.xml](weekly/model.xml) | 23 | 59 | 0 | 1 | 2,880 |

- **advance** — Advance the light cycle by six hours after 100 days.
- **day200** — Advance the light cycle by six hours after 200 days.
- **transient** — Invert light and darkness for eight days after day 100.
- **weekly** — After 75 days, repeat two inverted days followed by five normal days.

## Verification

[Study check](check.py) · [Numerical results](check.json)

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

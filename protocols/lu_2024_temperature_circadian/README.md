# Lu 2024 study protocols

[Model card](../../models/lu_2024_temperature_circadian/MODEL_CARD.md) · [Figures and tables](../../models/lu_2024_temperature_circadian/COMPARISON.md) · [All protocols](../README.md)

Each weekly schedule uses the nominal single cell with a 38.5 °C warm interval and a 35.5 °C cool interval. The alternating schedule starts at 2,400 h. The week is anchored to simulation time zero, so two days of that week have elapsed at the switch. The temperature signal equations for TS1 and TS2 retain rate rules. The 72-member cohort and Table 2 regression are reported in the figure comparison.

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| `weekly_6_1` | [model.ant](weekly_6_1/model.ant) | [model.xml](weekly_6_1/model.xml) | 11 | 21 | 2 | 1 | 6,000 |
| `weekly_5_2` | [model.ant](weekly_5_2/model.ant) | [model.xml](weekly_5_2/model.xml) | 11 | 21 | 2 | 1 | 6,000 |
| `weekly_3_4` | [model.ant](weekly_3_4/model.ant) | [model.xml](weekly_3_4/model.xml) | 11 | 21 | 2 | 1 | 6,000 |

- **weekly_6_1** — 6 reversed days and 1 normal days per week.
- **weekly_5_2** — 5 reversed days and 2 normal days per week.
- **weekly_3_4** — 3 reversed days and 4 normal days per week.

## Verification

All 11 states and 500 switches per schedule were checked against independent LSODA trajectories. The largest scaled difference was below 6.86 × 10⁻⁷. A full unit check reports 25 warnings about literal values per profile. The source equations use numerical concentration scales.

[Study check](check.py) · [Numerical results](checks.json)

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

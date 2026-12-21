# Lu 2024 study protocols

[Model card](../../models/lu_2024_temperature_circadian/MODEL_CARD.md) · [Figures and tables](../../models/lu_2024_temperature_circadian/COMPARISON.md) · [All protocols](../README.md) · [Remaining questions and checks](../../models/lu_2024_temperature_circadian/REMAINING_CHECKS.md)

**How does the cellular clock respond to different numbers of reversed temperature days each week?**

The [reference cell](../../models/lu_2024_temperature_circadian/model.ant) receives 12 hours at 38.5 °C followed by 12 hours at 35.5 °C every day. A reversed day starts cool and ends warm. All three protocols use the same cell and temperatures. Only the number of reversed days changes. The first number in a schedule name counts reversed days and the second counts normal days.

The schedule changes at hour 2,400, after 100 normal days. Weeks are counted from hour zero. At the switch, two days of the current week have already elapsed. This makes the first reversed block shorter than the blocks in later weeks.

## Protocols

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| [`weekly_6_1`](#weekly_6_1) | [model.ant](weekly_6_1/model.ant) | [model.xml](weekly_6_1/model.xml) | 11 | 21 | 2 | 1 | 6,000 |
| [`weekly_5_2`](#weekly_5_2) | [model.ant](weekly_5_2/model.ant) | [model.xml](weekly_5_2/model.xml) | 11 | 21 | 2 | 1 | 6,000 |
| [`weekly_3_4`](#weekly_3_4) | [model.ant](weekly_3_4/model.ant) | [model.xml](weekly_3_4/model.xml) | 11 | 21 | 2 | 1 | 6,000 |

### `weekly_6_1`

**How much adjustment occurs during a single normal day?** In each complete week, six reversed days are followed by one normal day. The first partial week has four reversed days left at the switch, so normal timing first returns at hour 2,496. The peak on that normal day can be compared with the unshifted cell and the next reversed day.

### `weekly_5_2`

**How does a two-day return affect the clock?** Five reversed days are followed by two normal days. The first normal day begins at hour 2,472, after three reversed days in the partial week. Comparing the two normal days shows whether the second peak moves closer to the reference timing.

### `weekly_3_4`

**What happens when more of the week follows normal timing?** Three reversed days are followed by four normal days. Only one reversed day remains in the first partial week. Normal timing first returns at hour 2,424. The four successive normal days allow the clock’s readjustment to be tracked before the next reversal.

## What is measured

Temperature is passed through two signals, `TS1` and `TS2`, each represented by a rate rule. Activated heat shock factor 1 (`actHSF1`) then influences transcription of the clock genes. The timing and size of the `actHSF1` and `mPerCry` peaks can be compared with the same cell on the uninterrupted schedule.

[Figure 7](../../models/lu_2024_temperature_circadian/COMPARISON.md#figure-7) and Table 2 address a population question. They measure how closely 500 cells oscillate together for each of 72 selected individuals. The nominal comparison averages 50 daily synchrony values over hours 1,200–2,400. The alternating schedules use 100 daily values over hours 3,600–6,000. Each protocol file supplies a single-cell trajectory.

## Verification

All 11 states and 500 switches per schedule were checked against independent LSODA trajectories. The largest scaled difference was below 6.86 × 10⁻⁷. A full unit check reports 25 warnings about literal values per profile. The source equations use numerical concentration scales.

[Study check](check.py) · [Numerical results](checks.json)

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

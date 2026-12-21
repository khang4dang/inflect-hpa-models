# Li 2021 study protocols

[Model card](../../models/li_2021_scn_hpa/MODEL_CARD.md) · [Figures and tables](../../models/li_2021_scn_hpa/COMPARISON.md) · [All protocols](../README.md) · [Remaining questions and checks](../../models/li_2021_scn_hpa/REMAINING_CHECKS.md)

**How quickly do the brain clock and corticosterone rhythm adjust to a change in light?**

All four experiments begin with 12 hours of light followed by 12 hours of darkness. The same 23 states are used. The [unshifted run](../../models/li_2021_scn_hpa/model.ant) keeps the original schedule. VIP and AVP are signals from the brain’s circadian clock in the suprachiasmatic nucleus (SCN). Following their timing alongside corticosterone (`CORT`) shows whether the hormone rhythm follows the clock immediately or adjusts over several days.

## Protocols

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| [`advance`](#advance) | [model.ant](advance/model.ant) | [model.xml](advance/model.xml) | 23 | 59 | 0 | 1 | 2,880 |
| [`day200`](#day200) | [model.ant](day200/model.ant) | [model.xml](day200/model.xml) | 23 | 59 | 0 | 1 | 7,200 |
| [`transient`](#transient) | [model.ant](transient/model.ant) | [model.xml](transient/model.xml) | 23 | 59 | 0 | 1 | 2,880 |
| [`weekly`](#weekly) | [model.ant](weekly/model.ant) | [model.xml](weekly/model.xml) | 23 | 59 | 0 | 1 | 2,880 |

### `advance`

**How does the system adjust when the day starts six hours earlier?** After 100 days (hour 2,400), the next light interval lasts six hours. From then on, 12 hours of darkness alternate with 12 hours of light on the earlier schedule. Daily peak times are compared with the unshifted run. The file check continues for 20 days after the change.

### `day200`

**How is recovery measured on the longer schedule in Figures 7–8?** The same six-hour advance begins at hour 4,800, after 200 days. The simulation continues for another 100 days. The study records define recovery using a shift greater than 5.8 hours. [Figure 7](../../models/li_2021_scn_hpa/COMPARISON.md#figure-7) follows the onset of VIP, AVP and corticosterone activity relative to the pre-advance mean. The file check separately records daily corticosterone peaks, which fell at 06:00 on each of the last 21 days.

### `transient`

**Does a temporary reversal leave a lasting shift?** From hour 2,400 up to hour 2,592, eight normal days are replaced by eight days with light and darkness exchanged. The original schedule is then restored for the final 12 days. [Figure 10](../../models/li_2021_scn_hpa/COMPARISON.md#figure-10) tracks the largest accumulated separation between corresponding corticosterone peaks in the shifted and unshifted runs. Tracking successive peaks preserves a shift that approaches a whole day.

### `weekly`

**Can a daily rhythm persist under repeated reversals?** Starting at hour 1,800, after 75 days, the first 48 hours of every 168-hour week are inverted. Five days on the original schedule follow. A new reversal then begins. The [Figure 11](../../models/li_2021_scn_hpa/COMPARISON.md#figure-11) analysis evaluates whether the period remains within 0.05 hours of 24 hours. The day-by-day peak times show how the rhythm varies within each week.

## Verification

The light state was checked every 15 minutes. All 23 state trajectories agreed between Antimony and SBML for the four schedules. The daily corticosterone peak times for the last 21 days of each run are recorded separately from the figure-specific recovery calculations.

[Study check](check.py) · [Numerical results](check.json)

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

# Li 2021 · Remaining questions and checks

[All ten papers](../../docs/REMAINING_CHECKS.md) · [Model card](MODEL_CARD.md) · [Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/li_2021_scn_hpa/README.md)

**The simulated population supports a trade-off between rapid adjustment to a permanent light shift and greater disruption during a temporary reversal.** In [Li and Androulakis (2021)](https://doi.org/10.1038/s41598-021-97019-7), individuals with similar daily corticosterone (CORT) rhythms can respond differently to a new schedule. Replaying the released analysis recovered all 9,616 values for four outcomes across 2,404 parameter sets. The largest uncertainty is how recovery and the direction of adjustment were measured for each individual.

## What the experiment measures

Light sets the rhythm of the core of the suprachiasmatic nucleus (SCN), the brain’s central clock. The core communicates with the shell through vasoactive intestinal peptide (VIP). The shell releases arginine vasopressin (AVP), which changes how quickly corticotropin-releasing hormone is cleared. This connects the light cycle to the daily rise and fall of CORT through the hypothalamic–pituitary–adrenal (HPA) axis.

Each simulated individual has a particular sensitivity to light and particular strengths of VIP and AVP signaling. A permanent change in working hours favors a clock that adjusts quickly. If the change lasts only a few days, the same rapid response may move the clock far from the schedule to which it will soon return. That is why recovery time, direction of shifting and temporary displacement are evaluated separately.

## Questions that matter most

### 1. Does the recovery time depend on where midnight is placed?

For the permanent 12 h inversion in [Figure 9](COMPARISON.md#figure-9), the [MATLAB procedure](https://github.com/IPAndroulakis/Light-SCN-HPA/blob/b539ebe473115ca2da0496bc691ffeb3ba133637/properties_calculation.m#L138-L149) searches for the first CORT peak whose clock hour is at least 11.5 h earlier than the reference. A peak moving from 23:30 to 00:30 crosses midnight but moves only one hour. Subtracting clock readings directly can turn that small change into a large apparent shift.

Only **421 of 2,404** independent estimates agreed with the stored recovery times within 0.1 day. The original calculation recorded 69 missing crossings as zero and returned two negative times. Changing only the clock origin across 12 tests changed at least one result for every individual. Elapsed recovery should remain unchanged when the same peaks are relabeled.

A separate analysis used the circular mean of the final ten baseline peaks, a target 12 h away and a tolerance of half an hour. At least seven subsequent peaks were required and all later observed peaks had to remain in range. On the saved source histories, 2,275 recoveries were confirmed and 129 remained unresolved under every clock origin. The original peak pairing, start of observation and intended persistence rule should be confirmed before individual recovery times are assigned.

### 2. Does the phase-delay index describe the hormonal response?

A phase delay means the daily peak moves later. The paper counts the schedules on which CORT shifts later, out of 23 tested. The released index uses core Per/Cry activity across 12 schedules. Because signaling passes through the SCN shell and HPA axis, the two signals can shift at different rates.

In [Figure 12](COMPARISON.md#figure-12), higher values of the released core index were associated with faster recovery and larger transient displacements. Both directions persisted when uncertainty was allowed for all 175 individuals failing at least one numerical peak check. The corresponding associations for the 23-schedule CORT index could have either sign. This leaves the hormonal interpretation unresolved. The required evidence is the state column, schedule list and per-schedule direction classification used for the published index.

### 3. Which individuals tolerate rotating shifts?

In the [eight-day reversal](COMPARISON.md#figure-10), the largest separation between disturbed and untreated CORT peaks is tracked. Cumulative movement can approach 24 h even when the final clock reading is close to baseline. Both cumulative shift and shortest clock distance should be retained. For alternating shifts, [Figure 11](COMPARISON.md#figure-11) uses an inclusive 0.1 h cutoff in the plotting code, while Figure 12 uses a strict 0.05 h cutoff and additional filters. Only 1,152 of 2,404 independent period offsets agreed within 0.02 h. The baseline schedules and group definitions need to be matched before comparing memberships.

There is a direct conflict within the paper. The Figure 11 caption places group A at higher light sensitivity, while the results text places group B higher. In the [released analysis](https://github.com/IPAndroulakis/Light-SCN-HPA/blob/b539ebe473115ca2da0496bc691ffeb3ba133637/plot_properties.m#L40-L109), group B retains a period close to 24 h on a schedule of two inverted days and five normal days. Applying the [plot filters](comparison/report.py) to the [first](comparison/joint1.json), [second](comparison/joint2.json) and [third](comparison/joint3.json) sets of results gives the following medians.

| Figure 11 group | Individuals | Light sensitivity | Recovery after permanent inversion | Temporary displacement |
|---|---:|---:|---:|---:|
| A | 1,732 | 0.190 | 48.06 days | 3.70 h |
| B | 672 | 0.665 | 25.07 days | 22.79 h |

The ordering agrees with the results text. The displacement column uses the original convention, so 22.79 h describes nearly a full turn around the clock. Group labels and the period cutoff should be confirmed against the original plot legend before attributing the group difference to light sensitivity alone.

### 4. How similar were the baseline rhythms?

The [selection code](https://github.com/IPAndroulakis/Light-SCN-HPA/blob/b539ebe473115ca2da0496bc691ffeb3ba133637/properties_calculation.m#L14-L64) requires a seven-point sum of squared errors below 2.8 and periods within 0.02 h of 24 h for AVP and CORT. Only **318 of 2,404** replayed profiles stayed within 20% of nominal at every one of 193 first-day samples. All readable [Figure 6](COMPARISON.md#figure-6) envelope points were reproduced using the complete cohort. The pointwise interpretation would select a different population.

In a separate screen of 20,000 candidates, 2,419 were selected independently, including 2,397 released cases. Replaying MATLAB accounted for all 29 differing decisions. Denser sampling of the same trajectories alone changed 16 of 39 classifications tested. The screening records and peak-sampling grid are needed to establish how the reported 20% criterion was applied.

## Other checks

- **Baseline and entrainment.** Five of seven [Figure 2](COMPARISON.md#figure-2) curves agreed. Both shell transcript curves differed. The [phase-response curve](COMPARISON.md#figure-3) matched 19 of 25 readings within 0.1 h. A delay is positive in the source analysis, while the caption calls an advance positive. The reference peak and sign need to be specified together. All 54 [Figure 5](COMPARISON.md#figure-5) boundary points were within 0.15 h. Counts of entrained conditions were more sensitive to how peaks were sampled, with 10 of 10 differences matching under the source procedure and 8 of 10 independently.
- **Which equations generated the panels?** The [export follows MATLAB](MODEL_CARD.md#paper-comparison). Light intensity and half-saturation are 0.04 and 2 in code versus 1 and 50 in print. Both pairs give the same fraction of 1/51. The transcription denominators, shell exponents (3.0919 and 8 versus 3 and 9), receptor binding (0.00329 versus 0.03) and nuclear loss differ. MATLAB removes the full nuclear flux and recycles 49%. Printed Eq. 24 removes only the recycled fraction. The code supplies the missing IC50 of 26.2. Each figure needs its generating parameter set and equation version.
- **Which signals were plotted?** In [Figure 4](COMPARISON.md#figure-4), activity was measured above 90% of the maximum plus 10% of the mean in [the code](https://github.com/IPAndroulakis/Light-SCN-HPA/blob/b539ebe473115ca2da0496bc691ffeb3ba133637/actogram_yl.m#L20-L68). The caption uses the minimum in place of the mean. VIP and AVP gave 4 of 12 matches. Substituting transcripts after inspection gave 12 of 12. Original plotting arrays would identify the signals.
- **Which day starts the plot?** The [four nominal schedules](../../protocols/li_2021_scn_hpa/check.json) agreed across formats. For [Figure 7](COMPARISON.md#figure-7), 13 of 27 initial marker readings agreed. The time origin after 1,200 h of settling and the day-200 tick positions need confirmation. The reported recovery threshold for a six-hour advance is a shift greater than 5.8 h. Correcting one missing-crossing index left the [Figure 8](COMPARISON.md#figure-8) selection of 1,908 individuals unchanged.

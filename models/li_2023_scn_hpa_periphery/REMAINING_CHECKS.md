# Li 2023 · Remaining questions and checks

[All ten papers](../../docs/REMAINING_CHECKS.md) · [Model card](MODEL_CARD.md) · [Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/li_2023_scn_hpa_periphery/README.md)

**The simulations support tighter alignment of peripheral clocks under stronger glucocorticoid rhythms. The timing of recovery after a shift is less certain.** The [paper](https://doi.org/10.1177/07487304231188541) relates faster recovery to shorter days before an advance and after a delay. Both associations appeared in the simulations. An advance moves the light cycle earlier, as in eastward travel. A delay moves it later, as in westward travel. For the specific six-hour shifts in Figure 6, the order of recovery was reversed. The implementation was expanded from [related author code](https://github.com/IPAndroulakis/SCN_HPA_photoperiod/blob/be22e68b9d5dd1272824f4ad1733937a013e483a/Probability_dependent_prob_Rsyn.m#L251-L302). The final study implementation was unavailable at review.

## How the central clock sets peripheral time

Light reaches the suprachiasmatic nucleus (SCN), the central clock. Signals from the SCN change the timing and size of the daily corticosterone (CORT) rhythm through the hypothalamic–pituitary–adrenal (HPA) axis. After a transport delay, the hormone binds a receptor. The nuclear complex promotes Per/Cry transcription in 1,000 simulated peripheral cells. Each cell has its own internal rhythm, so a common hormone signal can help the cells peak together.

The replication tracks two outcomes. **Phase shift** measures how far the final daily peak moves. **Recovery time** measures how many days pass before peaks settle near their new timing. Two schedules may end with the same peak time even if adjustment takes much longer under one of them. The origin and destination day lengths are varied separately to test this distinction.

## Questions that matter most

### 1. When has the peripheral clock recovered?

With eight hours of daylight before and after travel, [Figure 6](COMPARISON.md#figure-6) reports slower recovery after an advance. The simulated six-hour advance took **20.44 days** and the delay **30.86 days**. Shortening daylight from 16 to 8 h took 8.68 days versus 18 reported. Lengthening it took 27.68 versus 27 days. The disagreement is specific to the transition being tested.

The text describes less than one hour of variation between days. Figure 7 refers to reaching a band around the final phase. A drifting rhythm can move less than one hour per day while remaining far from its destination. In the [replication](comparison/NOTES.md#how-the-travel-simulations-were-scored), at least three peaks had to remain within one hour of an independently simulated destination phase, with no more than 0.25 h of drift over the final ten days in either the transition or the reference rhythm. Changing the definition on the same trajectories changed some recovery times but preserved the reversed advance–delay order. The original peak detector, destination reference and required number of consecutive days are needed.

### 2. How well do the travel predictions agree across schedules?

The five day lengths of 8, 10, 12, 14 and 16 h were paired at origin and destination. Each pair was tested under 3, 6 and 9 h advances and delays and a 12 h crossing. All 175 [published schedules](https://doi.org/10.25384/sage.23826558) were matched by origin, destination and shift. The 25 crossings of 12 h were kept separate from the directional regressions. Recovery was confirmed in 158 cases within 90 days. The longest published transition lasted 114 days. Extending the 17 unresolved cases beyond that duration would test whether the observation period was too short. A blank recovery time means the test ended without confirmation.

| Direction | Mean absolute phase error | Confirmed recovery times | Mean absolute recovery error |
|---|---:|---:|---:|
| Advance | 0.48 h | 75 of 75 | 8.98 days |
| Delay | 0.49 h | 62 of 75 | 7.66 days |
| 12 h crossing | 0.47 h | 21 of 25 | 10.41 days |

In the [paired results](comparison/paired.json), mean phase errors were under half an hour while mean recovery errors exceeded a week for every direction. For the six-hour schedules in [Figure 7](COMPARISON.md#figure-7), 31 of 97 scored values agreed.

The [refit](comparison/audit_jetlag.py) of the published workbook reproduced all 12 slope directions and significance decisions. Fitting the [independent simulations](comparison/report.py) reproduced **11 of 12 directions** and all 12 significance decisions. The estimated effect of destination daylight on advance recovery was +0.12 days per hour in the independent simulation versus −0.13 in the paper. Both estimates were statistically nonsignificant. This difference in sign provides little evidence for a true reversal. The delay recovery slope per hour crossed was 3.92 versus 1.89 days. The 13 unconfirmed delays could affect that estimate.

In practical terms, an extra hour of daylight at the origin was associated with 0.44 additional days of recovery after an advance in the simulations, compared with 1.21 days in [Supplementary Table 3](COMPARISON.md#supplementary-tables). After a delay, an extra hour at the destination was associated with 1.32 additional days versus 3.06 reported. The direction of the seasonal association is supported more consistently than its size. These estimates compare model schedules. A specific change in light exposure was not tested as a treatment.

### 3. Is the glucocorticoid signal sufficient to align peripheral clocks?

With 8 h of daylight, the [simulated daily CORT range](comparison/seasonal.json) was 0.210 and 354 of 1,000 cells peaked in the busiest 15-minute interval. With 16 h of daylight the range fell to 0.101 and that count fell to 112. The two changes are consistent with a stronger common signal concentrating the peak times. Because the light schedule and SCN connections also changed, this comparison alone cannot isolate the effect of amplitude.

Restoring glucocorticoid coupling increased [peripheral synchrony](COMPARISON.md#figure-s1) to 0.989 by day 60 versus 0.001 without coupling. The full simulation maintained coupling. The separate three-cell protocol switched it on at hour 400 and off at 1,600. Repeating both switches across 1,000 cells would test loss of synchrony after withdrawal. Varying only hormone amplitude while retaining the waveform timing would separate its effect from other seasonal changes.

### 4. Where does the timing difference first appear?

In [Figure 4](COMPARISON.md#figure-4), all nine CORT peaks were 0.90–1.15 h early. Dawn alignment and fixed midday were checked separately. A correction was estimated from the 12 h daylight profile by moving the peak 1.15 h later, multiplying concentrations by 0.858 and adding 0.006. Applying the same correction to all eight other waveforms brought them within tolerance. This fitted display adjustment is sensitive to peak location. The original annual light schedule and amplitude normalization remain unknown.

A second test supplied the CORT waveforms read from the paper directly to the peripheral equations. Seven of nine [Figure 5](COMPARISON.md#figure-5) phase comparisons then agreed, up from zero with simulated CORT. The summer distribution of peak times was still too broad. Part of the timing error therefore appears upstream of the peripheral clocks. At 12 h daylight the [saved ensemble](comparison/seasonal.json) peaked 16.5 h after dawn, 1.5 h before the stated liver Per/Cry target.

## Other checks

- **Peripheral feedback.** [Eq. 38](https://doi.org/10.25384/sage.23826555) names core nuclear PER–CRY without mapping 200 core cells to 1,000 peripheral cells. The precursor uses each cell’s own signal. Changing only the exponent from 8 to the published 9 [changed mean peripheral mRNA](../../protocols/li_2023_scn_hpa_periphery/checks.json) by up to 0.6413 at 39.75 h. Cell variability spans 0.955–1.015 versus 0.97–1.03 for ±3% around one.
- **Hormone and receptor equations.** [Eq. 29](COMPARISON.md#supplementary-tables) lacks the concentration of adrenocorticotropic hormone (ACTH) needed for half-maximal CORT production. The precursor makes CORT production proportional to ACTH. The clearance multiplier for corticotropin-releasing hormone is 1 + 8 × AVP in code and 1 + 8 × (1 + AVP) in print. When AVP is zero, those expressions give 1 and 9 respectively. HPA receptor binding is 0.00329 versus 0.03. Total nuclear exit is 0.57 per hour in code, with 49% recycled. The printed nuclear loss rate is 49% of that total. Peripheral free receptor loss and complex formation use distinct coefficients, 0.00329 and 1. Their concentration conversion and the units of Eq. 35 need clarification.
- **Entrainment.** [Figure 2](COMPARISON.md#figure-2) reproduced the uncoupled period after rounding, while phase depended on the observation time. Only 15 of 29 visible peripheral points met the [Figure 3](COMPARISON.md#figure-3) locking criterion. Original sampling windows and the criterion for stable phase are needed. In [Figure S2](COMPARISON.md#figure-s2), 35 of 129 shell AVP amplitudes changed by over 10% between cycles 101 and 102. Tighter numerical tolerances changed the ranges by at most 0.0059% in five repeat runs. This points to sensitivity to the measurement cycle. The [61 h numerical check](comparison/full.json) establishes agreement with the precursor equations on a fixed network. For [Figure S4](COMPARISON.md#figure-s4), synchrony was calculated over 48 h and the original protein trajectories are still needed.

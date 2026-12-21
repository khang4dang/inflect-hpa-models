# Li2023 · Paper and replication

[Study protocols](../../protocols/li_2023_scn_hpa_periphery/README.md) · [All comparisons](../../docs/COMPARISONS.md) · [Remaining questions and checks](REMAINING_CHECKS.md)

[Model card](MODEL_CARD.md) · [Antimony](model.ant) · [SBML](model.xml) · [Simulation methods](comparison/NOTES.md)

Li Y, Androulakis IP. The SCN-HPA-Periphery Circadian Timing System: Mathematical Modeling of Clock Synchronization and the Effects of Photoperiod on Jetlag Adaptation. Journal of Biological Rhythms. 2023;38(6):601–616. [DOI](https://doi.org/10.1177/07487304231188541).

## Evidence from the study records

The [journal supplement](https://journals.sagepub.com/doi/10.1177/07487304231188541#supplementary-materials) and Chapter 5 of Yannuo Li’s May 2023 dissertation were compared with the [precursor MATLAB equations](https://github.com/IPAndroulakis/SCN_HPA_photoperiod/blob/be22e68b9d5dd1272824f4ad1733937a013e483a/Probability_dependent_prob_Rsyn.m#L251-L302) and the [reaction model](model.ant).

| Quantity | Supplement and dissertation | Precursor and replication |
|---|---|---|
| Peripheral ensemble | 1,000 independent clocks driven by glucocorticoids | Two peripheral cells in the precursor sweep, expanded to 1,000 in the full export |
| Peripheral transcription | Coupling coefficient 1.8 nM⁻¹, constitutive activator 0.01 nM, inhibition constant 0.56 nM | All three values agree. The precursor calculates a cell-specific inhibition constant but uses the fixed 0.56 in transcription. |
| Feedback on peripheral Per/Cry | Supplementary Eq. 38 and dissertation Eq. 1 label nuclear PER–CRY as core. Supplementary Table 1, row 99 and dissertation Table A5 specify exponent 9. | Each cell’s own nuclear PER–CRY is used with [exponent 8](https://github.com/IPAndroulakis/SCN_HPA_photoperiod/blob/be22e68b9d5dd1272824f4ad1733937a013e483a/Probability_dependent_prob_Rsyn.m#L130). |
| Cell variability | Sobol sampling at ±3% | Multipliers range from 0.955 to 1.015, centered on 0.985. |
| AVP effect on the HPA axis | Coefficient 8 | 8 |

The stated calibration target for peripheral coupling was a liver Per/Cry peak six hours after lights-off under 12 h light and 12 h dark, equivalent to ZT18. This gives a separate phase check for the peripheral output.

### Peripheral binding

Supplementary Eqs. 34–37 and Table 1, rows 83–94 confirm a transport time of 0.25 h and distinct coefficients for free receptor loss (0.00329) and complex formation (1). The [precursor](https://github.com/IPAndroulakis/SCN_HPA_photoperiod/blob/be22e68b9d5dd1272824f4ad1733937a013e483a/Probability_dependent_prob_Rsyn.m#L254-L284) uses the same pair in both its glucocorticoid and mineralocorticoid receptor branches. Only the glucocorticoid branch is needed to drive the peripheral clocks. Separate reactions preserve both coefficients. The units printed for the loss coefficient in row 91 (μM h⁻¹) are inconsistent with the product of two concentrations in Eq. 35.

### Timing and observables

- **Figure 4.** The August 2022 notes compare schedules with fixed dawn, midday or dusk. Dissertation Figure 34 distinguishes the time references. Panel a aligns glucocorticoid profiles at dawn (ZT0). Panel b compares corticosterone amplitudes. Panels c–d hold midday fixed and compare glucocorticoid peak times and amplitudes. The amplitude normalization is unspecified.
- **Peripheral synchrony.** Dissertation Figure 36 uses consecutive two-hour intervals to calculate the synchronization index within a day.
- **Seasonal transitions.** Supplementary Figure S4 and dissertation Figure 37 report 18 days for 16 h to 8 h of light and 27 days for the reverse transition. These are study targets.
- **Jet lag.** The September 12, 2022 notes describe 50 schedules, with five initial and five final photoperiods of 8, 10, 12, 14 or 16 h and either a six-hour advance or delay. This was an earlier subset of the broader study. The notes do not establish how long a recovered phase had to persist.


### Full-network trajectory check

The [61 h comparison](comparison/full.py) followed 13,411 states through five light switches at 245 quarter-hour samples. The SBML reaction expressions and independently evaluated precursor equations were integrated with DOP853 on the same fixed graph. Light changes were imposed at the scheduled times in both calculations. The [maximum absolute difference](comparison/full.json) was 1.71 × 10⁻¹³. This test covers the reaction dynamics. Event execution was tested separately on the reduced networks.

### Travel schedules

A temporary zero-shift control block in the initial grid was replaced by the 25 published 12 h crossings. The 3, 6 and 9 h advances and delays were retained. Each simulation starts from the corresponding origin rhythm, switches to the destination network and follows the peripheral population for 90 days. Phase displacement is calculated from independent stationary rhythms. Recovery is scored separately from the simulated peak times. Blank recovery cells mark cases without a confirmed recovery.


The paper panels use original artwork. The simulation panels show results from the replication code. Original artwork retains its source licensing.

## Figure 1

| Paper | Replication |
|---|---|
| ![Original Figure 1](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/acfd/10615703/d3fdbdc39004/nihms-1914479-f0001.jpg) | SCN core and shell activity regulates the HPA axis through AVP. Glucocorticoid signaling couples the HPA output to peripheral oscillators. This panel describes the connections. |

## Figure 2

For 1,000 uncoupled cells, simulated period was 24.697 ± 0.236 h, matching 24.70 ± 0.24 h after rounding. Last-peak phase modulo 24 h gave 3.304 ± 1.818 rad against 3.10 ± 1.76. Observation time and phase definition remain open.

| Paper | Replication |
|---|---|
| ![Original Figure 2](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/acfd/10615703/d0f95a6898a8/nihms-1914479-f0002.jpg) | ![Replication Figure 2](comparison/simulation_fig2.png) |

## Figure 3

Across 210 light conditions, strict entrainment was confirmed at 120/133 visible SCN points, 39/56 HPA points and 15/29 peripheral points. Gray background points show the tested grid.

| Paper | Replication |
|---|---|
| ![Original Figure 3](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/acfd/10615703/f7015227d786/nihms-1914479-f0003.jpg) | ![Replication Figure 3](comparison/simulation_fig3.png) |

## Figure 4

Nine CORT waveforms peak 0.90–1.15 h early. None of the nine phase comparisons met the 0.25 h tolerance and one amplitude met the 5% tolerance. Annual forcing and normalization remain unresolved for panel b.

| Paper | Replication |
|---|---|
| ![Original Figure 4](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/acfd/10615703/66993b2ca611/nihms-1914479-f0004.jpg) | ![Replication Figure 4](comparison/simulation_fig4.png) |

## Figure 5

Final peak distributions are shown for four seasons with 1,000 cells each. For nine photoperiods, seven ensemble amplitudes were within 5% and phase errors were 1.24–2.40 h.

| Paper | Replication |
|---|---|
| ![Original Figure 5](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/acfd/10615703/6444e0ad3d22/nihms-1914479-f0005.jpg) | ![Replication Figure 5](comparison/simulation_fig5.png) |

## Figure 6

The 60-day ensemble traces show four transitions. Extending the seasonal runs to 90 days gave 8.68 and 27.68 days for shortening and lengthening light, against 18 and 27 days. Six-hour advance and delay recovered in 20.44 and 30.86 days, reversing the reported ordering.

| Paper | Replication |
|---|---|
| ![Original Figure 6](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/acfd/10615703/14746182fbd2/nihms-1914479-f0006.jpg) | ![Replication Figure 6](comparison/simulation_fig6.png) |

## Figure 7

Fifty simulated ±6 h schedules yield 100 phase and recovery values. Three recoveries remain unresolved and 31 of the 97 scored values agree with the published maps.

| Paper | Replication |
|---|---|
| ![Original Figure 7](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/acfd/10615703/9dda162a9a85/nihms-1914479-f0007.jpg) | ![Replication Figure 7](comparison/simulation_fig7.png) |

## Figure 8

Separate regressions use 75 advances and 75 delays for phase, 75 advances and 62 delays for confirmed recovery. The simulations match 11 of 12 published slope directions and all 12 significance decisions at *p* < 0.05. For recovery after an advance, each additional hour of destination daylight gave a slope of +0.12 days in the simulations and −0.13 days in the paper. Neither estimate was statistically significant. Recovery increased by 2.30 days per hour advanced and 3.92 days per hour delayed after adjusting for the two light durations.

| Paper | Replication |
|---|---|
| ![Original Figure 8](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/acfd/10615703/3c5aa099b12f/nihms-1914479-f0008.jpg) | ![Replication Figure 8](comparison/simulation_fig8.png) |

### Matched simulations and Supplementary Table 2

The [paired calculation](comparison/paired.py) joins each simulation to the [published workbook](https://doi.org/10.25384/sage.23826558) by both light durations and crossing direction. Directional regression coefficients above use the simulations. The [Supplementary Table 3 refit](#supplementary-tables) below uses the published output values.

| Crossing | Phase pairs | Mean absolute error (h) | Recovery pairs | Mean absolute error (days) |
|---|---:|---:|---:|---:|
| Advance, 3–9 h | 75 | 0.478 | 75 | 8.98 |
| Delay, 3–9 h | 75 | 0.492 | 62 | 7.66 |
| 12 h | 25 | 0.471 | 21 | 10.41 |

All 175 schedules were simulated and 158 met the recovery criterion. The 17 unconfirmed recovery times were excluded from the [paired errors](comparison/paired.json). For all 25 new 12 h crossings, the two integrators agreed within 3.91 × 10⁻⁷ scaled difference during a separate 48 h check under final periodic forcing.


## Figure S1

The paper switches coupling on at hour 400 and off at 1600. The simulation starts at restoration and follows sustained coupling. Restoring glucocorticoid coupling increased synchrony to 0.989 by day 60. The uncoupled control remained near 0.001.

| Paper | Replication |
|---|---|
| ![Original Figure S1](comparison/original_figS1.png) | ![Replication Figure S1](comparison/simulation_figS1.png) |

## Figure S2

For the 129 conditions with locked core Per/Cry rhythms, the SCN was continued from the saved 100th cycle through two additional light cycles. The plots show the cycle 102 peak-to-trough range of each ensemble mean divided by its own maximum across the grid.

| Paper | Replication |
|---|---|
| ![Original Figure S2](comparison/original_figS2.png) | ![Replication Figure S2](comparison/simulation_figS2.png) |

## Figure S3

For 8 and 16 h of light, final-day cell distributions and two-hour sliding synchrony were computed from all 1,000 cells. The bands span the 5th to 95th percentiles.

| Paper | Replication |
|---|---|
| ![Original Figure S3](comparison/original_figS3.png) | ![Replication Figure S3](comparison/simulation_figS3.png) |

## Figure S4

Rolling 48 h peripheral synchrony was calculated for the four Figure 6 transitions. The advance recovers faster in the precursor, reversing the published order. The protein trajectories were unavailable.

| Paper | Replication |
|---|---|
| ![Original Figure S4](comparison/original_figS4.png) | ![Replication Figure S4](comparison/simulation_figS4.png) |

## Figure S5

| Paper | Replication |
|---|---|
| ![Original Figure S5](comparison/original_figS5.png) | Schedule schematic. The simulation encodes advance as negative and delay as positive. This reverses the caption’s sign convention while keeping direction labels. |

## Figure S6

Ten maps summarize phase and recovery after 3 h and 9 h advances and delays and all 25 crossings of 12 h. Phase displacement for a 12 h crossing is reported as the magnitude of the workbook’s negative shift, using 12 h plus the destination minus origin stationary peak time.

| Paper | Replication |
|---|---|
| ![Original Figure S6](comparison/original_figS6.png) | ![Replication Figure S6](comparison/simulation_figS6.png) |

## Figure S7

The 175 schedules are included. Each point requires a confirmed recovery. The 12 h crossings are plotted separately and excluded from the Figure 8 directional regressions.

| Paper | Replication |
|---|---|
| ![Original Figure S7](comparison/original_figS7.png) | ![Replication Figure S7](comparison/simulation_figS7.png) |

## Supplementary tables

The three [journal supplements](https://journals.sagepub.com/doi/10.1177/07487304231188541#supplementary-materials) were checked against the May 2023 dissertation and the replication code.

### Supplementary Table 1 · Nominal model parameters and sources

The [published parameter table](https://doi.org/10.25384/sage.23826555) contains 119 entries. The comparisons below focus on the connections between subsystems and the terms that differ between the published equations and the [reaction model](model.ant).

| Parameter or process | Published supplement | Replication |
|---|---|---|
| Core–shell connectivity, rows 61–63 | Maximum photoperiod 16 h, exponent 4, minimum probability 0.01 | Same inputs. Connection probability at 12 h is 0.0316. |
| HPA feedback constants, Eqs. 27, 30 | No separate values for Kp1 or IC50,GRm in Table 1 | Kp1 = 6.5367 and IC50,GRm = 26.2 |
| AVP effect on CRH clearance, row 67 | Eq. 27 uses 1 + 8(1 + AVP) | 1 + 8 × mean shell AVP |
| Adrenal response to ACTH, row 72 | Eq. 29 uses a saturating response. The synthesis constant is 0.73 h⁻¹. No separate half-saturation constant is listed. | Linear response with coefficient 0.7281 h⁻¹ |
| Nuclear receptor loss in the HPA axis, rows 77–78 | Eq. 33 uses 0.49 × 0.57 h⁻¹ | Total exit rate 0.57 h⁻¹, with 49% recycled |
| HPA receptor binding, row 79 | 0.03 | 0.00329 |
| Peripheral transport and binding, rows 83, 91–92 | Delay 0.25 h, free receptor loss coefficient 0.00329, complex formation coefficient 1 | All three values agree. |
| Peripheral transcription, rows 95, 98–99, 119 | Coupling strength 1.8, inhibition constant 0.56, exponent 9, constitutive activator 0.01 | The exponent is 8. The other three values agree. The exponent of 9 is also listed in dissertation Table A5. |

### Supplementary Table 2 · Phase shifts and jet lag transition times

The [published workbook](https://doi.org/10.25384/sage.23826558) and dissertation Table A6 were compared cell by cell. Each of the five origin photoperiods was paired with each of the five destination photoperiods (8, 10, 12, 14 or 16 h of light). Each pair was evaluated under seven schedules.

| Quantity | Published workbook | Independent check against Table A6 |
|---|---|---|
| Schedules | 3, 6 and 9 h advances and delays, plus a 12 h crossing | All 175 schedule combinations present |
| Phase shift | 175 entries in hours | 175 exact matches, including the signed 12 h block |
| Transition time | 175 entries in days | 175 exact matches |
| Longest advance response | 114 days for a 3 h advance from 12 to 16 h of light | 114 days, retained in the regression |
| Longest delay response | 68 days for a 6 h delay from 14 to 16 h of light | 68 days, retained in the regression |

This checks the inputs used to refit the regressions. The 175 transition times are published simulation outputs.

### Supplementary Table 3 · Regression coefficients and intercepts

Four ordinary least-squares models were refitted to the values in Supplementary Table 2. Each direction contributes 75 schedules. The 25 crossings of 12 h have no separate advance or delay label and were excluded from these directional fits. Coefficients are listed in order of **origin day length, destination day length, hours crossed, intercept**.

| Outcome | [Published coefficients](https://doi.org/10.25384/sage.23826561) | Refit coefficients | Published R² | Refit R² |
|---|---|---|---:|---:|
| Advance, shift (h) | 0.3536, −0.3575, 0.9910, 0.0897 | 0.3570, −0.3641, 0.9979, 0.0728 | 0.995 | 0.9972 |
| Delay, shift (h) | −0.36, 0.36, 1.00, −0.02 | −0.3636, 0.3639, 1.0063, −0.0205 | 0.997 | 0.9970 |
| Advance, transition (days) | 1.21, −0.13, 2.27, 5.67 | 1.2200, −0.1167, 2.2667, 5.4000 | 0.223 | 0.2241 |
| Delay, transition (days) | −0.21, 3.06, 1.89, −15.013 | −0.2133, 3.0633, 1.8867, −15.0133 | 0.723 | 0.7234 |

When the published workbook is refitted, all 12 predictor signs and all 12 significance decisions at *p* < 0.05 agree. The [independent simulations](#figure-8) match 11 of those signs. Both photoperiods and crossing size predict phase shift in either direction. For transition time, the significant predictors are origin photoperiod and crossing size for advances, and destination photoperiod and crossing size for delays. The largest intercept difference is 0.27 days for advances. The published tables do not resolve why the coefficients differ.

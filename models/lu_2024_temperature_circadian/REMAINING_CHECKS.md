# Lu 2024 · Remaining questions and checks

[All ten papers](../../docs/REMAINING_CHECKS.md) · [Model card](MODEL_CARD.md) · [Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/lu_2024_temperature_circadian/README.md)

**The simulations support the central finding that a daily temperature rhythm can align peripheral cell clocks.** They also support the [paper’s](https://doi.org/10.3389/fsysb.2024.1256398) prediction that the same temperature change can improve alignment on one weekly schedule and reduce it on another. The main questions concern which individuals benefit, how long alignment takes, and how closely the model predicts experimental gene timing.

## How to read the experiments

A peripheral clock is a molecular system within a cell that produces a roughly daily rhythm. Individual cells can have slightly different cycle lengths. Even if all start together, over several days their peaks can drift apart. A regular temperature change provides a common timing signal. The model describes how this signal activates heat shock factor 1 (HSF1), a protein that influences the transcription of the clock genes Per and Cry.

The [reference schedule](COMPARISON.md#figure-a1) is 12 hours at 38.5 °C followed by 12 hours at 35.5 °C, a 3 °C peak-to-trough range. A reversed day starts cool and ends warm. For example, a 5:2 week has five reversed days followed by two normal days.

Three levels of simulation are used.

| Level | What it represents | What is measured |
|---|---|---|
| Single cell | One clock with a specified set of rates | The timing and size of the rise and fall of proteins and messenger RNA (mRNA). |
| Population of cells | Many clocks with slightly different rates experiencing the same temperature schedule | How closely the cells peak together and whether they follow the imposed cycle. |
| Virtual individual | One set of temperature-sensing parameters shared by a simulated population of cells | How well this population stays synchronized under different schedules. |

The synchrony score compares the variation over time of the population average with the average variation of individual cells. A score near 1 means their rhythms reinforce one another. Near 0, peaks in some cells can be cancelled by troughs in others. The score measures agreement among cells. Entrainment to temperature also requires the cells to follow the external timing signal.

## Questions that matter most

### 1. Does sensitivity to temperature variation help only under the three-reversed-day schedule?

**The regression results do not support an exclusive effect.** The [Results section](https://www.frontiersin.org/journals/systems-biology/articles/10.3389/fsysb.2024.1256398/full) attributes a contribution from sensitivity to temperature variation only to the 3:4 schedule. Both [Table 2](COMPARISON.md#table-2--individual-temperature-sensing-and-peripheral-synchrony) and the [replicated regressions](comparison/report.py) show a positive coefficient for this predictor under every schedule.

Three properties were varied across virtual individuals. They determine how strongly cells respond to mean temperature, how strongly they respond to changes around that mean and how the first temperature signal is converted into the second. The regression estimates how synchrony changes with each property when the other two are held fixed.

| Reversed and normal days | Published coefficient for variation sensitivity (β₂) | Replicated β₂ | Replicated p-value |
|---|---:|---:|---:|
| Normal schedule | 0.089 | 0.089650 | 0.00000536 |
| 6 and 1 | 0.144 | 0.144404 | 0.000503 |
| 5 and 2 | 0.369 | 0.368752 | 0.000112 |
| 3 and 4 | 0.623 | 0.622727 | 7.09 × 10⁻¹⁴ |

For example, a 0.1-unit increase in sensitivity corresponds to a fitted increase in synchrony of about 0.062 under 3:4 and 0.037 under 5:2. The estimate is largest under 3:4. If the article intended a threshold for a practically important benefit, that threshold needs clarification.

All 16 coefficients, including the intercepts, met the comparison tolerance. All significance decisions agreed at *p* < 0.05. The negative association between sensitivity to **mean** temperature and synchrony was also recovered. The discrepancy is in how one predictor is interpreted in the text.

### 2. Are individuals who synchronize well initially more resilient to schedule changes?

Of 300 candidate individuals, 72 met the published implementation’s selection criteria. Their population-average Per/Cry mRNA period was within 0.02 hours of 24 hours, and synchrony was at least 0.8. [All 72 selections](COMPARISON.md#population-selection-and-synchrony) were recovered. The largest difference from the archived selection scores was 0.00000154.

As a further check of [Figure 7](COMPARISON.md#figure-7), baseline synchrony was compared with each individual's subsequent synchrony using the same 72 rows of [simulated results](comparison/synthetic.json). The Pearson correlations between column 4 and columns 5–7 were 0.962, 0.947 and 0.540 for 6:1, 5:2 and 3:4. A high positive correlation means individuals who scored well initially tended to score well relative to their peers after the change. The association was weakest under 3:4. These comparisons concern the candidates who already synchronized well enough to be selected.

The visible Figure 7 marker positions agreed within 0.03. Overlapping symbols limited the six-reversed-day check to 40 independent centers, four short of the 44 required. The other two schedules yielded 63 and 68 centers. The original plotting coordinates would show which individuals occupy overlapping positions.

### 3. Does a stronger temperature change always improve synchronization?

Under an uninterrupted daily cycle, the [1,000-cell simulations](comparison/amplitude.json) gave Per/Cry mRNA synchrony of 0.00058 at constant temperature, 0.463 at a 1 °C range and 0.950 at 5 °C. Disabling HSF1 input also gave very low synchrony (0.00068). These results support the proposed route from temperature through HSF1 to the clock.

Under alternating schedules, the effect depended on which part of the week was changed. The following means were calculated from the last 100 of the 200 daily synchrony scores saved for each [Figure 6 simulation](comparison/shifts.json). Only the temperature range on reversed days was varied.

| Schedule | 1 °C | 3 °C | 5 °C |
|---|---:|---:|---:|
| 5 reversed, 2 normal | 0.015 | 0.549 | 0.858 |
| 3 reversed, 4 normal | 0.592 | 0.089 | 0.053 |

When reversed days dominated the week, increasing their temperature range reinforced the dominant schedule. When normal days dominated, a weaker reversed-day signal allowed the cells to remain more aligned. This is consistent with the [Figure 6](COMPARISON.md#figure-6) Results explanation.

**Which schedule was actually used?** Parts of the Results and Discussion refer to 4:3. The Figure 5B and 6B captions and the released simulations specify three reversed and four normal days. The reconstruction follows the latter. Swapping those counts would change which days dominate, so this distinction matters for interpreting the experiment. Across [Figures 5–6](COMPARISON.md#figure-5), 258 of 262 identifiable markers agreed after overlapping symbols were reviewed. The original day-specific coordinates would clarify the four mismatches.

### 4. Do cellular clocks stop when the temperature signal is removed?

A small population-average rhythm can arise because cells peak at different times. After the [return to constant temperature](comparison/reset.json), the simulation still showed measurable individual periods and widely dispersed phases. The abstract’s description of abolished oscillations is therefore best interpreted at the population level. The model supports loss of coordination among cells.

[Figure 3](COMPARISON.md#figure-3) shows roughly 30 days to synchronize and 45 to desynchronize. The text specifies 720-hour windows, while the [released analysis](https://github.com/IPAndroulakis/Temperature-induced-CR/blob/21dc726dc729c5bc15895d388090028aba79e4b6/Codes/Temp_HSF1_PCG_code.m) uses 72 hours. A 30-day average smooths changes over a much longer interval than a three-day average. The figure also leaves open how close a signal must be to its final level before it is considered settled.

In a separate analysis, temperature cycling began on day 10 and ended on day 65. The two starting schedules, two measures of the rhythm, three reference lengths (5, 10 or 15 days) and three tolerances (2%, 5% or 10%) gave 36 paired comparisons. Each measure had to enter the target band and stay there for the remaining observation period. Synchronization was faster in all 36 comparisons.

| Measure with a 5% band and ten-day final reference | Time to settle after cycling began | Time to settle after cycling ended |
|---|---:|---:|
| Daily synchrony | 25–26 days | 29 days |
| Size of the population-average mRNA rhythm | 21 days | 38 days |

The direction is robust across these definitions. Exact durations require the original observable, averaging window and stopping rule.

### 5. Does the calibrated clock predict the experimental peaks?

All 41 parameters agree with Table 1 after rounding. Both reaction formats recovered 24-hour periods for all seven clock variables and the [calibration objective](comparison/calibration.json) of 2.11328. All six [Figure 2](COMPARISON.md#figure-2) simulated waveforms passed the comparison against the published model. The underlying experimental timing differs.

| Quantity | Experimental target or marker | Replication | Timing difference |
|---|---:|---:|---:|
| Cytoplasmic PER/CRY protein after warming | 18 h | 16.81 h | 1.19 h early |
| Per/Cry mRNA after cooling | 23 h | 2.11 h | **3.11 h late** |
| Bmal1 mRNA after cooling | 12 h | 11.19 h | 0.81 h early |

Because the rhythm repeats every 24 hours, a peak at hour 23 is one hour before the next cycle starts. A peak at hour 2.11 in that next cycle is 3.11 hours later.

The [fitting procedure](COMPARISON.md#calibration-and-phase) uses the protein peak and two features of HSF1 activity. The transcript peaks are separate tests. The three fitted features constrain only three local combinations of nine adjusted parameters, so several parameter changes can leave the fit nearly unchanged. Finer output spacing changed the protein peak by just 0.01 hours. The optimizer seed, starting vector and iteration log are needed to reconstruct the search. Independent transcript measurements would help assess the remaining phase error.

## Other checks

**[Figures 3–4](COMPARISON.md#figure-4) and [S1](COMPARISON.md#figure-s1).** Rechecking grayscale traces recovered the constant-temperature and HSF1-disabled waveforms. Only 29 of 49 Figure 4B readings and 9 of 35 S1 mRNA readings were visible. Four of eight waveform groups and four of nine series describing variation among cells met the criteria. Source traces and the precise error-bar calculation would allow the hidden points and cell-to-cell variation to be checked.

**[Figure S2](COMPARISON.md#figure-s2).** This panel asks which temperature ranges and cycle lengths entrain the cells. All 45 visible entrainment points were recovered, with 15 additional simulated points. Original MATLAB replay also retained the extra point at a 3 °C range and a 23.4-hour cycle, with synchrony 0.873359. The final plotting filter is needed to explain why these combinations were absent from the figure.

**[Figure S3](COMPARISON.md#figure-s3).** The first 47 selected rows matched 131 readable colors but only four of 16 Table 2 coefficients. The full 72 remain supported for Table 2. Selection uses 501 cells over 20 days, Figure 7 uses 500 cells with 50 nominal days, and S3A describes 100 days. Changing the cell sample alone shifted synchrony by up to 0.00926 and changing the observation period shifted it by up to 0.00366. The S3 row indices and averaging code would resolve which comparison applies.

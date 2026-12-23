# Rao 2018 · Remaining questions and checks

[All ten papers](../../docs/REMAINING_CHECKS.md) · [Model card](MODEL_CARD.md) · [Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/rao_2018_chronopharmacology/README.md)

**At midnight, a single injection reduced the daily cortisol range by 19.72%. Repeated daily injections at midnight increased it by 12.16%.** Both results agree with the original Figure 6 values. This reversal supports the conclusion of [Rao and colleagues](https://doi.org/10.1080/07420528.2018.1498098) that the first response can be misleading about long-term treatment. The clock labels for the rest of the single-dose curve and the effects of a hormone challenge during treatment still need to be resolved.

## Why dosing time can change the body's own cortisol rhythm

The human hypothalamic–pituitary–adrenal (HPA) axis is a feedback loop. The hypothalamus releases corticotropin-releasing hormone (CRH), which stimulates the pituitary to release adrenocorticotropic hormone (ACTH). ACTH signals the adrenal glands to produce cortisol. When cortisol binds to glucocorticoid receptors, the resulting complexes enter the cell nucleus and suppress further CRH and ACTH production.

In this model, a synthetic glucocorticoid can activate the same feedback. An injection puts the drug directly into circulation. An oral dose has to be absorbed, and the slow oral formulation adds a delay. Even if all three doses are given at the same hour, their strongest effects can occur at different points in the natural cortisol cycle.

Two measurements capture different effects of treatment. **Amplitude** here means the difference between the daily cortisol peak and trough. **Peak time** is the clock time of the highest value. A dose can preserve the range while moving the peak by several hours. Both measurements are needed to assess preservation of the rhythm. The files use `CORT` for cortisol produced by the body and `GC` for circulating synthetic drug.

## Questions that matter most

### 1. What happens in the 24 hours after a midnight injection?

The [recovered study protocol](../../protocols/rao_2018_chronopharmacology/diurnal/figure6.py) was run for 100 days to establish the untreated rhythm. One more untreated day was recorded. At the next midnight, simulation hour 2,424, circulating synthetic glucocorticoid was set to one model unit. Cortisol and the other states were left unchanged. The response was followed through hour 2,448, including the last sample before any second injection. A matched untreated run followed the same light cycle over those 24 hours.

[Figure 6](COMPARISON.md#figure-6) measures the size of the daily cortisol swing. The untreated reference is the mean peak-to-trough range from hours 480 to 2,400. The percent change is 100 × (treated range / untreated reference − 1). For the repeated treatment comparison, the ranges were averaged over late cycles. The [numerical results](../../protocols/rao_2018_chronopharmacology/diurnal/figure6.json) were checked against the values stored in the original MATLAB figure.

| Midnight IV schedule | Original amplitude change | Replication |
|---|---:|---:|
| First 24 hours after one injection | −19.7237% | −19.7232% |
| Repeated daily injections | +12.1601% | +12.1601% |

The untreated range was 2.3893. After one injection the peak fell from 2.6965 to 2.2523, and the trough rose from 0.3072 to 0.3343. Together those changes narrowed the range to 1.9181. On the three-minute sampling grid, the peak moved from 07:18 to 06:00. The area under the cortisol curve measures total exposure over the day. It fell from 35.0307 to 30.4011 arbitrary concentration units × hours, a reduction of 13.22%. The difference between the two percentages reflects the shape of the hormone profile.

#### Why does the rest of the single-dose curve look different?

Each point in the full curve represents a separate dosing experiment. One injection at 01:00 was followed to 01:00 the next day, for example. For each trial, the first local peak and trough within the next 24 hours were measured. A value at the edge of the window can be high while cortisol is still rising. Treating that edge as a peak changes the result at several hours. At midnight the two methods agree.

The [clock comparison](../../protocols/rao_2018_chronopharmacology/diurnal/clock_check.json) shows a systematic difference between the two series. Only midnight and noon agreed within 0.01 percentage points when each single-dose result was compared with its own hour label. Comparing a simulated injection at hour `h` with the plotted point at `(24 − h) mod 24` brought 23 of 24 results within that distance. The root mean square error, a measure that gives larger discrepancies more weight, fell from 39.44 to 0.12 percentage points. The repeated-dose series already agreed at 23 of 24 hours in ordinary clock order.

The original [Figure 7](COMPARISON.md#figure-7) provides an independent check. The first 24 hours of the 01:00 trajectory show a reduction of 11.81%, almost exactly the value plotted at 23:00 in Figure 6. The 22:00 trajectory gives −41.81%, plotted at 02:00. The 09:00 trajectory gives +4.85%, plotted at 15:00. This pattern suggests that the single-dose values were assigned to hours in reverse order. Midnight and noon stay fixed under that reversal.

The exception involves the trajectory labeled 15:00. All 99 dosing restarts in Figure 7 occur at hour 14.92 (14:55:12), with the first state taken at hour 14.90. Replaying those times gives −18.4704% for the first day, matching the saved trajectory. The corresponding 09:00 point in Figure 6 is −18.4517%. An injection at exactly 15:00 gives −19.0566%. The [comparison script](../../protocols/rao_2018_chronopharmacology/diurnal/compare_figure6.py) checks the saved times directly.

**What remains to be confirmed?** The original plotting command would show how the first-dose amplitudes were assigned to clock hours in Figure 6. The reason for using 14.92 hours also remains open. The replication plot retains the simulated injection times. These questions affect which hours show the largest changes. The midnight comparison is independent of both issues. The oral series in [Figure S2](COMPARISON.md#figure-s2) needs a separate check.

### 2. Which daily dosing results can be tied to the original equations?

In the [recovered oral protocol](../../protocols/rao_2018_chronopharmacology/oral/response.py), 2,400 hours of settling are followed by an untreated day. Each daily dose replaces the gut amount while circulating drug carries over. Omitting the extra day increased the [Figure 2](COMPARISON.md#figure-2) drug concentration error from 6.29 × 10⁻¹⁰ to 0.01878 across 48,100 saved samples. For [Figure 4](COMPARISON.md#figure-4), the [24 amplitude changes](../../protocols/rao_2018_chronopharmacology/oral/figure4.json) differed from the archived values by an RMS of 0.000123 percentage points.

In an earlier reconstruction called H4A, four stages were used to represent the delayed effect of light, and only part of the receptor pool was recycled after nuclear exit. This model was fitted using untreated profiles and the 01:00 and 15:00 IV profiles in [Figure 7](COMPARISON.md#figure-7). Its six amplitude and peak-time curves in Figure 4 agreed with readable markers within 0.56–1.64 pixels RMS. When amplitude and timing were paired by dosing hour in [Figure 5](COMPARISON.md#figure-5), the IV and slow oral errors rose to 7.28 and 8.87 pixels. Overlapping markers make the hour assignments uncertain. The original slow-release dosing function and the paired numerical values by hour would distinguish a mismatch in dynamics from a marker assignment error.

### 3. Was CRH or ACTH given, and does treatment alter the response?

The manuscript names CRH but cites the ACTH equation. The [supplementary table](COMPARISON.md#supplementary-parameter-table) labels the 0.5 impulse ACTH. Stimulating CRH engages the pituitary before the adrenal response. Adding ACTH bypasses that step.

For each pulse, the [challenge test](../../protocols/rao_2018_chronopharmacology/challenge.py) measured the area under the cortisol curve for four hours. The area from a second run without that pulse was subtracted over the same hours. This leaves the extra cortisol exposure attributable to the challenge, even when cortisol would naturally have risen or fallen during those hours.

The archived values here are numerical, so errors are measured in cortisol area units. For the 12 untreated [Figure 9](COMPARISON.md#figure-9) points, adding 0.5 to CRH gave an RMS error of 0.0000322. ACTH gave 0.141 even after its dose was fitted. Starting at midnight instead of simulation hour 2,000 (08:00) gave 0.266. **The untreated series supports CRH.**

Figure 9 also asks whether a rhythm suppressed by daily drug treatment responds differently to a CRH pulse. The earlier fit matched the 15:00 IV curve. One marker in the 01:00 series could not be read reliably. Both treated series still need the recovered dosing history, including the handling of residual IV drug. Each challenge should be compared with the same ongoing treatment without the pulse.

## Other checks

### Do the example files represent long-term dosing?

In the recovered study protocol, four stages delay the effects of both light and darkness. Receptor complexes leave the nucleus at the full exit rate and 49% of the receptors are recycled. The [default example](MODEL_CARD.md#paper-comparison) uses three stages and slows nuclear exit by multiplying the exit rate by the recycling fraction. This can prolong the feedback signal. The example’s 72-hour schedule cannot establish long-term dosing effects.

### Why are the predicted oral peaks slightly early?

The fast oral peak at 2.68 hours falls at 2.70 on the sample grid. The original code reports the following sample, 2.75 hours, which explains the fast peak in the paper. The same offset would move 8.35 to 8.40 for slow release. The slow-release code is needed to confirm whether the same indexing was used.

### Does a high dose suppress cortisol regardless of timing?

The fitted IV comparison passed at 11 strengths in [Figure 8](COMPARISON.md#figure-8). In the [simulated dose series](comparison/simulated.json), all 24 hours showed suppression at 40 times the nominal dose, ranging from 27.46% to 45.84%. At ten times the nominal dose, increases up to 22.70% were still seen. The conclusion about suppression at every dosing hour therefore depends on how high the dose is.

Only 477 of 1,584 points were readable across Figures S4, S6 and S7, and seven of 66 curves passed. For Figures S8–S10, seven IV, five fast oral and four slow oral curves passed out of 11 per route. Numerical values indexed by dose and time are needed to resolve the supplementary comparisons.

The recovered oral protocol sets the nominal dose to one on the model scale. The earlier fitted model used an estimated input of 0.961549. A dose expressed in milligrams cannot be derived from this number alone. Conversion requires molecular weight, bioavailability, distribution volume, relative receptor potency and the concentration scale.

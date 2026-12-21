# Rao 2018 · Remaining questions and checks

[All ten papers](../../docs/REMAINING_CHECKS.md) · [Model card](MODEL_CARD.md) · [Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/rao_2018_chronopharmacology/README.md)

**The effect of daily dosing time on endogenous cortisol is supported most clearly for fast oral delivery.** In the recovered model, the same daily dose increased cortisol amplitude by 10.67% at midnight, changed it by only +0.19% at 06:00 and reduced it by 46.40% at 13:00. Two further claims in [Rao and colleagues](https://doi.org/10.1080/07420528.2018.1498098) remain open. How well does a single dose predict the long-term response, and how does treatment change the response to a hormone challenge?

## Why dosing time can change the body's own cortisol rhythm

The human hypothalamic–pituitary–adrenal (HPA) axis is a feedback loop. The hypothalamus releases corticotropin-releasing hormone (CRH), which stimulates the pituitary to release adrenocorticotropic hormone (ACTH). ACTH signals the adrenal glands to produce cortisol. When cortisol binds to glucocorticoid receptors, the resulting complexes enter the cell nucleus and suppress further CRH and ACTH production.

In this model, a synthetic glucocorticoid can activate the same feedback. An injection puts the drug directly into circulation. An oral dose has to be absorbed, and the slow oral formulation adds a delay. Even if all three doses are given at the same hour, their strongest effects can occur at different points in the natural cortisol cycle.

Two measurements capture different effects of treatment. **Amplitude** here means the difference between the daily cortisol peak and trough. **Peak time** is the clock time of the highest value. A dose can preserve the range while moving the peak by several hours. Both measurements are needed to assess preservation of the rhythm. The files use `CORT` for cortisol produced by the body and `GC` for circulating synthetic drug.

## Questions that matter most

### 1. Can the response to a single injection be reproduced?

[Figure 6](COMPARISON.md#figure-6) compares the percentage change in cortisol amplitude after one intravenous (IV) injection with the change after repeated daily injections. The measurement window matters. A calendar day can include hours before a late injection, while the next 24 hours follow the full response across midnight.

The [fitted model](comparison/NOTES.md) was tested at all 24 injection hours with an untreated control. For an injection at 20:00, the first calendar day includes only four hours after dosing. The dose-aligned window continues to 20:00 the next day. The choice can change which peak and trough enter the calculation.

The reference values were read from the published image. Distances in pixels measure how far the simulated points fall from the plotted markers. A root mean square (RMS) distance gives larger discrepancies more weight. Across 23 readable markers, the RMS distance from the single-dose curve was 146.73 pixels over the next 24 hours and 115.06 pixels over the first calendar day. The comparison limit was 3 pixels. The event checks and three numerical solvers agreed. Refining the untreated rhythm barely changed either error.

**Neither observation window reproduced the single-dose curve.** The timing comparison between single and repeated treatment therefore remains unresolved. The key missing records are the initial hormone and receptor states, settling time, first injection index and exact interval used to find the peak and trough. The same definitions should then be checked for the oral responses in [Figure S2](COMPARISON.md#figure-s2).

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

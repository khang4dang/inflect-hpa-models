# Yang 2011 · Remaining questions and checks

[Model card](MODEL_CARD.md) · [Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/yang_2011_tlr4_dual_regulation/README.md) · [Article](https://doi.org/10.1016/j.mbs.2011.05.005)

**The 24-hour reduction in the second inflammatory response was recovered. The strong enhancement at very short intervals was missed.** The two predictions depend on the same feedback system. Agreement with the later response leaves the early mechanism unresolved.

## How can a first input influence the second?

The model tracks a fast response through Toll-like receptor 4 (TLR4), IRAK, IKK and nuclear NF-κB. Nuclear NF-κB stimulates the pro-inflammatory program `P`. A second route through PI3K and Akt increases IκBα, which restrains nuclear NF-κB. Akt also promotes expression of IRAK-M. This inhibitor accumulates more slowly and can reduce activation of IRAK when another signal arrives. The persistence of IRAK-M provides a possible explanation for tolerance, meaning that the second inflammatory peak is lower than the corresponding peak in a control receiving only the later input.

## Questions that matter most

### 1. Does IRAK actually activate IKK in the equations used for the paper?

Equation 3 on page 153 prints the activation term as `k3 × IKK / (1 + IkBa)`. The other two terms in that balance are proportional to IKK or its square. If IKK starts at zero, every term is zero. No amount of upstream IRAK activation can initiate IKK through this equation.

This was tested by changing only the upstream input in the [printed IKK Antimony model](../../protocols/yang_2011_tlr4_dual_regulation/printed_ikk/model.ant) and [paired SBML](../../protocols/yang_2011_tlr4_dual_regulation/printed_ikk/model.xml). In the [single-input simulations](comparison/results.json), the self-input kept IKK at zero and the maximum of `P` remained at its initial value of 1.00. With IRAK as the input, `P` reached 6.41. Driving IKK directly from the LPS–receptor complex gave a similar first peak of 6.29.

The direct complex route bypasses inhibition of IRAK by IRAK-M. In an earlier comparison of the alternative equations, removing IRAK-M had no effect on the larger repeated-input peak with this bypass. A plausible first peak can therefore coexist with a missing feedback connection. The IRAK-driven version is the primary reconstruction because it preserves the role assigned to IRAK-M in Figure 1. The exact IKK equation and starting activity from the original simulation would settle this choice.

### 2. Why is the early increase so much smaller than in Figures 4 and 5?

For each interval, two simulations were started from the same initial vector. A first input was applied in one run. Both then received the later input at the same clock time. The ratio compares the highest `P` after that event with the highest `P` in the delayed-only control. A ratio above one indicates enhancement. A ratio below one indicates attenuation.

The [delay sweep](COMPARISON.md#figure-4) gives a ratio of 1.054 at 0.25 hours and 1.027 at 0.5 hours. The published short-delay curve reaches approximately 2.3. The difference remains visible at computed delays, so drawing a denser line between the output points cannot resolve it.

At the half-hour interval, adding to the residual signal produced a peak of 6.536. In an earlier diagnostic run, resetting the input to 1 gave 6.524. A single input of 2 gave 6.747. The paired response had returned close to its starting value by 24 hours. The repeated-input calculation therefore does not support the sustained response in [Figure 5](COMPARISON.md#figure-5) under these assumptions.

The most informative missing records are the original restart state and peak indices. When responses overlap, a maximum selected anywhere in a 24-hour window may still belong to the first response. The original definition of a separate second peak would establish what was measured. The source control initialization and the rule for residual input also need confirmation.

### 3. Does the simulation establish that IRAK-M explains tolerance?

At 24 hours, the repeated-input peak was 2.131 compared with 5.708 in the delayed-only control, a ratio of 0.373. Suppressing both IRAK-M transcript and protein increased the peak to 6.305. Suppressing the protein alone gave the same value to six decimal places. A retained transcript has no path back to IRAK while the protein is held at zero. The second peak alone cannot distinguish those two implementations.

The response is sensitive to the PI3K pathway as well. Increasing PI3K loss tenfold gave a second peak of 5.898 in [Figure 10](COMPARISON.md#figure-10). The PI3K intervention changes the fast IκBα response as well as IRAK-M transcription. That result supports an interaction between the two routes. The effect of removing IRAK-M supports a contribution to tolerance under the assumed wiring. Establishing sufficiency requires isolating the IRAK-M route from the other changes to the state of the system.

One further discrepancy matters for [Figure 7](COMPARISON.md#figure-7). In a control receiving the larger input after 24 hours of untreated evolution, `P` returned to 0.851 by hour 48. When the same input was applied at time zero, `P` was still at 8.515 after the same elapsed 24 hours. Starting from a different physiological state can change the simulated outcome. A separate equilibrium-initialized test also returned toward baseline in the delayed control, so baseline drift alone did not recover the sustained branch. The control’s original initial vector and pre-input trajectory are needed before interpreting the reported protective effect.

## Other checks

### 4. What do the negative states mean?

Equations 8 and 9 subtract constant terms from IRAK-M and IκBα production. The inherited cortisol and adrenergic equations also use departures from reference values. In the nominal experiment the lowest `IkBa`, `FR`, `FR_N` and `EPIR` were −0.0114, −0.1095, −0.1130 and −0.0090. These values can be evaluated mathematically because the denominators and fractional-power base remain positive. Their interpretation as absolute concentrations would fail.

The negative values were retained in both model formats. Clipping them to zero would change feedback and could create an apparently better match by changing the equations. The source record needed here is the mapping from the integrated state to the plotted quantity for each of these variables. With zero input, `P` also drifts from 1 to 0.875 in 24 hours. This makes it important to distinguish the inherited starting vector from an equilibrated baseline.

### 5. Which inherited parameters and transformations were used?

In Equation 2, transcript loss multiplies free receptor `R`. The inherited alternative uses transcript abundance `mRNA_R`. In Equation 5, the printed unshifted hormone terms differ from the [earlier physiological model](https://pmc.ncbi.nlm.nih.gov/articles/PMC2888557/). For example, applying Yang’s five adrenergic coefficients to the earlier shifted complex equation gives an initial complex derivative of +1.8814 per hour. Using the earlier coefficients together with that equation gives −0.0018. These different starting slopes feed into cAMP and the anti-inflammatory program.

An earlier investigation varied IKK input, transcript loss, hormone equations, normalization and initialization. Of 50 candidate configurations, four lacked a defined positive nuclear normalization reference. Forty-six could be compared. For six selected alternatives, the number of intervention curves within the graphical limits ranged from 2 to 9 of 48. No alternative resolved all discrepancies. The main export fixes the assumptions listed in the [model card](MODEL_CARD.md#inputs-inherited-from-earlier-models).

The Figure 2 energetic signal was checked as raw `E`, relative `E/E(0)` and reciprocal `E(0)/E`. The reciprocal view reduced the root mean square discrepancy from 23.1% to 5.67% of the panel span with the default parameters. Archived plotting code confirms the reciprocal display in the earlier model.

### What explains the five adrenergic entries in Table 1?

Two related implementations use different reference levels for the occupied adrenergic receptor, `EPIR`. The default follows the earlier published coefficients and applies loss proportional to `1 + EPIR`. Another MATLAB implementation subtracts the rate of binding at rest and applies first-order loss to the departure from rest. In that formulation the resting concentrations of free receptor and epinephrine are one, and the resting complex signal is zero.

The resting binding rate is `2.6566 × (1 + 0.6491) = 4.38099906`. Adding free-receptor loss of 2.2134 gives synthesis of 6.59439906. The resulting vector rounds to **6.594, 2.657, 0.649, 2.213 and 2.500**, exactly the five Table 1 entries. The complex derivative at rest is zero. This explains the apparent inconsistency when the paper’s coefficients are used with the other loss expression. The two sets of coefficients and equations belong together.

The [nominal experiment](comparison/inheritance.py) was repeated with both reaction formats. The same IRAK input to IKK and the same Yang-specific feedback terms were retained. A wider comparison also used the shared inflammatory and hormone coefficients, their documented resting turnover calculations, cAMP exponent 5.5088 and time constant 0.0525 h. The nuclear receptor term was divided by 2.2733 inside anti-inflammatory production. The nuclear trace was divided by its own peak for display.

| Figure 2 comparison | Curves within limits | Curves outside limits | Too few readings |
|---|---:|---:|---:|
| Default | 7 | 9 | 4 |
| Changed adrenergic coefficients and matching complex loss | 7 | 9 | 4 |
| Additional shared coefficients and normalization | 11 | 5 | 4 |

The [two additional runs](comparison/inheritance.json) agreed with direct integration to within 1.37 × 10⁻⁹ scaled error. The improved curves were receptor transcript, anti-inflammatory activity, energy and cAMP. Free receptor, pro-inflammatory activity, IRAK-M transcript, IRAK-M protein and Akt still differed. The adrenergic correction alone did not increase the number of passing curves. Neither alternative met both criteria for any of the seven complete experimental series. These runs tested the single-input figure. The earlier equations contain no IRAK-M or PI3K branch that could identify the connection used in Equation 3.

### 6. What is missing for the bootstrap in Figure 3?

The [GSE3284 expression series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE3284) was examined for TLR4, NFKBIA, IRAK3, IL1B, IL10RB and NDUFC2. In the earlier preprocessing check, twelve candidate probes across two platforms were examined under four transformations. These used an average of within-series ratios, a ratio of pooled means, a geometric mean of within-series ratios and a pooled placebo adjustment. All 48 combinations missed at least one graphical criterion for the corresponding published transcript symbols. The cortisol and epinephrine series require their own source measurements.

A separate check compared archived experimental summaries with the published symbols. Five series met the graphical criteria for all readable times, covering receptor transcript, `P`, `A`, reciprocal energy and epinephrine. Six readable cortisol symbols were consistent with the available summary, with three unresolved. The IκBα transcript series agreed with the 2009 corticosteroid paper but differed from Yang at 9 and 24 hours. No matching IRAK-M measurement vector was identified. Even a matching mean series leaves the replicate variation and bootstrap resampling unit unknown.

The original probe list, normalized four-replicate matrix, fit weights, constraints and bootstrap sampling unit are therefore needed. Table 2 also labels the 5th and 95th percentiles, while the text refers to the 50th and 1,950th ranked estimates from 2,000 fits. These imply approximately the 2.5th and 97.5th percentiles. The IRAK-M transcript loss coefficient also has no reported interval. Its fitted or fixed status would determine whether ten or eleven parameters were varied. The published means alone cannot determine the histogram shapes.

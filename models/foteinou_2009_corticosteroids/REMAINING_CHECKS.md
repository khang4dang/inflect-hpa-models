# Foteinou 2009 · Corticosteroids and systemic inflammation

[Model card](MODEL_CARD.md) · [Figures and table](COMPARISON.md) · [Study protocols](../../protocols/foteinou_2009_corticosteroids/README.md) · [Numerical results](comparison/results.json)

**The untreated response in Figure 7 depends strongly on the production coefficient for the pro-inflammatory signal.** The control recovered with the value printed in Table 1. With a coefficient recorded in a related group model, the untreated response stayed high and the treated response returned close to baseline. Both outcomes were obtained with the 2009 equations. The original Figure 7 parameter file would identify which value was used.

## Questions that matter most

### 1. Why does the untreated response resolve with the printed coefficients?

The [paper](https://doi.org/10.1371/journal.pone.0004706) proposes that a brief endotoxin signal can trigger pro-inflammatory activity that continues after the original stimulus disappears. IKK activates NF-κB, which increases the pro-inflammatory signal `P`. In turn, `P` reinforces IKK. This positive feedback competes with IκBα production, which limits NF-κB activity. The drug is proposed to strengthen this inhibition.

The [Figure 7](COMPARISON.md#figure-7) control was checked first using the published high input and no drug. The simulated `P` peaked at 9.07 times basal activity and fell back to 0.997 times basal activity after 24 hours. At approximately 13.4 hours the last clearly separable control reading from the paper was 20.57, compared with a simulated 1.11 on the same scale. The difference was already large well before the endpoint.

The initial conditions were then changed from the solved equilibrium to one for the nominally normalized states. The untreated signal still returned toward baseline. With this second initialization the resting control also drifted in the absence of a stimulus, making it less suitable for measuring the effect of treatment. A separate check using the later Yang model's transcript loss rate of 0.4634 per hour yielded a 24-hour ratio of 0.980. The missing persistent response therefore survived both checks. Direct integration of the printed balances agreed with the reaction models.

The [later group rerun of the indirect model](../foteinou_2009_indirect/REMAINING_CHECKS.md#which-terms-were-clarified-by-the-later-group-replay) suggests a further test. For a unit resting state, the loss of each normalized variable must balance its production at rest. In this [separate calculation](comparison/baseline.py), the four turnover rates were derived from the published production terms. All other parameters were kept fixed. This tests a possible baseline convention. The published turnover rates remain in the default model.

| Turnover coefficient | Table 1 | Derived for a unit resting state |
|---|---:|---:|
| Receptor transcript | 0.25 | 0.2466 |
| Pro-inflammatory response | 0.33 | 0.3015 |
| Anti-inflammatory response | 0.59 | 0.57267 |
| Energy response | 0.28 | 0.2568 |

The [three additional runs](comparison/baseline.json) kept the unstimulated response at one throughout the day. In the untreated Figure 7 comparison, `P` peaked at 8.64 and returned to 0.993 at 24 hours. Both model formats agreed with a separate numerical calculation to within 2.48 × 10⁻⁹ scaled error. Restoring an exact unit baseline therefore did not explain the sustained response in the paper.

### What did the later MATLAB files clarify?

A related implementation of the [autonomic model](https://pmc.ncbi.nlm.nih.gov/articles/PMC2888557/) contains the same receptor, IKK and NF-κB feedback terms. It records a basal production coefficient for `P` of 0.033116. The 2009 table prints 0.030. At three decimal places the later value would be 0.033. It was therefore tested as a distinct candidate value. It was selected from the earlier files without fitting a curve.

A [separate calculation](comparison/precision.py) kept the 2009 anti-inflammatory equation and used the same normalized starting states in every comparison. With balanced losses, resting production and loss are equal. For `P`, this sets `K_out_P = K_in_P × (1 + k_P2)`. A second comparison retained the published losses so that the production coefficient could be changed alone.

| Candidate inputs, normalized starting states | Untreated P at 13.4 h | Untreated P at 24 h | Treated P at 24 h | Figure 7 curves meeting both limits |
|---|---:|---:|---:|---:|
| Printed production coefficients, balanced losses | 1.233 | 0.993 | 0.996 | 5 of 9 |
| Only `K_in_P` changed to 0.033116, published losses | 21.310 | 21.088 | 1.035 | 9 of 9 |
| Only `K_in_P` changed to 0.033116, losses rebalanced | 20.535 | 20.235 | 0.996 | 9 of 9 |
| Other shared inputs changed, `K_in_P` held at 0.030, losses rebalanced | 1.224 | 0.994 | 0.996 | 5 of 9 |
| All tested production inputs changed, losses rebalanced | 20.527 | 20.228 | 0.996 | 9 of 9 |

At the last readable control point, 13.398 h, the paper gives 20.567. Changing only the independent production coefficient and rebalancing the loss gives 20.536 there. Across 138 readable positions on the untreated `P` curve the root mean square difference was 0.66% of the vertical span. The two NF-κB traces could not be separated for scoring. The 24-hour values in the table are simulation outputs.

In this comparison, the change in production allows the positive feedback from `P` to IKK to sustain activity after the original input fades. The simultaneous bolus then separates from the untreated trajectory. This supports the proposed mechanism for Figure 7 under a documented alternative. The original coefficient and turnover calculation remain the key questions. The other treatment schedules still need their own checks.

The [44 runs](comparison/precision.json) cover eleven coefficient and loss combinations across rest, the nominal response and the two Figure 7 branches. Antimony and SBML agreed in every run. The maximum scaled difference from independent integration was 6.77 × 10⁻⁹.

### 2. Does the failure arise in the stimulus or in the response pathways?

[Figure 3](COMPARISON.md#figure-3) gives a separate test of the stimulus equation. Halving clearance produces a persistent normalized endotoxin level of 1 − 3.395/4.5 = 0.24556. That value follows analytically from the nonzero equilibrium of the printed equation. The simulated stimulus matched the plotted curve with a root mean square error of 0.34 pixels. The other five curves failed the same test. This isolates a disagreement downstream of the input for that experiment.

In [Figure 4](COMPARISON.md#figure-4), the description of a knockout was interpreted as loss of inducible transcription because the plotted transcript remains at one. Under that interpretation the inhibitor stays at zero. Five curves met the criteria, including nuclear NF-κB and `P`. IKK nevertheless fell almost to zero, while the last readable point of the published curve was 11.6 at 23.6 hours. This combination is possible in the printed equations. With no inhibitor, the nuclear export term is zero, so NF-κB can remain high after kinase activity has faded. Agreement on NF-κB alone cannot confirm that the proposed loop maintains IKK.

[Figure 5](COMPARISON.md#figure-5) addresses prior inflammation. Doubling basal pro-inflammatory production while retaining the original initial state made the simulated response persist, but all six curves missed the reference. An earlier check also solved for a new starting equilibrium with that production rate. The late `P` level moved closer to the plot, while the maximum discrepancy across the curve remained 26.8% of its vertical span. The duration of the pre-existing condition and the state at the start of the plotted interval would settle which history should be simulated.

### 3. Can the time of treatment be compared fairly?

The same untreated control was used for the schedules in [Figures 7–11](COMPARISON.md#figure-7). With the timing assumptions documented in the model card, a smaller initial peak was observed for several schedules. The peak `P` ratio was 9.07 in the control, 7.56 in the simultaneous bolus simulation and 3.38 when exposure extended from six hours before the stimulus through six hours after it. All three were within 0.4% of baseline at 24 hours. The effect on the early peak is distinguishable from the proposed prevention of continuing inflammation.

The plasma concentration history adds a second uncertainty. A concentration held constant for a specified interval was used for the primary comparisons. The paper gives time windows, while the compartment receiving the input and the rate of entry are unclear. The 20 ng/mL reference from the later figures was carried into Figures 8–11 as a working assumption. The peak of the nuclear receptor signal occurred at 5.93 hours in the concurrent simulation, compared with about 2.2 hours in Figure 8. Dividing by a different maximum would rescale the curve and leave its peak time unchanged.

A separate comparison with constant entry into a biexponential drug model also missed the untreated persistent response. The drug input cannot change a control in which it is absent. The original plasma and nuclear-complex time series would allow the drug history to be tested independently of the inflammatory feedback.

### 4. Is the concentration conversion in Equation 7 the same as in the paper?

The receptor parameters were drawn from [Jin et al.](https://doi.org/10.1124/jpet.103.053256). The drug curve is in ng/mL and the association coefficient uses nmol/L. The primary simulation converts the concentration before computing receptor binding. Under that convention the plasma and receptor mRNA curves passed the [Figure 6](COMPARISON.md#figure-6) checks. Free receptor and both bound complexes differed.

A second calculation used the numerical plasma value directly in the binding term. All five panels then met the criteria across 44 readable points. Nineteen locations remained indistinguishable from the frame or otherwise ambiguous. The second calculation combines incompatible units unless the coefficient has already been converted. The original expression passed to the binding reaction, together with its units, would determine whether a prior conversion was implicit. The primary file retains the consistent units.

A separate group implementation of the Jin receptor subsystem was checked against its parameter spreadsheet. The two exponential components were added and their numerical sum was used directly in binding. The spreadsheet lists ng/mL for those components and L/(nmol·h) for the association constant. This gives a concrete precedent for the second calculation and explains why the units still require clarification. The file models receptor dynamics alone. Confirmation is needed that the same convention was used for the 2009 integrated model.

### 5. Which drug signal was normalized in the delayed intervention figures?

For [Figures 12 and 13](COMPARISON.md#figure-12), the nuclear complex was scaled by the peak of the lowest reference exposure for every curve in the same schedule. This preserves differences between simulated concentrations. Normalizing every curve to its own peak would force all maxima to one. Only the low reference nuclear signal passed in each figure. Ending exposure at hour six or at hour seven gave the same numbers of passing curves.

The alternative mechanism in Figure 13 is described as stimulation of the anti-inflammatory response. A multiplier on total `A` production was tested. An additive signal, or a change to only one production factor, would yield a different comparison. The original `A` equation, the denominator applied to each curve and the interval used to measure that denominator are needed to evaluate the claimed difference between the two mechanisms.

## Other checks

### Which baseline quantities are inferred?

Table 1 gives the synthesis coefficient for IκBα mRNA and omits its loss coefficient. With no nuclear NF-κB, no drug and a basal transcript of one, equality of production and loss requires a loss rate of 0.46 per hour. Equation 3 also subtracts a constant from protein production. This permits a zero starting protein value even though the transcript is present. An explicit definition of whether the protein represents an amount or a change from baseline would clarify the interpretation of negative values seen in the earlier alternative-loss check.

In the related MATLAB equations, transcript loss was set equal to basal synthesis. A later thesis appendix and transition-model supplement both give 0.46 per hour for the two coefficients. The higher-precision autonomic rates are both 0.46337. This supports the equality used here. Changing this turnover alone did not restore Figure 7.

The five experimental series plotted in Figure 2 were also checked against archived summaries at six times. All 30 markers were within one vertical pixel, including IκBα transcript and reciprocal energy. This verifies the mapping of the measurements to the plot. The simulated lines are assessed separately.

### What was measured in Figure 2?

The lines represent simulations. The filled symbols are the aggregate transcriptional signatures used for parameter estimation. Their comparison with the model measures agreement with calibration targets. Four of the five signatures met the threshold. The energy-related signature did not. The simulated `E` rises as the displayed signature falls, and using the inverse `E₀/E` improved agreement with the model line. The energy symbols still differed by up to 12.6% of the vertical span.

Sampling also matters. The simulated receptor complex peaks at about 0.2 hours. Hourly output misses much of this early peak. Connecting hourly samples matched nine model curves, compared with five using the three-minute series. The output grid and the transformation from a simulated energy variable to measured expression are therefore needed alongside the gene and probe lists used to construct the published signatures.

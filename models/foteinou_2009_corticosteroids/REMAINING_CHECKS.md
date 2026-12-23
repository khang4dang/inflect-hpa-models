# Foteinou 2009 · Corticosteroids and systemic inflammation

[Model card](MODEL_CARD.md) · [Figures and table](COMPARISON.md) · [Study protocols](../../protocols/foteinou_2009_corticosteroids/README.md) · [Numerical results](comparison/results.json)

**The central question is whether corticosteroid signaling can prevent persistent inflammation.** The model must first reproduce the response in the absence of the drug. Both treatment and control returned close to baseline in the high-input simulation. The control in the paper remained elevated. This discrepancy changes what can be concluded even when a treated curve agrees closely with the paper.

## Questions that matter most

### 1. Why does the untreated response resolve in the simulation?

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

**The most useful missing records are the original untreated trajectory, the unrounded parameter vector and the implemented feedback expression from Equation 6.** The first quantities to compare are receptor-complex activity, IKK and nuclear NF-κB during the rise and the subsequent fall. The time at which IKK diverges would help distinguish stimulus processing from a difference in feedback.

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

### 5. Which drug signal was normalized in the delayed intervention figures?

For [Figures 12 and 13](COMPARISON.md#figure-12), the nuclear complex was scaled by the peak of the lowest reference exposure for every curve in the same schedule. This preserves differences between simulated concentrations. Normalizing every curve to its own peak would force all maxima to one. Only the low reference nuclear signal passed in each figure. Ending exposure at hour six or at hour seven gave the same numbers of passing curves.

The alternative mechanism in Figure 13 is described as stimulation of the anti-inflammatory response. A multiplier on total `A` production was tested. An additive signal, or a change to only one production factor, would yield a different comparison. The original `A` equation, the denominator applied to each curve and the interval used to measure that denominator are needed to evaluate the claimed difference between the two mechanisms.

## Other checks

### Which baseline quantities are inferred?

Table 1 gives the synthesis coefficient for IκBα mRNA and omits its loss coefficient. With no nuclear NF-κB, no drug and a basal transcript of one, equality of production and loss requires a loss rate of 0.46 per hour. Equation 3 also subtracts a constant from protein production. This permits a zero starting protein value even though the transcript is present. An explicit definition of whether the protein represents an amount or a change from baseline would clarify the interpretation of negative values seen in the earlier alternative-loss check.

### What was measured in Figure 2?

The lines represent simulations. The filled symbols are the aggregate transcriptional signatures used for parameter estimation. Their comparison with the model measures agreement with calibration targets. Four of the five signatures met the threshold. The energy-related signature did not. The simulated `E` rises as the displayed signature falls, and using the inverse `E₀/E` improved agreement with the model line. The energy symbols still differed by up to 12.6% of the vertical span.

Sampling also matters. The simulated receptor complex peaks at about 0.2 hours. Hourly output misses much of this early peak. Connecting hourly samples matched nine model curves, compared with five using the three-minute series. The output grid and the transformation from a simulated energy variable to measured expression are therefore needed alongside the gene and probe lists used to construct the published signatures.

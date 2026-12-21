# Li 2024 · Remaining questions and checks

[All ten papers](../../docs/REMAINING_CHECKS.md) · [Model card](MODEL_CARD.md) · [Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/li_2024_gcn2_hpa/README.md)

**The direction of the hormonal response remains the most important question.** The [paper](https://doi.org/10.1152/physiolgenomics.00030.2024) predicts that stronger hormonal feedback to the brain during active-phase stress makes the daily brain clock rhythm larger and the circulating hormone rhythm smaller. The first prediction held across two versions of the clock equation. In the paired active-phase test below, the second prediction reversed when the equation was implemented as printed in the supplement.

Two other predictions were supported in the simulations. Reducing GCN2 weakened the clock rhythm under regular light and darkness. Removing GCN2 also allowed the clock's peak to adjust faster when the day started earlier. The late changes in cycle length reported in constant darkness could not be recovered.

## How the model connects stress and the clock

The suprachiasmatic nucleus (SCN) is the brain's central circadian clock. In the model, 500 neurons have slightly different internal clocks. Light acts on each neuron, and neighboring neurons exchange a chemical signal that helps align their rhythms. A daily cycle of 12 hours of light and 12 hours of darkness is used. The animals represented here are nocturnal, so the dark half is the active phase.

GCN2 is an enzyme involved in the cellular response to a shortage of amino acids. The [proposed mechanism](COMPARISON.md#figure-1) connects this pathway to the hypothalamic–pituitary–adrenal (HPA) axis in both directions.

1. A stress input stimulates production of corticotropin-releasing hormone (CRH). This increases adrenocorticotropic hormone (ACTH), which stimulates production of the circulating glucocorticoid represented by `CORT`.
2. In the model, CORT increases release of the neuronal signal. This activates GCN2 and, through the proteins eIF2α and ATF4, influences transcription of the clock genes Per and Cry.
3. The average neuronal signal also affects how rapidly CRH is removed. An altered clock can therefore change the hormonal response to the next stress interval.

The SCN rhythm is tracked by averaging Per/Cry messenger RNA (mRNA) over all 500 neurons. A small average rhythm can reflect weak oscillations within the neurons or large differences in when they peak. **Amplitude** measures the size of the rise and fall, **phase** describes when the peak occurs and **period** measures the time between peaks. A change in one can occur without equivalent changes in the others.

## Questions that matter most

### 1. Does stronger feedback reduce hormone amplitude during active-phase stress?

The coefficient `kfb` sets how much CORT increases neuronal signaling. At the [Table S1](COMPARISON.md#supplementary-table-s1) value of zero, this particular connection is switched off. Hormonal feedback within the HPA axis remains active. The baseline protocols use zero. The intervention examples start at 0.05.

**Why the clock equation matters.** Bmal1 is a clock gene. Its protein helps activate Per/Cry transcription, and the amount of PER–CRY protein in the nucleus in turn regulates Bmal1 transcription. Changing how strongly Bmal1 responds can change both the timing and strength of the signal sent back to the HPA axis.

[Supplementary Eq. 12](https://doi.org/10.6084/m9.figshare.25805098.v1) adds the constant `k4b` directly to cubed nuclear PER–CRY. The units of `k4b` (nM³) and the [earlier MATLAB model](MODEL_CARD.md#paper-comparison) support that reading. The alternative in the default file cubes the numerical constant too. With nuclear PER–CRY at 1 and the nominal constant at 2.16, the printed equation gives 31.65% of maximal activation. The alternative gives 9.03%. The two versions therefore make substantially different predictions at the same protein concentration.

**What was tested.** [Figure 8](COMPARISON.md#figure-8) uses colors to show how rhythm amplitude varies with GCN2 and feedback strength. In 308 simulated grid cases across both equations, numerical agreement was poor. For either equation, 0 of 41 readable active-phase values and 25 of 40 inactive-phase values fell within 10% of the published color scale.

A separate analysis tested a simpler question. When the same population is simulated twice and only feedback strength changes, does amplitude move in the predicted direction?

| Feedback increased from 0 to 0.1 | Change in SCN Per/Cry mRNA amplitude | Change in CORT amplitude |
|---|---:|---:|
| Published denominator | +0.8334 to +0.8355 | **+0.0304 to +0.0330** |
| Powered alternative | +0.6558 to +0.6574 | **−0.0591 to −0.0488** |

These model-unit ranges come from the 26 November 2026 replication follow-up. Four synthetic populations of 500 neurons each were paired across both equations and feedback settings. Total GCN2 was 10 nM, supplementary `ks` was 2, and stress was doubled during hours 12–24 each day. The change was measured both as the full peak-to-trough range and as the average daily range over the last 480 of 2,400 hours and over each 240-hour half. Halving the integration step from 0.025 to 0.0125 hours preserved the results in all 16 runs. An independent solver, CVODE, also confirmed the increase under the printed equation in the earlier population.

**Interpretation.** The smaller CORT rhythm proposed in the article was observed only with the alternative at this setting. A separate test of increasing GCN2 from 10 to 25 during active-phase stress supported both predicted directions in the four numerically reliable pairs. Four other pairs were excluded because of numerical disagreement. The effects of increasing GCN2 and increasing feedback therefore need to be evaluated separately.

**Needed first** are the Bmal1 equation used for the published simulations, neuron positions, cell-specific parameters, initial states and amplitude calculation for Figure 8. Repeating the same paired comparison with these inputs would show whether the reversal persists in the original network.

### 2. Can the population used to infer individual differences be recovered?

A virtual individual in [Figure 9](COMPARISON.md#figure-9) represents a whole simulated system with its own total GCN2, hormonal feedback strength (`kfb`) and sensitivity of CRH production to stress (`ks`). The study asks which combinations preserve normal hormone timing. It reports a relatively narrow range of feedback strengths and a positive association between GCN2 and stress sensitivity among qualifying individuals.

The selection rule matters because the association is calculated **after** individuals with mistimed hormone rhythms are excluded. In this study, hour zero is lights-on and hour 12 is lights-off. The target is a CORT peak within two hours of lights-off, between hours 10 and 14.

The original stress input over the day and the coefficient multiplying it need to be distinguished. Main Eq. 12 uses a single stress coefficient. Supplementary Eq. 16 multiplies `ks × kp1`, nominally 0.6 × 0.38 = 0.228. The equations agree if the main coefficient is this product. Entering a value of 2 as `ks` gives 0.76 before the feedback factor. Entering 2 as the whole coefficient instead gives 2. This changes the strength of the signal delivered to every simulated individual.

With sampling limits inferred from the plotted axes and constant unit stress, **0 of 300 draws per equation** placed the final five CORT peaks in the target window. A separate 2,400-hour test combined both coefficient interpretations, both clock equations, active and inactive stress, GCN2 of 10 or 25 and feedback of 0 or 0.1. All 23 numerically reliable runs missed the timing target. Nine failed numerical checks and were excluded from physiological interpretation.

The replication scatterplots show all draws before screening. No qualifying population was available to evaluate the reported association or narrow feedback range. The caption gives 300 individuals without separate generated and retained counts. The input schedule, coefficient mapping, sampling bounds, accepted rows and peak-selection code would allow the same population to be selected and compared.

### 3. Does GCN2 loss weaken the rhythm and lengthen its period?

The [study records](COMPARISON.md#evidence-from-the-study-records) show a change from 20 nM GCN2 in the dissertation to 10 nM in the final supplement. The PER–CRY formation rate also changed from 0.30 to 0.33. The published values were used. A half knockout was represented by 5 nM and a complete knockout by zero.

| GCN2 under daily light cycles | [Figure 3](COMPARISON.md#figure-3) amplitude | Printed equation | Powered alternative |
|---|---:|---:|---:|
| Normal, 10 nM | 1.52 | 0.675 | 0.951 |
| Half, 5 nM | 0.89 | 0.222 | 0.449 |
| Knockout, 0 nM | 0.14 | 0.146 | 0.144 |

Both equations support a weaker rhythm with less GCN2. The normal and half-knockout amplitudes are substantially smaller than reported. Only the alternative knockout matched the full waveform, which also tests the shape and timing of the curve.

Constant darkness removes the daily light cue, allowing the interval between successive peaks to be studied as the rhythm weakens. [Figure 4](COMPARISON.md#figure-4) describes initial shortening followed by lengthening. After extending all 12 runs to 600 hours after intervention, the final 48-hour ranges were below 0.000001. The remaining peaks were insufficient to establish the later lengthening. A period cannot be assigned once distinct peaks disappear.

Figure 4A also has uneven time increments at evenly spaced ticks. Both printed-tick and uniform-time readings were tested. The original time series, the state at the GCN2 change and the rule for detecting small peaks would help distinguish an axis problem from a difference in damping.

### 4. Can light or stress reset the clock at the reported times?

A phase response measures how much earlier or later a peak occurs after a brief stimulus compared with an undisturbed run. Without a measurable reference peak, the shift is undefined. This prevented the [Figure 5](COMPARISON.md#figure-5) comparison under the printed equation in darkness.

Under the alternative, 336 independent three-hour pulses covered 24 phases and seven feedback strengths. The light pulse used half nominal intensity. The stress pulse raised the input from 1 to 5. At the assumed panel A feedback of 0.1, 0 of 19 light shifts and 2 of 22 stress shifts agreed within an hour. Neither the signed area, where advances and delays can cancel, nor the absolute area matched panel B. The original stabilization interval, feedback, peak pairing and integration rule would resolve how these curves were calculated.

### 5. Does faster adjustment to jet lag mean that the rhythm has recovered?

[Figure 6](COMPARISON.md#figure-6) tests a six-hour advance of the light schedule. The article reports about six days to adjust with normal GCN2 and one day with knockout. The daily activity plots use a shift after 20 days (hour 480), while the continuous waveforms show the change at hour 1,200. Both onsets were tested in the 26 November reanalysis of 116 retained trajectories.

| Equation and shift onset | Normal GCN2 | Knockout |
|---|---:|---:|
| Printed, hour 480 or 1,200 | 7 days | 3 days |
| Powered alternative, hour 480 | 11 days | 1 day |
| Powered alternative, hour 1,200 | 10 days | 1 day |

The table gives the first day of sustained peak adjustment. Each daily peak had to stay within 15 minutes of its six-hour advance target, with intervals within 15 minutes of 24 hours, for at least five days and through day 40. Knockout adjusted faster in all four comparisons. The exact duration depends on the response definition.

A clock can peak at the new time while its rhythm is still weak. Across the 116 runs, including 108 perturbations of stress-response parameters, 101 met the peak timing criterion. Only 57 met it while also returning within 5% of their own prior amplitude and daily mean. In 51 cases, the pre-shift waveform was too unstable to define recovery of these features. Neither relative changes in recovery time nor the sensitivity measure in Eq. 23 reproduced the [Figure 7](COMPARISON.md#figure-7) comparison. The original recovery algorithm and trajectories would clarify the ranking of GCN2 and the other stress-response parameters.

## Other checks

[Figure 2](COMPARISON.md#figure-2) shows ten neurons under different patterns of communication. In every panel, some published values fell outside the range of all 500 simulated neurons. Choosing another ten neurons from the same simulation cannot explain those values. Matching the original cell traces requires the network, starting states and plotted cell identities.

[Independent 48-hour checks](COMPARISON.md#full-intervention-check) agreed within 8.80 × 10⁻⁹ scaled error for both formulations. This establishes that the specified reactions and scheduled changes were implemented consistently. The longer experiments address a separate question of whether those choices produce the paper’s results.

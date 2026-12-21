# Rao 2019 · Remaining questions and checks

[All ten papers](../../docs/REMAINING_CHECKS.md) · [Model card](MODEL_CARD.md) · [Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/rao_2019_allostatic_hpa/README.md)

**Similar daily corticosterone rhythms were obtained from many combinations of feedback and adrenal sensitivity. The simulated noon response to an acute stressor increased across chronic stress groups.** The stronger prediction in [Rao and Androulakis](https://doi.org/10.1038/s41598-019-47605-7) concerns the same individual. Greater stress responsiveness is predicted to accompany greater sensitivity to disturbances in the light cycle and faster adjustment to a new schedule. The published recovery patterns have yet to be reproduced.

## How can two individuals have the same rhythm and respond differently?

In this rat model, the hypothalamus releases corticotropin-releasing hormone (CRH). The pituitary responds by releasing adrenocorticotropic hormone (ACTH), which stimulates the adrenal glands to make corticosterone. Corticosterone feeds back through its receptor to reduce both CRH and ACTH production. Light helps determine when this cycle peaks.

Each simulated individual is represented by three numbers, called a parameter triple. `Kp1` and `Kp2` set how strongly the receptor signal inhibits CRH and ACTH production. Smaller values give stronger inhibition at the same receptor signal. `kp3` sets how much corticosterone is produced in response to ACTH. More sensitive adrenal glands can be balanced by stronger feedback, leaving the daily corticosterone rhythm similar.

To represent chronic stress, basal CRH synthesis was multiplied by 1.5 or 2. Parameter combinations that preserve the daily rhythm under this extra drive represent possible adaptations. A brief stress pulse or a shift in the light schedule can reveal differences hidden by the similar baseline rhythms. This is why a good baseline fit alone cannot establish the proposed trade-off.

## Questions that matter most

### 1. Are the individuals most disturbed by a temporary light change the fastest to adjust to a permanent one?

[Figure 4](COMPARISON.md#figure-4) compares the largest shift in corticosterone peak time during a temporary disruption with the days required to synchronize after a permanent change. An individual whose rhythm shifts readily could be more disrupted by a few nights of changed lighting yet adapt more quickly to a permanent change.

The methods specify a 96-hour inversion and, separately, a 10-hour delay of lights-on from 07:00 to 17:00. The caption calls the permanent change an inversion. Reversing light and darkness and moving a 14-hour light interval by 12 hours produce different schedules.

In the published color maps, each location represents a combination of regulatory parameters. Its color reports either a peak shift in hours or a recovery time in days. To check these maps, six schedules were tested across 3,588 parameter sets under baseline conditions. All 21,528 simulations passed numerical checks after refinement. **None of 24 comparisons of the published surfaces passed** across timing definitions and population choices. The same simulations were scored using multiple definitions, so these comparisons share data.

For the 10-hour delay applied at midnight, only 971 of 3,311 readable values agreed using the first pair of successive peaks within three minutes of the same clock time. In 102 of 3,588 simulations that agreement was later lost. Requiring eight successive intervals also failed to recover the surface.

The actual switch times on the first day, the treatment of peaks across midnight and the required duration of agreement are needed. A decisive test would pair each individual's temporary phase shift with its permanent recovery time using the original numerical values. Neighboring colors in the printed surface can represent several individuals.

### 2. Which population was used to calculate stress responses?

All 11,605 [archived triples](https://github.com/AndroulakisGrp/RR_Allostasis_HPA) match the female parameter surfaces in Rao 2017 Figure 10. For the stressed groups, none of those triples matched the corresponding 2017 Figure 12 response groups within a distance of 10⁻¹² in parameter space. The groups used to draw a surface and to calculate the response differed in those 2017 figures even within the same stress condition. Both population choices were tested for [Figure 2c](COMPARISON.md#figure-2).

For the comparison below, the same brief stress input was applied in a separate run at each hour tested. A unit pulse temporarily multiplies CRH synthesis by 41 at onset, with the excess declining exponentially at 6.79 per hour. The response was measured as the extra area under the corticosterone curve over the next four hours. Subtracting the area without the pulse for the same individual and chronic drive removes the underlying daily rhythm.

| Noon response | Baseline | Intermediate | High |
|---|---:|---:|---:|
| Published, read from Figure 2c | 1.894 | 2.588 | 3.139 |
| 2019 archive | 1.995 | 2.723 | 3.243 |
| 2017 response groups | 1.929 | 2.604 | 3.154 |

Across [11 readable means](comparison/acute.json), changing groups reduced the root mean square error from 0.06630 to 0.01794. All 11 then fell within 0.08 of the published values in model area units, compared with eight using the 2019 archive. The direction was consistent across both choices. The original membership and pulse settings are needed to identify the source calculation. Separate groups cannot establish how one individual's parameters changed during adaptation.

### 3. Which signal synchronized the rhythm?

**Entrainment** means that the hormone rhythm settles into the period of a recurring external signal. Figure 3 varies both the period and the strength of that signal. A wider region of synchronization indicates that more combinations of period and strength can reset the rhythm.

Supplementary Equation S1 omits time from the sinusoid. Read literally, the stimulus stays at one value throughout the simulation. The [forcing test](comparison/forcing.py) compared a fixed input with two periodic signals at the first grid point. With a 24-hour period and strength 0.1, both added CRH production and increased CRH clearance gave eight final peak intervals of 24 hours. The corresponding daily corticosterone ranges were 0.60958 and 2.76295. The fixed input produced only three peaks in 2,400 hours. The literal constant input failed to sustain a rhythm at this grid point.

Matching the period at one setting therefore leaves a large difference in hormone amplitude. Only two of twelve partial [Figure 3](COMPARISON.md#figure-3) boundary comparisons passed when strength was scaled by the full or half intrinsic corticosterone range. The exact parameter rows, initial phase, scaling and route through production, clearance or the light signal remain necessary.

A separate analysis of 27 representative models compared the range of periodic inputs that synchronized each model with the fraction of small perturbations that settled within eight cycles. With input scaled to the full corticosterone range, the pooled rank correlation was −0.740. Models that could synchronize to a wider range of inputs generally settled less often within the observation period. Among the nine high-stress models the correlation was +0.160, giving little indication of the same ordering within that group. This provides limited support for a trade-off across groups. Recovery from a small perturbation and adaptation to a shifted light schedule are different tests.

## Other checks

### Were all archived individuals eligible?

The [Table S1 comparison](COMPARISON.md#table-s1--parameter-ranges) identified 2,031 archived values of `Kp1` above the stated maximum of 6. Two printed grid rows could not be matched at the displayed precision. After 6,000 hours of settling, 9,496 of 11,605 triples met all three rhythm criteria. Of 2,109 that missed at least one criterion, 2,081 fell outside the mean interval. The target mean was 2.40 ± 0.14. All 11,605 passed the amplitude criterion and 11,558 passed the peak-time criterion. The original bounds, unrounded grid and acceptance code would help identify why those rows were retained.

### How do the paper and code differ?

The [archived equations](MODEL_CARD.md#paper-comparison) use four light and five dark stages, the square of the fourth darkness signal and full nuclear exit with 49% recycling. Squaring the signal changes how quickly the effect of daylight fades as darkness begins. In the printed equations, the final stage is indexed 3 and the darkness term is linear. The recycling fraction also multiplies the rate of exit from the nucleus, prolonging the feedback signal. The variants labeled `printed` change only nuclear loss. Figure-specific functions are needed to isolate these differences.

### Can the unforced hormone rhythm explain recovery?

The paper also estimates how quickly a small disturbance to the rhythm decays in the absence of daily light signals. A regression relates that decay rate to the three regulatory parameters.

None of nine [Figure S1](COMPARISON.md#figure-s1) profiles passed all waveform and period checks. Among 9,102 qualifying cycles, none of the 12 fitted [Table S2](COMPARISON.md#table-s2--floquet-regression) coefficients fell inside its published interval. For example, the nominal `Kp2` coefficient changed from +0.0115 to −0.00373. This reverses the estimated direction of the association between that feedback parameter and the decay rate. The choice of decay rate and cycle inclusion rules must be reconciled before that regression can explain recovery.

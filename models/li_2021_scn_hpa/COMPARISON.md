# Li2021 · Paper and replication

[Study protocols](../../protocols/li_2021_scn_hpa/README.md) · [All comparisons](../../docs/COMPARISONS.md) · [Remaining questions and checks](REMAINING_CHECKS.md)

[Model card](MODEL_CARD.md) · [Antimony](model.ant) · [SBML](model.xml) · [Simulation methods](comparison/NOTES.md)

Li Y, Androulakis IP. Light entrainment of the SCN circadian clock and implications for personalized alterations of corticosterone rhythms in shift work and jet lag. Scientific Reports. 2021;11:17929. [DOI](https://doi.org/10.1038/s41598-021-97019-7).

## Evidence from the study records

The November 2020 notes describe the two coupled compartments. The February 23, 2021 study compared temporary light inversions lasting 2, 4, 8 and 10 days. In some simulations, the accumulated advance approached a full cycle. Measuring only the shortest distance on a 24 h clock would conceal this behavior. The March 9 record confirms the expanded cohort of 2,404 parameter sets. The earlier 189 sets from a 20,000-point screen were an intermediate result.

The 2023 dissertation confirms the following conventions.

| Figure | Protocol or observable |
|---|---|
| 4 | VIP, AVP and CORT are displayed above the minimum plus 90% of the oscillation range. |
| 7–8 | A six-hour advance begins on displayed day 200. Recovery is defined by a phase shift exceeding 5.8 h. |
| 9 | Permanent 12 h inversion is used for CORT recovery. The phase delay index counts schedules with a rightward shift. Its reported maximum is 10. |
| 10 | The largest separation between perturbed and untreated CORT peaks is measured following an eight-day inversion. |
| 11 | After 75 days, two reversed days alternate with five normal days each week. The period criterion is 24 ± 0.05 h. |

The notes support tracking cumulative peak shifts in Figure 10. The peak pairing rule, handling of a missed crossing and required persistence of recovery were not specified in the records reviewed.

### Light schedule verification

| Schedule | Reaction model | Check |
|---|---|---|
| 6 h advance after 100 days | [Antimony](../../protocols/li_2021_scn_hpa/advance/model.ant) · [SBML](../../protocols/li_2021_scn_hpa/advance/model.xml) | Independent DOP853 trajectory over 120 days |
| 6 h advance after 200 days | [Antimony](../../protocols/li_2021_scn_hpa/day200/model.ant) · [SBML](../../protocols/li_2021_scn_hpa/day200/model.xml) | 300 days, with CORT peaks at 06:00 throughout the final 21 days |
| 8 days inverted after 100 days | [Antimony](../../protocols/li_2021_scn_hpa/transient/model.ant) · [SBML](../../protocols/li_2021_scn_hpa/transient/model.xml) | Switch back to the initial schedule at hour 2,592 |
| 2 inverted and 5 normal days per week after 75 days | [Antimony](../../protocols/li_2021_scn_hpa/weekly/model.ant) · [SBML](../../protocols/li_2021_scn_hpa/weekly/model.xml) | Inversion begins at hour 1,800 |

The [schedule check](../../protocols/li_2021_scn_hpa/check.py) verified the light state every 15 minutes. Both formats returned identical values for all 23 states in all four protocols. Across all four DOP853 checks the largest absolute difference divided by 1 + absolute reference value was below 4.21 × 10⁻⁷. Each 120-day run used 11,521 samples and the 300-day run used 28,801. The [daily peaks](../../protocols/li_2021_scn_hpa/check.json) describe the nominal parameter set. These checks do not assign a recovery time to the full cohort.


The paper panels use original artwork. The simulation panels show results from the replication code. Original artwork retains its source licensing.

## Figure 1

| Paper | Replication |
|---|---|
| ![Original Figure 1](https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41598-021-97019-7/MediaObjects/41598_2021_97019_Fig1_HTML.png) | The SCN core communicates with the shell through VIP. AVP couples the shell to the hormonal response. |

## Figure 2

Independent DOP853 trajectories are shown. Five of seven sampled curves met the criterion. Shell Per/Cry and Bmal1 mRNA missed it. The bottom panel scales each output to its maximum.

| Paper | Replication |
|---|---|
| ![Original Figure 2](https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41598-021-97019-7/MediaObjects/41598_2021_97019_Fig2_HTML.png) | ![Replication Figure 2](comparison/simulation_fig2.png) |

## Figure 3

The independent phase-response calculation placed 19 of 25 points within 0.1 h of the graph. RMS error was 0.087 h.

| Paper | Replication |
|---|---|
| ![Original Figure 3](https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41598-021-97019-7/MediaObjects/41598_2021_97019_Fig3_HTML.png) | ![Replication Figure 3](comparison/simulation_fig3.png) |

## Figure 4

Independent actograms use the code threshold of 90% maximum plus 10% mean in each 48 h window. The peptide interpretation passed 4 of 12 component-stage checks. Replacing both peptide observations with Per/Cry transcripts passed 12 of 12 after the discrepancy was identified. The original plotted columns remain unresolved.

| Paper | Replication |
|---|---|
| ![Original Figure 4](https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41598-021-97019-7/MediaObjects/41598_2021_97019_Fig4_HTML.png) | ![Replication Figure 4](comparison/simulation_fig4.png) |

## Figure 5

All 54 sampled boundaries from the independent run were within 0.15 h. Across 5,060 conditions, the original adaptive solver output matched 10 of 10 count differences, dense observations 9 of 10 and the independent implementation 8 of 10.

| Paper | Replication |
|---|---|
| ![Original Figure 5](https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41598-021-97019-7/MediaObjects/41598_2021_97019_Fig5_HTML.png) | ![Replication Figure 5](comparison/simulation_fig5.png) |

## Figure 6

The original MATLAB replay reproduced all three sampled envelope and nominal series. All 2,404 released cases are plotted. Only 318 met a pointwise 20% criterion as applied to these traces.

| Paper | Replication |
|---|---|
| ![Original Figure 6](https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41598-021-97019-7/MediaObjects/41598_2021_97019_Fig6_HTML.png) | ![Replication Figure 6](comparison/simulation_fig6.png) |

## Figure 7

Independent VIP, AVP and CORT activity onsets are shown around the day-200 advance. The second panel shows onset shifts from the pre-advance mean. The initial reading matched 13 of 27 points. Horizontal tick alignment was subsequently questioned, leaving exact marker identities unresolved.

| Paper | Replication |
|---|---|
| ![Original Figure 7](https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41598-021-97019-7/MediaObjects/41598_2021_97019_Fig7_HTML.png) | ![Replication Figure 7](comparison/simulation_fig7.png) |

## Figure 8

The original code selected 1,908 cases. Five means and ten range endpoints met their image criteria. The source’s missing-crossing indexing changes one core recovery value relative to per-person indexing. Both values fall below the inclusion threshold.

| Paper | Replication |
|---|---|
| ![Original Figure 8](https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41598-021-97019-7/MediaObjects/41598_2021_97019_Fig8_HTML.png) | ![Replication Figure 8](comparison/simulation_fig8.png) |

## Figure 9

The original replay recovered all 2,404 stored recovery values and core phase-delay indices. Only 421 independent recovery estimates agreed within 0.1 day. Negative source indices are retained as computational outputs and have no interpretation as elapsed recovery durations.

| Paper | Replication |
|---|---|
| ![Original Figure 9](https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41598-021-97019-7/MediaObjects/41598_2021_97019_Fig9_HTML.png) | ![Replication Figure 9](comparison/simulation_fig9.png) |

## Figure 10

The original 8-day inversion calculation reproduced the stored transient displacements. The plot retains the original displacement convention, including values approaching 24 h.

| Paper | Replication |
|---|---|
| ![Original Figure 10](https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41598-021-97019-7/MediaObjects/41598_2021_97019_Fig10_HTML.png) | ![Replication Figure 10](comparison/simulation_fig10.png) |

## Figure 11

Independent actograms are shown for groups A and B. The original code uses an inclusive 0.1 h cutoff for group B. The respective groups contain 1,732 and 672 cases.

| Paper | Replication |
|---|---|
| ![Original Figure 11](https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41598-021-97019-7/MediaObjects/41598_2021_97019_Fig11_HTML.png) | ![Replication Figure 11](comparison/simulation_fig11.png) |

## Figure 12

All 9,616 outcomes from the original coupled analyses agreed with the released table within 1e-9 before rounding. The display filters and strict 0.05 h cutoff retained 1,673 group A and 648 group B cases. The panels show the three pairwise projections.

| Paper | Replication |
|---|---|
| ![Original Figure 12](https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41598-021-97019-7/MediaObjects/41598_2021_97019_Fig12_HTML.png) | ![Replication Figure 12](comparison/simulation_fig12.png) |

## Table 1

The [published parameters](https://www.nature.com/articles/s41598-021-97019-7/tables/1) are compared with the nominal implementation in row order. Each value follows the parameter in the same position. The core and shell scales of 1.02 and 1.036 have been applied to the base clock constants. The shell equations also multiply their entire right-hand sides by 1.10, except the nuclear PER–CRY equation, which uses 1.05. These seven factors are kept separate from the constants below.

| Rows | Parameters | Paper | Model |
|---|---|---|---|
| 1–3 | v1bm, k1bm, k1im | 9.18, 1.02, 0.57 | 9.18, 1.02, 0.5712 |
| 4–6 | vc1, cm, pm | 0.1, 1, 8 | 0.1, 1, 8 |
| 7–9 | k1dm, vl, Kl | 0.12, 0.25, 50 | 0.1224, 0.25, 2 |
| 10–12 | k2bm, qm, k2dm | 0.31, 2, 0.05 | 0.306, 2, 0.051 |
| 13–15 | k2tm, k3tm, k3dm | 0.24, 0.02, 0.12 | 0.2448, 0.0204, 0.1224 |
| 16–19 | v4bm, k4bm, rm, k4dm | 3.67, 2.2, 3, 0.77 | 3.672, 2.2032, 3, 0.765 |
| 20–22 | k5bm, k5dm, k5tm | 0.24, 0.06, 0.46 | 0.2448, 0.0612, 0.459 |
| 23–25 | k6tm, k6dm, k6pm | 0.06, 0.12, 0.09 | 0.0612, 0.1224, 0.0918 |
| 26–27 | k7pm, k7dm | 0.003, 0.01 | 0.00306, 0.00918 |
| 28–29 | kvs1, kdv1 | 1.5, 1.5 | 1.5, 1.5 |
| 30–32 | v1be, k1be, k1ie | 10.26, 1.14, 0.64 | 9.324, 1.036, 0.58016 |
| 33–35 | vc2, ce, pe | 1.01, 3, 9 | 1.0126, 3.0919, 8 |
| 36–39 | k1de, k2be, qe, k2de | 0.14, 0.34, 2, 0.06 | 0.12432, 0.3108, 2, 0.0518 |
| 40–42 | k2te, k3te, k3de | 0.27, 0.02, 0.13 | 0.24864, 0.02072, 0.12432 |
| 43–46 | v4be, k4be, re, k4de | 4.1, 2.46, 3, 0.85 | 3.7296, 2.23776, 3, 0.777 |
| 47–49 | k5be, k5de, k5te | 0.27, 0.07, 0.51 | 0.24864, 0.06216, 0.4662 |
| 50–52 | k6te, k6de, k6pe | 0.07, 0.14, 0.1 | 0.06216, 0.12432, 0.09324 |
| 53–54 | k7pe, k7de | 0.003, 0.01 | 0.003108, 0.009324 |
| 55–56 | kvs2, kdv2 | 1, 1 | 1, 1 |
| 57–60 | kp1, Kp1, Vd1, Kd1 | 0.38, 6.54, 0.35, 4.39 | 0.38192584, 6.5367191, 0.34916012, 4.387512 |
| 61–62 | vcoe, s | 0.85, 3 | 0.85, 3 |
| 63–66 | kp2, Kp2, Vd2, Kd2 | 0.46, 1.63, 1, 0.85 | 0.45611933, 1.6279458, 1.0014945, 0.84875148 |
| 67–69 | kp3, Vd3, Kd3 | 0.73, 0.72, 0.18 | 0.72812286, 0.72449958, 0.18074329 |
| 70–73 | ksyn_GRm, ksyn_GR, rf, kre | 2.9, 1.2, 0.49, 0.57 | 2.9, 1.1987612, 0.49, 0.57 |
| 74–77 | kon, kdeg_GR, kdeg_GRm, kT | 0.03, 0.06, 0.11, 0.63 | 0.00329, 0.0572, 0.1124031, 0.63 |

The light input and half-saturation constant differ by the same factor, giving a daytime saturation fraction of 1/51 in both cases. In rows 34–35 the code uses shell exponents 3.0919 and 8. Row 74 gives 0.03 for receptor binding, compared with 0.00329 in the code. The receptor transcription constant IC50 is 26.2 in the implementation and absent from Table 1.

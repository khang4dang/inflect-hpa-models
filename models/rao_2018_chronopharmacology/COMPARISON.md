# Rao2018 · Paper and replication

[Study protocols](../../protocols/rao_2018_chronopharmacology/README.md) · [All comparisons](../../docs/COMPARISONS.md) · [Remaining questions and checks](REMAINING_CHECKS.md)

[Model card](MODEL_CARD.md) · [Antimony](model.ant) · [SBML](model.xml) · [Simulation methods](comparison/NOTES.md)

Rao RT, Scherholz ML, Androulakis IP. Modeling the Influence of Chronopharmacological Administration of Synthetic Glucocorticoids on the Hypothalamic-Pituitary-Adrenal Axis. Chronobiology International. 2018;35(12):1619–1636. [DOI](https://doi.org/10.1080/07420528.2018.1498098).

The diurnal IV and oral functions, parameter workspace, dosing driver and final submission figures were compared with the supplement. The driver equilibrates for 2,400 h. Light is on from 06:00 to 18:00. Four stages feed each light and darkness signal. The light denominator is 0.1 + light4² and the clearance multiplier is 1 + 25 dark4². The receptor transcription IC50 is 26.2. Nuclear complexes leave at the full rate and 49% of receptors return.

The [diurnal core in Antimony](../../protocols/rao_2018_chronopharmacology/diurnal/model.ant) and [SBML](../../protocols/rao_2018_chronopharmacology/diurnal/model.xml) implements this configuration with optional daily IV dosing and an independent CRH event. The printed-equation and fitted protocols remain separately identified. Both exports reproduced the 12 nominal Figure 9 responses with a four-hour cortisol area RMSE of 0.0000322. The [challenge test](../../protocols/rao_2018_chronopharmacology/challenge.py) also compares an ACTH pulse. Even after fitting its amplitude, the ACTH RMSE was 0.141.


The earlier H4A fit is available for Figures 2–9 and S1–S10. Additional simulations use the recovered oral driver in Figures 2 and 4, the diurnal IV protocol in Figure 6 and the diurnal CRH challenge in Figure 9. [Supplementary source](https://tandf.figshare.com/articles/journal_contribution/6879830).

The March dosing records and the driver specify replacement of the systemic IV amount or oral depot at each dose. For exposure, the baseline is the preceding dose-aligned day. Amplitude is referenced to the average untreated peak-to-trough range. Daily exposure was integrated at 0.05 h intervals on days 1, 14 and 90. The fast oral maximum at 2.68 h rounds to the 2.70 h grid point. The driver indexes one sample past the maximum, giving the reported 2.75 h. Applying the same offset to the five-stage slow route moves 8.35 to 8.40 h. This last step is inferred.


The paper panels use original artwork. The simulation panels show results from the replication code. Original artwork retains its source licensing.

## Figure 1

| Paper | Replication |
|---|---|
| ![Original Figure 1](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0f8a/6292202/b8aab63a5767/nihms-1514534-f0001.jpg) | Four-stage light and dark delays, competitive receptor binding, full nuclear turnover and partial recycling were used in H4A. |

## Figure 2

Fast and slow peaks at 2.68 and 8.33 h compare with 2.75 and 8.4 h reported.

| Paper | Replication |
|---|---|
| ![Original Figure 2](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0f8a/6292202/5519427d71b1/nihms-1514534-f0002.jpg) | ![Replication Figure 2](comparison/simulation_fig2.png) |

### Fast oral replay from the archived dosing driver

All 48,100 archived fast oral samples, including repeated timestamps, were compared with the [driver replay](../../protocols/rao_2018_chronopharmacology/oral/complete_pk.json). RMSE was 6.29 × 10⁻¹⁰. Omitting the untreated day raised it to 0.01878.

![Fast oral simulation for Figure 2](comparison/simulation_fig2b.png)

## Figure 3

Daily IV doses from 60 to 228 h. Only the treated and untreated cortisol curves are shown.

| Paper | Replication |
|---|---|
| ![Original Figure 3](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0f8a/6292202/08a9a077d394/nihms-1514534-f0003.jpg) | ![Replication Figure 3](comparison/simulation_fig3.png) |

## Figure 4

All six amplitude and phase curves passed the digitized comparison. Raw RMS errors ranged from 0.56 to 1.64 pixels across 20–23 readable points per curve.

| Paper | Replication |
|---|---|
| ![Original Figure 4](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0f8a/6292202/7209daa68041/nihms-1514534-f0004.jpg) | ![Replication Figure 4](comparison/simulation_fig4.png) |

### Fast oral replay from the archived dosing driver

For the fast oral route, the RMSE in the percentage change in cortisol amplitude was 0.000123 percentage points across [24 dosing hours](../../protocols/rao_2018_chronopharmacology/oral/figure4.json). The maximum absolute difference was 0.000380 percentage points.

![Fast oral simulation for Figure 4](comparison/simulation_fig4b.png)

## Figure 5

RMS distances of 7.28 and 8.87 pixels for IV and slow oral exceeded the comparison criterion. Some markers overlapped.

| Paper | Replication |
|---|---|
| ![Original Figure 5](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0f8a/6292202/7760b0e3ce13/nihms-1514534-f0005.jpg) | ![Replication Figure 5](comparison/simulation_fig5.png) |

## Figure 6

At midnight, the [recovered IV protocol](../../protocols/rao_2018_chronopharmacology/diurnal/figure6.py) reproduced both the reduction in cortisol amplitude over the next 24 hours (−19.72%) and the increase with repeated dosing (+12.16%). The upper panel shows the midnight experiment. Each point below it represents an independent injection schedule.

| Paper | Replication |
|---|---|
| ![Original Figure 6](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0f8a/6292202/94a4cf888075/nihms-1514534-f0006.jpg) | ![Replication Figure 6](comparison/simulation_fig6b.png) |

The lower panel uses the actual simulated injection hours. For the single injection, 23 of 24 points agreed within 0.01 percentage points when the archived labels were read in reverse around midnight. For repeated dosing, 23 of 24 agreed in ordinary clock order. The [timing review](REMAINING_CHECKS.md#why-does-the-rest-of-the-single-dose-curve-look-different) explains the independent check against Figure 7 and the exception at 15:00.

[Earlier H4A simulation](comparison/simulation_fig6.png) · [Recovered protocol results](../../protocols/rao_2018_chronopharmacology/diurnal/figure6.json) · [Clock comparison](../../protocols/rao_2018_chronopharmacology/diurnal/clock_check.json)

## Figure 7

Hourly IV responses and selected cortisol profiles are shown. Two treated profiles contributed to fitting.

| Paper | Replication |
|---|---|
| ![Original Figure 7](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0f8a/6292202/abb1790e82be/nihms-1514534-f0007.jpg) | ![Replication Figure 7](comparison/simulation_fig7.png) |

## Figure 8

IV amplitude and timing checks passed across 11 strength levels. RMS error was 2.06 pixels.

| Paper | Replication |
|---|---|
| ![Original Figure 8](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0f8a/6292202/b99d0b7ef934/nihms-1514534-f0008.jpg) | ![Replication Figure 8](comparison/simulation_fig8.png) |

## Figure 9

The fitted CRH pulse was 0.505403 model units. Four-hour cortisol responses were evaluated at 12 challenge hours. The untreated and IV15 profiles passed the image comparison. One IV01 marker was unresolved.

| Paper | Replication |
|---|---|
| ![Original Figure 9](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0f8a/6292202/dad93473b846/nihms-1514534-f0009.jpg) | ![Replication Figure 9](comparison/simulation_fig9.png) |

### Independent test of the nominal challenge

![Diurnal model with a CRH pulse](comparison/simulation_fig9b.png)

The saved figure uses simulation hours 2000, 2002, …, 2022. Hour 2000 corresponds to 08:00. A separate CRH increment of 0.5 was applied at each time and the matched four-hour control area was subtracted. Treating the first point as midnight increased RMSE to 0.266. The supplement labels the impulse ACTH, while the manuscript describes CRH. The numerical comparison supports CRH. This check covers the nominal series only.


## Figure S1

Withdrawal after 276 h and daily 08 h dosing are shown separately. Only parts of the original traces could be isolated.

| Paper | Replication |
|---|---|
| ![Original Figure S1](comparison/original_figS1.png) | ![Replication Figure S1](comparison/simulation_figS1.png) |

## Figure S2

A single dose was evaluated over the next 24 hours for each route and compared with chronic dosing.

| Paper | Replication |
|---|---|
| ![Original Figure S2](comparison/original_figS2.png) | ![Replication Figure S2](comparison/simulation_figS2.png) |

## Figure S3

Selected simulated profiles correspond to 01, 09, 15 and 22 h. They provide a common clock comparison across routes.

| Paper | Replication |
|---|---|
| ![Original Figure S3](comparison/original_figS3.png) | ![Replication Figure S3](comparison/simulation_figS3.png) |

## Figure S4

Of 1,584 source points, 477 were readable. Seven of 66 curves passed the primary comparison.

| Paper | Replication |
|---|---|
| ![Original Figure S4](comparison/original_figS4.png) | ![Replication Figure S4](comparison/simulation_figS4.png) |

## Figure S5

Amplitude RMSE was 1.05 percentage points for fast oral and 3.07 for slow oral. Timing was within one hour for 20 of 20 and 15 of 16 readable labels.

| Paper | Replication |
|---|---|
| ![Original Figure S5](comparison/original_figS5.png) | ![Replication Figure S5](comparison/simulation_figS5.png) |

## Figure S6

Of 1,584 source points, 477 were readable. Seven of 66 curves passed the primary comparison.

| Paper | Replication |
|---|---|
| ![Original Figure S6](comparison/original_figS6.png) | ![Replication Figure S6](comparison/simulation_figS6.png) |

## Figure S7

Of 1,584 source points, 477 were readable. Seven of 66 curves passed the primary comparison.

| Paper | Replication |
|---|---|
| ![Original Figure S7](comparison/original_figS7.png) | ![Replication Figure S7](comparison/simulation_figS7.png) |

## Figure S8

Of 11 area–amplitude relationships per route, 7 IV, 5 fast oral and 4 slow oral curves passed. Marker identity by clock hour remains uncertain.

| Paper | Replication |
|---|---|
| ![Original Figure S8](comparison/original_figS8.png) | ![Replication Figure S8](comparison/simulation_figS8.png) |

## Figure S9

Of 11 area–amplitude relationships per route, 7 IV, 5 fast oral and 4 slow oral curves passed. Marker identity by clock hour remains uncertain.

| Paper | Replication |
|---|---|
| ![Original Figure S9](comparison/original_figS9.png) | ![Replication Figure S9](comparison/simulation_figS9.png) |

## Figure S10

Of 11 area–amplitude relationships per route, 7 IV, 5 fast oral and 4 slow oral curves passed. Marker identity by clock hour remains uncertain.

| Paper | Replication |
|---|---|
| ![Original Figure S10](comparison/original_figS10.png) | ![Replication Figure S10](comparison/simulation_figS10.png) |

## Supplementary parameter table

The supplement has one unnumbered parameter table on pages 1–2. Values below use its numerical scales.

| Input | Paper | Diurnal implementation |
|---|---|---|
| CRH synthesis and feedback | 0.28643, 1.4911 | 0.286444, 1.491143 after the driver multipliers |
| CRH clearance | 0.3492, 4.3875 | 0.349160, 4.387512 |
| ACTH synthesis and feedback | 0.4333, 4.7662 | 0.433313, 4.766193 |
| ACTH clearance | 1.0015, 0.8488 | 1.001494, 0.848751 |
| Cortisol production and clearance | 0.557, 0.7245, 0.1807 | 0.556993, 0.724500, 0.180743 |
| Initial GR and mRNA | 540.7, 25.8 | 540.7, 25.8 |
| Transcription and mRNA loss | 2.9, 2.9/25.8 | 2.9, 0.112403101 |
| Translation and receptor loss | 540.7 × 0.0572/25.8, 0.0572 | 1.19876124, 0.0572 |
| Binding and translocation | 0.00329, 0.63 | 0.00329, 0.63 |
| Recycling fraction and exit | 0.49, 0.57 | 0.49, 0.57 |
| Impulse | 0.5 labeled ACTH | 0.5 added to CRH |
| Fast absorption and elimination | 0.42, 0.33 | 0.42 and 0.33 in the oral driver. The new IV export uses elimination only. |
| Slow transit | Five stages | Five stages in the fitted oral protocol |

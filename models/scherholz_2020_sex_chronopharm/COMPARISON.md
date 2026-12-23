# Scherholz2020 · Paper and replication

[Study protocols](../../protocols/scherholz_2020_sex_chronopharm/README.md) · [All comparisons](../../docs/COMPARISONS.md) · [Remaining questions and checks](REMAINING_CHECKS.md)

[Model card](MODEL_CARD.md) · [Antimony](model.ant) · [SBML](model.xml) · [Simulation methods](comparison/NOTES.md)

Scherholz ML, Rao RT, Androulakis IP. Modeling inter-sex and inter-individual variability in response to chronopharmacological administration of synthetic glucocorticoids. Chronobiology International. 2020;37(2):281–296. Online 2019. [DOI](https://doi.org/10.1080/07420528.2019.1660357).

## Population selection and treatment schedule

The population driver, saved peak flags and July 2019 figure files were checked together. The schedule workbook contains two identical blocks of 1,800 rows. Each block covers 100 individuals, three dose strengths (0.1×, 1×, 10×) and six clock hours (0, 4, 8, 12, 16, 20). All 12 saved flag arrays contain 1,800 entries, giving **21,600 treatment checks** across the two sexes, two chronic conditions and three routes.

After 100 days of equilibration, the first dose was given at the selected hour. Each day for 100 days, the IV amount in circulation or the oral amount in the gut was set to the dose strength. Other states continued from the preceding interval. High stress doubled basal CRH synthesis. Doses are model amounts.

Peak detection began at sample 10,000 of the retained CORT trace, which starts ten days before the first dose for IV and at dosing onset for the oral routes. At least 20 peaks were required. From peak 10 through the fifth peak before the end, the mean absolute deviation of consecutive peak intervals from 24 h had to be at most 0.1 h. One failed schedule excluded the individual across all routes. The archived flag counts were verified directly. The original peak detector was absent from the driver folder.

| Group | Failed IV schedules | Failed fast oral | Failed slow oral | Individuals retained out of 100 | Plotted |
|---|---:|---:|---:|---:|---:|
| Male, baseline | 3 | 0 | 0 | 97 | 50 |
| Female, baseline | 10 | 47 | 68 | 54 | 50 |
| Male, high stress | 3 | 0 | 0 | 97 | 50 |
| Female, high stress | 19 | 30 | 66 | 50 | 50 |

Each of the four panels in Figure 6 and four in S2 contains the same 100 parameter triples highlighted in S1. Each of the eight panels in S5 and S6 has the same 50 high-stress female triples as S4, but only 32 of the 50 high-stress male triples overlap. The S4 plotting command reuses the baseline selection indices for males. The high-stress response plots use a separate draw. These comparisons were made on the three coordinates together, allowing for point reordering.

### Verification of the recovered model

Receptor translocation uses the bound complex. The nuclear pool is cleared at the full recycling rate and 49% returns to the free pool. Four light stages and the fourth of five dark stages regulate clearance with a factor of 1 + 25 dark4². These settings differ from the printed-equation examples. The first-day concentrations are zero for CRH, ACTH, CORT and both complexes.

The three new Antimony and SBML pairs passed at two dosing times on the example triple. For the population replay, 50 male and 50 female triples in the April and July nominal selections matched exactly as sets. The largest individual baseline RMSE across all three routes was 0.0000866 over 240 samples per individual. The full replay covers 1,800 trajectories across six administration times and three routes. At 28 of 36 settings the amplitude and peak shifts matched Figure 5 within 0.01 percentage points and 0.01 hours, respectively.


### Recovered dosing models

| Daily regimen | Antimony | SBML |
|---|---|---|
| Bolus | [IV](../../protocols/scherholz_2020_sex_chronopharm/iv/model.ant) | [IV](../../protocols/scherholz_2020_sex_chronopharm/iv/model.xml) |
| Immediate release | [Oral](../../protocols/scherholz_2020_sex_chronopharm/fast/model.ant) | [Oral](../../protocols/scherholz_2020_sex_chronopharm/fast/model.xml) |
| Controlled release | [Oral](../../protocols/scherholz_2020_sex_chronopharm/slow/model.ant) | [Oral](../../protocols/scherholz_2020_sex_chronopharm/slow/model.xml) |

The [replay script](../../protocols/scherholz_2020_sex_chronopharm/replay.py) verifies each export pair at 08:00 and 20:00. To replay the selected groups, supply a folder with male.npz and female.npz using the [baseline input layout](../../scripts/check_rao2017_individuals.py). The latest population profiles are included under Figure 5. The earlier screen is shown separately throughout. It yielded only nine nominal and six high-stress male cases under the plotted bounds.


The paper panels use original artwork. The simulation panels show results from the replication code. Original artwork retains its source licensing.

## Figure 1

| Paper | Replication |
|---|---|
| ![Original Figure 1](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7d58/7054177/24dfbbb72de1/nihms-1540110-f0001.jpg) | The HPA axis, synthetic drug delivery and receptor competition are represented by model reactions. |

## Figure 2

Nine nominal male rhythms were averaged. The mean CORT curve missed the raw image criterion with 4.78 pixels RMS error.

| Paper | Replication |
|---|---|
| ![Original Figure 2](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7d58/7054177/9f75ac08b08f/nihms-1540110-f0002.jpg) | ![Replication Figure 2](comparison/simulation_fig2.png) |

## Figure 3

Independent unit-input integrations peaked at 2.68 h for fast oral and 8.33 h for slow oral dosing. The paper reports 2.8 and 8.4 h.

| Paper | Replication |
|---|---|
| ![Original Figure 3](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7d58/7054177/2c2175f1cf37/nihms-1540110-f0003.jpg) | ![Replication Figure 3](comparison/simulation_fig3.png) |

## Figure 4

The final two days after daily IV dosing at 04 h were compared with the untreated male rhythm. Only endogenous CORT is plotted.

| Paper | Replication |
|---|---|
| ![Original Figure 4](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7d58/7054177/97efc8b0b3b4/nihms-1540110-f0004.jpg) | ![Replication Figure 4](comparison/simulation_fig4.png) |

## Figure 5

The three routes were evaluated over six clock times. One fast and one slow oral time lacked a complete group.

| Paper | Replication |
|---|---|
| ![Original Figure 5](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7d58/7054177/0e4a8e124059/nihms-1540110-f0005.jpg) | ![Replication Figure 5](comparison/simulation_fig5.png) |

![Daily mean CORT by route and clock](comparison/simulation_fig4b.png)

[Mean profiles](../../protocols/scherholz_2020_sex_chronopharm/population.json) · [Plot code](../../protocols/scherholz_2020_sex_chronopharm/plot.py)

### Repeated dosing in the recovered population

![Mean of individual CORT responses at all six clock times](comparison/simulation_fig5b.png)

The [individual analysis](../../protocols/scherholz_2020_sex_chronopharm/individual.py) used all 50 selected male and 50 selected female parameter sets. For each of the three administration routes and six clock hours, a new run was started from the same untreated initial state. The 1,800 unit-dose simulations used the recovered SBML equations. Results are available as [population summaries](../../protocols/scherholz_2020_sex_chronopharm/individual.json).

Each pre-dose day began at hour 2,328. Each treated day began at hour 4,776. Daily CORT was sampled every 0.1 h. Relative amplitude was calculated per individual as 100 × (treated range / untreated range − 1). The change in peak clock time was wrapped to [−12, 12) h. Individual changes were averaged within each sex. Bands show one population standard deviation. Gray shading shows darkness.

The 36 response means were compared with the original Figure 5 plotting arrays. Root mean square differences were **0.158 percentage points** for amplitude and **0.943 h** for peak timing. At 28 of the 36 settings both deviations were below 0.01 in the corresponding units. The largest differences were 0.613 percentage points and 3.606 h, both for female slow oral dosing at midnight. The archived plotting script averages the individual changes. The original peak-processing function remains unavailable.

| Sex | Route | Dose hour | Paper ΔA (%) | Replay ΔA (%) | Paper Δpeak (h) | Replay Δpeak (h) |
|---|---|---:|---:|---:|---:|---:|
| Male | IV | 00 | -11.73 | -11.73 | +1.86 | +1.86 |
| Male | IV | 04 | -27.99 | -27.75 | +3.56 | +3.19 |
| Male | IV | 08 | -7.21 | -7.21 | -7.76 | -7.76 |
| Male | IV | 12 | +3.30 | +3.30 | -4.44 | -4.44 |
| Male | IV | 16 | +5.26 | +5.26 | -1.91 | -1.91 |
| Male | IV | 20 | -0.39 | -0.39 | +0.08 | +0.08 |
| Female | IV | 00 | -0.54 | -0.54 | +1.35 | +1.35 |
| Female | IV | 04 | -7.14 | -7.14 | +2.92 | +2.92 |
| Female | IV | 08 | -3.12 | -3.50 | -6.52 | -5.50 |
| Female | IV | 12 | +2.95 | +2.95 | -3.49 | -3.49 |
| Female | IV | 16 | +3.82 | +3.82 | -1.18 | -1.18 |
| Female | IV | 20 | +2.33 | +2.33 | +0.18 | +0.18 |
| Male | Fast oral | 00 | -23.92 | -23.92 | +2.72 | +2.72 |
| Male | Fast oral | 04 | -20.77 | -20.76 | -4.99 | -4.99 |
| Male | Fast oral | 08 | -4.78 | -4.78 | -6.09 | -6.09 |
| Male | Fast oral | 12 | +2.13 | +2.13 | -3.25 | -3.25 |
| Male | Fast oral | 16 | +0.45 | +0.45 | -1.00 | -1.00 |
| Male | Fast oral | 20 | -8.68 | -8.68 | +0.84 | +0.84 |
| Female | Fast oral | 00 | -6.04 | -5.93 | +1.39 | +1.57 |
| Female | Fast oral | 04 | -13.41 | -12.91 | -9.21 | -5.65 |
| Female | Fast oral | 08 | -0.58 | -0.43 | -5.46 | -5.42 |
| Female | Fast oral | 12 | +3.09 | +3.09 | -2.39 | -2.39 |
| Female | Fast oral | 16 | +2.69 | +2.69 | -0.47 | -0.47 |
| Female | Fast oral | 20 | -0.06 | -0.06 | +0.67 | +0.67 |
| Male | Slow oral | 00 | -21.96 | -21.96 | -5.38 | -5.38 |
| Male | Slow oral | 04 | -7.20 | -7.20 | -5.61 | -5.61 |
| Male | Slow oral | 08 | -1.18 | -1.18 | -2.98 | -2.98 |
| Male | Slow oral | 12 | -3.73 | -3.73 | -0.84 | -0.84 |
| Male | Slow oral | 16 | -14.14 | -14.14 | +0.93 | +0.93 |
| Male | Slow oral | 20 | -32.01 | -32.01 | +2.53 | +2.53 |
| Female | Slow oral | 00 | -11.96 | -11.35 | -8.30 | -4.70 |
| Female | Slow oral | 04 | -1.34 | -1.20 | -5.17 | -5.13 |
| Female | Slow oral | 08 | +2.21 | +2.21 | -2.27 | -2.27 |
| Female | Slow oral | 12 | +1.68 | +1.68 | -0.37 | -0.37 |
| Female | Slow oral | 16 | -2.11 | -2.11 | +0.62 | +0.62 |
| Female | Slow oral | 20 | -11.59 | -11.51 | -0.99 | +1.25 |


## Figure 6

The 04 and 16 h responses are indexed by simulated male individual. The sex comparison remains unavailable in this screen.

| Paper | Replication |
|---|---|
| ![Original Figure 6](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7d58/7054177/58876f3c2c30/nihms-1540110-f0006.jpg) | ![Replication Figure 6](comparison/simulation_fig6.png) |

## Figure 7

Daily IV extrema were calculated for 0.1, 1 and 10 times the nominal dose. All six clock times were available.

| Paper | Replication |
|---|---|
| ![Original Figure 7](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7d58/7054177/dd2c58a8c277/nihms-1540110-f0007.jpg) | ![Replication Figure 7](comparison/simulation_fig7.png) |

## Figure 8

The earlier nominal male nuclear receptor complex mean differed from the reference by 105.63 pixels RMS. [Equation 7 was checked](REMAINING_CHECKS.md#what-does-r-in-equation-7-represent) against the three dosing functions. All use the bound complex for nuclear entry. The male and female profiles still need to be compared in the selected groups with full nuclear exit and partial recycling.

| Paper | Replication |
|---|---|
| ![Original Figure 8](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7d58/7054177/8bd7dfde5126/nihms-1540110-f0008.jpg) | ![Replication Figure 8](comparison/simulation_fig8.png) |

## Figure 9

The six chronic male profiles were evaluated at the same dose times and routes. One time was incomplete for each oral route.

| Paper | Replication |
|---|---|
| ![Original Figure 9](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7d58/7054177/f6bbe640ee29/nihms-1540110-f0009.jpg) | ![Replication Figure 9](comparison/simulation_fig9.png) |

## Figure 10

All six clock times contributed to the male IV extrema at each strength under chronic drive.

| Paper | Replication |
|---|---|
| ![Original Figure 10](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7d58/7054177/c5dbab78c2ea/nihms-1540110-f0010.jpg) | ![Replication Figure 10](comparison/simulation_fig10.png) |

## Figure S1

The nine qualifying nominal male triples are shown in projection with adrenal sensitivity encoded by color.

| Paper | Replication |
|---|---|
| ![Original Figure S1](comparison/original_figS1.png) | ![Replication Figure S1](comparison/simulation_figS1.png) |

## Figure S2

Individual nominal male responses to the slow formulation at 08 and 20 h are shown where daily settling was verified.

| Paper | Replication |
|---|---|
| ![Original Figure S2](comparison/original_figS2.png) | ![Replication Figure S2](comparison/simulation_figS2.png) |

## Figure S3

Nominal slow-release extrema use five complete clocks at 1× and all six at 0.1× and 10×.

| Paper | Replication |
|---|---|
| ![Original Figure S3](comparison/original_figS3.png) | ![Replication Figure S3](comparison/simulation_figS3.png) |

## Figure S4

Six male triples met the CORT conditions under increased CRH drive.

| Paper | Replication |
|---|---|
| ![Original Figure S4](comparison/original_figS4.png) | ![Replication Figure S4](comparison/simulation_figS4.png) |

## Figure S5

Individual chronic male responses are shown for the 04 and 16 h IV protocols.

| Paper | Replication |
|---|---|
| ![Original Figure S5](comparison/original_figS5.png) | ![Replication Figure S5](comparison/simulation_figS5.png) |

## Figure S6

Individual chronic male responses are shown for slow-release dosing at 08 and 20 h.

| Paper | Replication |
|---|---|
| ![Original Figure S6](comparison/original_figS6.png) | ![Replication Figure S6](comparison/simulation_figS6.png) |

## Figure S7

Chronic slow-release extrema use five complete clocks at 1× and all six at 0.1× and 10×.

| Paper | Replication |
|---|---|
| ![Original Figure S7](comparison/original_figS7.png) | ![Replication Figure S7](comparison/simulation_figS7.png) |

## Supplementary Table 1

Displayed values are compared with the archived dosing implementation. Extra digits were retained in the simulation. The original B3 and B4 examples use the rounded table constants.

| Input | Published | Archived dosing model |
|---|---|---|
| CRH synthesis, clearance maximum, half-saturation | 0.3819, 0.3492, 4.3875 | 0.38192584, 0.34916012, 4.38751198 |
| ACTH synthesis, clearance maximum, half-saturation | 0.4561, 1.0015, 0.8488 | 0.45611933, 1.00149445, 0.84875148 |
| CORT clearance maximum, half-saturation | 0.7245, 0.1807 | 0.72449958, 0.18074329 |
| Initial GR and GR mRNA | 540.7, 25.8 | 540.7, 25.8 |
| GR mRNA synthesis and degradation | 2.9, 2.9 / 25.8 | 2.9, 0.112403101 |
| GR degradation and synthesis | 0.0572, 540.7 × 0.0572 / 25.8 | 0.0572, 1.19876124 |
| Recycling fraction and exit rate | 0.49, 0.57 | 0.49, 0.57 |
| Binding and translocation | 0.00329, 0.63 | 0.00329, 0.63 |
| ACTH impulse, stress decay and induction | 0.5, 6.79, 40 | Inactive in the dosing experiment |
| Light transit, effect synthesis, Hill coefficient and decay | 0.92, 1, 2, 0.92 | 0.92, 1, 2, 0.92 |
| Dark enhancement of light-effect removal | 24 | 25 multiplying the square of the fourth dark signal |
| Oral absorption, elimination and five transfer rates | 0.42, 0.33, 1 each | 0.42, 0.33, 1 each |

The archived slow oral equation multiplies systemic input by 1.005. For a unit dose on the 0.1 h sampling grid, the simulated 24 h drug areas are 3.0295 for IV, 3.0253 for fast oral and 3.0143 for slow oral. Both oral areas are within 0.6% of IV. The fast and slow peaks occur at 2.7 and 8.3 h versus 2.8 and 8.4 h reported in Section 4.2.

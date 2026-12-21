# Rao2019 · Paper and replication

[Study protocols](../../protocols/rao_2019_allostatic_hpa/README.md) · [All comparisons](../../docs/COMPARISONS.md) · [Remaining questions and checks](REMAINING_CHECKS.md)

[Model card](MODEL_CARD.md) · [Antimony](model.ant) · [SBML](model.xml) · [Simulation methods](comparison/NOTES.md)

Rao R, Androulakis IP. Allostatic adaptation and personalized physiological trade-offs in the circadian regulation of the HPA axis: A mathematical modeling approach. Scientific Reports. 2019;9:11212. [DOI](https://doi.org/10.1038/s41598-019-47605-7).

The October 2017 entrainment notes specify a time-varying input, ε × (1 + sin(2πt/τ)). They test adding it to CRH synthesis and, separately, multiplying CRH clearance by 1 + input. The March 2018 draft scales the drive to the free-running amplitude and tests eight consecutive peaks. The archived function also contains a light-mediated route. These are distinct experiments.

All 11,605 archived triples were matched to the female Figure 10 surfaces in Rao 2017 within 10⁻¹² in Euclidean distance. The stressed groups had no matching triples in the corresponding 2017 Figure 12 response cohorts at that tolerance. Figure 2c was therefore checked against both population choices.


The original panels are cropped from [Rao and Androulakis, Scientific Reports (2019)](https://doi.org/10.1038/s41598-019-47605-7) and its supplement under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).


The paper panels use original artwork. The simulation panels show results from the replication code. Original artwork retains its source licensing.

## Figure 1

| Paper | Replication |
|---|---|
| ![Original Figure 1](comparison/original_fig1.png) | Chronic stress increases basal CRH drive. The two feedback sensitivities and adrenal sensitivity vary across parameter sets. |

## Figure 2

The simulated CORT band midpoint had a 3.35-pixel RMS error. Of six acute inputs, multiplicative stress of 1 gave the lowest mean-response RMSE, 0.0663, but missed the comparison criterion. The simulation shows this case. Mean noon four-hour responses were 1.995, 2.723 and 3.243. Noon classes use five bins based on pooled sample standard deviation.

| Paper | Replication |
|---|---|
| ![Original Figure 2](comparison/original_fig2.png) | ![Replication Figure 2](comparison/simulation_fig2.png) |

### Figure 2c · Effect of population choice

The same unit stress pulse was applied to the female parameter sets in each comparison. Each response is the stimulated four-hour CORT area minus the matched untreated area. Midnight was counted once.

| Noon response | Published, digitized | 2019 archive replay | 2017 Figure 12 replay |
|---|---:|---:|---:|
| Nominal | 1.894 | 1.995 | 1.929 |
| Intermediate | 2.588 | 2.723 | 2.604 |
| High | 3.139 | 3.243 | 3.154 |
| RMSE across 11 readable means | — | 0.06630 | 0.01794 |

The published means differ from the female means in Rao 2017 Figure 11 by an RMSE of 0.00297. The closer agreement supports a separate response cohort. Its precise membership remains unresolved.

[All clock times](comparison/acute.json) include the independent RK4 replay. With the same archived vectors, its 18 distinct means agreed with the earlier run within 2.94 × 10⁻⁷. Changing the population brought 11 of 11 readable means within 0.08, up from 8 of 11.


## Figure 3

The plotted boundaries use full intrinsic CORT range. Archived nominal rows 8, 6 and 3 (Table S4 rows 8, 5 and 2) are shown above. Nominal row 6, intermediate row 5 and high row 5 are shown below. Only 2 of 12 partial comparisons across full and half range passed. The row assignments and normalization are conditional. The conceptual recovery sketches are omitted.

| Paper | Replication |
|---|---|
| ![Original Figure 3](comparison/original_fig3.png) | ![Replication Figure 3](comparison/simulation_fig3.png) |

### Periodic input check

[Run the forcing test](comparison/forcing.py) with Antimony, RoadRunner, SciPy and NumPy. At the first grid point, the input amplitude was fixed at 0.1 and the period at 24 h. Nuclear turnover was held at the archived formulation. Each simulation ran for 2,400 h with 0.02 h output spacing.

| Coupling | Last eight CORT peak intervals | Final daily range |
|---|---|---:|
| Additive synthesis | All 24 h | 0.60958 |
| Multiplicative clearance | All 24 h | 2.76295 |
| Constant argument control | Only three peaks in the entire run | 0 |

The constant interpretation cannot account for sustained entrainment here. One period does not locate the full boundary.


## Figure 4

Temporary inversion is modeled as 96 hours of complementary light input. For a permanent 10 h delay, recovery is the first successive pair of peak times agreeing to within three minutes in clock phase. None of 24 surface comparisons passed across alternative protocols, metrics and cohorts.

| Paper | Replication |
|---|---|
| ![Original Figure 4](comparison/original_fig4.png) | ![Replication Figure 4](comparison/simulation_fig4.png) |

## Figure 5

| Paper | Replication |
|---|---|
| ![Original Figure 5](comparison/original_fig5.png) | The conceptual architecture synthesizes the preceding results. It has no independent numerical output. |

## Figure S1

The first nominal sample is shown over 48 hours after matching the CORT trough. No independent time offset was applied to CRH or ACTH. None of the nine candidate profiles met all period and waveform criteria.

| Paper | Replication |
|---|---|
| ![Original Figure S1](comparison/original_figS1.png) | ![Replication Figure S1](comparison/simulation_figS1.png) |

## Figure S2

The magnitude of the leading nontrivial relaxation exponent was estimated for 2,847 of 3,588 nominal rows. Fitted regression coefficients differ from Table S2.

| Paper | Replication |
|---|---|
| ![Original Figure S2](comparison/original_figS2.png) | ![Replication Figure S2](comparison/simulation_figS2.png) |

## Figure S3

The late intrinsic CORT peak-to-trough range is shown for the unforced oscillator. The numerical and periodicity checks passed for 3,092 of 3,588 nominal rows.

| Paper | Replication |
|---|---|
| ![Original Figure S3](comparison/original_figS3.png) | ![Replication Figure S3](comparison/simulation_figS3.png) |

## Table S1 · Parameter ranges

| Parameter | Paper | Archived inputs |
|---|---|---|
| Kp1 | 0–6 | 2,019 nominal and 12 intermediate rows exceed 6. The maximum is 18.218. |
| Kp2 | 0–20 | All archived rows within range |
| kp3 | 0–1.5 | All archived rows within range |
| Basal synthesis | 0.3819 | 0.38192584 before chronic scaling |
| Recycling | 0.49 at 0.57/h | Full removal at 0.57/h, 49% recycled |
| Stress decay and gain | 6.79/h and 40 | Same values in the pulse replay |

## Table S2 · Floquet regression

Coefficient order is intercept, Kp1, Kp2, kp3. The replication regresses the positive decay magnitude over qualifying autonomous cycles. None of the 12 coefficients met the published interval check.

| Group | Paper | Replication | Qualifying cycles |
|---|---|---|---:|
| Nominal | 0.1897, 0.00106, 0.0115, −0.1311 | 0.09822, −0.00358, −0.00373, −0.08643 | 2,847 |
| Intermediate | 0.1825, 0.0005, 0.0052, −0.0809 | 0.14623, −0.01808, −0.00955, −0.09059 | 2,664 |
| High | 0.1783, −0.0009, 0.0014, −0.0565 | 0.20727, −0.05530, −0.02603, −0.07567 | 3,591 |

## Table S3 · Female CORT criteria

| Criterion | Paper | Replication interval | Passing rows |
|---|---:|---:|---:|
| Mean | 2.40 ± 0.14 | 2.26–2.54 | 9,524 |
| Amplitude | 2.2 ± 0.42 | 1.78–2.62 | 11,605 |
| Peak (h) | 20.7 ± 0.9 | 19.8–21.6 | 11,558 |

All three criteria were met by 2,931/3,588 nominal, 2,868/3,518 intermediate and 3,697/4,499 high-stress rows. The mean accounts for most exclusions.

## Table S4 · Nominal grid

A triple was matched only when each coordinate agreed within half a unit of its last printed digit.

| Paper row | Printed Kp1, Kp2, kp3 | Matching archive row and values |
|---|---|---|
| 1 | 11.524, 0.8057, 0.501 | 2 · 11.524, 0.805698, 0.501482 |
| 2 | 8.714, 0.995, 0.499 | No match |
| 3 | 6.649, 1.242, 0.499 | No match |
| 4 | 8.057, 1.207, 0.619 | 5 · 8.05734, 1.20677, 0.619099 |
| 5 | 6.152, 1.491, 0.619 | 6 · 6.15194, 1.49115, 0.61866 |
| 6 | 4.854, 1.782, 0.62 | 7 · 4.85388, 1.78217, 0.619615 |
| 7 | 6.537, 1.628, 0.728 | 1 · 6.53672, 1.62795, 0.728123 |
| 8 | 5.122, 1.95, 0.728 | 8 · 5.12242, 1.94985, 0.727709 |
| 9 | 4.133, 2.219, 0.728 | 9 · 4.13259, 2.21882, 0.728463 |

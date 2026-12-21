# Pierre2017 · Paper and replication

[Study protocols](../../protocols/pierre_2017_hepato_hpa_renal/README.md) · [All comparisons](../../docs/COMPARISONS.md) · [Remaining questions and checks](REMAINING_CHECKS.md)

[Model card](MODEL_CARD.md) · [Antimony](model.ant) · [SBML](model.xml) · [Simulation methods](comparison/NOTES.md)

Pierre K, Schlesinger N, Androulakis IP. The Hepato-Hypothalamic-Pituitary-Adrenal-Renal Axis: Mathematical Modeling of Cortisol’s Production, Metabolism, and Seasonal Variation. Journal of Biological Rhythms. 2017;32(5):469–484. [DOI](https://doi.org/10.1177/0748730417729929).

## Population and sensitivity analysis

A September 2016 sampling note used a spring cortisol peak between 08:00 and 09:00 and reported 1,288 candidates followed by 853 after knockout screening. In the July 2017 supplement, the phase criterion is relative to the earlier spring reference (±1 hour). The amplitude tolerance is ±5%. After knockout, 828 individuals were retained, with 741 assigned consistently across seasons. The earlier counts refer to a different screen.

The November 2016 analysis notes specify z-scoring both enzyme amplitudes before clustering and standardizing predictors and responses before multivariate regression. Local sensitivity was evaluated from cortisone amplitude and phase after increasing and decreasing each parameter by 10%.

| Selection stage | Paper | Simulation |
|---|---:|---:|
| Latin hypercube samples | 65,536 | 65,536 |
| After knockout screening | 828 | 530 |
| Same assigned cluster across seasons | 741 | 302 |
| Separate global sensitivity period screen | 20,606 | 44,332 |

All 128 local perturbations integrated successfully. Of the 64 paired sensitivity indices, 56 met the daily cycle and feature checks. The original sample vectors, initial states and knockout timing remain unresolved. The cluster comparisons use the reconstructed spring reference.


The paper panels use original artwork. The simulation panels show results from the replication code. Original artwork retains its source licensing.

## Figure 1

| Paper | Replication |
|---|---|
| ![Original Figure 1](comparison/original_fig1.png) | The 32-state network links central hormonal feedback, peripheral metabolism, inflammatory signaling and the molecular clock. |

## Figure 2

All eight autumn peak phases missed the 0.75 h criterion. Switching to nuclear BMAL1 degradation also missed all eight.

| Paper | Replication |
|---|---|
| ![Original Figure 2](comparison/original_fig2.png) | ![Replication Figure 2](comparison/simulation_fig2.png) |

### Testing the phase discrepancy

The 28 November 2016 equations also use cytoplasmic BMAL1 in the nuclear loss term. The July supplement retains the equation while its parameter description refers to nuclear degradation. Both versions were tested.

The [seasonal check](comparison/seasonal.py) simulated 100 days in Antimony and SBML for each season and each loss law. Both cortisol compartments were initialized together to 0.15, 0.30 or 0.60. The last two days were compared at five-minute intervals.

| Season | Light | Adrenal exponent | Printed loss, peak | Nuclear loss, peak |
|---|---|---:|---:|---:|
| Winter | 08–16 | 1.5 | 07:15 | 07:05 |
| Spring | 06–18 | 1 | 04:50 | 04:45 |
| Summer | 04–20 | 0.75 | 06:05 | 06:05 |
| Autumn | 07–17 | 1.2 | 04:05 | 03:50 |

In all 24 scenarios both formats returned identical peripheral cortisol samples. The largest difference between consecutive days was below 2 × 10⁻⁹. [Changing the starting concentration](comparison/seasonal.json) had no effect on the measured peak times. Neither change recovered the 08:00–09:00 spring target in the September 2016 development notes. This earlier target is distinct from the final eligibility rule.


## Figure 3

The four fluxes are plotted against peripheral cortisol and time. All four autumn time series missed the sparse image criterion under both BMAL1 loss laws.

| Paper | Replication |
|---|---|
| ![Original Figure 3](comparison/original_fig3.png) | ![Replication Figure 3](comparison/simulation_fig3.png) |

## Figure 4

All 1,208 daily flux integrations converged. None of five panels matched the paper. The replication uses the printed ACTH-dependent flux, cortisol-to-cortisone area ratio and minimum-to-maximum whiskers.

| Paper | Replication |
|---|---|
| ![Original Figure 4](comparison/original_fig4.png) | ![Replication Figure 4](comparison/simulation_fig4.png) |

## Figure 5

Enzyme amplitudes are peak minus trough for each season. Colors distinguish the four stable clusters in the 302-case population.

| Paper | Replication |
|---|---|
| ![Original Figure 5](comparison/original_fig5.png) | ![Replication Figure 5](comparison/simulation_fig5.png) |

## Figure 6

The ratios compare individual cortisol maxima and minima after HSD1 knockout with their matched controls.

| Paper | Replication |
|---|---|
| ![Original Figure 6](comparison/original_fig6.png) | ![Replication Figure 6](comparison/simulation_fig6.png) |

## Figure 7

Spring means use paired untreated and knockout cortisol trajectories. The eight mean curves missed the image criterion.

| Paper | Replication |
|---|---|
| ![Original Figure 7](comparison/original_fig7.png) | ![Replication Figure 7](comparison/simulation_fig7.png) |

## Figure 8

Spring HSD1 activation is shown as mean ± sample SD. All four mean curves missed the image criterion.

| Paper | Replication |
|---|---|
| ![Original Figure 8](comparison/original_fig8.png) | ![Replication Figure 8](comparison/simulation_fig8.png) |

## Figure S1

The four light inputs are centered on noon and applied as daily steps.

| Paper | Replication |
|---|---|
| ![Original Figure S1](comparison/original_figS1.png) | ![Replication Figure S1](comparison/simulation_figS1.png) |

## Figure S2

The spring activation flux is plotted against cortisone, with HSD1 and cortisone trajectories split at noon.

| Paper | Replication |
|---|---|
| ![Original Figure S2](comparison/original_figS2.png) | ![Replication Figure S2](comparison/simulation_figS2.png) |

## Figure S3

The spring inactivation flux is plotted against peripheral cortisol, with HSD2 and cortisol trajectories split at noon.

| Paper | Replication |
|---|---|
| ![Original Figure S3](comparison/original_figS3.png) | ![Replication Figure S3](comparison/simulation_figS3.png) |

## Figure S4

Spring k8a, k10a and k12d values are grouped by stable cluster.

| Paper | Replication |
|---|---|
| ![Original Figure S4](comparison/original_figS4.png) | ![Replication Figure S4](comparison/simulation_figS4.png) |

## Figure S5

Each box summarizes the knockout-to-control peak cortisol ratio within a season and cluster.

| Paper | Replication |
|---|---|
| ![Original Figure S5](comparison/original_figS5.png) | ![Replication Figure S5](comparison/simulation_figS5.png) |

## Figure S6

The same cases are compared by trough cortisol ratio.

| Paper | Replication |
|---|---|
| ![Original Figure S6](comparison/original_figS6.png) | ![Replication Figure S6](comparison/simulation_figS6.png) |

## Figure S7

Spring ACTH means were computed from the 302 matched control and knockout histories. The individual maximum ratios were checked against the saved fold changes.

| Paper | Replication |
|---|---|
| ![Original Figure S7](comparison/original_figS7.png) | ![Replication Figure S7](comparison/simulation_figS7.png) |

## Figure S8

Amplitude sensitivity is shown for eligible perturbation pairs. Of 64 parameter–season combinations, 56 passed the pair checks. Missing bars indicate unresolved pairs.

| Paper | Replication |
|---|---|
| ![Original Figure S8](comparison/original_figS8.png) | ![Replication Figure S8](comparison/simulation_figS8.png) |

## Figure S9

Phase sensitivity uses the same pair selection. None of the eight local sensitivity panels across S8 and S9 met the graphical criterion.

| Paper | Replication |
|---|---|
| ![Original Figure S9](comparison/original_figS9.png) | ![Replication Figure S9](comparison/simulation_figS9.png) |

## Figure S10

The global screen retained 44,332 of 65,536 samples, compared with 20,606 reported. The plotted amplitude indices use the retained sample.

| Paper | Replication |
|---|---|
| ![Original Figure S10](comparison/original_figS10.png) | ![Replication Figure S10](comparison/simulation_figS10.png) |

## Figure S11

Phase indices use circular distances on the same retained sample. Differences in membership affect both global comparisons.

| Paper | Replication |
|---|---|
| ![Original Figure S11](comparison/original_figS11.png) | ![Replication Figure S11](comparison/simulation_figS11.png) |

## Figure S12

Spring time scales were calculated from local Jacobian spectra. The plotted curves are sorted at each time. A correspondence between eigenmodes and individual species was unavailable.

| Paper | Replication |
|---|---|
| ![Original Figure S12](comparison/original_figS12.png) | ![Replication Figure S12](comparison/simulation_figS12.png) |

## Supplementary Table S1

Spring parameter medians are ordered by cluster 1–4. The reconstructed groups contain 86, 70, 82 and 64 individuals. Their membership depends on the simulated spring reference. None of the 44 medians agreed to the printed precision.

| Parameter | Paper | Simulation |
|---|---|---|
| k8a | 0.582, 0.673, 0.712, 0.727 | 0.625, 0.722, 0.739, 0.689 |
| k8p | 1.269, 1.762, 1.010, 1.776 | 1.225, 1.800, 1.034, 1.868 |
| k8d | 2.818, 2.610, 2.478, 2.600 | 2.612, 2.572, 2.532, 2.357 |
| k9a | 1.072, 1.239, 1.418, 1.415 | 1.233, 1.330, 1.419, 1.417 |
| k9d | 7.219, 6.905, 6.704, 5.900 | 6.819, 6.284, 6.326, 5.638 |
| k10a | 7.117, 7.936, 8.345, 8.588 | 7.341, 7.976, 8.584, 9.782 |
| K10a | 0.324, 0.295, 0.409, 0.410 | 0.225, 0.249, 0.400, 0.282 |
| k10d | 1.627, 1.520, 1.429, 1.434 | 1.495, 1.358, 1.449, 1.436 |
| k11a | 12.320, 13.678, 14.902, 14.363 | 12.999, 12.649, 15.495, 14.846 |
| k11d | 0.896, 0.861, 0.872, 0.818 | 0.897, 0.832, 0.894, 0.828 |
| k12d | 0.233, 0.260, 0.266, 0.280 | 0.239, 0.263, 0.254, 0.277 |

## Supplementary Table S2

Each row compares the four spring cluster regressions for one enzyme, in cluster order. The 88 coefficients and eight R² values differed from the published values by more than half a unit in the last printed decimal.

| Response and predictor | Paper | Simulation |
|---|---|---|
| HSD1 · k8a | 0.375, 0.420, 0.350, 0.652 | 0.509, 1.139, 0.597, 0.757 |
| HSD1 · k8p | 0.503, 0.532, 0.722, 0.767 | 0.985, 0.828, 0.950, 0.831 |
| HSD1 · k8d | -0.313, -0.368, -0.340, -0.573 | -0.463, -0.840, -0.731, -0.739 |
| HSD1 · k9a | 0.369, 0.420, 0.341, 0.607 | 0.504, 1.177, 0.724, 0.672 |
| HSD1 · k9d | -0.331, -0.363, -0.319, -0.603 | -0.508, -0.973, -0.693, -0.746 |
| HSD1 · k10a | 0.285, 0.246, 0.200, 0.155 | 0.204, 0.438, 0.440, 0.795 |
| HSD1 · K10a | -0.004, -0.068, -0.051, -0.109 | -0.064, -0.286, -0.115, -0.296 |
| HSD1 · k10d | -0.243, -0.242, -0.205, -0.208 | -0.285, -0.558, -0.495, -0.986 |
| HSD1 · k11a | 0.278, 0.252, 0.202, 0.181 | 0.201, 0.545, 0.432, 0.975 |
| HSD1 · k11d | -0.243, -0.229, -0.210, -0.224 | -0.280, -0.606, -0.476, -0.971 |
| HSD1 · k12d | 0.086, 0.054, 0.094, 0.109 | 0.157, 0.284, 0.188, 0.273 |
| HSD1 · R² | 0.76, 0.83, 0.88, 0.83 | 0.92, 0.76, 0.89, 0.90 |
| HSD2 · k8a | 0.207, 0.131, 0.132, 0.219 | 0.414, 0.696, 0.752, 0.563 |
| HSD2 · k8p | -0.103, -0.231, -0.193, -0.066 | -0.160, -0.162, -0.062, -0.135 |
| HSD2 · k8d | -0.223, -0.149, -0.195, -0.227 | -0.432, -0.414, -0.900, -0.543 |
| HSD2 · k9a | 0.191, 0.151, 0.153, 0.211 | 0.383, 0.706, 0.849, 0.490 |
| HSD2 · k9d | -0.198, -0.137, -0.166, -0.227 | -0.431, -0.480, -0.830, -0.668 |
| HSD2 · k10a | 0.526, 0.456, 0.656, 0.686 | 0.686, 1.129, 1.419, 1.179 |
| HSD2 · K10a | 0.217, 0.272, 0.257, 0.302 | 0.519, 0.785, 0.708, 0.812 |
| HSD2 · k10d | -0.457, -0.415, -0.638, -0.727 | -0.708, -0.947, -1.290, -1.229 |
| HSD2 · k11a | 0.519, 0.435, 0.665, 0.718 | 0.791, 1.106, 1.283, 1.452 |
| HSD2 · k11d | -0.411, -0.356, -0.643, -0.627 | -0.670, -0.945, -1.060, -1.064 |
| HSD2 · k12d | 0.333, 0.270, 0.331, 0.230 | 0.245, 0.190, 0.128, 0.185 |
| HSD2 · R² | 0.79, 0.76, 0.81, 0.73 | 0.89, 0.84, 0.68, 0.77 |

## Supplementary Table S3

The bar indices used in the sensitivity analysis were checked against the supplement. In particular, index 4 precedes both clock-dependent terms.

| Indices | Paper | Simulation |
|---|---|---|
| 1–4 | k8a, k8b, K8b, k8p | k8a, k8b, K8b, k8p |
| 5–8 | k8c, K8c, k8d, k9a | k8c, K8c, k8d, k9a |
| 9–12 | k9d, k10a, K10a, k10b | k9d, k10a, K10a, k10b |
| 13–16 | k10d, k11a, k11d, k12d | k10d, k11a, k11d, k12d |

## Supplementary Table S4

Each row follows the parameter order shown in the first column. Winter, spring, summer and autumn are listed in that order. The spring model is the default. Values are on the numerical scale of the equations.

| Parameter group | Paper | Implementation |
|---|---|---|
| Seasonal adrenal exponent | 1.5, 1, 0.75, 1.2 | 1.5, 1, 0.75, 1.2 |
| kp1, InCRH, Kp1, Vd1, Kd1 | 0.7965, 1, 1.0577, 0.5084, 1.9627 | 0.7965, 1, 1.0577, 0.5084, 1.9627 |
| kfp1, kfp2 | 0.15, 0.06 | 0.15, 0.06 |
| kp2, Kp2, Vd2, Kd2 | 0.6857, 2.3978, 0.5129, 0.3069 | 0.6857, 2.3978, 0.5129, 0.3069 |
| kp3, Kp3, Vd3, Kd3 | 1.0302, 1.1299, 0.3444, 0.4695 | 1.0302, 1.1299, 0.3444, 0.4695 |
| ksynRm, IC50Rm, R0, Rm0 | 2.9, 26.2, 540.7, 25.8 | 2.9, 26.2, 540.7, 25.8 |
| kdgrR, Rf, kre, kon, kT | 0.0572, 0.49, 0.57, 0.00329, 0.63 | 0.0572, 0.49, 0.57, 0.00329, 0.63 |
| kFMR, KFMR, kFGR, KFGR | 1.1011, 0.5, 15, 30 | 1.1011, 0.5, 15, 30 |
| kMR, MRT, KMR, kMRdeg, KMRdeg | 0.34, 1.45, 0.21, 0.7, 1.65 | 0.34, 1.45, 0.21, 0.7, 1.65 |
| kbMR, krMR, kbGR, krGR | 0.00329, 0.001, 0.00329, 0.001 | 0.00329, 0.001, 0.00329, 0.001 |
| konMR, konGR, kTMR, kTGR, kreMR, kreGR | 1, 1, 1, 1, 1, 1 | 1, 1, 1, 1, 1, 1 |
| kGR, GRT, KGR, kGRdeg, KGRdeg | 1.18, 1.81, 0.74, 1.52, 1.05 | 1.18, 1.81, 0.74, 1.52, 1.05 |
| kf, kc, v1b, k1b, k1i, c | 1.2, 0.009, 9, 1, 0.56, 0.01 | 1.2, 0.009, 9, 1, 0.56, 0.01 |
| p, k1d, k2b, q, k2d, k2t | 8, 0.12, 0.3, 2, 0.05, 0.24 | 8, 0.12, 0.3, 2, 0.05, 0.24 |
| k3t, k3d, v4b, k4b, r, k4d | 0.02, 0.12, 3.6, 2.16, 3, 0.75 | 0.02, 0.12, 3.6, 2.16, 3, 0.75 |
| k5b, k5d, k5t, k6t, k6d | 0.24, 0.06, 0.45, 0.06, 0.12 | 0.24, 0.06, 0.45, 0.06, 0.12 |
| k6a, k7a, k7d | 0.09, 0.003, 0.09 | 0.09, 0.003, 0.09 |
| kinmP, kfr, Kfr, kpc, Kpc | 7.3, 1.07, 1, 0.3, 25 | 7.3, 1.07, 1, 0.3, 25 |
| koutmP, kinP, koutP | 2.89, 0.29, 1.06 | 2.89, 0.29, 1.06 |
| kinmRp, kfr2, Kfr2, koutmRp | 0.61, 0.8, 0.5, 0.19 | 0.61, 0.8, 0.5, 0.19 |
| kinRp, kd, koutRp, koutPR | 1.11, 0.14, 0.26, 1.3 | 1.11, 0.14, 0.26, 1.3 |
| k8a, k8b, K8b, k8c, K8c | 0.7132, 0.1942, 1.14, 0.0744, 0.4774 | 0.7132, 0.1942, 1.14, 0.0744, 0.4774 |
| k8p, k8d, k9a, k9d | 1.445, 2.4134, 1.3382, 6.2035 | 1.445, 2.4134, 1.3382, 6.2035 |
| k10a, K10a, k10b, k10d | 8.1253, 0.3392, 0.0337, 1.3789 | 8.1253, 0.3392, 0.0337, 1.3789 |
| k11a, k11d, kcat1, KmF | 13.6271, 0.7775, 16.2, 0.8 | 13.6271, 0.7775, 16.2, 0.8 |
| kcat2, KmE, k12d | 0.01, 0.055, 0.2441 | 0.01, 0.055, 0.2441 |
| kdgrRm, ksynR | 2.9 / 25.8, 540.7 × 0.0572 / 25.8 | 0.11240310, 1.19876124 |

The source uses both µM and nM alongside protein-normalized receptor values. The concentration conversions remain unresolved.

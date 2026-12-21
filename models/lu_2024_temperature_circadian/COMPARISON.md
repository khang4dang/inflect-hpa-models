# Lu2024 · Paper and replication

[Study protocols](../../protocols/lu_2024_temperature_circadian/README.md) · [All comparisons](../../docs/COMPARISONS.md) · [Remaining questions and checks](REMAINING_CHECKS.md)

[Model card](MODEL_CARD.md) · [Antimony](model.ant) · [SBML](model.xml) · [Simulation methods](comparison/NOTES.md)

Lu L, Li Y, Schloss R, Androulakis IP. Mathematical modeling of temperature-induced circadian rhythms. Frontiers in Systems Biology. 2024;4:1256398. [DOI](https://doi.org/10.3389/fsysb.2024.1256398).

## Evidence from the study records

The [author code and data](https://github.com/IPAndroulakis/Temperature-induced-CR/tree/21dc726dc729c5bc15895d388090028aba79e4b6/Codes) were checked against the group records. The MATLAB simulation script and the 72-row selection file match the group copies. All 1,800 entries in the 300-row temperature-sensing workbook agree.

### Population selection and synchrony

The [selection script](https://github.com/IPAndroulakis/Temperature-induced-CR/blob/21dc726dc729c5bc15895d388090028aba79e4b6/Codes/Temp_HSF1_PCG_code.m#L873-L946) varies three temperature-sensing parameters across 300 Sobol candidates. The ranges for Table 1 rows 1, 2 and 5 are 0.05–0.5, 0.4–1 and 5–30. A candidate qualifies when the ensemble Per/Cry mRNA period differs from 24 h by less than 0.02 h and synchrony is at least 0.8. **All 72 selected individuals were recovered.** The largest absolute difference from the 72 archived synchrony values was 0.00000154.

The synchrony ratio divides the temporal variance of the ensemble mean by the average temporal variance of the individual cells. The selection and [Figure 7 calculations](https://github.com/IPAndroulakis/Temperature-induced-CR/blob/21dc726dc729c5bc15895d388090028aba79e4b6/Codes/Temp_HSF1_PCG_code.m#L948-L1058) use different cells and time windows.

| Calculation | Cell rows in the 1,000-cell workbook | Averaging interval |
|---|---|---|
| Selection | 500–1,000 inclusive, 501 cells | One ratio over hours 2,400–2,880 (20 days) |
| Figure 7 and Table 2, nominal | 1–500 | Mean of 50 daily ratios ending after hour 1,200 through hour 2,400 |
| Figure 7 and Table 2, alternating schedule | 1–500 | Mean of 100 daily ratios ending after hour 3,600 through hour 6,000 |
| Figure S3A caption | Cell rows unspecified | 100 days |

The November 2022 notes describe the period and synchrony filters. The January 16, 2023 comparison identifies individuals 1, 9, 10 and 18. Their four nominal values match the selection file to four decimal places. The 5:2 results below use five reversed days followed by two normal days each week.

| Individual | Recorded nominal | Replicated selection | Recorded 5:2 | Replicated 5:2, final 100 days |
|---:|---:|---:|---:|---:|
| 1 | 0.8794 | 0.8794 | 0.3850 | 0.3789 |
| 9 | 0.9669 | 0.9669 | 0.8935 | 0.8831 |
| 10 | 0.9203 | 0.9203 | 0.5321 | 0.5341 |
| 18 | 0.8435 | 0.8435 | 0.2719 | 0.2627 |

Changing the cell rows alone changed synchrony by up to 0.00926 over a common 20-day interval. Extending a 20-day interval to 100 days changed it by up to 0.00366. The January record leaves the exact averaging interval for its four shifted values unspecified.

### Calibration and phase

The [calibration script](https://github.com/IPAndroulakis/Temperature-induced-CR/blob/21dc726dc729c5bc15895d388090028aba79e4b6/Codes/ParamEstim_Temp_HSF1_PCG_code.m) uses 20 PER2 measurements and a fitted cosine sampled at 49 half-hour time points. Six temperature-sensing rates and constants were set manually. Nine parameters were fitted using simulated annealing, constrained simplex and sequential quadratic programming, with limits of 200, 100 and 10 iterations. The archived settings recover the objective. The random starting vector, seed and search history remain unavailable.

| Objective term | Target | Replication at the released parameter values | Weight |
|---|---:|---:|---:|
| Cytoplasmic PER/CRY peak (h) | 18.00 | 16.81 | 1 |
| Active HSF1 amplitude divided by midrange | 0.6000 | 0.4834 | 50 |
| Active HSF1 midrange | 1.0000 | 1.0185 | 50 |

The weighted sum of squared errors was 2.11328. All seven clock periods were 24 h. The three objective terms constrain three local combinations of the nine fitted parameters. The transcript markers in Figure 2 were evaluated separately. Relative to cold onset, Per/Cry mRNA peaked at 2.11 h against 23 h in the experimental comparison, a circular difference of +3.11 h. Bmal1 mRNA peaked at 11.19 h against 12 h, a difference of −0.81 h.

### Remaining figure differences

- **Figures 5–6.** Nine of 594 original marker regions differed from the simulation. A second review confirmed three of these as distinct markers and left six unresolved. Separating overlapping squares exposed one additional mismatch in Figure 5D. The day-specific source coordinates would identify which observations the overlaps represent.
- **Figure 7.** For 6, 5 and 3 reversed days per week, 40, 63 and 68 of 72 original points could be distinguished. All three sets met the coordinate tolerance. The six-day schedule fell four points short of the 44-point coverage criterion.
- **Figure S2.** All 45 visible entrainment points were recovered, with 15 additional simulated points. The original MATLAB trajectory and plotting rules also retained a tested extra point at synchrony 0.873359. The final plotting mask remains unresolved.
- **Figure S3.** The 72-member comparison resolved 28, 30 and 29 colors across the three panels. Restricting the comparison to the first 47 individuals gave 131 readable colors across the panels, all within 0.05. Extra points in panel A leave that subset unconfirmed. Figure 7 and Table 2 use the full 72-member selection.


### Nominal calibration replay

The [calibration observables](comparison/calibration.py) were evaluated in both reaction exports over 6,000 h. The peak was measured from hour 4,800 up to hour 4,825, excluding the endpoint. Active HSF1 was measured from 4,806 through 4,830 h. Local maxima above the midrange were used to calculate each of the seven mean clock periods over the final 1,200 h.

On a 0.01 h output grid the weighted objective was 2.11328. Coarsening to 0.05 h moved the reported peak by 0.01 h. Both grids passed the period criterion, a sum of squared deviations from 24 h no greater than 0.001 h². [All eleven states agreed between formats](comparison/calibration.json) on both grids. This evaluates the archived parameters using CVODE with uniform sampling. The original optimizer evaluated adaptive MATLAB solver output.


The paper panels use original artwork. The simulation panels show results from the replication code. Original artwork retains its source licensing.

## Figure 1

| Paper | Replication |
|---|---|
| ![Original Figure 1](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0831/12341955/7dc45b9c28ab/fsysb-04-1256398-g001.jpg) | Temperature acts through TS1 and TS2, activated HSF1 and heat-shock protein feedback to regulate the peripheral clock. This panel represents the network. |

## Figure 2

All six simulated waveforms and three phase markers met their comparison criteria. PER/CRY peaks 16.8 h after warming. Per/Cry and Bmal1 mRNA peak 2.1 and 11.2 h after cooling. The Per/Cry mRNA peak still differs from the experimental target by 3.11 h.

| Paper | Replication |
|---|---|
| ![Original Figure 2](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0831/12341955/7cb284efa54c/fsysb-04-1256398-g002.jpg) | ![Replication Figure 2](comparison/simulation_fig2.png) |

## Figure 3

Synchrony builds faster than it dissipates under all 36 paired definitions. The released analysis uses 72 h windows, while the text gives 720 h. The threshold behind the reported 30 and 45 days remains open. Phase and period bars show one standard deviation.

| Paper | Replication |
|---|---|
| ![Original Figure 3](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0831/12341955/60a85cd3c19c/fsysb-04-1256398-g003.jpg) | ![Replication Figure 3](comparison/simulation_fig3.png) |

## Figure 4

Seven inputs include disabled HSF1 signaling and constant temperature. For these two conditions normalized waveform errors in B are 0.00183 and 0.00188. Only 29/49 readings could be scored, just below 60% coverage. Across Figures 3 and 4, four of eight waveform groups and four of nine dispersion series met their criteria.

| Paper | Replication |
|---|---|
| ![Original Figure 4](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0831/12341955/f7df2fd4e9cd/fsysb-04-1256398-g004.jpg) | ![Replication Figure 4](comparison/simulation_fig4.png) |

## Figure 5

Four alternating schedules were simulated after 50 nominal days. Gray shows log-scaled counts of cell peaks in half-hour bins. Red marks ensemble peaks. Figures 5 and 6 together yielded 258 agreements among 262 identifiable markers, with insufficient coverage for individual fixed-day series.

| Paper | Replication |
|---|---|
| ![Original Figure 5](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0831/12341955/3974cbaae10a/fsysb-04-1256398-g005.jpg) | ![Replication Figure 5](comparison/simulation_fig5.png) |

## Figure 6

The 1 °C and 5 °C temperature ranges were compared on reversed days of each weekly schedule. Red indicates 5 °C and blue 1 °C. Overlapping published markers limit fixed-day comparisons.

| Paper | Replication |
|---|---|
| ![Original Figure 6](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0831/12341955/f357ebe33904/fsysb-04-1256398-g006.jpg) | ![Replication Figure 6](comparison/simulation_fig6.png) |

## Figure 7

The 72 virtual individuals were simulated under three weekly schedules. Identifiable centers agreed within 0.03. The 3/7 and 5/7 schedules met coverage with 68 and 63 centers, while 6/7 had 40 of the 44 required.

| Paper | Replication |
|---|---|
| ![Original Figure 7](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0831/12341955/21f3e82dc438/fsysb-04-1256398-g007.jpg) | ![Replication Figure 7](comparison/simulation_fig7.png) |

## Figure A1

The plotted temperature inputs use 12 h warm and cool intervals. Two weeks are shown from hour 2,400. Rotation follows absolute simulation time, so a switch can fall within a cycle.

| Paper | Replication |
|---|---|
| ![Original Figure A1](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0831/12341955/8656b33ce4d4/FSYSB_fsysb-2024-1256398_wc_app1.jpg) | ![Replication Figure A1](comparison/simulation_figA1.png) |

## Figure S1

Five mean temperatures from 32 to 40 °C were tested. The active HSF1 comparison passed with 30/35 readable values. Only 9/35 mRNA values were readable.

| Paper | Replication |
|---|---|
| ![Original Figure S1](comparison/original_figS1.png) | ![Replication Figure S1](comparison/simulation_figS1.png) |

## Figure S2

All 105 period and temperature combinations were simulated. The visible phase coordinates agreed at 90/105 locations. The model produced 15 additional points. Direct MATLAB replay confirmed the additional point at 3 °C and 23.4 h.

| Paper | Replication |
|---|---|
| ![Original Figure S2](comparison/original_figS2.png) | ![Replication Figure S2](comparison/simulation_figS2.png) |

## Figure S3

All 72 virtual individuals are displayed with 100-day means. A separate test using the first 47 selected rows matched 131/131 readable colors but only 4/16 Table 2 coefficients. The original S3 cohort and nominal averaging window remain unresolved.

| Paper | Replication |
|---|---|
| ![Original Figure S3](comparison/original_figS3.png) | ![Replication Figure S3](comparison/simulation_figS3.png) |

## Table 1 · Nominal model parameters

The [41 published values](https://doi.org/10.3389/fsysb.2024.1256398) were compared with the [author parameter vector](https://github.com/IPAndroulakis/Temperature-induced-CR/blob/21dc726dc729c5bc15895d388090028aba79e4b6/Codes/Temp_HSF1_PCG_code.m#L4-L26) used in the [reaction model](model.ant). Rows 8–16 retain extra digits in the code. All nine round to the published values. The 1,000-cell population varies 35 parameters by up to 3% around the nominal values. Rows 6, 17, 19, 22, 25 and 32 are fixed across cells.

| Rows | Parameters in table order | Paper | Model |
|---|---|---|---|
| 1–3 | `vact0,ts1` · `vact1,ts1` · `vina,ts1` | 0.13, 0.65, 0.65 | 0.13, 0.65, 0.65 |
| 4–7 | `vb,ts2` · `kb,ts2` · `n` · `vd,ts2` | 8, 20, 3, 0.45 | 8, 20, 3, 0.45 |
| 8–9 | `kT` · `KT` | 27.17, 3.68 | 27.1731, 3.676 |
| 10–12 | `vact,hsf1` · `HSF1tot` · `vina,hsf1` | 0.33, 20.89, 20.65 | 0.3343, 20.8923, 20.6516 |
| 13–14 | `vb,hsp` · `vd,hsp` | 8.72, 2.37 | 8.718, 2.3686 |
| 15–17 | `khsf1` · `Khsf1` · `khsf1,ci` | 39.97, 1.07, 1 | 39.9689, 1.0723, 1 |
| 18–21 | `v1b` · `c` · `k1b` · `k1i` | 9, 0.01, 1, 0.56 | 9, 0.01, 1, 0.56 |
| 22–25 | `p` · `k1d` · `k2b` · `q` | 8, 0.12, 0.3, 2 | 8, 0.12, 0.3, 2 |
| 26–29 | `k2d` · `k2t` · `k3t` · `k3d` | 0.05, 0.24, 0.02, 0.12 | 0.05, 0.24, 0.02, 0.12 |
| 30–33 | `v4b` · `k4b` · `r` · `k4d` | 3.6, 2.16, 3, 0.75 | 3.6, 2.16, 3, 0.75 |
| 34–37 | `k5b` · `k5d` · `k5t` · `k6t` | 0.24, 0.06, 0.45, 0.06 | 0.24, 0.06, 0.45, 0.06 |
| 38–41 | `k6d` · `k6a` · `k7a` · `k7d` | 0.12, 0.09, 0.003, 0.09 | 0.12, 0.09, 0.003, 0.09 |

## Table 2 · Individual temperature sensing and peripheral synchrony

Four ordinary least-squares regressions were fitted to the [simulated synchrony values](comparison/synthetic.json) using [the comparison code](comparison/report.py). Each regression uses all 72 individuals and has 68 residual degrees of freedom. The three predictors are the TS1 response to mean temperature (β₁), the TS1 response to temperature variation (β₂) and the TS2 production constant (β₃). β₀ is the intercept. The schedule gives reversed and normal days in a seven-day cycle.

| Schedule | Term | Paper β | Replication β | Paper p | Replication p |
|---|---|---:|---:|---:|---:|
| Nominal | β₀ | 0.904 | 0.903478 | 0 | 2.84e-58 |
| Nominal | β₁ | -0.806 | -0.805580 | 1e-14 | 2.98e-14 |
| Nominal | β₂ | 0.089 | 0.089650 | 1e-6 | 5.36e-6 |
| Nominal | β₃ | 0.002 | 0.002154 | 1e-4 | 1.94e-4 |
| 6:1 | β₀ | 0.800 | 0.800063 | 0 | 3.22e-33 |
| 6:1 | β₁ | -1.676 | -1.676067 | 1e-13 | 1.73e-13 |
| 6:1 | β₂ | 0.144 | 0.144404 | 1e-4 | 5.03e-4 |
| 6:1 | β₃ | 0.007 | 0.006561 | 1e-7 | 5.92e-7 |
| 5:2 | β₀ | 0.495 | 0.494559 | 1e-8 | 5.44e-8 |
| 5:2 | β₁ | -4.458 | -4.458355 | 1e-16 | 3.12e-16 |
| 5:2 | β₂ | 0.369 | 0.368752 | 1e-4 | 1.12e-4 |
| 5:2 | β₃ | 0.017 | 0.016845 | 1e-8 | 3.52e-8 |
| 3:4 | β₀ | 0.269 | 0.268754 | 1e-5 | 2.76e-5 |
| 3:4 | β₁ | -3.252 | -3.251566 | 1e-16 | 5.33e-16 |
| 3:4 | β₂ | 0.623 | 0.622727 | 1e-14 | 7.09e-14 |
| 3:4 | β₃ | -0.006 | -0.005609 | 1e-3 | 0.00659 |

All 16 coefficients met the larger of 0.002 absolute error and 2% relative error. The largest absolute difference was 0.0006505 for nominal β₂. All 16 significance decisions agree at *p* < 0.05. The paper prints zero for two intercept probabilities. Both fitted values are positive. The TS2 coefficient changes sign under the 3:4 schedule in both analyses.

# Rao2017 · Sex differences and variability in the HPA axis

[Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/rao_2017_hpa_variability/README.md) · [Default Antimony](model.ant) · [Default SBML](model.xml) · [Remaining questions and checks](REMAINING_CHECKS.md)

Rohit T. Rao and Ioannis P. Androulakis. [Modeling the Sex Differences and Interindividual Variability in the Activity of the Hypothalamic-Pituitary-Adrenal Axis](https://doi.org/10.1210/en.2017-00544). *Endocrinology* 158, 4017–4037 (2017).

[Antimony](model.ant) · [SBML Level 3 Version 2](model.xml) · [Module](module.json) · [Interface](interface.json) · [Metadata](metadata.json) · [Provenance](provenance.json)

[Side-by-side figures and tables](COMPARISON.md) · [Population inputs](#population-inputs) · [Paper comparison](#paper-comparison) · [States](#states) · [Reactions](#reactions) · [Rate rules](#rate-rules) · [Verification](#verification) · [Individual trajectories](#individual-trajectories-in-the-later-dosing-study) · [Remaining checks](#remaining-checks)

## Model and protocol

A 14-hour light period entrains the daily rhythms of CRH, ACTH and corticosterone (CORT) in rats. ACTH stimulates adrenal CORT production. The nuclear glucocorticoid receptor complex inhibits CRH and ACTH production and receptor transcription.

**All 17 continuous states are governed by 28 reactions.** Six events control the light schedule and optional challenges. Time is measured in hours. Hormones and receptors retain the numerical scales of the source implementation.

The default is the first male baseline example in the archived simulation driver. It starts at midnight before equilibration. CRH, ACTH, CORT and both receptor complexes start at zero. GR mRNA starts at 25.8 and free receptor at 540.7. Light switches on at 07:00 and off at 21:00 each day.

| Input | Default | Use |
|---|---:|---|
| `Kp1` | 1.796377 | Feedback on CRH production |
| `Kp2` | 2.589283 | Feedback on ACTH production |
| `kp3` | 0.318482 | Adrenal response to ACTH |
| `chronic_factor` | 1 | Multiplier of lowercase `kp1`. Intermediate and high stress use 1.5 and 2 |
| `ACTH_amount` | 0.5 | Additive ACTH increment in model coordinates |
| `stress_amount` | 1 | Normalized acute stress increment with CRH gain 40 and clearance 6.79 per hour |

The full-precision values are in [model.ant](model.ant). The ACTH event increment is set by `ACTH_amount`. The [six example parameter sets](../../docs/rao2017_checks.json) pair each chronic factor with its own feedback and adrenal parameters. Changing the multiplier alone tests the same individual at a different drive.

### Population inputs

**Keep each `Kp1`, `Kp2`, `kp3` triple together.** The first two parameters determine sensitivity to nuclear feedback. The third sets the adrenal response to ACTH. The lowercase `kp1` sets basal CRH synthesis. Chronic stress multiplies `kp1` through `chronic_factor`. The same reaction laws are used for both sexes.

The feedback intervals below were inferred from the ordered Figure 10 coordinates. Parameter notes in both formats record this interpretation. These intervals place no limits on the reaction rates or on values supplied by the user.

| Figure 10 group | CRH drive | Inferred `Kp1` | Inferred `Kp2` | Surface points |
|---|---:|---:|---:|---:|
| Male | 1× | 0.1–20 | 0.1–6 | 15,803 |
| Male | 1.5× | 0.1–9 | 0.1–6 | 3,598 |
| Male | 2× | 0.1–5 | 0.1–6 | 1,029 |
| Female | 1× | 0.1–20 | 0.1–6 | 4,440 |
| Female | 1.5× | 0.1–20 | 0.1–6 | 3,956 |
| Female | 2× | 0.1–20 | 0.1–6 | 8,546 |

The [sampling analysis](#sampling-and-fitted-surfaces) distinguishes plotted coordinates from individuals accepted during calibration. The original sampling interval for `kp3` remains unknown.

### Running the model

From the repository root, the following commands export the two trajectories and run the [six-example verification](../../scripts/check_rao2017.py).

```bash
python scripts/run_model.py rao_2017_hpa_variability --format antimony --duration 4824 --points 19297 --output outputs/rao2017_antimony.csv
python scripts/run_model.py rao_2017_hpa_variability --format sbml --duration 4824 --points 19297 --output outputs/rao2017_sbml.csv
python scripts/check_rao2017.py
```

The archived example runs to hour 6,001. For the Figure 4 comparison, the day beginning at hour 4,800 is used. The first 24 hours include the initial transient.

### Independent challenges

1. Run the untreated rhythm using the chosen parameter triple and chronic factor. All four optional pulse times default to 10⁹ hours.
2. Start a fresh run with the same inputs. For a noon ACTH injection, set `ACTH_time1 = 4812`. For an acute stress test, run a separate simulation with `stress_time1 = 4812`. A second event of either kind can be scheduled with `ACTH_time2` or `stress_time2`.
3. Integrate CORT from the event until four hours later. Subtract the untreated integral over the identical interval. Keep the chronic factor, parameter triple and clock time matched. Repeat independently at each clock time.

### CRH production during acute stress

The 27 February 2017 equations use `1 + u` with `u(0) = 40`. Supplementary Eq. 15 uses `1 + 40 × stressor`. Setting `u = 40 × stressor` gives the same time course in both conventions. From a resting stress signal of zero, the event adds **1** to `stressor`. The factor 40 is applied once in the reaction rate.

| CRH synthesis reaction | Rate |
|---|---|
| `CRH_production` | `B = kp1 × chronic_factor × Kp1 / (Kp1 + DRN)` |
| `CRH_stress_production` | `B × ks × stressor` |

**For total CRH synthesis, add the two reaction rates.** Previously `CRH_production` contained both terms. Both rates experience the same chronic drive and nuclear feedback. After an isolated pulse, the total is `B(t) × [1 + 40 exp(−6.79 t)]` for elapsed time `t` in hours. Synthesis rises to 41 times its ongoing rate at onset. The CRH, ACTH and CORT concentrations remain continuous at that instant.

The same pulse was used for both sexes, all clock times and all three chronic conditions in the replay. The choice of matched control was tested against the plotted responses.

## Paper comparison

The [article](https://doi.org/10.1210/en.2017-00544), Tables 1–2, supplementary Eqs. 1–16 and final submission Table S1 were compared with the 2016–2017 development records, saved figures and subsequent MATLAB example. The default follows the active HPA and light pathways in the archived example.

| Process | Implementation and evidence |
|---|---|
| Light and dark transit, Eqs. 1–6 | Four stages of light and four of its complement are active. The fourth dark stage enters clearance as `1 + 25 dark4²`. The printed term is linear. A downstream fifth dark state and eight peripheral or cytokine states have no effect on the retained balances and are omitted. |
| Light half-saturation, Eq. 6 | `KM = 0.1` follows from the squared half-saturation constant 0.01 on the normalized light scale. |
| Hormones, Eqs. 7–9 | The eight common coefficients are retained at the precision of the saved workspace. CRH clearance increases with the light effect. |
| Receptor regulation, Eqs. 10–13 | `IC50 = 26.2` agrees with [Ramakrishnan et al., Table I](https://pmc.ncbi.nlm.nih.gov/articles/PMC4207287/). The archived model uses full nuclear exit. Printed Eq. 13 includes the recycling fraction in the exit rate. |
| Acute stress, Eqs. 14–15 | The two [CRH production rates](#crh-production-during-acute-stress) sum to the rate in Eq. 15. Stress is cleared by first-order decay in Eq. 14. |
| Rhythm fitting, Eq. 16 | The experimental rhythms were scaled by the male fitted mean of 102. A 24-hour cosine is fitted directly to simulated CORT on the model scale. Table 1 and S1 use the coefficient A, half the fitted peak-to-trough excursion. |

### Receptor recycling and loss

CORT modulates binding without being consumed from the circulating pool. After nuclear translocation, 49% of exiting receptor returns to the free cytoplasmic pool and 51% leaves the modeled pool.

```antimony
GR_CORT_binding: GR => DR; kon*CORT*GR;
GR_nuclear_translocation: DR => DRN; kT*DR;
GR_recycling: DRN => GR; rf*kre*DRN;
GR_unrecycled_loss: DRN =>; (1-rf)*kre*DRN;
```

The two exit reactions sum to `kre × DRN`. The earlier [three-stage](variants/hpa/source_three_stage/model.ant) and [four-stage](variants/hpa/four_stage_index_hypothesis/model.ant) alternatives retain the printed nuclear loss and linear dark term for comparison. In both earlier variants, `CRH_production` still includes the stress term in a single reaction.

<!-- begin generated inventory -->

## Default model inventory

| States | Reaction species | Reactions | Rate rules | Assignment rules | Events |
| --- | --- | --- | --- | --- | --- |
| 17 | 17 | 28 | 0 | 0 | 6 |

Each state is counted once. Rate-rule targets are included in the state count. Assignment rules compute derived quantities, and events apply scheduled changes.

### States

| State ID | Initial value | Updated by |
| --- | --- | --- |
| `CRH` | 0 | Reactions |
| `ACTH` | 0 | Reactions |
| `CORT` | 0 | Reactions |
| `GRmRNA` | 25.8 | Reactions |
| `GR` | 540.7 | Reactions |
| `DR` | 0 | Reactions |
| `DRN` | 0 | Reactions |
| `light1` | 0 | Reactions |
| `light2` | 0 | Reactions |
| `light3` | 0 | Reactions |
| `light4` | 0 | Reactions |
| `dark1` | 0 | Reactions |
| `dark2` | 1 | Reactions |
| `dark3` | 1 | Reactions |
| `dark4` | 1 | Reactions |
| `light_effect` | 1 | Reactions |
| `stressor` | 0 | Reactions |

### Reactions

A dash marks an empty role. Modifiers influence the rate without being consumed. Kinetic laws are listed by reaction ID in [model.ant](model.ant).

| Reaction ID | Reactant | Product | SBML modifiers |
| --- | --- | --- | --- |
| `CRH_production` | — | `CRH` | `DRN` |
| `CRH_stress_production` | — | `CRH` | `stressor`, `DRN` |
| `CRH_clearance` | `CRH` | — | `light_effect` |
| `ACTH_production` | — | `ACTH` | `CRH`, `DRN` |
| `ACTH_clearance` | `ACTH` | — | — |
| `CORT_production` | — | `CORT` | `ACTH` |
| `CORT_clearance` | `CORT` | — | — |
| `GR_transcription` | — | `GRmRNA` | `DRN` |
| `GR_mRNA_degradation` | `GRmRNA` | — | — |
| `GR_translation` | — | `GR` | `GRmRNA` |
| `GR_degradation` | `GR` | — | — |
| `GR_CORT_binding` | `GR` | `DR` | `CORT` |
| `GR_nuclear_translocation` | `DR` | `DRN` | — |
| `GR_recycling` | `DRN` | `GR` | — |
| `GR_unrecycled_loss` | `DRN` | — | — |
| `light_input` | — | `light1` | — |
| `light_transit_12` | `light1` | `light2` | — |
| `light_transit_23` | `light2` | `light3` | — |
| `light_transit_34` | `light3` | `light4` | — |
| `light_exit` | `light4` | — | — |
| `dark_input` | — | `dark1` | — |
| `dark_transit_12` | `dark1` | `dark2` | — |
| `dark_transit_23` | `dark2` | `dark3` | — |
| `dark_transit_34` | `dark3` | `dark4` | — |
| `dark_exit` | `dark4` | — | — |
| `light_effect_production` | — | `light_effect` | `light4` |
| `light_effect_clearance` | `light_effect` | — | `dark4` |
| `stress_clearance` | `stressor` | — | — |

### Rate rules

None. All state derivatives are determined by reaction stoichiometry and kinetic laws.

### Other protocols

<details>

<summary>Show protocol files and inventory differences</summary>

Counts are per file. Protocols with the same state IDs, reaction IDs and rate-rule targets are grouped. Each link opens the corresponding Antimony file for the exact rate laws, inputs and events.

**17 states · 26 reactions · 0 rate rules**

Removed reactions `CRH_stress_production`, `GR_unrecycled_loss`.

[hpa/four_stage_index_hypothesis](variants/hpa/four_stage_index_hypothesis/model.ant)

**15 states · 24 reactions · 0 rate rules**

Removed states `dark4`, `light4`. Removed reactions `CRH_stress_production`, `GR_unrecycled_loss`, `dark_transit_34`, `light_transit_34`.

[hpa/source_three_stage](variants/hpa/source_three_stage/model.ant)

</details>

## Verification

### Current reaction files

**Format checks passed for all 3 pairs.** Antimony was compiled and compared with the paired SBML. The [export report](../../docs/validation_report.json) covers species, reaction participants, modifiers, kinetic laws, initial values, rules and events. No errors or warnings were recorded in these checks.

**All 196 derivative comparisons passed.** The default was checked against [independent balances](../../scripts/check_rao2017.py). Both earlier formulations were checked against their [original rate rules](https://github.com/khang4dang/inflect-mechanistic-models/tree/dc571b4bda1428f08ae628699222a7a0134e0bdf/models/rao_2017_hpa_variability). The initial state and three seeded states were tested. The [balance report](../../docs/process_comparison.json) scales each absolute difference by one plus the absolute reference value.

| Scope | Comparisons | Largest scaled difference | Tolerance |
| --- | --- | --- | --- |
| Default model | 68 | 4.974e-16 | 1e-11 |
| Default and 2 additional exports | 196 | 9.974e-16 | 1e-11 |

**Trajectory comparisons passed.** All states were sampled every 15 minutes in CVODE. The [trajectory report](../../docs/smoke_report.json) records the largest scaled differences between formats (tolerance 1e-7) and against the independent LSODA trajectories (tolerance 1e-6).

| Protocol | States | Hours | Samples | Between formats | Against reference |
| --- | --- | --- | --- | --- | --- |
| Default model | 17 | 24 | 97 | 0 | 2.435e-08 |

### Extended protocol checks

The [extended comparison](../../docs/protocol_checks.json) used the same sampling interval and tolerances. Each scenario includes all dynamic states.

| Exports | Scenarios | Duration (h) | Between formats | Against reference |
| --- | --- | --- | --- | --- |
| 3 | 6 | 48 | 0 | 2.436e-08 |

### Long-run and challenge checks

The first archived example for each sex and chronic condition was run in both formats. For each example, an untreated run and two independent noon challenges were simulated through hour 4,824. All 36 CVODE runs agreed with [independent LSODA calculations](../../scripts/check_rao2017.py) within the 1e-6 tolerance. [Inputs and per-run errors](../../docs/rao2017_checks.json)

| Comparison | Error measure | Maximum difference |
| --- | --- | --- |
| Untreated trajectory | Scaled | 3.147e-08 |
| Fitted CORT features | Absolute | 8.826e-08 |
| Pre-pulse agreement with control | Scaled | 0 |
| Post-pulse trajectory | Scaled | 2.7e-08 |
| Four-hour CORT ΔAUC | Absolute | 1.037e-08 |

Each row is one example. A fixed 24-hour cosine was fitted to 96 quarter-hour CORT samples starting at hour 4,800. The table shows the reference values. The Table 1 column tests the three rhythm criteria. The last two columns give the four-hour CORT response to each pulse.

| Sex | CRH factor | Mean | A | Peak (h) | Table 1 | ACTH ΔAUC | Stress ΔAUC |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Male | 1× | 1.12894 | 1.16152 | 21.10994 | Yes | 0.91564 | 1.44409 |
| Male | 1.5× | 1.03252 | 1.08658 | 21.35751 | Yes | 1.00355 | 1.90192 |
| Male | 2× | 0.94305 | 0.97208 | 21.41460 | Yes | 1.16372 | 2.16465 |
| Female | 1× | 2.54811 | 2.48673 | 21.60647 | No | 1.50198 | 1.48674 |
| Female | 1.5× | 2.36203 | 2.43763 | 20.56038 | Yes | 1.54075 | 2.02538 |
| Female | 2× | 2.51172 | 2.10231 | 20.72579 | Yes | 2.79534 | 3.32380 |

<!-- end generated inventory -->

The archived female baseline example has a fitted mean of 2.54811 and a peak at 21.60647 h. These exceed the Table 1 upper limits of 2.54 and 21.6 h. Both formats reproduce that behavior. The other five examples meet all three rhythm criteria.

### Individual trajectories in the later dosing study

**Both reaction formats gave identical CORT values at all 24,000 comparisons.** The April 2019 figures for the [Scherholz, Rao and Androulakis dosing study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7054177/) provided 50 untreated simulated individuals per sex. Each parameter triple was run from the exported midnight state. The plots start three days before hour 2,400, so 240 samples per individual were compared from hour 2,328 through 2,351.9 at six-minute intervals. The leading reference curve in each panel was excluded.

| Group | Individuals | CORT samples | RMSE against archived curves | Maximum absolute error |
|---|---:|---:|---:|---:|
| Male | 50 | 12,000 | 0.00000960 | 0.0000367 |
| Female | 50 | 12,000 | 0.0000401 | 0.000146 |

Errors are in model units. The original parameter and curve order was used without fitting, interpolation or rescaling. Minimizing the total squared error over all possible pairings recovered the same order in each sex. Using the 2017 comparison day at hour 4,800 instead raised the female RMSE to 0.000211 on the same grid. Each study therefore retains its own comparison window.

All six parameter arrays in the later workspace match the archived example workspace. Their rows can include repeats. For example, the female baseline array has 8,838 rows and 4,066 distinct triples, while Figure 10 contains 4,440 distinct vertices. The later comparison tests individual dynamics and leaves the membership of the 2017 baseline population open.

[Individual verification script](../../scripts/check_rao2017_individuals.py) · [Results by format](../../docs/rao2017_individuals.json)

### Effect of separating the two CRH reactions

The current SBML was compared with the [previous single-rate version](https://github.com/khang4dang/inflect-mechanistic-models/blob/071d42858e22e4e27e6dab422be52e10b27bdb15/models/rao_2017_hpa_variability/model.xml) in 24 runs. Each of the six examples was run for 48 hours under four protocols. These included a control, ACTH at hour 36, acute stress at hour 36 and two stress pulses 7.5 minutes apart starting at hour 36. The paired pulses tested event handling. Across 1,537 samples per run, the maximum scaled difference was 9.16 × 10⁻¹³ for the 17 states and 2.63 × 10⁻¹² for total CRH production. The new rates were summed for this comparison.

### Population check of the reaction model

For each of the 37,372 Figure 10 points, both formats were restarted from the seven HPA states saved at hour 4,776. A repeating light profile was used at the matching clock time. Each case was advanced for 48 hours in RoadRunner. The final day was compared with the independent RK4 replay at 97 quarter-hour points, including both midnights. CORT and the seven hourly HPA states agreed exactly between formats.

| Comparison | Maximum scaled difference | Tolerance |
|---|---:|---:|
| CORT profile over hours 4,800–4,824 | 4.23 × 10⁻⁸ | 10⁻⁶ |
| Seven HPA states at hour 4,824 | 1.86 × 10⁻⁸ | 10⁻⁶ |

The [replay script](../../scripts/check_rao2017_population.py) also checks the hourly states against RK4. The [results by sex and chronic condition](../../docs/rao2017_population.json) include the Figure 7 comparison. The original parameter arrays and saved states are required to repeat this population check. The six full-length examples above can be rerun using the files in this repository.

### Sampling and fitted surfaces

**The 15,803 male baseline points separate into four ordered groups** of 2,523, 3,348, 6,708 and 3,224 points. Within each group, a polynomial in `Kp1` and `Kp2` predicted the plotted `kp3` to within 10⁻¹⁰ on alternating held-out rows. The lowest degrees were 2, 4, 4 and 3. Degree 3 sufficed for each female Figure 10 group. These fits describe the surfaces. Adrenal synthesis in each simulation remains `kp3 × ACTH`.

Across the six Figure 10 surfaces and the two stressed female Figure 12 groups, 39,738 coordinates were consistent with **11 separately scrambled Sobol sequences**. A common step of 101 corresponds to [MATLAB `Leap = 100`](https://www.mathworks.com/help/stats/sobolset.html). A skip of 1,000 is compatible with the observed ordering. Other offsets also fit.

The groups and candidate intervals were identified from the full plots. As an internal check, every third row was used to estimate the relationship between the first two coordinates. The first 30 binary digits of scaled `Kp2` were recovered for all 26,490 remaining rows. Both the printed Table 1 intervals and simply swapping their upper limits failed this check.

The reconstructed sequence spans of the four male baseline groups are approximately 200,000, 200,000, 400,000 and 200,000 positions. They exclude a single 50,000-point run under this design. Only stage one has a documented count of 50,000 draws. Neither the number of stage-two proposals nor the number accepted can be read from a plot.

[Sampling verification script](../../scripts/check_rao2017_sampling.py) · [Results for all 11 groups](../../docs/rao2017_sampling.json)

### Female populations under chronic stress

**Use the Figure 10 points for surface geometry and the Figure 12 points for the stressed female CORT distributions.** At each chronic drive a polynomial was fitted to `kp3` using only the Figure 12 values of `Kp1` and `Kp2`. It predicted all 12,502 Figure 10 values of `kp3` with maximum absolute error below 2 × 10⁻¹⁴. No pair of predictor coordinates was shared between the two figures at the same drive. The fit describes how the surface was represented. It adds no reaction to the HPA model.

The following errors compare equally weighted daily cosine fits with the digitized female CORT curves in Supplementary Figures S1 and S2. Each entry is a root mean square error (RMSE) in model units. The sample standard deviation at each clock time was compared with the plotted band half-width.

| Panel and CRH drive | Source | Points | Mean curve RMSE | Band half-width RMSE |
|---|---|---:|---:|---:|
| S1, 1.5× | Figure 10 | 3,956 | 0.04302 | 0.10894 |
| S1, 1.5× | Figure 12 | 836 | **0.00400** | **0.00123** |
| S2, 2× | Figure 10 | 8,546 | 0.06852 | 0.09717 |
| S2, 2× | Figure 12 | 1,530 | **0.00388** | **0.00115** |

All **2,366 Figure 12 cases** were run in both formats from hour 4,776 with and without a noon pulse on the second day. The two formats gave identical CORT profiles, hourly core states, fitted rhythm features and four-hour CORT responses. Against the independent RK4 replay, the maximum scaled CORT error was 4.15 × 10⁻⁸ and the maximum absolute four-hour response error was 9.43 × 10⁻⁸. The simulated noon means were 2.604 and 3.154, compared with 2.585 and 3.132 in Figure 11.

[Surface check](../../scripts/check_rao2017_surfaces.py) · [Prediction errors and control](../../docs/rao2017_surfaces.json) · [Population check](../../scripts/check_rao2017_cohorts.py) · [Results for both formats](../../docs/rao2017_cohorts.json)

The script headers specify the external inputs needed to repeat these checks. The coordinate arrays, reference trajectories and digitized figure data are stored separately.

### Archived numerical checks

The [population comparison](../../docs/PAPER_REVIEW.md#rao2017) used a separate numerical replay of the saved figure coordinates. The six examples above test the portable files. The following results describe the larger population analysis.

- **Figures 5 and 7.** Across 15,803 male and 4,440 female baseline points, the largest absolute difference between replayed daily mean CORT and the stored Figure 7 CORT area divided by 24 was below 0.00074. The ACTH-labeled Figure 7 arrays duplicate CRH in the saved graphics. Figure 5 was used for ACTH.
- **Initial conditions.** Two different starting states agreed within 10⁻⁶ scaled error by hour 6,000 for 37,360 of 37,372 Figure 10 points. The remaining 12 intermediate-stress female cases met the same threshold by hour 9,600.
- **Recycling.** With 1,000 sampled baseline points per sex, 952 male and 809 female rhythms met the Table 1 criteria. Applying the printed recycling fraction to total nuclear loss, with the other inputs held fixed, gave zero matches in both samples.
- **Female feedback range.** The early CRH feedback curves independently give `Kp1 > 6` for 129 of 314 examples, with a maximum of 18.46. The high values in Figure 5b are consistent with the CRH feedback parameter.
- **Figure 9.** Adding 0.5 directly to ACTH gave an RMSE of 0.05593 over the 12 response means. Adding 0.4 gave 0.23698. Four-hour CORT areas were compared without rescaling.
- **Figures 11–13 and S3.** Across 36 means, a common stress jump of 1 gave a root mean square error of 0.0327 in four-hour CORT area, compared with 0.8990 for a jump of 0.1. With the Figure 12 coordinates, 15,378 of 15,433 noon response categories agreed. The matched chronic control gave the smallest error among the tested references. Across 24 stressed responses in Figure 11, switching from Figure 10 to Figure 12 coordinates reduced the RMSE of the means from 0.02671 to 0.01231 and of the bar half-widths from 0.03719 to 0.00469.

### Population and response discrepancies

**Baseline rhythms.** Every subset of the replayed Figure 10 individuals can be represented by nonnegative weights summing to one. The female Figure 4 CORT mean and standard deviation curves and the Table S1 statistics could not be recovered together by any such weighting. This held for five fitting grids, two integration step sizes and rounding of Table S1. The male CORT-only test was inconclusive. For Figure 6, no common weighting within either sex recovered the mean and standard deviation curves for all three hormones together.

**Surface area.** For both sexes, Figure 10 area declined from baseline through intermediate to high stress for every maximum edge cutoff from 0.5 through 1.0 tested on the original coordinates. Delaunay triangles were formed in the `Kp1`–`Kp2` plane and filtered by their longest three-dimensional edge. Dividing the axes by the Table 1 widths after filtering preserved the decline. Each printed area is smaller than the projected area of the saved mesh in the original units. For example, the baseline male projection is 2.21977 and the caption gives 0.3736. A three-dimensional surface covering that same footprint must have at least its projected area.

**ACTH and acute stress.** Responses below are four-hour CORT area differences from matched controls at noon for baseline males. The ACTH target was digitized from Figure 9. Figure 13 repeats the baseline stress values in Figure 11.

| Source | ACTH ΔAUC | Acute stress ΔAUC |
|---|---:|---:|
| Published responses | ≈0.8340 | 1.2730 |
| All 15,803 Figure 10 points | 0.9010 | 1.3702 |
| 15,109 passing Table 1 | 0.8915 | 1.3563 |
| 4,000 Figure 12 points | 0.9044 | 1.3742 |

The six clock times were tested separately for each challenge. Under this protocol, no common nonnegative weighting of the Figure 10 points within either sex matched all 12 response means. The dose and response scale were kept fixed.

### Remaining checks

The [detailed review](REMAINING_CHECKS.md) explains how each discrepancy affects the paper’s main conclusions and which evidence would resolve it.

| Check | Why it remains open and what would resolve it |
|---|---|
| Stage-two sampling | The plotted coordinates support the inferred feedback ranges and multiple runs. The sampler and parameter triples before surface fitting would establish `kp3` bounds, counts before and after screening, and reuse across chronic conditions. |
| Figures 4 and 6 and Table S1 | Changing membership or weights alone did not resolve the joint comparisons. The original individual parameter IDs, fitted hormone curves, fitting window and normalization would identify how the population summaries were calculated. |
| Figure 10 | The decline with stress was reproduced. The final input points, axis transformation, retained triangles and area formula are needed to reproduce the six caption values. |
| Figures 9, 11 and 13 | The original challenge scripts and individual response arrays would establish the ACTH unit conversion, pulse timing, control selection and four-hour integration grid used for plotting. |

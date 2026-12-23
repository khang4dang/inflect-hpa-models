# Lu2024 — Mathematical modeling of temperature-induced circadian rhythms

[Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/lu_2024_temperature_circadian/README.md) · [Default Antimony](model.ant) · [Default SBML](model.xml) · [Remaining questions and checks](REMAINING_CHECKS.md)

The single-cell model links temperature sensing to the heat-shock response and circadian clock.

Lu L, Li Y, Schloss R, Androulakis IP. Mathematical modeling of temperature-induced circadian rhythms. Frontiers in Systems Biology. 2024;4:1256398. [DOI](https://doi.org/10.3389/fsysb.2024.1256398).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

[Paper comparison](#paper-comparison) · [States](#states) · [Reactions](#reactions) · [Rate rules](#rate-rules) · [Verification](#verification) · [Remaining checks](#remaining-checks)

## Model and protocol

The eleven states comprise seven molecular clock variables, active HSF1, inducible HSP, and two temperature signals. All states start at one. A recurring event switches temperature between 38.5 and 35.5 °C every 12 hours.

Time is measured in hours, temperature in degrees Celsius, and cell states use the source model’s numerical scales.

## Group records and replication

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

## Paper comparison

The nominal cell follows [Eqs. 1–12 and Table 1](https://doi.org/10.3389/fsysb.2024.1256398). Extra digits for the nine fitted constants are taken from the [author implementation](https://github.com/IPAndroulakis/Temperature-induced-CR/blob/21dc726dc729c5bc15895d388090028aba79e4b6/Codes/Temp_HSF1_PCG_code.m#L1103-L1149). All eleven states start at one. The first warm interval is followed by a cool interval of equal length. The temperature signals are intermediate states. No HPA hormone is produced by this module.

The extended comparison covered 4,800 hours of settling and another 72 hours. In the source plot, transcript peak time is aligned by subtracting 4,812 hours before taking the remainder modulo 24. This introduces a 12-hour offset relative to the protein phase.

Eqs. 13–17 describe population analyses. The author archive contains a 1,000-cell workbook and a 72-member selection. The Figure S3 caption specifies 100 days. The [selection and plotting code](https://github.com/IPAndroulakis/Temperature-induced-CR/blob/21dc726dc729c5bc15895d388090028aba79e4b6/Codes/Temp_HSF1_PCG_code.m#L891-L1054) uses rows 500–1,000 over 20 days for selection and rows 1–500 over 50 days for the Figure 7 nominal estimate. The averaging interval matters when comparing synchrony.

[Source checks and numerical results](../../docs/PAPER_REVIEW.md#lu2024)

## Reactions and signals

The mathematical temperature signals `TS1` and `TS2` retain rate rules. HSF1 activation and deactivation, inducible HSP synthesis and degradation, and clock protein transport are named reactions. In particular, `actHSF1_activation` depends on `TS2`, and `mPerCry_transcription` depends on active HSF1 and inducible HSP.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets.

- Clock transcript/protein states
- Active HSF1, inducible HSP and temperature-sensing coordinates

<!-- begin generated inventory -->

## Default model inventory

| States | Reaction species | Reactions | Rate rules | Assignment rules | Events |
| --- | --- | --- | --- | --- | --- |
| 11 | 9 | 21 | 2 | 0 | 1 |

Each state is counted once. Rate-rule targets are included in the state count. Assignment rules compute derived quantities, and events apply scheduled changes.

### States

| State ID | Initial value | Updated by |
| --- | --- | --- |
| `mPerCry` | 1 | Reactions |
| `PerCry` | 1 | Reactions |
| `nucPerCry` | 1 | Reactions |
| `mBmal1` | 1 | Reactions |
| `Bmal1` | 1 | Reactions |
| `nucBmal1` | 1 | Reactions |
| `ClockBmal1` | 1 | Reactions |
| `actHSF1` | 1 | Reactions |
| `indHSP` | 1 | Reactions |
| `TS1` | 1 | Rate rule |
| `TS2` | 1 | Rate rule |

### Reactions

A dash marks an empty role. Modifiers influence the rate without being consumed. Kinetic laws are listed by reaction ID in [model.ant](model.ant).

| Reaction ID | Reactant | Product | SBML modifiers |
| --- | --- | --- | --- |
| `mPerCry_transcription` | — | `mPerCry` | `ClockBmal1`, `nucPerCry`, `actHSF1`, `indHSP` |
| `mPerCry_decay` | `mPerCry` | — | — |
| `mBmal1_transcription` | — | `mBmal1` | `nucPerCry` |
| `mBmal1_decay` | `mBmal1` | — | — |
| `PerCry_translation` | — | `PerCry` | `mPerCry` |
| `PerCry_nuclear_import` | `PerCry` | `nucPerCry` | — |
| `PerCry_nuclear_export` | `nucPerCry` | `PerCry` | — |
| `Bmal1_translation` | — | `Bmal1` | `mBmal1` |
| `Bmal1_nuclear_import` | `Bmal1` | `nucBmal1` | — |
| `Bmal1_nuclear_export` | `nucBmal1` | `Bmal1` | — |
| `ClockBmal1_formation` | `nucBmal1` | `ClockBmal1` | — |
| `ClockBmal1_dissociation` | `ClockBmal1` | `nucBmal1` | — |
| `PerCry_degradation` | `PerCry` | — | — |
| `nucPerCry_degradation` | `nucPerCry` | — | — |
| `Bmal1_degradation` | `Bmal1` | — | — |
| `nucBmal1_degradation` | `nucBmal1` | — | — |
| `ClockBmal1_degradation` | `ClockBmal1` | — | — |
| `actHSF1_activation` | — | `actHSF1` | `TS2`, `indHSP` |
| `actHSF1_deactivation` | `actHSF1` | — | — |
| `indHSP_synthesis` | — | `indHSP` | `actHSF1` |
| `indHSP_degradation` | `indHSP` | — | — |

### Rate rules

| State ID | Derivative per hour |
| --- | --- |
| `TS1` | `0.13*37+0.65*(T-37)-0.65*TS1` |
| `TS2` | `8*(TS1/20)^3/(1+(TS1/20)^3)-0.45*TS2` |

## Verification

### Current reaction files

**Format checks passed for the default pair.** Antimony was compiled and compared with the paired SBML. The [export report](../../docs/validation_report.json) covers species, reaction participants, modifiers, kinetic laws, initial values, rules and events. No errors or warnings were recorded in these checks.

**All 44 derivative comparisons passed.** Reaction balances were compared with the [original rate rules](https://github.com/khang4dang/inflect-mechanistic-models/tree/dc571b4bda1428f08ae628699222a7a0134e0bdf/models/lu_2024_temperature_circadian) at the initial state and three seeded test states. The [balance report](../../docs/process_comparison.json) uses the absolute difference divided by one plus the absolute reference value.

| Scope | Comparisons | Largest scaled difference | Tolerance |
| --- | --- | --- | --- |
| Default model | 44 | 4.762e-17 | 1e-11 |

**Trajectory comparisons passed.** All states were sampled every 15 minutes in CVODE. The [trajectory report](../../docs/smoke_report.json) records the largest scaled differences between formats (tolerance 1e-7) and against the original rate-rule trajectories (tolerance 1e-6).

| Protocol | States | Hours | Samples | Between formats | Against original |
| --- | --- | --- | --- | --- | --- |
| Default model | 11 | 24 | 97 | 0 | 1.708e-14 |

### Extended protocol checks

The [extended comparison](../../docs/protocol_checks.json) used the same sampling interval and tolerances. Each scenario includes all dynamic states.

| Exports | Scenarios | Duration (h) | Between formats | Against original |
| --- | --- | --- | --- | --- |
| 1 | 1 | 4,872 | 0 | 4.711e-11 |

<!-- end generated inventory -->

### Archived numerical checks

Six nominal export tests passed. A 4,800-hour settling run followed by a 72-hour CVODE/DOP853 comparison had maximum scaled error 3.16188e-7. The checks included the 12-hour temperature events.

### Nominal calibration replay

The [calibration observables](comparison/calibration.py) were evaluated in both reaction exports over 6,000 h. The peak was measured from hour 4,800 up to hour 4,825, excluding the endpoint. Active HSF1 was measured from 4,806 through 4,830 h. Local maxima above the midrange were used to calculate each of the seven mean clock periods over the final 1,200 h.

On a 0.01 h output grid the weighted objective was 2.11328. Coarsening to 0.05 h moved the reported peak by 0.01 h. Both grids passed the period criterion, a sum of squared deviations from 24 h no greater than 0.001 h². [All eleven states agreed between formats](comparison/calibration.json) on both grids. This evaluates the archived parameters using CVODE with uniform sampling. The original optimizer evaluated adaptive MATLAB solver output.

### Remaining checks

The [detailed review](REMAINING_CHECKS.md) explains how each discrepancy affects the paper’s main conclusions and which evidence would resolve it.

| Check | What remains and why |
|---|---|
| Calibration | The calibration settings and objective were recovered. The initial random draw, seed and optimization history are needed for an exact search replay. The fitted Per/Cry mRNA peak differs from the experimental marker by 3.11 h. |
| Figures 3–4 | The analysis script and paper describe different synchrony windows. The threshold used for the 30-day and 45-day transitions and the dispersion calculation are still unclear. |
| Figures 5–6 | Overlapping plot symbols prevent a day-by-day assignment. The original numerical coordinates would resolve marker identity and permit a complete comparison. |
| Figure 7 | The three schedules and 72 virtual individuals were recovered. Under six reversed days per week, only 40 of 72 points could be located independently, four below the prespecified threshold. |
| Figures S2–S3 | Fifteen additional entrainment points appear in the simulations. The plotting mask for S2 and the selected rows and time window for S3 remain open. The full 72-member regression is supported by all 16 Table 2 coefficients. |

Study-specific assumptions and original source records are listed in [metadata.json](metadata.json).

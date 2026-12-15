# Lu2024 — Mathematical modeling of temperature-induced circadian rhythms

The single-cell model links temperature sensing to the heat-shock response and circadian clock.

Lu L, Li Y, Schloss R, Androulakis IP. Mathematical modeling of temperature-induced circadian rhythms. Frontiers in Systems Biology. 2024;4:1256398. [DOI](https://doi.org/10.3389/fsysb.2024.1256398).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

[Paper comparison](#paper-comparison) · [States](#states) · [Reactions](#reactions) · [Rate rules](#rate-rules) · [Verification](#verification) · [Remaining checks](#remaining-checks)

## Model and protocol

The eleven states comprise seven molecular clock variables, active HSF1, inducible HSP, and two temperature signals. All states start at one. A recurring event switches temperature between 38.5 and 35.5 °C every 12 hours.

Time is measured in hours, temperature in degrees Celsius, and cell states use the source model’s numerical scales.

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

**All 44 derivative comparisons passed.** Reaction balances were compared with the [original rate rules](https://github.com/khang4dang/inflect-hpa-models/tree/dc571b4bda1428f08ae628699222a7a0134e0bdf/models/lu_2024_temperature_circadian) at the initial state and three seeded test states. The [balance report](../../docs/process_comparison.json) uses the absolute difference divided by one plus the absolute reference value.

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

### Remaining checks

| Check | Why it remains open and what would resolve it |
|---|---|
| Population simulations | The archived cell workbook and selection are available. The membership, averaging windows and temperature histories used for the final panels need to be reconciled with the captions before the population summaries can be compared. |
| Calibration and peak timing | The three calibration observations constrain three local combinations of nine parameters. The original optimization settings and additional phase observations are needed to resolve the remaining differences in transcript peak timing. |
| Figures 5 and 6 | Nine discrepancies remained in the original comparison of 594 isolated plot components. Overlapping markers obscure the day associated with several observations. The numerical series are needed for a day-by-day comparison. |
| Figure 7, six days out of seven | Only 40 of 72 plotted points could be distinguished independently under this schedule, below the required 44. The original coordinates are needed to resolve overlapping points. |

Study-specific assumptions and original source records are listed in [metadata.json](metadata.json).

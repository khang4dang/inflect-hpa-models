# Rao2017 — Modeling the sex differences and interindividual variability in the activity of the hypothalamic-pituitary-adrenal axis

Three-stage and four-stage light-transit formulations connect the daily light cycle to HPA activity.

Rao RT, Androulakis IP. Modeling the Sex Differences and Interindividual Variability in the Activity of the Hypothalamic-Pituitary-Adrenal Axis. Endocrinology. 2017;158(11):4017–4037. [DOI](https://doi.org/10.1210/en.2017-00544).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

[Paper comparison](#paper-comparison) · [States](#states) · [Reactions](#reactions) · [Rate rules](#rate-rules) · [Verification](#verification) · [Remaining checks](#remaining-checks)

## Model and protocol

The default 15-state model starts from the recorded equilibrated state. Daily light events switch on at hour 7 and off at hour 21. ACTH and stress pulse events have default trigger times of `1e9` hours and magnitudes of 0.5 and 1, respectively. The four-stage variant has 17 states. The parameter candidates are `KM = 0.1` and `IC50 = 26.2`.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

## Paper comparison

[Methods, pp. 4019–4022](https://doi.org/10.1210/en.2017-00544), Tables 1–2 and supplementary Eqs. 1–15 were checked. In this rodent model, light increases CRH clearance. Darkness is taken as the complement of light. Eqs. 3 and 5 leave the number of delay stages open. Both the three-stage and [four-stage](variants/hpa/four_stage_index_hypothesis/model.ant) implementations were tested for 48 hours.

The selected values (`Kp1 = 1.5`, `Kp2 = 5`, `kp3 = 0.375`) fall within Table 1. The receptor baselines 540.7 and 25.8 enter the synthesis and turnover terms. The exported initial state comes from equilibration.

**ACTH pulses are controlled by `ACTH_amount`.** Its default of 0.5 agrees with Table 2. The separate parameter `kimp` records the table value and is unused by the events. The timing tests activated ACTH at hours 6 and 30 and stress at 12 and 36. The unit stress pulse, hormone scale, `KM` and `IC50` need source confirmation. The supplementary methods were available. The separate Supplemental Table 1 with simulated rhythm summaries was unavailable.

[Source checks and numerical results](../../docs/PAPER_REVIEW.md#rao2017)

## Reactions and signals

ACTH stimulates corticosterone production. The two Antimony reactions below describe production and saturable clearance independently.

```antimony
CORT_production: => CORT; kp3*ACTH;
CORT_clearance: CORT =>; Vd3*CORT/(Kd3+CORT);
```

Corticosterone also modulates `GR_CORT_binding`, which converts free receptor to bound receptor. Nuclear translocation and recycling are separate reactions. Rate rules describe the light and dark delay chains, the light effect, and stress decay.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets. The [variants](variants/) directory contains additional protocols.

- CRH, ACTH and rodent corticosterone
- Receptor transcript, free and bound receptor, nuclear bound receptor

<!-- begin generated inventory -->

## Default model inventory

| States | Reaction species | Reactions | Rate rules | Assignment rules | Events |
| --- | --- | --- | --- | --- | --- |
| 15 | 7 | 13 | 8 | 0 | 6 |

Each state is counted once. Rate-rule targets are included in the state count. Assignment rules compute derived quantities, and events apply scheduled changes.

### States

| State ID | Initial value | Updated by |
| --- | --- | --- |
| `CRH` | 1.89619226942273 | Reactions |
| `ACTH` | 1.07540562798892 | Reactions |
| `CORT` | 0.737253104657078 | Reactions |
| `GRmRNA` | 22.8451520828684 | Reactions |
| `GR` | 483.415119950348 | Reactions |
| `DR` | 2.31892127319748 | Reactions |
| `DRN` | 5.20372615007606 | Reactions |
| `light1` | 0.0632916070759623 | Rate rule |
| `light2` | 0.237974365421776 | Rate rule |
| `light3` | 0.479020330016665 | Rate rule |
| `dark1` | 0.936708392924038 | Rate rule |
| `dark2` | 0.762025634578224 | Rate rule |
| `dark3` | 0.520979669983335 | Rate rule |
| `light_effect` | 0.0770829953399723 | Rate rule |
| `stressor` | 0 | Rate rule |

### Reactions

A dash marks an empty role. Modifiers influence the rate without being consumed. Kinetic laws are listed by reaction ID in [model.ant](model.ant).

| Reaction ID | Reactant | Product | SBML modifiers |
| --- | --- | --- | --- |
| `CRH_production` | — | `CRH` | `DRN` |
| `CRH_clearance` | `CRH` | — | — |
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

### Rate rules

| State ID | Derivative per hour |
| --- | --- |
| `light1` | `kt*(light_signal-light1)` |
| `dark1` | `kt*(1-light_signal-dark1)` |
| `light2` | `kt*(light1-light2)` |
| `dark2` | `kt*(dark1-dark2)` |
| `light3` | `kt*(light2-light3)` |
| `dark3` | `kt*(dark2-dark3)` |
| `light_effect` | `kus*light3^hill/(KM^hill+light3^hill)-kdeg_effect*light_effect*(1+keff*dark3)` |
| `stressor` | `-kstress_out*stressor` |

### Other protocols

<details>

<summary>Show protocol files and inventory differences</summary>

Counts are per file. Protocols with the same state IDs, reaction IDs and rate-rule targets are grouped. Each link opens the corresponding Antimony file for the exact rate laws, inputs and events.

**17 states · 13 reactions · 10 rate rules**

Added states `dark4`, `light4`. Added rule targets `dark4`, `light4`.

[hpa/four_stage_index_hypothesis](variants/hpa/four_stage_index_hypothesis/model.ant)

</details>

## Verification

### Current reaction files

**Format checks passed for all 2 pairs.** Antimony was compiled and compared with the paired SBML. The [export report](../../docs/validation_report.json) covers species, reaction participants, modifiers, kinetic laws, initial values, rules and events. No errors or warnings were recorded in these checks.

**All 128 derivative comparisons passed.** Reaction balances were compared with the [original rate rules](https://github.com/khang4dang/inflect-hpa-models/tree/dc571b4bda1428f08ae628699222a7a0134e0bdf/models/rao_2017_hpa_variability) at the initial state and three seeded test states. The [balance report](../../docs/process_comparison.json) uses the absolute difference divided by one plus the absolute reference value.

| Scope | Comparisons | Largest scaled difference | Tolerance |
| --- | --- | --- | --- |
| Default model | 60 | 8.747e-16 | 1e-11 |
| Default and 1 additional export | 128 | 9.974e-16 | 1e-11 |

**Trajectory comparisons passed.** All states were sampled every 15 minutes in CVODE. The [trajectory report](../../docs/smoke_report.json) records the largest scaled differences between formats (tolerance 1e-7) and against the original rate-rule trajectories (tolerance 1e-6).

| Protocol | States | Hours | Samples | Between formats | Against original |
| --- | --- | --- | --- | --- | --- |
| Default model | 15 | 24 | 97 | 0 | 4.396e-12 |

### Extended protocol checks

The [extended comparison](../../docs/protocol_checks.json) used the same sampling interval and tolerances. Each scenario includes all dynamic states.

| Exports | Scenarios | Duration (h) | Between formats | Against original |
| --- | --- | --- | --- | --- |
| 2 | 4 | 48 | 0 | 2.444e-11 |

<!-- end generated inventory -->

### Archived numerical checks

Six representative Antimony/SBML comparisons passed in the archived verification records, with a 48-hour comparison window.

### Remaining checks

| Check | Why it remains open and what would resolve it |
|---|---|
| Confirm the light and receptor equations | The published methods omit `KM` and `IC50` and leave the light delay indexing incomplete. The values 0.1 and 26.2 and the choice of three or four stages need to be checked against the parameter file used for the figures. |
| Reproduce the male and female rhythm distributions | The original sample arrays and selected cohorts are unavailable. At the reference scale of 1, the baseline search yielded 18 candidates in the male band and none in the female band. The hormone normalization and selection criteria are needed to compare both distributions. |
| Match ACTH and stress challenges | The ACTH increment of 0.5 needs a concentration scale, and the stress pulse magnitude was unspecified. The assumed unit stress pulse missed the readable male response points in Figure 13. Both inputs should be checked against the original protocols. |

Study-specific assumptions and original source records are listed in [metadata.json](metadata.json).

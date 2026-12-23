# Scherholz2020 — Modeling inter-sex and inter-individual variability in response to chronopharmacological administration of synthetic glucocorticoids

[Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/scherholz_2020_sex_chronopharm/README.md) · [Default Antimony](model.ant) · [Default SBML](model.xml) · [Remaining questions and checks](REMAINING_CHECKS.md)

The HPA response to timed synthetic glucocorticoid delivery is modeled across receptor and transit formulations.

Scherholz ML, Rao RT, Androulakis IP. Modeling inter-sex and inter-individual variability in response to chronopharmacological administration of synthetic glucocorticoids. Chronobiology International. 2020;37(2):281–296. Online 2019. [DOI](https://doi.org/10.1080/07420528.2019.1660357).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

[Paper comparison](#paper-comparison) · [States](#states) · [Reactions](#reactions) · [Rate rules](#rate-rules) · [Verification](#verification) · [Remaining checks](#remaining-checks)

## Model and protocol

The default B3/IV model is a zero-drug reference with a recorded equilibrated state. Light events repeat daily from hour 7 to 21, and dose events follow the selected protocol. The paired files preserve full initial-value precision. The inherited parameter candidates are `IC50 = 26.2` and `KM = 0.1`. B3 and B4 protocols are distinguished from the F3 equation interpretation.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

## Group records and replication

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

## Paper comparison

[Sections 3.1–3.4 and 4.1–4.2, Eqs. 1–22](https://pmc.ncbi.nlm.nih.gov/articles/PMC7054177/) and [supplementary Table 1 and Figures S1 and S4](https://doi.org/10.6084/m9.figshare.11316869.v1) were checked. The rat model uses corticosterone, increased CRH clearance in light and a dark-effect coefficient of 24. Equation 6 and all three archived functions identify `R` in Eq. 7 as `GRbound`. Both B3 and B4 use this transfer. The [receptor check](REMAINING_CHECKS.md#what-does-r-in-equation-7-represent) separates the identity of the binding complex from the rate of nuclear exit. Three and four transit stages are used, respectively.

The daily examples dose at hours 4 and 28. Boundary cases give 0.3 at hours 0 and 48 and 1 at hours 7 and 31. These cases test event timing at light changes and at the endpoint. The paper varies dose timing in four-hour steps with 0.1, 1 and 10 times the nominal dose. The supplement illustrates groups of 50 males and 50 females. The figure-specific selections are compared above.

The calculated fast and slow peaks after an isolated unit oral dose were 2.68 and 8.33 hours, compared with 2.8 and 8.4 hours in Section 4.2.

[Source checks and numerical results](../../docs/PAPER_REVIEW.md#scherholz2020)

## Reactions and signals

The reactions `GR_CORT_binding` and `GR_GC_binding` describe endogenous and synthetic glucocorticoid binding to the same free receptor pool. Nuclear translocation, receptor recycling, and `GC_elimination` are separate processes. Oral variants include direct absorption or transit through five intermediate states. Light and dark delays and the light effect remain rate rules.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets. The [variants](variants/) directory contains additional protocols.

- Rodent corticosterone and HPA/receptor trajectories
- Normalized drug delivery and exposure states

<!-- begin generated inventory -->

## Default model inventory

| States | Reaction species | Reactions | Rate rules | Assignment rules | Events |
| --- | --- | --- | --- | --- | --- |
| 15 | 8 | 15 | 7 | 0 | 2 |

Each state is counted once. Rate-rule targets are included in the state count. Assignment rules compute derived quantities, and events apply scheduled changes.

### States

| State ID | Initial value | Updated by |
| --- | --- | --- |
| `CRH` | 1.89212126355974 | Reactions |
| `ACTH` | 1.06984305089457 | Reactions |
| `CORT` | 0.729138034262535 | Reactions |
| `GRmRNA` | 22.843313945176 | Reactions |
| `GR` | 483.495511095245 | Reactions |
| `GRbound` | 2.30464922637461 | Reactions |
| `GRboundN` | 5.19686764837834 | Reactions |
| `GC` | 0 | Reactions |
| `light1` | 0.0632916071021441 | Rate rule |
| `light2` | 0.237974365390966 | Rate rule |
| `light3` | 0.479020329987112 | Rate rule |
| `dark1` | 0.936708392897856 | Rate rule |
| `dark2` | 0.762025634609034 | Rate rule |
| `dark3` | 0.520979670012887 | Rate rule |
| `light_effect` | 0.0801773114929413 | Rate rule |

### Reactions

A dash marks an empty role. Modifiers influence the rate without being consumed. Kinetic laws are listed by reaction ID in [model.ant](model.ant).

| Reaction ID | Reactant | Product | SBML modifiers |
| --- | --- | --- | --- |
| `CRH_production` | — | `CRH` | `GRboundN` |
| `CRH_clearance` | `CRH` | — | — |
| `ACTH_production` | — | `ACTH` | `CRH`, `GRboundN` |
| `ACTH_clearance` | `ACTH` | — | — |
| `CORT_production` | — | `CORT` | `ACTH` |
| `CORT_clearance` | `CORT` | — | — |
| `GR_transcription` | — | `GRmRNA` | `GRboundN` |
| `GR_mRNA_degradation` | `GRmRNA` | — | — |
| `GR_translation` | — | `GR` | `GRmRNA` |
| `GR_degradation` | `GR` | — | — |
| `GR_CORT_binding` | `GR` | `GRbound` | `CORT` |
| `GR_GC_binding` | `GR` | `GRbound` | `GC` |
| `GR_nuclear_translocation` | `GRbound` | `GRboundN` | — |
| `GR_recycling` | `GRboundN` | `GR` | — |
| `GC_elimination` | `GC` | — | — |

### Rate rules

| State ID | Derivative per hour |
| --- | --- |
| `light1` | `kt*(light_input-light1)` |
| `light2` | `kt*(light1-light2)` |
| `light3` | `kt*(light2-light3)` |
| `dark1` | `kt*(1-light_input-dark1)` |
| `dark2` | `kt*(dark1-dark2)` |
| `dark3` | `kt*(dark2-dark3)` |
| `light_effect` | `kus*light3^n/(KM^n+light3^n)-kdeg_effect*light_effect*(1+keff*dark3)` |

### Other protocols

<details>

<summary>Show protocol files and inventory differences</summary>

Counts are per file. Protocols with the same state IDs, reaction IDs and rate-rule targets are grouped. Each link opens the corresponding Antimony file for the exact rate laws, inputs and events.

**16 states · 16 reactions · 7 rate rules**

Added states `GC_GIT`. Added reactions `GC_absorption`.

[protocols/B3_fast_boundary](variants/protocols/B3_fast_boundary/model.ant) · [protocols/B3_fast_daily4](variants/protocols/B3_fast_daily4/model.ant) · [protocols/B3_fast_zero](variants/protocols/B3_fast_zero/model.ant)

**15 states · 15 reactions · 7 rate rules**

Identifiers match the default model.

[protocols/B3_iv_boundary](variants/protocols/B3_iv_boundary/model.ant) · [protocols/B3_iv_daily4](variants/protocols/B3_iv_daily4/model.ant)

**21 states · 23 reactions · 7 rate rules**

Added states `GC_GIT`, `TC1`, `TC2`, `TC3`, `TC4`, `TC5`. Added reactions `GC_delayed_absorption`, `GC_gut_depletion`, `GC_transit_exit`, `GC_transit_to_TC1`, `GC_transit_to_TC2`, `GC_transit_to_TC3`, `GC_transit_to_TC4`, `GC_transit_to_TC5`.

[protocols/B3_slow_boundary](variants/protocols/B3_slow_boundary/model.ant) · [protocols/B3_slow_daily4](variants/protocols/B3_slow_daily4/model.ant) · [protocols/B3_slow_zero](variants/protocols/B3_slow_zero/model.ant)

**18 states · 16 reactions · 9 rate rules**

Added states `GC_GIT`, `dark4`, `light4`. Added reactions `GC_absorption`. Added rule targets `dark4`, `light4`.

[protocols/B4_fast_boundary](variants/protocols/B4_fast_boundary/model.ant) · [protocols/B4_fast_daily4](variants/protocols/B4_fast_daily4/model.ant) · [protocols/B4_fast_zero](variants/protocols/B4_fast_zero/model.ant)

**17 states · 15 reactions · 9 rate rules**

Added states `dark4`, `light4`. Added rule targets `dark4`, `light4`.

[protocols/B4_iv_boundary](variants/protocols/B4_iv_boundary/model.ant) · [protocols/B4_iv_daily4](variants/protocols/B4_iv_daily4/model.ant) · [protocols/B4_iv_zero](variants/protocols/B4_iv_zero/model.ant)

**23 states · 23 reactions · 9 rate rules**

Added states `GC_GIT`, `TC1`, `TC2`, `TC3`, `TC4`, `TC5`, `dark4`, `light4`. Added reactions `GC_delayed_absorption`, `GC_gut_depletion`, `GC_transit_exit`, `GC_transit_to_TC1`, `GC_transit_to_TC2`, `GC_transit_to_TC3`, `GC_transit_to_TC4`, `GC_transit_to_TC5`. Added rule targets `dark4`, `light4`.

[protocols/B4_slow_boundary](variants/protocols/B4_slow_boundary/model.ant) · [protocols/B4_slow_daily4](variants/protocols/B4_slow_daily4/model.ant) · [protocols/B4_slow_zero](variants/protocols/B4_slow_zero/model.ant)

</details>

## Verification

### Current reaction files

**Format checks passed for all 18 pairs.** Antimony was compiled and compared with the paired SBML. The [export report](../../docs/validation_report.json) covers species, reaction participants, modifiers, kinetic laws, initial values, rules and events. No errors or warnings were recorded in these checks.

**All 1,320 derivative comparisons passed.** Reaction balances were compared with the [original rate rules](https://github.com/khang4dang/inflect-mechanistic-models/tree/dc571b4bda1428f08ae628699222a7a0134e0bdf/models/scherholz_2020_sex_chronopharm) at the initial state and three seeded test states. The [balance report](../../docs/process_comparison.json) uses the absolute difference divided by one plus the absolute reference value.

| Scope | Comparisons | Largest scaled difference | Tolerance |
| --- | --- | --- | --- |
| Default model | 60 | 2.178e-16 | 1e-11 |
| Default and 17 additional exports | 1,320 | 1.523e-15 | 1e-11 |

**Trajectory comparisons passed.** All states were sampled every 15 minutes in CVODE. The [trajectory report](../../docs/smoke_report.json) records the largest scaled differences between formats (tolerance 1e-7) and against the original rate-rule trajectories (tolerance 1e-6).

| Protocol | States | Hours | Samples | Between formats | Against original |
| --- | --- | --- | --- | --- | --- |
| Default model | 15 | 24 | 97 | 0 | 1.163e-13 |
| [B3_slow_daily4](variants/protocols/B3_slow_daily4/model.ant) | 21 | 48 | 193 | 0 | 3.129e-13 |

### Extended protocol checks

The [extended comparison](../../docs/protocol_checks.json) used the same sampling interval and tolerances. Each scenario includes all dynamic states.

| Exports | Scenarios | Duration (h) | Between formats | Against original |
| --- | --- | --- | --- | --- |
| 18 | 18 | 48 | 0 | 5.935e-10 |

<!-- end generated inventory -->

### Archived numerical checks

All 18 archived B3/B4 SBML/CVODE/Radau/roundtrip comparisons passed after the initial-value serialization correction, with maximum scaled error 2.385e-9. The verification window was 48 hours. F3 has derivative-level checks.

### Remaining checks

The [detailed review](REMAINING_CHECKS.md) explains how each discrepancy affects the paper’s main conclusions and which evidence would resolve it.

| Check | Why it remains open and what would resolve it |
|---|---|
| Compare the Figure 8 nuclear complex profiles | The transported receptor is identified. The settled male and female profiles still need to be compared using the archived full nuclear exit rate and the selected groups. |
| Match remaining high-stress panels | The male response and S4 selections overlap in 32 of 50 triples. The appropriate membership must be chosen separately for each figure. |
| Resolve responses that did not repeat daily | Of 882 archived treatments, 39 initially failed the 24-hour repeatability check. Longer runs resolved 21, leaving 18 non-daily responses. The original settling criterion and treatment of these cases in population summaries need to be established. |

Study-specific assumptions and original source records are listed in [metadata.json](metadata.json).

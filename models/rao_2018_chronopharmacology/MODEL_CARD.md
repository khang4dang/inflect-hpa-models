# Rao2018 — Modeling the influence of chronopharmacological administration of synthetic glucocorticoids on the hypothalamic-pituitary-adrenal axis

[Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/rao_2018_chronopharmacology/README.md) · [Default Antimony](model.ant) · [Default SBML](model.xml) · [Remaining questions and checks](REMAINING_CHECKS.md)

The timing and delivery of synthetic glucocorticoids are modeled alongside endogenous HPA dynamics.

Rao RT, Scherholz ML, Androulakis IP. Modeling the Influence of Chronopharmacological Administration of Synthetic Glucocorticoids on the Hypothalamic-Pituitary-Adrenal Axis. Chronobiology International. 2018;35(12):1619–1636. [DOI](https://doi.org/10.1080/07420528.2018.1498098).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

[Paper comparison](#paper-comparison) · [States](#states) · [Reactions](#reactions) · [Rate rules](#rate-rules) · [Verification](#verification) · [Remaining checks](#remaining-checks)

## Model and protocol

The default H3R/IV protocol is a zero-drug reference. CRH, ACTH, and CORT start at one with light initially off. The 72-hour schedule switches light on at hours 6, 30, and 54 and off at hours 18, 42, and 66. Additive doses at time zero are included in the initial values. Later doses are scheduled as events.

The 27 protocol exports cover nine combinations of equations and routes, including IV, fast oral, and slow oral delivery. Drug amounts use normalized model coordinates.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

## Group records and replication

The diurnal IV and oral functions, parameter workspace, dosing driver and final submission figures were compared with the supplement. The driver equilibrates for 2,400 h. Light is on from 06:00 to 18:00. Four stages feed each light and darkness signal. The light denominator is 0.1 + light4² and the clearance multiplier is 1 + 25 dark4². The receptor transcription IC50 is 26.2. Nuclear complexes leave at the full rate and 49% of receptors return.

The [diurnal core in Antimony](../../protocols/rao_2018_chronopharmacology/diurnal/model.ant) and [SBML](../../protocols/rao_2018_chronopharmacology/diurnal/model.xml) implements this configuration with optional daily IV dosing and an independent CRH event. The printed-equation and fitted protocols remain separately identified. Both exports reproduced the 12 nominal Figure 9 responses with a four-hour cortisol area RMSE of 0.0000322. The [challenge test](../../protocols/rao_2018_chronopharmacology/challenge.py) also compares an ACTH pulse. Even after fitting its amplitude, the ACTH RMSE was 0.141.

## Paper comparison

**`CORT` represents endogenous cortisol in this human model.** In [Eqs. 1–21 and the model description](https://pmc.ncbi.nlm.nih.gov/articles/PMC6292202/), light reduces CRH clearance. Cortisol and the synthetic glucocorticoid compete for the same receptor. The [supplement, pp. 1–2](https://doi.org/10.6084/m9.figshare.6879830.v1) supplies the hormone coefficients, receptor baselines and absorption, elimination and transit rates of 0.42, 0.33 and 1 per hour. H3R and H4R use fractional nuclear loss. In H4A the full nuclear pool turns over and a fraction is recycled.

The 27 files cover zero drug, daily dosing at hours 0, 24, 48 and 72, and cessation after doses at hours 6 and 30. The final daily dose occurs at the endpoint. The paper's hourly dosing sweep, chronic settling and challenge experiment are separate analyses. The challenge paragraph names CRH but cites Eq. 8 for ACTH. The original finite protocols omit challenges. A separate diurnal export includes the CRH pulse.

With an isolated unit oral dose, the calculated fast and slow peak times were 2.68 and 8.33 hours. Figure 2 reports 2.75 and 8.4 hours. These values refer to the drug profile, separately from the endogenous cortisol response.

[Source checks and numerical results](../../docs/PAPER_REVIEW.md#rao2018)

## Reactions and signals

Endogenous cortisol and synthetic glucocorticoid binding are distinguished by `GR_CORT_binding` and `GR_GC_binding`. Oral variants include direct absorption or a sequence of transit reactions followed by delayed absorption. In the slow route, gut depletion and transit entry use different rate constants, as do transit exit and absorption. Light and dark delays, the light effect, and inactive delivery states retain their rate rules.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets. The [variants](variants/) directory contains additional protocols.

- Endogenous cortisol and HPA/receptor states
- Normalized synthetic drug and delivery-compartment states

<!-- begin generated inventory -->

## Default model inventory

| States | Reaction species | Reactions | Rate rules | Assignment rules | Events |
| --- | --- | --- | --- | --- | --- |
| 21 | 8 | 15 | 13 | 0 | 6 |

Each state is counted once. Rate-rule targets are included in the state count. Assignment rules compute derived quantities, and events apply scheduled changes.

### States

| State ID | Initial value | Updated by |
| --- | --- | --- |
| `CRH` | 1 | Reactions |
| `ACTH` | 1 | Reactions |
| `CORT` | 1 | Reactions |
| `GR_mRNA` | 25.8 | Reactions |
| `GR` | 540.7 | Reactions |
| `GR_bound` | 0 | Reactions |
| `GR_bound_N` | 0 | Reactions |
| `GC` | 0 | Reactions |
| `GIT` | 0 | Rate rule |
| `TC1` | 0 | Rate rule |
| `TC2` | 0 | Rate rule |
| `TC3` | 0 | Rate rule |
| `TC4` | 0 | Rate rule |
| `TC5` | 0 | Rate rule |
| `light1` | 0 | Rate rule |
| `light2` | 0 | Rate rule |
| `light3` | 0 | Rate rule |
| `dark1` | 1 | Rate rule |
| `dark2` | 1 | Rate rule |
| `dark3` | 1 | Rate rule |
| `light_effect` | 0 | Rate rule |

### Reactions

A dash marks an empty role. Modifiers influence the rate without being consumed. Kinetic laws are listed by reaction ID in [model.ant](model.ant).

| Reaction ID | Reactant | Product | SBML modifiers |
| --- | --- | --- | --- |
| `CRH_production` | — | `CRH` | `GR_bound_N` |
| `CRH_clearance` | `CRH` | — | — |
| `ACTH_production` | — | `ACTH` | `CRH`, `GR_bound_N` |
| `ACTH_clearance` | `ACTH` | — | — |
| `CORT_production` | — | `CORT` | `ACTH` |
| `CORT_clearance` | `CORT` | — | — |
| `GR_transcription` | — | `GR_mRNA` | `GR_bound_N` |
| `GR_mRNA_degradation` | `GR_mRNA` | — | — |
| `GR_translation` | — | `GR` | `GR_mRNA` |
| `GR_degradation` | `GR` | — | — |
| `GR_CORT_binding` | `GR` | `GR_bound` | `CORT` |
| `GR_GC_binding` | `GR` | `GR_bound` | `GC` |
| `GR_nuclear_translocation` | `GR_bound` | `GR_bound_N` | — |
| `GR_recycling` | `GR_bound_N` | `GR` | — |
| `GC_elimination` | `GC` | — | — |

### Rate rules

| State ID | Derivative per hour |
| --- | --- |
| `GIT` | `0` |
| `TC1` | `0` |
| `TC2` | `0` |
| `TC3` | `0` |
| `TC4` | `0` |
| `TC5` | `0` |
| `light1` | `kt_light*(light_signal-light1)` |
| `light2` | `kt_light*(light1-light2)` |
| `light3` | `kt_light*(light2-light3)` |
| `dark1` | `kt_light*((1-light_signal)-dark1)` |
| `dark2` | `kt_light*(dark1-dark2)` |
| `dark3` | `kt_light*(dark2-dark3)` |
| `light_effect` | `kus*light3^hill/(KM^hill+light3^hill)-kdeg_effect*light_effect*(1+keff*dark3)` |

### Other protocols

<details>

<summary>Show protocol files and inventory differences</summary>

Counts are per file. Protocols with the same state IDs, reaction IDs and rate-rule targets are grouped. Each link opens the corresponding Antimony file for the exact rate laws, inputs and events.

**21 states · 16 reactions · 12 rate rules**

Added reactions `GC_absorption`. Removed rule targets `GIT`.

[protocols/H3R_fast_cessation](variants/protocols/H3R_fast_cessation/model.ant) · [protocols/H3R_fast_daily](variants/protocols/H3R_fast_daily/model.ant) · [protocols/H3R_fast_zero](variants/protocols/H3R_fast_zero/model.ant)

**21 states · 15 reactions · 13 rate rules**

Identifiers match the default model.

[protocols/H3R_iv_cessation](variants/protocols/H3R_iv_cessation/model.ant) · [protocols/H3R_iv_daily](variants/protocols/H3R_iv_daily/model.ant)

**21 states · 23 reactions · 7 rate rules**

Added reactions `GC_delayed_absorption`, `GC_gut_depletion`, `GC_transit_exit`, `GC_transit_to_TC1`, `GC_transit_to_TC2`, `GC_transit_to_TC3`, `GC_transit_to_TC4`, `GC_transit_to_TC5`. Removed rule targets `GIT`, `TC1`, `TC2`, `TC3`, `TC4`, `TC5`.

[protocols/H3R_slow_cessation](variants/protocols/H3R_slow_cessation/model.ant) · [protocols/H3R_slow_daily](variants/protocols/H3R_slow_daily/model.ant) · [protocols/H3R_slow_zero](variants/protocols/H3R_slow_zero/model.ant)

**23 states · 17 reactions · 14 rate rules**

Added states `dark4`, `light4`. Added reactions `GC_absorption`, `GR_unrecycled_loss`. Added rule targets `dark4`, `light4`. Removed rule targets `GIT`.

[protocols/H4A_fast_cessation](variants/protocols/H4A_fast_cessation/model.ant) · [protocols/H4A_fast_daily](variants/protocols/H4A_fast_daily/model.ant) · [protocols/H4A_fast_zero](variants/protocols/H4A_fast_zero/model.ant)

**23 states · 16 reactions · 15 rate rules**

Added states `dark4`, `light4`. Added reactions `GR_unrecycled_loss`. Added rule targets `dark4`, `light4`.

[protocols/H4A_iv_cessation](variants/protocols/H4A_iv_cessation/model.ant) · [protocols/H4A_iv_daily](variants/protocols/H4A_iv_daily/model.ant) · [protocols/H4A_iv_zero](variants/protocols/H4A_iv_zero/model.ant)

**23 states · 24 reactions · 9 rate rules**

Added states `dark4`, `light4`. Added reactions `GC_delayed_absorption`, `GC_gut_depletion`, `GC_transit_exit`, `GC_transit_to_TC1`, `GC_transit_to_TC2`, `GC_transit_to_TC3`, `GC_transit_to_TC4`, `GC_transit_to_TC5`, `GR_unrecycled_loss`. Added rule targets `dark4`, `light4`. Removed rule targets `GIT`, `TC1`, `TC2`, `TC3`, `TC4`, `TC5`.

[protocols/H4A_slow_cessation](variants/protocols/H4A_slow_cessation/model.ant) · [protocols/H4A_slow_daily](variants/protocols/H4A_slow_daily/model.ant) · [protocols/H4A_slow_zero](variants/protocols/H4A_slow_zero/model.ant)

**23 states · 16 reactions · 14 rate rules**

Added states `dark4`, `light4`. Added reactions `GC_absorption`. Added rule targets `dark4`, `light4`. Removed rule targets `GIT`.

[protocols/H4R_fast_cessation](variants/protocols/H4R_fast_cessation/model.ant) · [protocols/H4R_fast_daily](variants/protocols/H4R_fast_daily/model.ant) · [protocols/H4R_fast_zero](variants/protocols/H4R_fast_zero/model.ant)

**23 states · 15 reactions · 15 rate rules**

Added states `dark4`, `light4`. Added rule targets `dark4`, `light4`.

[protocols/H4R_iv_cessation](variants/protocols/H4R_iv_cessation/model.ant) · [protocols/H4R_iv_daily](variants/protocols/H4R_iv_daily/model.ant) · [protocols/H4R_iv_zero](variants/protocols/H4R_iv_zero/model.ant)

**23 states · 23 reactions · 9 rate rules**

Added states `dark4`, `light4`. Added reactions `GC_delayed_absorption`, `GC_gut_depletion`, `GC_transit_exit`, `GC_transit_to_TC1`, `GC_transit_to_TC2`, `GC_transit_to_TC3`, `GC_transit_to_TC4`, `GC_transit_to_TC5`. Added rule targets `dark4`, `light4`. Removed rule targets `GIT`, `TC1`, `TC2`, `TC3`, `TC4`, `TC5`.

[protocols/H4R_slow_cessation](variants/protocols/H4R_slow_cessation/model.ant) · [protocols/H4R_slow_daily](variants/protocols/H4R_slow_daily/model.ant) · [protocols/H4R_slow_zero](variants/protocols/H4R_slow_zero/model.ant)

</details>

## Verification

### Current reaction files

**Format checks passed for all 27 pairs.** Antimony was compiled and compared with the paired SBML. The [export report](../../docs/validation_report.json) covers species, reaction participants, modifiers, kinetic laws, initial values, rules and events. No errors or warnings were recorded in these checks.

**All 2,412 derivative comparisons passed.** Reaction balances were compared with the [original rate rules](https://github.com/khang4dang/inflect-mechanistic-models/tree/dc571b4bda1428f08ae628699222a7a0134e0bdf/models/rao_2018_chronopharmacology) at the initial state and three seeded test states. The [balance report](../../docs/process_comparison.json) uses the absolute difference divided by one plus the absolute reference value.

| Scope | Comparisons | Largest scaled difference | Tolerance |
| --- | --- | --- | --- |
| Default model | 84 | 1.598e-16 | 1e-11 |
| Default and 26 additional exports | 2,412 | 1.949e-16 | 1e-11 |

**Trajectory comparisons passed.** All states were sampled every 15 minutes in CVODE. The [trajectory report](../../docs/smoke_report.json) records the largest scaled differences between formats (tolerance 1e-7) and against the original rate-rule trajectories (tolerance 1e-6).

| Protocol | States | Hours | Samples | Between formats | Against original |
| --- | --- | --- | --- | --- | --- |
| Default model | 21 | 24 | 97 | 0 | 3.057e-13 |
| [H4R_fast_daily](variants/protocols/H4R_fast_daily/model.ant) | 23 | 72 | 289 | 0 | 3.375e-13 |
| [H3R_slow_cessation](variants/protocols/H3R_slow_cessation/model.ant) | 21 | 72 | 289 | 0 | 1.515e-13 |

### Extended protocol checks

The [extended comparison](../../docs/protocol_checks.json) used the same sampling interval and tolerances. Each scenario includes all dynamic states.

| Exports | Scenarios | Duration (h) | Between formats | Against original |
| --- | --- | --- | --- | --- |
| 27 | 27 | 72 | 0 | 9.957e-13 |

<!-- end generated inventory -->

### Archived numerical checks

All 27 archived Antimony/libSBML/CVODE comparisons passed, with maximum scaled error 3.9732e-9.

### Remaining checks

The [detailed review](REMAINING_CHECKS.md) explains how each discrepancy affects the paper’s main conclusions and which evidence would resolve it.

| Check | Why it remains open and what would resolve it |
|---|---|
| Recheck treated challenges | The nominal Figure 9 series supports CRH +0.5. The treated responses still depend on IV timing and residual drug handling. |
| Trace the slow route | The diurnal driver identifies the fast and IV settings. Its slow oral counterpart remains missing. |
| Check the Figure 6 clock labels | The first dose at midnight reduced the cortisol range by 19.72%. Repeated dosing increased it by 12.16%. Both agree with the original. The single-dose series appears to run in reverse clock order. The plotting command and the reason for the 14.92-hour restart in the 15:00 series remain open. |
| Map normalized drug amounts to physical exposure | The unit checks identify a combined dose factor. Conversion to a physical dose requires the compound’s molecular weight, bioavailability, distribution volume, relative receptor potency, and concentration scale. |

Study-specific assumptions and original source records are listed in [metadata.json](metadata.json).

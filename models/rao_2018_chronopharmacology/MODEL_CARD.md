# Rao2018 — Modeling the influence of chronopharmacological administration of synthetic glucocorticoids

The timing and delivery of synthetic glucocorticoids are modeled alongside endogenous HPA dynamics.

Rao RT, Scherholz ML, Androulakis IP. Modeling the Influence of Chronopharmacological Administration of Synthetic Glucocorticoids on the Hypothalamic-Pituitary-Adrenal Axis. Chronobiology International. 2018;35(12):1619–1636. [DOI](https://doi.org/10.1080/07420528.2018.1498098).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

[States](#states) · [Reactions](#reactions) · [Rate rules](#rate-rules) · [Verification](#verification) · [Remaining checks](#remaining-checks)

## Model and protocol

The default H3R/IV protocol is a zero-drug reference. CRH, ACTH, and CORT start at one with light initially off. The 72-hour schedule switches light on at hours 6, 30, and 54 and off at hours 18, 42, and 66. Additive doses at time zero are included in the initial values. Later doses are scheduled as events.

The 27 protocol exports cover nine combinations of equations and routes, including IV, fast oral, and slow oral delivery. Drug amounts use normalized model coordinates. Each variant retains its transit, receptor-loss, and challenge definitions.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

## Reactions and signals

Endogenous corticosterone and synthetic glucocorticoid binding are distinguished by `GR_CORT_binding` and `GR_GC_binding`. Oral variants include direct absorption or a sequence of transit reactions followed by delayed absorption. In the slow route, gut depletion and transit entry use different rate constants, as do transit exit and absorption. Light and dark delays, the light effect, and inactive delivery states retain their rate rules.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets. The [variants](variants/) directory contains additional protocols.

- Endogenous corticosterone and HPA/receptor states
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

**All 2,412 derivative comparisons passed.** Reaction balances were compared with the [original rate rules](https://github.com/khang4dang/inflect-hpa-models/tree/dc571b4bda1428f08ae628699222a7a0134e0bdf/models/rao_2018_chronopharmacology) at the initial state and three seeded test states. The [balance report](../../docs/process_comparison.json) uses the absolute difference divided by one plus the absolute reference value.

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

<!-- end generated inventory -->

### Archived numerical checks

All 27 archived Antimony/libSBML/CVODE comparisons passed, with maximum scaled error 3.9732e-9.

### Remaining checks

| Check | Why it remains open and what would resolve it |
|---|---|
| Remaining protocol trajectories | The trajectory report covers the default model and two oral protocols. The other 24 files have export and derivative checks. Time courses across doses, cessation and light switches remain to be compared for those files. |
| Identify the equation and parameter set used in each figure | Light coefficients and `IC50` are missing from the supplement. H3R and H4R use the printed nuclear loss term, while H4A uses an alternative. The original configuration is needed to distinguish these choices from the separately fitted H4A parameters. |
| Reproduce single-dose and treatment-onset responses | Both observation windows tested for the fitted candidate missed Figure 6. The starting state, equilibration duration, dose timing, and interval used to measure the hormone response are needed to repeat that comparison. |
| Map normalized drug amounts to physical exposure | The unit checks identify a combined dose factor. Conversion to a physical dose requires the compound’s molecular weight, bioavailability, distribution volume, relative receptor potency, and concentration scale. |

Study-specific assumptions and original source records are listed in [metadata.json](metadata.json).

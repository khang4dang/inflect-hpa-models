# Li2023 — SCN–HPA–periphery precursor

An implementation based on related author code connects the SCN and HPA axis to a population of peripheral clocks.

Li Y, Androulakis IP. The SCN-HPA-Periphery Circadian Timing System: Mathematical Modeling of Clock Synchronization and the Effects of Photoperiod on Jetlag Adaptation. Journal of Biological Rhythms. 2023;38(6):601–616. [DOI](https://doi.org/10.1177/07487304231188541).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

[Paper comparison](#paper-comparison) · [States](#states) · [Reactions](#reactions) · [Rate rules](#rate-rules) · [Verification](#verification) · [Remaining checks](#remaining-checks)

## Model and protocol

The expanded network contains 200 core cells, 600 shell cells, seven shared HPA states, four peripheral transport and receptor states, and 1,000 seven-state peripheral clocks. All 13,411 states start at one. A recurring light event sets dawn at hour zero and dusk at hour 12. Reduced networks are stored as separate variants.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

## Paper comparison

[Methods, pp. 603–604 and Figure 1](https://journals.sagepub.com/doi/full/10.1177/07487304231188541) describe a central clock, an HPA relay and 1,000 peripheral cells. The [related author code](https://github.com/IPAndroulakis/SCN_HPA_photoperiod/blob/be22e68b9d5dd1272824f4ad1733937a013e483a/Probability_dependent_prob_Rsyn.m#L251-L302) supplies the peripheral equations used here. The [listed supplement and two workbooks](https://journals.sagepub.com/doi/10.1177/07487304231188541#supplementary-materials) were unavailable for comparison. The [repository linked by the article](https://github.com/IPAndroulakis/Photoperiod-periphery) contained no implementation at review.

The [precursor experiment](https://github.com/IPAndroulakis/SCN_HPA_photoperiod/blob/be22e68b9d5dd1272824f4ad1733937a013e483a/Probability_dependent_prob_Rsyn.m#L3-L64) uses 60 core cells, 180 shell cells and two peripheral cells in a connectivity sweep. For this export the populations were expanded to 200, 600 and 1,000 cells. Four peripheral signaling states were retained from 13 additional states. The other nine do not feed back into the clocks. The connection probability was fixed at `0.01 × (16/12)^4`, about 0.0316.

The precursor uses a 0.25-hour transport time, peripheral inhibition constant 0.56 and transcription multiplier `1 + 1.8 × FGRN`. Its Sobol interval is 0.955–1.015. The ±3% specified in the paper would give 0.97–1.03 around 1. The 96-state variants were tested for 61 hours under 12 hours of light per day, constant darkness and 10 hours of light in a 30-hour cycle. Figure 2 removes peripheral coupling, Figure 4 holds midday fixed across seasons and Figures 6–8 use 175 separate schedules.

[Source checks and numerical results](../../docs/PAPER_REVIEW.md#li2023)

## Reactions and signals

Assignment rules calculate the coupling signals between neurons. The reactions `periphery_F_inflow` and `periphery_F_outflow` reproduce the lag between the central hormone signal and the peripheral response. Peripheral receptor binding and nuclear import are explicit processes. The nuclear receptor complex modulates transcriptional activation in each peripheral clock.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets. The [variants](variants/) directory contains additional protocols.

- SCN core/shell clock and transmitter states
- HPA/receptor and peripheral transport states
- Individual peripheral molecular clocks

<!-- begin generated inventory -->

## Default model inventory

| States | Reaction species | Reactions | Rate rules | Assignment rules | Events |
| --- | --- | --- | --- | --- | --- |
| 13,411 | 13,411 | 33,022 | 0 | 1,401 | 1 |

Each state is counted once. Rate-rule targets are included in the state count. Assignment rules compute derived quantities, and events apply scheduled changes.

### Cell index

Replace `{i}` with any integer in the inclusive range shown. For example, `core_{i}_PerCry_mRNA` starts with `core_0_PerCry_mRNA`. Each link opens a complete list of individual identifiers.

| Population | Cells | States per cell | Reactions per cell | All IDs by cell index |
| --- | --- | --- | --- | --- |
| SCN core | 200 | 8 | 20 | [0–199](inventory/core-0-199.md) |
| SCN shell | 600 | 8 | 20 | [0–199](inventory/shell-0-199.md) · [200–399](inventory/shell-200-399.md) · [400–599](inventory/shell-400-599.md) |
| Peripheral clocks | 1,000 | 7 | 17 | [0–199](inventory/peripheral-0-199.md) · [200–399](inventory/peripheral-200-399.md) · [400–599](inventory/peripheral-400-599.md) · [600–799](inventory/peripheral-600-799.md) · [800–999](inventory/peripheral-800-999.md) |

### States

#### SCN core states · i = 0–199

| State ID | Initial value | Updated by |
| --- | --- | --- |
| `core_{i}_PerCry_mRNA` | 1 | Reactions |
| `core_{i}_PERCRY` | 1 | Reactions |
| `core_{i}_PERCRYN` | 1 | Reactions |
| `core_{i}_Bmal1_mRNA` | 1 | Reactions |
| `core_{i}_BMAL1` | 1 | Reactions |
| `core_{i}_BMAL1N` | 1 | Reactions |
| `core_{i}_CLOCKBMAL1` | 1 | Reactions |
| `core_{i}_VIP` | 1 | Reactions |

#### SCN shell states · i = 0–599

| State ID | Initial value | Updated by |
| --- | --- | --- |
| `shell_{i}_PerCry_mRNA` | 1 | Reactions |
| `shell_{i}_PERCRY` | 1 | Reactions |
| `shell_{i}_PERCRYN` | 1 | Reactions |
| `shell_{i}_Bmal1_mRNA` | 1 | Reactions |
| `shell_{i}_BMAL1` | 1 | Reactions |
| `shell_{i}_BMAL1N` | 1 | Reactions |
| `shell_{i}_CLOCKBMAL1` | 1 | Reactions |
| `shell_{i}_AVP` | 1 | Reactions |

#### Peripheral clocks states · i = 0–999

| State ID | Initial value | Updated by |
| --- | --- | --- |
| `peripheral_{i}_PerCry_mRNA` | 1 | Reactions |
| `peripheral_{i}_PERCRY` | 1 | Reactions |
| `peripheral_{i}_PERCRYN` | 1 | Reactions |
| `peripheral_{i}_Bmal1_mRNA` | 1 | Reactions |
| `peripheral_{i}_BMAL1` | 1 | Reactions |
| `peripheral_{i}_BMAL1N` | 1 | Reactions |
| `peripheral_{i}_CLOCKBMAL1` | 1 | Reactions |

#### Shared states

| State ID | Initial value | Updated by |
| --- | --- | --- |
| `hpa_CRH` | 1 | Reactions |
| `hpa_ACTH` | 1 | Reactions |
| `hpa_CORT` | 1 | Reactions |
| `hpa_GR_mRNA` | 1 | Reactions |
| `hpa_GR` | 1 | Reactions |
| `hpa_FGR` | 1 | Reactions |
| `hpa_FGRN` | 1 | Reactions |
| `periphery_F` | 1 | Reactions |
| `periphery_GR` | 1 | Reactions |
| `periphery_FGR` | 1 | Reactions |
| `periphery_FGRN` | 1 | Reactions |

### Reactions

A dash marks an empty role. Modifiers influence the rate without being consumed. Kinetic laws are listed by reaction ID in [model.ant](model.ant).

#### SCN core reactions · i = 0–199

| Reaction ID | Reactant | Product | SBML modifiers |
| --- | --- | --- | --- |
| `core_{i}_PerCry_mRNA_transcription` | — | `core_{i}_PerCry_mRNA` | `core_{i}_CLOCKBMAL1`, `core_{i}_PERCRYN` |
| `core_{i}_PerCry_mRNA_degradation` | `core_{i}_PerCry_mRNA` | — | — |
| `core_{i}_PerCry_mRNA_light_induction` | — | `core_{i}_PerCry_mRNA` | — |
| `core_{i}_PERCRY_translation` | — | `core_{i}_PERCRY` | `core_{i}_PerCry_mRNA` |
| `core_{i}_PERCRY_degradation` | `core_{i}_PERCRY` | — | — |
| `core_{i}_PERCRY_nuclear_import` | `core_{i}_PERCRY` | `core_{i}_PERCRYN` | — |
| `core_{i}_PERCRY_nuclear_export` | `core_{i}_PERCRYN` | `core_{i}_PERCRY` | — |
| `core_{i}_PERCRYN_degradation` | `core_{i}_PERCRYN` | — | — |
| `core_{i}_Bmal1_mRNA_transcription` | — | `core_{i}_Bmal1_mRNA` | `core_{i}_PERCRYN` |
| `core_{i}_Bmal1_mRNA_degradation` | `core_{i}_Bmal1_mRNA` | — | — |
| `core_{i}_BMAL1_translation` | — | `core_{i}_BMAL1` | `core_{i}_Bmal1_mRNA` |
| `core_{i}_BMAL1_degradation` | `core_{i}_BMAL1` | — | — |
| `core_{i}_BMAL1_nuclear_import` | `core_{i}_BMAL1` | `core_{i}_BMAL1N` | — |
| `core_{i}_BMAL1_nuclear_export` | `core_{i}_BMAL1N` | `core_{i}_BMAL1` | — |
| `core_{i}_BMAL1N_degradation` | `core_{i}_BMAL1N` | — | — |
| `core_{i}_CLOCKBMAL1_formation` | `core_{i}_BMAL1N` | `core_{i}_CLOCKBMAL1` | — |
| `core_{i}_CLOCKBMAL1_dissociation` | `core_{i}_CLOCKBMAL1` | `core_{i}_BMAL1N` | — |
| `core_{i}_CLOCKBMAL1_degradation` | `core_{i}_CLOCKBMAL1` | — | — |
| `core_{i}_VIP_production` | — | `core_{i}_VIP` | `core_{i}_PERCRY` |
| `core_{i}_VIP_clearance` | `core_{i}_VIP` | — | — |

#### SCN shell reactions · i = 0–599

| Reaction ID | Reactant | Product | SBML modifiers |
| --- | --- | --- | --- |
| `shell_{i}_PerCry_mRNA_transcription` | — | `shell_{i}_PerCry_mRNA` | `shell_{i}_CLOCKBMAL1`, `shell_{i}_PERCRYN` |
| `shell_{i}_PerCry_mRNA_degradation` | `shell_{i}_PerCry_mRNA` | — | — |
| `shell_{i}_PerCry_mRNA_core_signal_induction` | — | `shell_{i}_PerCry_mRNA` | — |
| `shell_{i}_PERCRY_translation` | — | `shell_{i}_PERCRY` | `shell_{i}_PerCry_mRNA` |
| `shell_{i}_PERCRY_degradation` | `shell_{i}_PERCRY` | — | — |
| `shell_{i}_PERCRY_nuclear_import` | `shell_{i}_PERCRY` | `shell_{i}_PERCRYN` | — |
| `shell_{i}_PERCRY_nuclear_export` | `shell_{i}_PERCRYN` | `shell_{i}_PERCRY` | — |
| `shell_{i}_PERCRYN_degradation` | `shell_{i}_PERCRYN` | — | — |
| `shell_{i}_Bmal1_mRNA_transcription` | — | `shell_{i}_Bmal1_mRNA` | `shell_{i}_PERCRYN` |
| `shell_{i}_Bmal1_mRNA_degradation` | `shell_{i}_Bmal1_mRNA` | — | — |
| `shell_{i}_BMAL1_translation` | — | `shell_{i}_BMAL1` | `shell_{i}_Bmal1_mRNA` |
| `shell_{i}_BMAL1_degradation` | `shell_{i}_BMAL1` | — | — |
| `shell_{i}_BMAL1_nuclear_import` | `shell_{i}_BMAL1` | `shell_{i}_BMAL1N` | — |
| `shell_{i}_BMAL1_nuclear_export` | `shell_{i}_BMAL1N` | `shell_{i}_BMAL1` | — |
| `shell_{i}_BMAL1N_degradation` | `shell_{i}_BMAL1N` | — | — |
| `shell_{i}_CLOCKBMAL1_formation` | `shell_{i}_BMAL1N` | `shell_{i}_CLOCKBMAL1` | — |
| `shell_{i}_CLOCKBMAL1_dissociation` | `shell_{i}_CLOCKBMAL1` | `shell_{i}_BMAL1N` | — |
| `shell_{i}_CLOCKBMAL1_degradation` | `shell_{i}_CLOCKBMAL1` | — | — |
| `shell_{i}_AVP_production` | — | `shell_{i}_AVP` | `shell_{i}_PERCRY` |
| `shell_{i}_AVP_clearance` | `shell_{i}_AVP` | — | — |

#### Peripheral clocks reactions · i = 0–999

| Reaction ID | Reactant | Product | SBML modifiers |
| --- | --- | --- | --- |
| `peripheral_{i}_PerCry_mRNA_transcription` | — | `peripheral_{i}_PerCry_mRNA` | `peripheral_{i}_CLOCKBMAL1`, `periphery_FGRN`, `peripheral_{i}_PERCRYN` |
| `peripheral_{i}_PerCry_mRNA_degradation` | `peripheral_{i}_PerCry_mRNA` | — | — |
| `peripheral_{i}_PERCRY_translation` | — | `peripheral_{i}_PERCRY` | `peripheral_{i}_PerCry_mRNA` |
| `peripheral_{i}_PERCRY_degradation` | `peripheral_{i}_PERCRY` | — | — |
| `peripheral_{i}_PERCRY_nuclear_import` | `peripheral_{i}_PERCRY` | `peripheral_{i}_PERCRYN` | — |
| `peripheral_{i}_PERCRY_nuclear_export` | `peripheral_{i}_PERCRYN` | `peripheral_{i}_PERCRY` | — |
| `peripheral_{i}_PERCRYN_degradation` | `peripheral_{i}_PERCRYN` | — | — |
| `peripheral_{i}_Bmal1_mRNA_transcription` | — | `peripheral_{i}_Bmal1_mRNA` | `peripheral_{i}_PERCRYN` |
| `peripheral_{i}_Bmal1_mRNA_degradation` | `peripheral_{i}_Bmal1_mRNA` | — | — |
| `peripheral_{i}_BMAL1_translation` | — | `peripheral_{i}_BMAL1` | `peripheral_{i}_Bmal1_mRNA` |
| `peripheral_{i}_BMAL1_degradation` | `peripheral_{i}_BMAL1` | — | — |
| `peripheral_{i}_BMAL1_nuclear_import` | `peripheral_{i}_BMAL1` | `peripheral_{i}_BMAL1N` | — |
| `peripheral_{i}_BMAL1_nuclear_export` | `peripheral_{i}_BMAL1N` | `peripheral_{i}_BMAL1` | — |
| `peripheral_{i}_BMAL1N_degradation` | `peripheral_{i}_BMAL1N` | — | — |
| `peripheral_{i}_CLOCKBMAL1_formation` | `peripheral_{i}_BMAL1N` | `peripheral_{i}_CLOCKBMAL1` | — |
| `peripheral_{i}_CLOCKBMAL1_dissociation` | `peripheral_{i}_CLOCKBMAL1` | `peripheral_{i}_BMAL1N` | — |
| `peripheral_{i}_CLOCKBMAL1_degradation` | `peripheral_{i}_CLOCKBMAL1` | — | — |

#### Shared reactions

| Reaction ID | Reactant | Product | SBML modifiers |
| --- | --- | --- | --- |
| `hpa_CRH_production` | — | `hpa_CRH` | `hpa_FGRN` |
| `hpa_CRH_clearance` | `hpa_CRH` | — | — |
| `hpa_ACTH_production` | — | `hpa_ACTH` | `hpa_CRH`, `hpa_FGRN` |
| `hpa_ACTH_clearance` | `hpa_ACTH` | — | — |
| `hpa_CORT_production` | — | `hpa_CORT` | `hpa_ACTH` |
| `hpa_CORT_clearance` | `hpa_CORT` | — | — |
| `hpa_GR_mRNA_transcription` | — | `hpa_GR_mRNA` | `hpa_FGRN` |
| `hpa_GR_mRNA_degradation` | `hpa_GR_mRNA` | — | — |
| `hpa_GR_translation` | — | `hpa_GR` | `hpa_GR_mRNA` |
| `hpa_GR_degradation` | `hpa_GR` | — | — |
| `hpa_GR_binding` | `hpa_GR` | `hpa_FGR` | `hpa_CORT` |
| `hpa_FGR_nuclear_import` | `hpa_FGR` | `hpa_FGRN` | — |
| `hpa_GR_recycling` | `hpa_FGRN` | `hpa_GR` | — |
| `hpa_FGRN_unrecycled_loss` | `hpa_FGRN` | — | — |
| `periphery_F_inflow` | — | `periphery_F` | `hpa_CORT` |
| `periphery_F_outflow` | `periphery_F` | — | — |
| `periphery_GR_production` | — | `periphery_GR` | `periphery_F` |
| `periphery_GR_degradation` | `periphery_GR` | — | — |
| `periphery_GR_binding_loss` | `periphery_GR` | — | `periphery_F` |
| `periphery_FGR_formation` | — | `periphery_FGR` | `periphery_F`, `periphery_GR` |
| `periphery_FGR_nuclear_import` | `periphery_FGR` | `periphery_FGRN` | — |
| `periphery_GR_recycling` | `periphery_FGRN` | `periphery_GR` | — |

### Rate rules

None. All state derivatives are determined by reaction stoichiometry and kinetic laws.

### Other protocols

<details>

<summary>Show protocol files and inventory differences</summary>

Counts are per file. Protocols with the same state IDs, reaction IDs and rate-rule targets are grouped. Each link opens the corresponding Antimony file for the exact rate laws, inputs and events.

**96 states · 233 reactions · 0 rate rules**

SCN core 0–1. SCN shell 0–5. Peripheral clocks 0–2. Shared IDs are retained.

[small_verified/LD12](variants/small_verified/LD12/model.ant) · [small_verified/dark](variants/small_verified/dark/model.ant) · [small_verified/period30_light10](variants/small_verified/period30_light10/model.ant)

</details>

## Verification

### Current reaction files

**Format checks passed for all 4 pairs.** Antimony was compiled and compared with the paired SBML. The [export report](../../docs/validation_report.json) covers species, reaction participants, modifiers, kinetic laws, initial values, rules and events. No errors or warnings were recorded in these checks.

**All 54,796 derivative comparisons passed.** Reaction balances were compared with the [original rate rules](https://github.com/khang4dang/inflect-hpa-models/tree/dc571b4bda1428f08ae628699222a7a0134e0bdf/models/li_2023_scn_hpa_periphery) at the initial state and three seeded test states. The [balance report](../../docs/process_comparison.json) uses the absolute difference divided by one plus the absolute reference value.

| Scope | Comparisons | Largest scaled difference | Tolerance |
| --- | --- | --- | --- |
| Default model | 53,644 | 1.577e-16 | 1e-11 |
| Default and 3 additional exports | 54,796 | 1.577e-16 | 1e-11 |

**Trajectory comparisons passed.** All states were sampled every 15 minutes in CVODE. The [trajectory report](../../docs/smoke_report.json) records the largest scaled differences between formats (tolerance 1e-7) and against the original rate-rule trajectories (tolerance 1e-6).

| Protocol | States | Hours | Samples | Between formats | Against original |
| --- | --- | --- | --- | --- | --- |
| [LD12](variants/small_verified/LD12/model.ant) | 96 | 49 | 197 | 0 | 5.893e-14 |

### Extended protocol checks

The [extended comparison](../../docs/protocol_checks.json) used the same sampling interval and tolerances. Each scenario includes all dynamic states.

| Exports | Scenarios | Duration (h) | Between formats | Against original |
| --- | --- | --- | --- | --- |
| 3 | 3 | 61 | 0 | 1.087e-13 |

<!-- end generated inventory -->

### Archived numerical checks

The archived 96-state test system passed three protocols and 2,304 scalar derivative checks. The full 13,411-state implementation is listed separately in the export report.

### Remaining checks

| Check | Why it remains open and what would resolve it |
|---|---|
| Full precursor trajectory | The 61-hour comparisons cover three reduced networks of 96 states each. The earlier full-size verification job timed out. A matching 13,411-state reference run and reaction-model run are still needed across light transitions. |
| Published model identity | The equations come from an adjacent precursor. The final supplement, parameter set and generating scripts are needed to identify changes made for the 2023 paper. |
| Peripheral receptor binding | The precursor uses coefficients of 0.00329 for free receptor loss and 1 for complex formation. Both are preserved as separate processes. A shared transfer would require confirmation of the receptor scales and units. |
| Seasonal profiles in Figure 4 | The plotted hormone signal, phase origin and amplitude normalization need confirmation. A common definition is needed across seasons to compare the simulated peaks and amplitudes. |
| Schedules and recovery in Figures 6–8 | The original spreadsheet is unavailable, so the 175 tested schedules include inferred zero-shift cases. Depending on the recovery rule, 161, 164 or 175 cases were confirmed. The schedule list and persistence criterion are needed to score them consistently. |

Study-specific assumptions and original source records are listed in [metadata.json](metadata.json).

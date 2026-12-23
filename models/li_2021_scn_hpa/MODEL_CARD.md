# Li2021 — Light entrainment of the SCN circadian clock and implications for personalized alterations of corticosterone rhythms in shift work and jet lag

[Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/li_2021_scn_hpa/README.md) · [Default Antimony](model.ant) · [Default SBML](model.xml) · [Remaining questions and checks](REMAINING_CHECKS.md)

The SCN core and shell oscillators are coupled to the HPA axis through AVP.

Li Y, Androulakis IP. Light entrainment of the SCN circadian clock and implications for personalized alterations of corticosterone rhythms in shift work and jet lag. Scientific Reports. 2021;11:17929. [DOI](https://doi.org/10.1038/s41598-021-97019-7).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

[Paper comparison](#paper-comparison) · [States](#states) · [Reactions](#reactions) · [Rate rules](#rate-rules) · [Verification](#verification) · [Remaining checks](#remaining-checks)

## Model and protocol

This 23-state model combines an eight-state core oscillator, an eight-state shell oscillator, and seven HPA and receptor states. All states start at one. The defaults are `light_intensity = 0.04`, `period = 24` hours, and `photoperiod = 12` hours. The recurring light event first switches off at hour 12. Jet-lag, shift-work, and staged coupling studies use explicit protocol schedules.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

## Group records and replication

## Evidence from the study records

The November 2020 notes describe the two coupled compartments. The February 23, 2021 study compared temporary light inversions lasting 2, 4, 8 and 10 days. In some simulations, the accumulated advance approached a full cycle. Measuring only the shortest distance on a 24 h clock would conceal this behavior. The March 9 record confirms the expanded cohort of 2,404 parameter sets. The earlier 189 sets from a 20,000-point screen were an intermediate result.

The 2023 dissertation confirms the following conventions.

| Figure | Protocol or observable |
|---|---|
| 4 | VIP, AVP and CORT are displayed above the minimum plus 90% of the oscillation range. |
| 7–8 | A six-hour advance begins on displayed day 200. Recovery is defined by a phase shift exceeding 5.8 h. |
| 9 | Permanent 12 h inversion is used for CORT recovery. The phase delay index counts schedules with a rightward shift. Its reported maximum is 10. |
| 10 | The largest separation between perturbed and untreated CORT peaks is measured following an eight-day inversion. |
| 11 | After 75 days, two reversed days alternate with five normal days each week. The period criterion is 24 ± 0.05 h. |

The notes support tracking cumulative peak shifts in Figure 10. The peak pairing rule, handling of a missed crossing and required persistence of recovery were not specified in the records reviewed.

### Light schedule verification

| Schedule | Reaction model | Check |
|---|---|---|
| 6 h advance after 100 days | [Antimony](../../protocols/li_2021_scn_hpa/advance/model.ant) · [SBML](../../protocols/li_2021_scn_hpa/advance/model.xml) | Independent DOP853 trajectory over 120 days |
| 6 h advance after 200 days | [Antimony](../../protocols/li_2021_scn_hpa/day200/model.ant) · [SBML](../../protocols/li_2021_scn_hpa/day200/model.xml) | 300 days, with CORT peaks at 06:00 throughout the final 21 days |
| 8 days inverted after 100 days | [Antimony](../../protocols/li_2021_scn_hpa/transient/model.ant) · [SBML](../../protocols/li_2021_scn_hpa/transient/model.xml) | Switch back to the initial schedule at hour 2,592 |
| 2 inverted and 5 normal days per week after 75 days | [Antimony](../../protocols/li_2021_scn_hpa/weekly/model.ant) · [SBML](../../protocols/li_2021_scn_hpa/weekly/model.xml) | Inversion begins at hour 1,800 |

The [schedule check](../../protocols/li_2021_scn_hpa/check.py) verified the light state every 15 minutes. Both formats returned identical values for all 23 states in all four protocols. Across all four DOP853 checks the largest absolute difference divided by 1 + absolute reference value was below 4.21 × 10⁻⁷. Each 120-day run used 11,521 samples and the 300-day run used 28,801. The [daily peaks](../../protocols/li_2021_scn_hpa/check.json) describe the nominal parameter set. These checks do not assign a recovery time to the full cohort.

## Paper comparison

The 23 balances were checked against [Eqs. 1–24](https://doi.org/10.1038/s41598-021-97019-7), [Table 1](https://www.nature.com/articles/s41598-021-97019-7/tables/1) and [nominal.m, lines 86–160](https://github.com/IPAndroulakis/Light-SCN-HPA/blob/b539ebe473115ca2da0496bc691ffeb3ba133637/nominal.m#L86-L160). The default follows the MATLAB implementation.

| Quantity | Paper | Default export |
|---|---|---|
| Daylight and half-saturation | 1 and 50 | 0.04 and 2, giving the same fraction of 1/51 |
| Activator in Eqs. 2 and 10 | Inside the `k1b` factor | Outside the factor |
| Shell exponents, rows 34–35 | 3 and 9 | 3.0919 and 8 |
| Receptor binding, row 74 | 0.03 | 0.00329 |
| `IC50` in Eq. 21 | Omitted from Table 1 | 26.2 |
| Total nuclear loss, Eq. 24 | `0.49 × 0.57 × DRN` | `0.57 × DRN`, with 49% recycled |

The switches `printed_denominator` and `printed_nuclear_loss` affect only their respective terms. Cytoplasmic and nuclear PER/CRY have different shell rate multipliers of 1.1 and 1.05. The 72-hour baseline was checked with repeating light. Four additional light schedules are linked above.

[Source checks and numerical results](../../docs/PAPER_REVIEW.md#li2021)

## Reactions and signals

Light induction of Per/Cry transcription is represented by `PerCry_mRNA_core_light_induction`. Clock protein translation, nuclear import and export, complex formation, and turnover are resolved separately. Shell transport retains a distinct gain and loss where the two state equations use different scaling factors. VIP and AVP each have production and clearance reactions. AVP modulates `CRH_clearance`, linking the clock to HPA signaling.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets.

- Clock transcripts/proteins, VIP and AVP
- CRH, ACTH, rodent corticosterone and receptor states

<!-- begin generated inventory -->

## Default model inventory

| States | Reaction species | Reactions | Rate rules | Assignment rules | Events |
| --- | --- | --- | --- | --- | --- |
| 23 | 23 | 59 | 0 | 0 | 1 |

Each state is counted once. Rate-rule targets are included in the state count. Assignment rules compute derived quantities, and events apply scheduled changes.

### States

| State ID | Initial value | Updated by |
| --- | --- | --- |
| `PerCry_mRNA_core` | 1 | Reactions |
| `PER_CRY_core` | 1 | Reactions |
| `nucPER_CRY_core` | 1 | Reactions |
| `Bmal1_mRNA_core` | 1 | Reactions |
| `BMAL1_core` | 1 | Reactions |
| `nucBMAL1_core` | 1 | Reactions |
| `CLOCK_BMAL1_core` | 1 | Reactions |
| `VIP` | 1 | Reactions |
| `PerCry_mRNA_shell` | 1 | Reactions |
| `PER_CRY_shell` | 1 | Reactions |
| `nucPER_CRY_shell` | 1 | Reactions |
| `Bmal1_mRNA_shell` | 1 | Reactions |
| `BMAL1_shell` | 1 | Reactions |
| `nucBMAL1_shell` | 1 | Reactions |
| `CLOCK_BMAL1_shell` | 1 | Reactions |
| `AVP` | 1 | Reactions |
| `CRH` | 1 | Reactions |
| `ACTH` | 1 | Reactions |
| `CORT` | 1 | Reactions |
| `GRmRNA` | 1 | Reactions |
| `GR` | 1 | Reactions |
| `DR` | 1 | Reactions |
| `DRN` | 1 | Reactions |

### Reactions

A dash marks an empty role. Modifiers influence the rate without being consumed. Kinetic laws are listed by reaction ID in [model.ant](model.ant).

| Reaction ID | Reactant | Product | SBML modifiers |
| --- | --- | --- | --- |
| `PerCry_mRNA_core_light_induction` | — | `PerCry_mRNA_core` | — |
| `PerCry_mRNA_core_transcription` | — | `PerCry_mRNA_core` | `CLOCK_BMAL1_core`, `VIP`, `nucPER_CRY_core` |
| `PerCry_mRNA_core_decay` | `PerCry_mRNA_core` | — | — |
| `Bmal1_mRNA_core_transcription` | — | `Bmal1_mRNA_core` | `nucPER_CRY_core` |
| `Bmal1_mRNA_core_decay` | `Bmal1_mRNA_core` | — | — |
| `PER_CRY_core_translation` | — | `PER_CRY_core` | `PerCry_mRNA_core` |
| `PER_CRY_core_nuclear_import` | `PER_CRY_core` | `nucPER_CRY_core` | — |
| `PER_CRY_core_nuclear_export` | `nucPER_CRY_core` | `PER_CRY_core` | — |
| `BMAL1_core_translation` | — | `BMAL1_core` | `Bmal1_mRNA_core` |
| `BMAL1_core_nuclear_import` | `BMAL1_core` | `nucBMAL1_core` | — |
| `BMAL1_core_nuclear_export` | `nucBMAL1_core` | `BMAL1_core` | — |
| `CLOCK_BMAL1_core_formation` | `nucBMAL1_core` | `CLOCK_BMAL1_core` | — |
| `CLOCK_BMAL1_core_dissociation` | `CLOCK_BMAL1_core` | `nucBMAL1_core` | — |
| `PER_CRY_core_degradation` | `PER_CRY_core` | — | — |
| `nucPER_CRY_core_degradation` | `nucPER_CRY_core` | — | — |
| `BMAL1_core_degradation` | `BMAL1_core` | — | — |
| `nucBMAL1_core_degradation` | `nucBMAL1_core` | — | — |
| `CLOCK_BMAL1_core_degradation` | `CLOCK_BMAL1_core` | — | — |
| `PerCry_mRNA_shell_transcription` | — | `PerCry_mRNA_shell` | `CLOCK_BMAL1_shell`, `VIP`, `nucPER_CRY_shell` |
| `PerCry_mRNA_shell_decay` | `PerCry_mRNA_shell` | — | — |
| `Bmal1_mRNA_shell_transcription` | — | `Bmal1_mRNA_shell` | `nucPER_CRY_shell` |
| `Bmal1_mRNA_shell_decay` | `Bmal1_mRNA_shell` | — | — |
| `PER_CRY_shell_translation` | — | `PER_CRY_shell` | `PerCry_mRNA_shell` |
| `PER_CRY_shell_nuclear_import_loss` | `PER_CRY_shell` | — | — |
| `PER_CRY_shell_nuclear_import_gain` | — | `nucPER_CRY_shell` | `PER_CRY_shell` |
| `PER_CRY_shell_nuclear_export_loss` | `nucPER_CRY_shell` | — | — |
| `PER_CRY_shell_nuclear_export_gain` | — | `PER_CRY_shell` | `nucPER_CRY_shell` |
| `BMAL1_shell_translation` | — | `BMAL1_shell` | `Bmal1_mRNA_shell` |
| `BMAL1_shell_nuclear_import_loss` | `BMAL1_shell` | — | — |
| `BMAL1_shell_nuclear_import_gain` | — | `nucBMAL1_shell` | `BMAL1_shell` |
| `BMAL1_shell_nuclear_export_loss` | `nucBMAL1_shell` | — | — |
| `BMAL1_shell_nuclear_export_gain` | — | `BMAL1_shell` | `nucBMAL1_shell` |
| `CLOCK_BMAL1_shell_formation_loss` | `nucBMAL1_shell` | — | — |
| `CLOCK_BMAL1_shell_formation_gain` | — | `CLOCK_BMAL1_shell` | `nucBMAL1_shell` |
| `CLOCK_BMAL1_shell_dissociation_loss` | `CLOCK_BMAL1_shell` | — | — |
| `CLOCK_BMAL1_shell_dissociation_gain` | — | `nucBMAL1_shell` | `CLOCK_BMAL1_shell` |
| `PER_CRY_shell_degradation` | `PER_CRY_shell` | — | — |
| `nucPER_CRY_shell_degradation` | `nucPER_CRY_shell` | — | — |
| `BMAL1_shell_degradation` | `BMAL1_shell` | — | — |
| `nucBMAL1_shell_degradation` | `nucBMAL1_shell` | — | — |
| `CLOCK_BMAL1_shell_degradation` | `CLOCK_BMAL1_shell` | — | — |
| `VIP_production` | — | `VIP` | `PER_CRY_core` |
| `VIP_clearance` | `VIP` | — | — |
| `AVP_production` | — | `AVP` | `PER_CRY_shell` |
| `AVP_clearance` | `AVP` | — | — |
| `CRH_production` | — | `CRH` | `DRN` |
| `CRH_clearance` | `CRH` | — | `AVP` |
| `ACTH_production` | — | `ACTH` | `CRH`, `DRN` |
| `ACTH_clearance` | `ACTH` | — | — |
| `CORT_production` | — | `CORT` | `ACTH` |
| `CORT_clearance` | `CORT` | — | — |
| `GRmRNA_transcription` | — | `GRmRNA` | `DRN` |
| `GRmRNA_decay` | `GRmRNA` | — | — |
| `GR_translation` | — | `GR` | `GRmRNA` |
| `GR_corticosterone_binding` | `GR` | `DR` | `CORT` |
| `GR_degradation` | `GR` | — | — |
| `DR_nuclear_import` | `DR` | `DRN` | — |
| `GR_recycling` | `DRN` | `GR` | — |
| `DRN_turnover` | `DRN` | — | — |

### Rate rules

None. All state derivatives are determined by reaction stoichiometry and kinetic laws.

## Verification

### Current reaction files

**Format checks passed for the default pair.** Antimony was compiled and compared with the paired SBML. The [export report](../../docs/validation_report.json) covers species, reaction participants, modifiers, kinetic laws, initial values, rules and events. No errors or warnings were recorded in these checks.

**All 92 derivative comparisons passed.** Reaction balances were compared with the [original rate rules](https://github.com/khang4dang/inflect-mechanistic-models/tree/dc571b4bda1428f08ae628699222a7a0134e0bdf/models/li_2021_scn_hpa) at the initial state and three seeded test states. The [balance report](../../docs/process_comparison.json) uses the absolute difference divided by one plus the absolute reference value.

| Scope | Comparisons | Largest scaled difference | Tolerance |
| --- | --- | --- | --- |
| Default model | 92 | 1.634e-16 | 1e-11 |

**Trajectory comparisons passed.** All states were sampled every 15 minutes in CVODE. The [trajectory report](../../docs/smoke_report.json) records the largest scaled differences between formats (tolerance 1e-7) and against the original rate-rule trajectories (tolerance 1e-6).

| Protocol | States | Hours | Samples | Between formats | Against original |
| --- | --- | --- | --- | --- | --- |
| Default model | 23 | 24 | 97 | 0 | 2.512e-14 |

### Extended protocol checks

The [extended comparison](../../docs/protocol_checks.json) used the same sampling interval and tolerances. Each scenario includes all dynamic states.

| Exports | Scenarios | Duration (h) | Between formats | Against original |
| --- | --- | --- | --- | --- |
| 1 | 1 | 72 | 0 | 1.063e-13 |

<!-- end generated inventory -->

### Archived numerical checks

The archived implementation passed 60 derivative fixtures, with maximum scaled error 8.338e-16. The nominal DOP853/Radau comparison had maximum scaled error 4.1095e-8. Nominal Antimony/SBML transport was also executed.

### Remaining checks

The [detailed review](REMAINING_CHECKS.md) explains how each discrepancy affects the paper’s main conclusions and which evidence would resolve it.

| Check | Why it remains open and what would resolve it |
|---|---|
| Population transfer | All four nominal light schedules agreed with independent DOP853 integration. Population recovery still depends on the peak and time-origin conventions. |
| Equation versions | The binding coefficient is 0.03 in the printed table and 0.00329 in the recovered code. The transcription denominator and nuclear receptor loss also differ. Each figure needs to be matched to the equations used to generate it. |
| Figures 4 and 7 | Figure 4 identifies VIP, AVP and CORT. Its threshold is the minimum plus 90% of the range. The [actogram code](https://github.com/IPAndroulakis/Light-SCN-HPA/blob/b539ebe473115ca2da0496bc691ffeb3ba133637/actogram_yl.m#L20-L68) uses 90% of the maximum plus 10% of the mean. Figure 7 advances light by six hours on displayed day 200. The plotting arrays and the time origin after 1,200 hours of settling are needed to align both figures. |
| Population recovery after light shifts | The archived source replay recovered all 2,404 recovery values. Only 421 independent estimates agreed within 0.1 day. Phase wrapping, missing crossings and the required duration of recovery need to be fixed before the refined trajectories are rescored. |

Study-specific assumptions and original source records are listed in [metadata.json](metadata.json).

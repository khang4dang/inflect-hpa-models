# Li2024 — Computational modeling of the synergistic role of GCN2 and the HPA axis in regulating the integrated stress response in the central circadian timing system

[Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/li_2024_gcn2_hpa/README.md) · [Default Antimony](model.ant) · [Default SBML](model.xml) · [Remaining questions and checks](REMAINING_CHECKS.md)

The integrated stress response is coupled to the neuronal clock and HPA axis through GCN2 signaling.

Li Y, Lu L, Levy JL, Anthony TG, Androulakis IP. Computational modeling of the synergistic role of GCN2 and the HPA axis in regulating the integrated stress response in the central circadian timing system. Physiological Genomics. 2024;56(8):531–543. [DOI](https://doi.org/10.1152/physiolgenomics.00030.2024).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

[Paper comparison](#paper-comparison) · [States](#states) · [Reactions](#reactions) · [Rate rules](#rate-rules) · [Verification](#verification) · [Remaining checks](#remaining-checks)

## Model and protocol

The default model contains 500 synthetic neurons with eleven states each and seven shared HPA and receptor states, giving 5,507 states. The published denominator and an alternative are provided separately.

In both 48-hour examples, the GCN2 pool changes to 20 at hour 12. The stress input rises from 2 to 5 at hour 18 and returns to 2 at hour 21. At hour 24 the eIF2α pool changes to 7.5 and stress returns to 1. At hour 30 light and ATF4 degradation are switched off. At hour 36 neurons are uncoupled and stress returns to 2. Light and self-coupling resume at hour 42. The initial mutual coupling is not restored. Stress returns to 1 at hour 48.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

## Group records and replication

## Evidence from the study records

The March 2023 notes and Chapter 4 of Yannuo Li’s May 2023 dissertation describe a single neuronal population. Core and shell neurons share the same equations, with local coupling by distance. The uncoupled, self-coupled and mutually coupled experiments differ in which transmitter signals reach each neuron. The reviewed records do not provide the final 500 neuronal positions, cell-specific parameter samples or starting states.

| Question | Study records | Interpretation for replication |
|---|---|---|
| How much GCN2 was present? | Dissertation Table A4 gives 20 nM. The [published supplement](https://doi.org/10.6084/m9.figshare.25805098.v1) gives 10 nM in Table S1, row 2. | The nominal published pool is 10 nM. A change to 20 nM doubles it. |
| What constitutes a knockout? | The March 10 note assigns 10% of nominal to both knockout labels. Dissertation Figure 25 distinguishes half the nominal amount from zero. | With the published pool, the half and full knockouts correspond to 5 and 0 nM. |
| When was the pool changed? | The March 27 pilot changed the GCN2 pool on day 9 after initial settling. Dissertation Figure 26 tracks how the period changes as oscillations damp in darkness. | The pilot explains why successive peak intervals were followed. Its onset time remains specific to that experiment. |
| Which clock constants changed? | Table A4 gives 0.30 for PER–CRY formation. Final Table S1, row 23 gives 0.33. Both tables give 2.16 nM³ for Bmal1 activation and an exponent of 3. | The model uses 0.33 before cell variation. The units support adding 2.16 directly to the cube of nuclear PER–CRY in the [published-equation variant](variants/full500/literal_supplement_combined/model.ant). |
| How was stress scaled? | Dissertation Eq. 7 multiplies CRH production by stress and kp1. Supplementary Eq. 16 adds ks. | With Table S1 values the coefficient multiplying stress is 0.6 × 0.38 = 0.228. A conversion for the coefficient varied in the main article is unspecified. |
| When was light advanced? | Dissertation Figure 27 describes 20 days on a 12 h light and 12 h dark cycle followed by a six-hour advance on day 21 for the actograms. The waveform panels place the shift at 1,200 h. | The two time references are recorded separately. The 48 h example checks the switching behavior. |

## Paper comparison

**For the published Bmal1 equation, use the 500-cell [Antimony](variants/full500/literal_supplement_combined/model.ant) or [SBML](variants/full500/literal_supplement_combined/model.xml) variant.** [Supplementary Eq. 12 and Table S1, rows 30–31](https://doi.org/10.6084/m9.figshare.25805098.v1) give `k4b + PCn^r`, with nominal `k4b = 2.16 nM³` and `r = 3`. The [earlier MATLAB equations](https://github.com/IPAndroulakis/SCN_HPA_photoperiod/blob/be22e68b9d5dd1272824f4ad1733937a013e483a/Probablity_dependent_model_properties.m#L573-L609) use the same form. The default named `inherited_clock_hypothesis` tests `k4b^r + PCn^r`. At nominal parameters and nuclear PER/CRY of 1, the two activation fractions are 0.3165 and 0.0903, respectively.

All 64 Table S1 entries were mapped across the 24 exports. After applying the 20 cell-specific multipliers, one explicit override remains. Every example uses feedback strength `kfb = 0.05`, while row 13 lists 0. The receptor and transcript start at 540.7 and 25.8. The other starting values and the neuronal geometry are reconstruction inputs.

Both 500-cell files use a short intervention schedule. The six-hour light advance occurs within 48 hours. The [study](https://doi.org/10.1152/physiolgenomics.00030.2024) places the advance on day 21 in supplementary Section 1.2.1. Section 1.2.2 places both pulse experiments in constant darkness. The reduced-network light-pulse test uses darkness and the stress-pulse test uses a light/dark cycle.

[Source checks and numerical results](../../docs/PAPER_REVIEW.md#li2024)

## Reactions and signals

Each neuron has reactions for GCN2 activation and deactivation, eIF2α phosphorylation and dephosphorylation, and ATF4 synthesis and degradation. For example, `cell0_GCN2_active_activation` and `cell0_eIF2a_P_phosphorylation` identify two steps in the first neuron. Assignment rules compute the coupling signals. Hormone production, clearance, receptor binding, nuclear import, and recycling are represented in the shared HPA subsystem.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets. The [variants](variants/) directory contains additional protocols.

- Neuronal clock and integrated-stress-response states
- CRH, ACTH, corticosterone and receptor states

<!-- begin generated inventory -->

## Default model inventory

| States | Reaction species | Reactions | Rate rules | Assignment rules | Events |
| --- | --- | --- | --- | --- | --- |
| 5,507 | 5,507 | 13,013 | 0 | 501 | 8 |

Each state is counted once. Rate-rule targets are included in the state count. Assignment rules compute derived quantities, and events apply scheduled changes.

### Cell index

Replace `{i}` with any integer in the inclusive range shown. For example, `cell{i}_GCN2_active` starts with `cell0_GCN2_active`. Each link opens a complete list of individual identifiers.

| Population | Cells | States per cell | Reactions per cell | All IDs by cell index |
| --- | --- | --- | --- | --- |
| Neurons | 500 | 11 | 26 | [0–199](inventory/cell-0-199.md) · [200–399](inventory/cell-200-399.md) · [400–499](inventory/cell-400-499.md) |

### States

#### Neurons states · i = 0–499

| State ID | Initial value | Updated by |
| --- | --- | --- |
| `cell{i}_GCN2_active` | 0 | Reactions |
| `cell{i}_eIF2a_P` | 0 | Reactions |
| `cell{i}_ATF4` | 0 | Reactions |
| `cell{i}_V` | 1 | Reactions |
| `cell{i}_PerCry_mRNA` | 1 | Reactions |
| `cell{i}_PER_CRY` | 1 | Reactions |
| `cell{i}_nuclear_PER_CRY` | 1 | Reactions |
| `cell{i}_Bmal1_mRNA` | 1 | Reactions |
| `cell{i}_BMAL1` | 1 | Reactions |
| `cell{i}_nuclear_BMAL1` | 1 | Reactions |
| `cell{i}_CLOCK_BMAL1` | 1 | Reactions |

#### Shared states

| State ID | Initial value | Updated by |
| --- | --- | --- |
| `CRH` | 1 | Reactions |
| `ACTH` | 1 | Reactions |
| `CORT` | 1 | Reactions |
| `receptor_mRNA` | 25.8 | Reactions |
| `receptor` | 540.7 | Reactions |
| `DR` | 0 | Reactions |
| `DRN` | 0 | Reactions |

### Reactions

A dash marks an empty role. Modifiers influence the rate without being consumed. Kinetic laws are listed by reaction ID in [model.ant](model.ant).

#### Neurons reactions · i = 0–499

| Reaction ID | Reactant | Product | SBML modifiers |
| --- | --- | --- | --- |
| `cell{i}_PerCry_mRNA_transcription` | — | `cell{i}_PerCry_mRNA` | `cell{i}_CLOCK_BMAL1`, `cell{i}_ATF4`, `cell{i}_nuclear_PER_CRY` |
| `cell{i}_PerCry_mRNA_degradation` | `cell{i}_PerCry_mRNA` | — | — |
| `cell{i}_PerCry_mRNA_light_induction` | — | `cell{i}_PerCry_mRNA` | — |
| `cell{i}_PER_CRY_translation` | — | `cell{i}_PER_CRY` | `cell{i}_PerCry_mRNA` |
| `cell{i}_PER_CRY_degradation` | `cell{i}_PER_CRY` | — | — |
| `cell{i}_PER_CRY_nuclear_import` | `cell{i}_PER_CRY` | `cell{i}_nuclear_PER_CRY` | — |
| `cell{i}_PER_CRY_nuclear_export` | `cell{i}_nuclear_PER_CRY` | `cell{i}_PER_CRY` | — |
| `cell{i}_nuclear_PER_CRY_degradation` | `cell{i}_nuclear_PER_CRY` | — | — |
| `cell{i}_Bmal1_mRNA_transcription` | — | `cell{i}_Bmal1_mRNA` | `cell{i}_nuclear_PER_CRY` |
| `cell{i}_Bmal1_mRNA_degradation` | `cell{i}_Bmal1_mRNA` | — | — |
| `cell{i}_BMAL1_translation` | — | `cell{i}_BMAL1` | `cell{i}_Bmal1_mRNA` |
| `cell{i}_BMAL1_degradation` | `cell{i}_BMAL1` | — | — |
| `cell{i}_BMAL1_nuclear_import` | `cell{i}_BMAL1` | `cell{i}_nuclear_BMAL1` | — |
| `cell{i}_BMAL1_nuclear_export` | `cell{i}_nuclear_BMAL1` | `cell{i}_BMAL1` | — |
| `cell{i}_nuclear_BMAL1_degradation` | `cell{i}_nuclear_BMAL1` | — | — |
| `cell{i}_CLOCK_BMAL1_formation` | `cell{i}_nuclear_BMAL1` | `cell{i}_CLOCK_BMAL1` | — |
| `cell{i}_CLOCK_BMAL1_dissociation` | `cell{i}_CLOCK_BMAL1` | `cell{i}_nuclear_BMAL1` | — |
| `cell{i}_CLOCK_BMAL1_degradation` | `cell{i}_CLOCK_BMAL1` | — | — |
| `cell{i}_GCN2_active_activation` | — | `cell{i}_GCN2_active` | — |
| `cell{i}_GCN2_active_deactivation` | `cell{i}_GCN2_active` | — | — |
| `cell{i}_eIF2a_P_phosphorylation` | — | `cell{i}_eIF2a_P` | `cell{i}_GCN2_active` |
| `cell{i}_eIF2a_P_dephosphorylation` | `cell{i}_eIF2a_P` | — | — |
| `cell{i}_ATF4_synthesis` | — | `cell{i}_ATF4` | `cell{i}_eIF2a_P` |
| `cell{i}_ATF4_degradation` | `cell{i}_ATF4` | — | — |
| `cell{i}_V_production` | — | `cell{i}_V` | `CORT`, `cell{i}_PER_CRY` |
| `cell{i}_V_clearance` | `cell{i}_V` | — | — |

#### Shared reactions

| Reaction ID | Reactant | Product | SBML modifiers |
| --- | --- | --- | --- |
| `CRH_production` | — | `CRH` | `DRN` |
| `CRH_clearance` | `CRH` | — | — |
| `ACTH_production` | — | `ACTH` | `CRH`, `DRN` |
| `ACTH_clearance` | `ACTH` | — | — |
| `CORT_production` | — | `CORT` | `ACTH` |
| `CORT_clearance` | `CORT` | — | — |
| `receptor_mRNA_transcription` | — | `receptor_mRNA` | `DRN` |
| `receptor_mRNA_degradation` | `receptor_mRNA` | — | — |
| `receptor_translation` | — | `receptor` | `receptor_mRNA` |
| `receptor_degradation` | `receptor` | — | — |
| `receptor_binding` | `receptor` | `DR` | `CORT` |
| `DR_nuclear_import` | `DR` | `DRN` | — |
| `receptor_recycling` | `DRN` | `receptor` | — |

### Rate rules

None. All state derivatives are determined by reaction stoichiometry and kinetic laws.

### Other protocols

<details>

<summary>Show protocol files and inventory differences</summary>

Counts are per file. Protocols with the same state IDs, reaction IDs and rate-rule targets are grouped. Each link opens the corresponding Antimony file for the exact rate laws, inputs and events.

**5,507 states · 13,013 reactions · 0 rate rules**

Identifiers match the default model.

[full500/literal_supplement_combined](variants/full500/literal_supplement_combined/model.ant)

**40 states · 91 reactions · 0 rate rules**

Neurons 0–2. Shared IDs are retained.

[small_events/inherited_clock_hypothesis_coupling_changes](variants/small_events/inherited_clock_hypothesis_coupling_changes/model.ant) · [small_events/inherited_clock_hypothesis_jetlag](variants/small_events/inherited_clock_hypothesis_jetlag/model.ant) · [small_events/inherited_clock_hypothesis_light_pulse](variants/small_events/inherited_clock_hypothesis_light_pulse/model.ant) · [small_events/inherited_clock_hypothesis_pool_changes](variants/small_events/inherited_clock_hypothesis_pool_changes/model.ant) · [small_events/inherited_clock_hypothesis_stress_pulse](variants/small_events/inherited_clock_hypothesis_stress_pulse/model.ant) · [small_events/literal_supplement_coupling_changes](variants/small_events/literal_supplement_coupling_changes/model.ant) · [small_events/literal_supplement_jetlag](variants/small_events/literal_supplement_jetlag/model.ant) · [small_events/literal_supplement_light_pulse](variants/small_events/literal_supplement_light_pulse/model.ant) · [small_events/literal_supplement_pool_changes](variants/small_events/literal_supplement_pool_changes/model.ant) · [small_events/literal_supplement_stress_pulse](variants/small_events/literal_supplement_stress_pulse/model.ant) · [small_network/inherited_clock_hypothesis_mutual_DD_inactive](variants/small_network/inherited_clock_hypothesis_mutual_DD_inactive/model.ant) · [small_network/inherited_clock_hypothesis_mutual_LD_active](variants/small_network/inherited_clock_hypothesis_mutual_LD_active/model.ant) · [small_network/inherited_clock_hypothesis_self_DD_inactive](variants/small_network/inherited_clock_hypothesis_self_DD_inactive/model.ant) · [small_network/inherited_clock_hypothesis_self_LD_active](variants/small_network/inherited_clock_hypothesis_self_LD_active/model.ant) · [small_network/inherited_clock_hypothesis_uncoupled_DD_inactive](variants/small_network/inherited_clock_hypothesis_uncoupled_DD_inactive/model.ant) · [small_network/inherited_clock_hypothesis_uncoupled_LD_active](variants/small_network/inherited_clock_hypothesis_uncoupled_LD_active/model.ant) · [small_network/literal_supplement_mutual_DD_inactive](variants/small_network/literal_supplement_mutual_DD_inactive/model.ant) · [small_network/literal_supplement_mutual_LD_active](variants/small_network/literal_supplement_mutual_LD_active/model.ant) · [small_network/literal_supplement_self_DD_inactive](variants/small_network/literal_supplement_self_DD_inactive/model.ant) · [small_network/literal_supplement_self_LD_active](variants/small_network/literal_supplement_self_LD_active/model.ant) · [small_network/literal_supplement_uncoupled_DD_inactive](variants/small_network/literal_supplement_uncoupled_DD_inactive/model.ant) · [small_network/literal_supplement_uncoupled_LD_active](variants/small_network/literal_supplement_uncoupled_LD_active/model.ant)

</details>

## Verification

### Current reaction files

**Format checks passed for all 24 pairs.** Antimony was compiled and compared with the paired SBML. The [export report](../../docs/validation_report.json) covers species, reaction participants, modifiers, kinetic laws, initial values, rules and events. No errors or warnings were recorded in these checks.

**All 47,576 derivative comparisons passed.** Reaction balances were compared with the [original rate rules](https://github.com/khang4dang/inflect-mechanistic-models/tree/dc571b4bda1428f08ae628699222a7a0134e0bdf/models/li_2024_gcn2_hpa) at the initial state and three seeded test states. The [balance report](../../docs/process_comparison.json) uses the absolute difference divided by one plus the absolute reference value.

| Scope | Comparisons | Largest scaled difference | Tolerance |
| --- | --- | --- | --- |
| Default model | 22,028 | 1.528e-16 | 1e-11 |
| Default and 23 additional exports | 47,576 | 1.528e-16 | 1e-11 |

**Trajectory comparisons passed.** All states were sampled every 15 minutes in CVODE. The [trajectory report](../../docs/smoke_report.json) records the largest scaled differences between formats (tolerance 1e-7) and against the original rate-rule trajectories (tolerance 1e-6).

| Protocol | States | Hours | Samples | Between formats | Against original |
| --- | --- | --- | --- | --- | --- |
| [inherited_clock_hypothesis_pool_changes](variants/small_events/inherited_clock_hypothesis_pool_changes/model.ant) | 40 | 48 | 193 | 0 | 3.343e-13 |

### Extended protocol checks

The [extended comparison](../../docs/protocol_checks.json) used the same sampling interval and tolerances. Each scenario includes all dynamic states.

| Exports | Scenarios | Duration (h) | Between formats | Against original |
| --- | --- | --- | --- | --- |
| 22 | 22 | 48 | 0 | 3.798e-13 |

<!-- end generated inventory -->

### Archived numerical checks

Two full 500-cell archived exports passed comparisons for all 5,507 state trajectories, with maximum scaled difference about 2.30e-9. The archived transport checks cover 24 representative full and reduced-network cases.

### Full intervention check

[Both 500-cell formulations](comparison/full.py) were evaluated for 48 hours with the same synthetic neuronal population. The [published equation](variants/full500/literal_supplement_combined/model.ant) uses the unpowered constant. The [default hypothesis](model.ant) raises it to the third power. Regeneration from Antimony reproduced the paired SBML in each case.

The exported reaction expressions and stoichiometry were evaluated against a separate implementation of the equations with tighter integration tolerances. Eight scheduled events changed light, pools, stress, degradation or coupling. All 2,518 event assignments per formulation were included. Each trajectory was sampled every 15 minutes with eight additional pre-event measurements. The [numerical report](comparison/full.json) records the differences divided by one plus the absolute reference value.

| Denominator term | States | State comparisons | Maximum scaled difference |
|---|---:|---:|---:|
| k4b | 5,507 | 1,106,907 | 8.80 × 10⁻⁹ |
| k4b³ | 5,507 | 1,106,907 | 8.65 × 10⁻⁹ |

The 48 h protocol tests the exported interventions. The paper comparisons use the longer experiments described in the [simulation notes](comparison/NOTES.md).

### Remaining checks

The [detailed review](REMAINING_CHECKS.md) explains how each discrepancy affects the paper’s main conclusions and which evidence would resolve it.

| Check | Why it remains open and what would resolve it |
|---|---|
| Clock equation and stress input | The supplement specifies the unpowered constant in Eq. 12. The actual simulation files are needed to identify the form used for each figure. Supplementary Eq. 16 gives an effective coefficient of ks × kp1 = 0.6 × 0.38 = 0.228. The conversion to the single coefficient in main Eq. 12 needs confirmation for the parameter sweep. |
| Neuronal population and waveforms | The 500-cell population is synthetic. The original neuron parameters, geometry and initial states are needed to match individual traces in Figure 2. Only the knockout under the powered equation passed the Figure 3 waveform check. None of the 300 draws per equation passed the Figure 9 timing screen. |
| Long-term recurring stress | Of 32 archived 2,400-hour cases, nine failed numerical checks. The other 23 missed the timing target of ZT12 ± 2 hours for the final five peaks. Numerical convergence and agreement with the timing target must be assessed separately. |

Study-specific assumptions and original source records are listed in [metadata.json](metadata.json).

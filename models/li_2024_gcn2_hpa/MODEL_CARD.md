# Li2024 — Computational modeling of the synergistic role of GCN2 and the HPA axis in regulating the integrated stress response in the central circadian timing system

The integrated stress response is coupled to the neuronal clock and HPA axis through GCN2 signaling.

Li Y, Lu L, Levy JL, Anthony TG, Androulakis IP. Computational modeling of the synergistic role of GCN2 and the HPA axis in regulating the integrated stress response in the central circadian timing system. Physiological Genomics. 2024;56(8):531–543. [DOI](https://doi.org/10.1152/physiolgenomics.00030.2024).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

[States](#states) · [Reactions](#reactions) · [Rate rules](#rate-rules) · [Verification](#verification) · [Remaining checks](#remaining-checks)

## Model and protocol

The default inherited-clock model contains 500 synthetic neurons with eleven states each and seven shared HPA and receptor states, giving 5,507 states. The literal-clock and inherited-clock formulations are separate variants based on the final journal article and revised supplement.

The 48-hour protocol uses events to change the GCN2 pool at hour 12, apply stress from hours 18 to 21, change the eIF2α pool at hour 24, and set ATF4 degradation to zero at hour 30. Neurons are uncoupled at hour 36 and recoupled at hour 42. The light and stress schedule ends at hour 48.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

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

**All 47,576 derivative comparisons passed.** Reaction balances were compared with the [original rate rules](https://github.com/khang4dang/inflect-hpa-models/tree/dc571b4bda1428f08ae628699222a7a0134e0bdf/models/li_2024_gcn2_hpa) at the initial state and three seeded test states. The [balance report](../../docs/process_comparison.json) uses the absolute difference divided by one plus the absolute reference value.

| Scope | Comparisons | Largest scaled difference | Tolerance |
| --- | --- | --- | --- |
| Default model | 22,028 | 1.528e-16 | 1e-11 |
| Default and 23 additional exports | 47,576 | 1.528e-16 | 1e-11 |

**Trajectory comparisons passed.** All states were sampled every 15 minutes in CVODE. The [trajectory report](../../docs/smoke_report.json) records the largest scaled differences between formats (tolerance 1e-7) and against the original rate-rule trajectories (tolerance 1e-6).

| Protocol | States | Hours | Samples | Between formats | Against original |
| --- | --- | --- | --- | --- | --- |
| [inherited_clock_hypothesis_pool_changes](variants/small_events/inherited_clock_hypothesis_pool_changes/model.ant) | 40 | 48 | 193 | 0 | 3.343e-13 |

<!-- end generated inventory -->

### Archived numerical checks

Two full 500-cell archived exports passed comparisons for all 5,507 state trajectories, with maximum scaled difference about 2.30e-9. The archived transport checks cover 24 representative full and reduced-network cases.

### Remaining checks

| Check | Why it remains open and what would resolve it |
|---|---|
| Full 500-cell intervention trajectory | The current 48-hour comparison covers a 40-state pool-change protocol. Both full 5,507-state formulations need all-state comparisons through the combined stress, pool and coupling events. The two archived full-size checks used the earlier implementation. |
| Clock equation and stress input | The Bmal1 denominator is given as `k4b + PCn^r` in the supplement and `k4b^r + PCn^r` in the earlier clock model. The executed expression and the mapping from the main-text stress coefficient to `ks*kp1` need confirmation for each protocol. |
| Neuronal population and waveforms | The 500-cell population is synthetic. The original neuron parameters, geometry and initial states are needed to match individual traces in Figure 2. Only one of six archived Figure 3 waveform comparisons passed. |
| Long-term recurring stress | Of 32 archived 2,400-hour cases, nine failed numerical checks. The other 23 missed the timing target of ZT12 ± 2 hours for the final five peaks. Numerical convergence and agreement with the timing target must be assessed separately. |

Study-specific assumptions and original source records are listed in [metadata.json](metadata.json).

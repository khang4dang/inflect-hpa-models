# Li2022 — Light-induced synchronization of the SCN coupled oscillators and implications for entraining the HPA axis

[Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/li_2022_scn_hpa/README.md) · [Default Antimony](model.ant) · [Default SBML](model.xml) · [Remaining questions and checks](REMAINING_CHECKS.md)

A fixed network of 800 SCN neurons drives the HPA axis through the mean AVP signal from the shell.

Li Y, Androulakis IP. Light-induced synchronization of the SCN coupled oscillators and implications for entraining the HPA axis. Frontiers in Endocrinology. 2022;13:960351. [DOI](https://doi.org/10.3389/fendo.2022.960351).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

[Paper comparison](#paper-comparison) · [States](#states) · [Reactions](#reactions) · [Rate rules](#rate-rules) · [Verification](#verification) · [Remaining checks](#remaining-checks)

## Model and protocol

The 6,407 states comprise eight states per neuron across 200 core and 600 shell neurons, plus seven shared HPA and receptor states. All states start at one. The default 12-hour light and 12-hour dark cycle begins at dawn with light intensity 1 and `kc = 1/150`. A smaller [example](examples/) contains two core neurons, six shell neurons, and 71 states.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

## Group records and replication

## Evidence from the study records

The September 2021 prototype already used cytoplasmic PER–CRY protein to drive VIP production. In the core feedback term, the VIP signal was halved only in the numerator. Both choices were retained in the [published MATLAB equations](https://github.com/IPAndroulakis/SCN_HPA_photoperiod/blob/be22e68b9d5dd1272824f4ad1733937a013e483a/Probablity_dependent_model_properties.m#L556-L580).

The prototype used ten core positions, an initial vector of eight values and a zero distance threshold. Under its strict distance test, no neighbors qualify and the average has a zero denominator. Its parameter multipliers span 0.975–1. The later 200-core and 600-shell network is supported by the dissertation and the released code. The later multiplier range of 0.955–1.015 was retained for replication.

The manuscript draft defines phase relative to midnight at the 50th peak, period from the mean interpeak interval and synchrony over 50 days. The MATLAB phase calculation uses the last detected peak. These definitions can select different peaks in a free-running simulation. The study records reviewed did not establish a numerical convergence threshold or resolve the weak-coupling coefficient in Figure 7.

### Full fixed-network trajectory

The [49-hour trajectory check](comparison/full.py) evaluated the kinetic laws and stoichiometry of all 16,014 SBML reactions. The [MathML evaluator](../../scripts/fixed_network.py) groups reactions with matching arithmetic and applies the weighted coupling rules as a sparse matrix. The [independent NumPy model](../../reference/li2022/reference.py) was integrated on the same 12-hour light and darkness intervals. This isolates the continuous dynamics from simulator event handling.

[All 6,407 states at 197 time points](comparison/full.json) agreed within 1.71 × 10⁻¹³ in absolute terms. The largest difference divided by 1 + absolute reference value was 8.26 × 10⁻¹⁵. The six derivative fixtures and the 71-state RoadRunner comparison also passed. Figure 10 changes the graph during simulation and is a separate experiment.

## Paper comparison

[Methods, Eqs. 1–34 and supplementary Tables 1–2](https://www.frontiersin.org/journals/endocrinology/articles/10.3389/fendo.2022.960351/full) were compared with the [authors’ network equations](https://github.com/IPAndroulakis/SCN_HPA_photoperiod/blob/be22e68b9d5dd1272824f4ad1733937a013e483a/Probablity_dependent_model_properties.m#L533-L637). The 200-core and 600-shell layout comes from the network properties study. Light was disabled in that script. The export uses the [probability study’s daylight response](https://github.com/IPAndroulakis/SCN_HPA_photoperiod/blob/be22e68b9d5dd1272824f4ad1733937a013e483a/Probability_dependent_prob_Rsyn.m#L123-L131). The pairs of light intensity and half-saturation values (0.04, 2) and (1, 50) yield the same fraction.

| Term | Published expression or table | Export following MATLAB |
|---|---|---|
| Per/Cry activation, Eqs. 2 and 10 | Full local input | Input halved before exponentiation in the numerator only, activator outside the `k1b` factor in the denominator |
| VIP driver, Eq. 9 | Transcript | Cytoplasmic PER/CRY, also used for AVP |
| Shell averages, Eqs. 28 and 30 | Neighbor count | Neighbor count plus one |
| CRH clearance multiplier, Eq. 19 | Additional inner 1 | `1 + 8 × mean_shell_AVP` |
| CORT production, Eq. 21 | Saturating | Linear in ACTH |
| Nuclear receptor loss, Eq. 25 | Fractional | Full loss with 49% recycled |
| Table 1, rows 30, 33 and 35 | 10.26, 10 and 9 | 9.324, 5 and 8 before cell variation |
| Table 1, rows 55–56 and 74 | 1, 1 and 0.03 | 1.5, 1.5 and 0.00329 |

The 20 Sobol multipliers span a nominal interval of 0.955–1.015, with base scales of 1.02 and 1.036. This differs from a ±3% interval centered on 1. One network is fixed at connection probability 0.3. Changing day length alone leaves the connections fixed. The seasonal study in Eqs. 31–34 and Figure 10 requires changes to the network.

[Source checks and numerical results](../../docs/PAPER_REVIEW.md#li2022)

## Reactions and signals

Cell-specific reactions describe clock transcription, protein synthesis, nuclear transport, degradation, and VIP or AVP turnover. Assignment rules calculate weighted coupling signals and `mean_shell_AVP` from the fixed graph and neuronal coefficients. The recurring `light_switch` event sets the light input. In the HPA subsystem, ACTH drives `hpa_CORT_production` and the receptor complex enters the nucleus through `hpa_DR_nuclear_import`.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets.

- Individual and ensemble clock/transmitter states
- CRH, ACTH, rodent corticosterone and receptor states

<!-- begin generated inventory -->

## Default model inventory

| States | Reaction species | Reactions | Rate rules | Assignment rules | Events |
| --- | --- | --- | --- | --- | --- |
| 6,407 | 6,407 | 16,014 | 0 | 1,401 | 1 |

Each state is counted once. Rate-rule targets are included in the state count. Assignment rules compute derived quantities, and events apply scheduled changes.

### Cell index

Replace `{i}` with any integer in the inclusive range shown. For example, `core_{i}_PerCry_mRNA` starts with `core_0_PerCry_mRNA`. Each link opens a complete list of individual identifiers.

| Population | Cells | States per cell | Reactions per cell | All IDs by cell index |
| --- | --- | --- | --- | --- |
| SCN core | 200 | 8 | 20 | [0–199](inventory/core-0-199.md) |
| SCN shell | 600 | 8 | 20 | [0–199](inventory/shell-0-199.md) · [200–399](inventory/shell-200-399.md) · [400–599](inventory/shell-400-599.md) |

### States

#### SCN core states · i = 0–199

| State ID | Initial value | Updated by |
| --- | --- | --- |
| `core_{i}_PerCry_mRNA` | 1 | Reactions |
| `core_{i}_PERCRY` | 1 | Reactions |
| `core_{i}_nucPERCRY` | 1 | Reactions |
| `core_{i}_Bmal1_mRNA` | 1 | Reactions |
| `core_{i}_BMAL1` | 1 | Reactions |
| `core_{i}_nucBMAL1` | 1 | Reactions |
| `core_{i}_CLOCKBMAL1` | 1 | Reactions |
| `core_{i}_VIP` | 1 | Reactions |

#### SCN shell states · i = 0–599

| State ID | Initial value | Updated by |
| --- | --- | --- |
| `shell_{i}_PerCry_mRNA` | 1 | Reactions |
| `shell_{i}_PERCRY` | 1 | Reactions |
| `shell_{i}_nucPERCRY` | 1 | Reactions |
| `shell_{i}_Bmal1_mRNA` | 1 | Reactions |
| `shell_{i}_BMAL1` | 1 | Reactions |
| `shell_{i}_nucBMAL1` | 1 | Reactions |
| `shell_{i}_CLOCKBMAL1` | 1 | Reactions |
| `shell_{i}_AVP` | 1 | Reactions |

#### Shared states

| State ID | Initial value | Updated by |
| --- | --- | --- |
| `hpa_CRH` | 1 | Reactions |
| `hpa_ACTH` | 1 | Reactions |
| `hpa_CORT` | 1 | Reactions |
| `hpa_GR_mRNA` | 1 | Reactions |
| `hpa_GR` | 1 | Reactions |
| `hpa_DR` | 1 | Reactions |
| `hpa_DRN` | 1 | Reactions |

### Reactions

A dash marks an empty role. Modifiers influence the rate without being consumed. Kinetic laws are listed by reaction ID in [model.ant](model.ant).

#### SCN core reactions · i = 0–199

| Reaction ID | Reactant | Product | SBML modifiers |
| --- | --- | --- | --- |
| `core_{i}_PerCry_mRNA_transcription` | — | `core_{i}_PerCry_mRNA` | `core_{i}_CLOCKBMAL1`, `core_{i}_nucPERCRY` |
| `core_{i}_PerCry_mRNA_degradation` | `core_{i}_PerCry_mRNA` | — | — |
| `core_{i}_PerCry_mRNA_light_induction` | — | `core_{i}_PerCry_mRNA` | — |
| `core_{i}_PERCRY_translation` | — | `core_{i}_PERCRY` | `core_{i}_PerCry_mRNA` |
| `core_{i}_PERCRY_degradation` | `core_{i}_PERCRY` | — | — |
| `core_{i}_PERCRY_nuclear_import` | `core_{i}_PERCRY` | `core_{i}_nucPERCRY` | — |
| `core_{i}_PERCRY_nuclear_export` | `core_{i}_nucPERCRY` | `core_{i}_PERCRY` | — |
| `core_{i}_nucPERCRY_degradation` | `core_{i}_nucPERCRY` | — | — |
| `core_{i}_Bmal1_mRNA_transcription` | — | `core_{i}_Bmal1_mRNA` | `core_{i}_nucPERCRY` |
| `core_{i}_Bmal1_mRNA_degradation` | `core_{i}_Bmal1_mRNA` | — | — |
| `core_{i}_BMAL1_translation` | — | `core_{i}_BMAL1` | `core_{i}_Bmal1_mRNA` |
| `core_{i}_BMAL1_degradation` | `core_{i}_BMAL1` | — | — |
| `core_{i}_BMAL1_nuclear_import` | `core_{i}_BMAL1` | `core_{i}_nucBMAL1` | — |
| `core_{i}_BMAL1_nuclear_export` | `core_{i}_nucBMAL1` | `core_{i}_BMAL1` | — |
| `core_{i}_nucBMAL1_degradation` | `core_{i}_nucBMAL1` | — | — |
| `core_{i}_CLOCKBMAL1_formation` | `core_{i}_nucBMAL1` | `core_{i}_CLOCKBMAL1` | — |
| `core_{i}_CLOCKBMAL1_dissociation` | `core_{i}_CLOCKBMAL1` | `core_{i}_nucBMAL1` | — |
| `core_{i}_CLOCKBMAL1_degradation` | `core_{i}_CLOCKBMAL1` | — | — |
| `core_{i}_VIP_production` | — | `core_{i}_VIP` | `core_{i}_PERCRY` |
| `core_{i}_VIP_clearance` | `core_{i}_VIP` | — | — |

#### SCN shell reactions · i = 0–599

| Reaction ID | Reactant | Product | SBML modifiers |
| --- | --- | --- | --- |
| `shell_{i}_PerCry_mRNA_transcription` | — | `shell_{i}_PerCry_mRNA` | `shell_{i}_CLOCKBMAL1`, `shell_{i}_nucPERCRY` |
| `shell_{i}_PerCry_mRNA_degradation` | `shell_{i}_PerCry_mRNA` | — | — |
| `shell_{i}_PerCry_mRNA_core_signal_induction` | — | `shell_{i}_PerCry_mRNA` | — |
| `shell_{i}_PERCRY_translation` | — | `shell_{i}_PERCRY` | `shell_{i}_PerCry_mRNA` |
| `shell_{i}_PERCRY_degradation` | `shell_{i}_PERCRY` | — | — |
| `shell_{i}_PERCRY_nuclear_import` | `shell_{i}_PERCRY` | `shell_{i}_nucPERCRY` | — |
| `shell_{i}_PERCRY_nuclear_export` | `shell_{i}_nucPERCRY` | `shell_{i}_PERCRY` | — |
| `shell_{i}_nucPERCRY_degradation` | `shell_{i}_nucPERCRY` | — | — |
| `shell_{i}_Bmal1_mRNA_transcription` | — | `shell_{i}_Bmal1_mRNA` | `shell_{i}_nucPERCRY` |
| `shell_{i}_Bmal1_mRNA_degradation` | `shell_{i}_Bmal1_mRNA` | — | — |
| `shell_{i}_BMAL1_translation` | — | `shell_{i}_BMAL1` | `shell_{i}_Bmal1_mRNA` |
| `shell_{i}_BMAL1_degradation` | `shell_{i}_BMAL1` | — | — |
| `shell_{i}_BMAL1_nuclear_import` | `shell_{i}_BMAL1` | `shell_{i}_nucBMAL1` | — |
| `shell_{i}_BMAL1_nuclear_export` | `shell_{i}_nucBMAL1` | `shell_{i}_BMAL1` | — |
| `shell_{i}_nucBMAL1_degradation` | `shell_{i}_nucBMAL1` | — | — |
| `shell_{i}_CLOCKBMAL1_formation` | `shell_{i}_nucBMAL1` | `shell_{i}_CLOCKBMAL1` | — |
| `shell_{i}_CLOCKBMAL1_dissociation` | `shell_{i}_CLOCKBMAL1` | `shell_{i}_nucBMAL1` | — |
| `shell_{i}_CLOCKBMAL1_degradation` | `shell_{i}_CLOCKBMAL1` | — | — |
| `shell_{i}_AVP_production` | — | `shell_{i}_AVP` | `shell_{i}_PERCRY` |
| `shell_{i}_AVP_clearance` | `shell_{i}_AVP` | — | — |

#### Shared reactions

| Reaction ID | Reactant | Product | SBML modifiers |
| --- | --- | --- | --- |
| `hpa_CRH_production` | — | `hpa_CRH` | `hpa_DRN` |
| `hpa_CRH_clearance` | `hpa_CRH` | — | — |
| `hpa_ACTH_production` | — | `hpa_ACTH` | `hpa_CRH`, `hpa_DRN` |
| `hpa_ACTH_clearance` | `hpa_ACTH` | — | — |
| `hpa_CORT_production` | — | `hpa_CORT` | `hpa_ACTH` |
| `hpa_CORT_clearance` | `hpa_CORT` | — | — |
| `hpa_GR_mRNA_transcription` | — | `hpa_GR_mRNA` | `hpa_DRN` |
| `hpa_GR_mRNA_degradation` | `hpa_GR_mRNA` | — | — |
| `hpa_GR_translation` | — | `hpa_GR` | `hpa_GR_mRNA` |
| `hpa_GR_degradation` | `hpa_GR` | — | — |
| `hpa_GR_binding` | `hpa_GR` | `hpa_DR` | `hpa_CORT` |
| `hpa_DR_nuclear_import` | `hpa_DR` | `hpa_DRN` | — |
| `hpa_GR_recycling` | `hpa_DRN` | `hpa_GR` | — |
| `hpa_DRN_unrecycled_loss` | `hpa_DRN` | — | — |

### Rate rules

None. All state derivatives are determined by reaction stoichiometry and kinetic laws.

### Other protocols

<details>

<summary>Show protocol files and inventory differences</summary>

Counts are per file. Protocols with the same state IDs, reaction IDs and rate-rule targets are grouped. Each link opens the corresponding Antimony file for the exact rate laws, inputs and events.

**71 states · 174 reactions · 0 rate rules**

SCN core 0–1. SCN shell 0–5. Shared IDs are retained.

[Small example](examples/small.ant)

</details>

## Verification

### Current reaction files

**Format checks passed for the default pair.** Antimony was compiled and compared with the paired SBML. The [export report](../../docs/validation_report.json) covers species, reaction participants, modifiers, kinetic laws, initial values, rules and events. No errors or warnings were recorded in these checks.

**All 25,912 derivative comparisons passed.** Reaction balances were compared with the [original rate rules](https://github.com/khang4dang/inflect-mechanistic-models/tree/dc571b4bda1428f08ae628699222a7a0134e0bdf/models/li_2022_scn_hpa) at the initial state and three seeded test states. The [balance report](../../docs/process_comparison.json) uses the absolute difference divided by one plus the absolute reference value.

| Scope | Comparisons | Largest scaled difference | Tolerance |
| --- | --- | --- | --- |
| Default model | 25,628 | 1.577e-16 | 1e-11 |
| Default and 1 additional export | 25,912 | 1.577e-16 | 1e-11 |

**Independent Li2022 checks passed.** For all 6,407 states, the 6 independent derivative fixtures gave a maximum absolute difference of 3.042e-14. Internal SBML consistency was checked on the full network. The [71-state example](examples/small.ant) passed all libSBML consistency categories. Over 49 hours and 197 samples, the maximum normalized difference between RoadRunner CVODE and SciPy DOP853 was 1.666e-08. Light transitions were checked at hours 12, 24, 36 and 48. [Test results](validation.json) · [Reference inputs](../../reference/li2022/README.md)

<!-- end generated inventory -->

### Archived numerical checks

The archived Python/C implementation passed 12 MATLAB derivative fixtures and independent 24-hour SCN/HPA comparisons. A separate 6,407-state, 2,400-hour independent-solver refinement passed its recorded checks.

### Remaining checks

The [detailed review](REMAINING_CHECKS.md) explains how each discrepancy affects the paper’s main conclusions and which evidence would resolve it.

| Check | Why it remains open and what would resolve it |
|---|---|
| Full-network simulator and global SBML checks | The 6,407-state fixed-graph trajectory passed with externally scheduled light. RoadRunner compilation, built-in event handling and global consistency on the full graph remain open. |
| Figure 3, small networks | Two shell synchrony targets still differ at core sizes of five and ten neurons. The original random draws, network geometries and per-trial results are needed to reproduce those means. |
| Figure 7, coupling strengths | The light condition and conversion from plotted coupling labels to the interregional coefficient remain uncertain. In the archived eight-network comparison, all eight stronger-coupling curves passed and all eight weak-coupling curves differed. |
| Figure 7, settling | The weak-coupling results change with the observation window. A fixed criterion for settling is needed before comparing the subsequent 50-day window. |
| Figure 10, changing connectivity | The default network is fixed. The switching sequence and plotted region need confirmation. In the archived 9,600-hour comparison, all four mean contrasts passed but only five of six stationarity checks passed. |

Study-specific assumptions and original source records are listed in [metadata.json](metadata.json).

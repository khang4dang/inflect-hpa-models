# Pierre2017 — The Hepato-Hypothalamic-Pituitary-Adrenal-Renal Axis: Mathematical Modeling of Cortisol's Production, Metabolism, and Seasonal Variation

[Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/pierre_2017_hepato_hpa_renal/README.md) · [Default Antimony](model.ant) · [Default SBML](model.xml) · [Remaining questions and checks](REMAINING_CHECKS.md)

The 32-state model links seasonal changes in cortisol production to metabolism, clearance, inflammation, and peripheral clocks.

Pierre K, Schlesinger N, Androulakis IP. The Hepato-Hypothalamic-Pituitary-Adrenal-Renal Axis: Mathematical Modeling of Cortisol’s Production, Metabolism, and Seasonal Variation. Journal of Biological Rhythms. 2017;32(5):469–484. [DOI](https://doi.org/10.1177/0748730417729929).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

[Paper comparison](#paper-comparison) · [States](#states) · [Reactions](#reactions) · [Rate rules](#rate-rules) · [Verification](#verification) · [Remaining checks](#remaining-checks)

## Model and protocol

The default model uses numerical starting values selected for the reconstruction, the printed cytoplasmic BMAL-loss interpretation (`nuclear_loss = 0`), and numerical scales `interface_scale = signal_scale = 1`. The spring protocol sets `nseason = 1` with recurring light events at hours 6 and 18. Seasonal protocols vary photoperiod and the adrenal exponent together. The HSD1 knockout sets `k8a` to zero.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

## Group records and replication

## Population and sensitivity analysis

A September 2016 sampling note used a spring cortisol peak between 08:00 and 09:00 and reported 1,288 candidates followed by 853 after knockout screening. In the July 2017 supplement, the phase criterion is relative to the earlier spring reference (±1 hour). The amplitude tolerance is ±5%. After knockout, 828 individuals were retained, with 741 assigned consistently across seasons. The earlier counts refer to a different screen.

The November 2016 analysis notes specify z-scoring both enzyme amplitudes before clustering and standardizing predictors and responses before multivariate regression. Local sensitivity was evaluated from cortisone amplitude and phase after increasing and decreasing each parameter by 10%.

| Selection stage | Paper | Simulation |
|---|---:|---:|
| Latin hypercube samples | 65,536 | 65,536 |
| After knockout screening | 828 | 530 |
| Same assigned cluster across seasons | 741 | 302 |
| Separate global sensitivity period screen | 20,606 | 44,332 |

All 128 local perturbations integrated successfully. Of the 64 paired sensitivity indices, 56 met the daily cycle and feature checks. The original sample vectors, initial states and knockout timing remain unresolved. The cluster comparisons use the reconstructed spring reference.

## Paper comparison

[Methods, pp. 471–473](https://doi.org/10.1177/0748730417729929), supplementary Eqs. 1–32 and Table S4 were checked. The two 15-minute transit times in Eqs. 4 and 9 are encoded as 0.25 hours. In Eqs. 10–15, peripheral free receptor loss and complex formation have different coefficients, 0.00329 and 1. They are represented by separate reactions. The central pair shares a binding rate.

Eq. 21 uses cytoplasmic BMAL1 in the nuclear degradation term. Table S4 describes nuclear BMAL1 degradation. The default follows the equation. The alternative can be selected with `nuclear_loss = 1`. The receptor baselines are supplied in the supplement. The full starting vector is a numerical choice.

All four seasonal protocols from Figure S1 and Table S4 were tested for 72 hours each. The light interval and adrenal response exponent must be changed together.

| Season | Light hours | `nseason` |
|---|---|---:|
| Winter | 08–16 | 1.5 |
| Spring | 06–18 | 1 |
| Summer | 04–20 | 0.75 |
| Autumn | 07–17 | 1.2 |

Separate rate checks included HSD1 inhibition with `k8a = 0`. The seasonal waveforms and integrated cortisol budgets still depend on the source cohort, phase at initialization and concentration scales.

[Source checks and numerical results](../../docs/PAPER_REVIEW.md#pierre2017)

## Reactions and signals

The reactions `HSD1_cortisone_to_cortisol` and `HSD2_cortisol_to_cortisone` connect peripheral cortisol and cortisone in opposite directions. Assignment rules calculate their enzyme-dependent rates, binding signals, and feedback terms. Receptor production, binding, nuclear import, and recycling are resolved separately for the central and peripheral pathways.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets.

- Cortisol and cortisone model trajectories
- HPA, receptor, peripheral clock and inflammatory model states

<!-- begin generated inventory -->

## Default model inventory

| States | Reaction species | Reactions | Rate rules | Assignment rules | Events |
| --- | --- | --- | --- | --- | --- |
| 32 | 32 | 71 | 0 | 11 | 2 |

Each state is counted once. Rate-rule targets are included in the state count. Assignment rules compute derived quantities, and events apply scheduled changes.

### States

| State ID | Initial value | Updated by |
| --- | --- | --- |
| `CRH` | 1 | Reactions |
| `ACTH` | 1 | Reactions |
| `Fperiphery` | 0.3 | Reactions |
| `Fcentral` | 0.3 | Reactions |
| `mRNA_Rcentral` | 25.8 | Reactions |
| `Rcentral` | 540.7 | Reactions |
| `FRcentral` | 1 | Reactions |
| `FRNcentral` | 1 | Reactions |
| `Pcentral` | 1 | Reactions |
| `MR` | 0.3 | Reactions |
| `FMR` | 0.1 | Reactions |
| `FMRN` | 0.1 | Reactions |
| `GR` | 0.3 | Reactions |
| `FGR` | 0.1 | Reactions |
| `FGRN` | 0.1 | Reactions |
| `PerCry_mRNA` | 1 | Reactions |
| `PERCRY` | 1 | Reactions |
| `PERCRYN` | 1 | Reactions |
| `Bmal1_mRNA` | 1 | Reactions |
| `BMAL1` | 1 | Reactions |
| `BMAL1N` | 1 | Reactions |
| `CLOCKBMAL1` | 1 | Reactions |
| `mRNA_P` | 1 | Reactions |
| `P` | 1 | Reactions |
| `mRNA_Rp` | 1 | Reactions |
| `Rp` | 1 | Reactions |
| `PR` | 0.1 | Reactions |
| `HSD1_mRNA` | 0.3 | Reactions |
| `HSD1` | 0.1 | Reactions |
| `HSD2_mRNA` | 1 | Reactions |
| `HSD2` | 10 | Reactions |
| `E` | 0.05 | Reactions |

### Reactions

A dash marks an empty role. Modifiers influence the rate without being consumed. Kinetic laws are listed by reaction ID in [model.ant](model.ant).

| Reaction ID | Reactant | Product | SBML modifiers |
| --- | --- | --- | --- |
| `CRH_production` | — | `CRH` | `FRNcentral` |
| `CRH_clearance` | `CRH` | — | — |
| `ACTH_production` | — | `ACTH` | `CRH`, `FRNcentral`, `Pcentral` |
| `ACTH_clearance` | `ACTH` | — | — |
| `cortisol_production` | — | `Fperiphery` | `ACTH`, `P` |
| `HSD1_cortisone_to_cortisol` | `E` | `Fperiphery` | `HSD1` |
| `HSD2_cortisol_to_cortisone` | `Fperiphery` | `E` | `HSD2` |
| `cortisol_clearance` | `Fperiphery` | — | — |
| `cortisone_clearance` | `E` | — | — |
| `Fcentral_input` | — | `Fcentral` | `Fperiphery` |
| `Fcentral_turnover` | `Fcentral` | — | — |
| `Pcentral_input` | — | `Pcentral` | `P` |
| `Pcentral_turnover` | `Pcentral` | — | — |
| `mRNA_Rcentral_transcription` | — | `mRNA_Rcentral` | `FRNcentral` |
| `mRNA_Rcentral_decay` | `mRNA_Rcentral` | — | — |
| `Rcentral_translation` | — | `Rcentral` | `mRNA_Rcentral` |
| `Rcentral_cortisol_binding` | `Rcentral` | `FRcentral` | `Fcentral` |
| `Rcentral_degradation` | `Rcentral` | — | — |
| `FRcentral_nuclear_import` | `FRcentral` | `FRNcentral` | — |
| `Rcentral_recycling` | `FRNcentral` | `Rcentral` | — |
| `FRNcentral_turnover` | `FRNcentral` | — | — |
| `MR_production` | — | `MR` | `Fperiphery` |
| `MR_degradation` | `MR` | — | — |
| `MR_binding_loss` | `MR` | — | `Fperiphery` |
| `FMR_formation` | — | `FMR` | `Fperiphery`, `MR` |
| `FMR_nuclear_import` | `FMR` | `FMRN` | — |
| `FMRN_turnover` | `FMRN` | — | — |
| `MR_recycling` | — | `MR` | `FMRN` |
| `GR_production` | — | `GR` | `Fperiphery` |
| `GR_degradation` | `GR` | — | — |
| `GR_binding_loss` | `GR` | — | `Fperiphery` |
| `FGR_formation` | — | `FGR` | `Fperiphery`, `GR` |
| `FGR_nuclear_import` | `FGR` | `FGRN` | — |
| `FGRN_turnover` | `FGRN` | — | — |
| `GR_recycling` | — | `GR` | `FGRN` |
| `PerCry_transcription` | — | `PerCry_mRNA` | `CLOCKBMAL1`, `PERCRYN`, `P` |
| `PerCry_FGRN_stimulation` | — | `PerCry_mRNA` | `FGRN`, `CLOCKBMAL1` |
| `PerCry_mRNA_decay` | `PerCry_mRNA` | — | — |
| `PERCRY_translation` | — | `PERCRY` | `PerCry_mRNA` |
| `PERCRY_degradation` | `PERCRY` | — | — |
| `PERCRY_nuclear_import` | `PERCRY` | `PERCRYN` | — |
| `PERCRY_nuclear_export` | `PERCRYN` | `PERCRY` | — |
| `PERCRYN_degradation` | `PERCRYN` | — | — |
| `Bmal1_mRNA_transcription` | — | `Bmal1_mRNA` | `PERCRYN` |
| `Bmal1_mRNA_decay` | `Bmal1_mRNA` | — | — |
| `BMAL1_translation` | — | `BMAL1` | `Bmal1_mRNA` |
| `BMAL1_degradation` | `BMAL1` | — | — |
| `BMAL1_nuclear_import` | `BMAL1` | `BMAL1N` | — |
| `BMAL1_nuclear_export` | `BMAL1N` | `BMAL1` | — |
| `BMAL1N_degradation` | `BMAL1N` | — | `BMAL1` |
| `CLOCKBMAL1_formation` | `BMAL1N` | `CLOCKBMAL1` | — |
| `CLOCKBMAL1_dissociation` | `CLOCKBMAL1` | `BMAL1N` | — |
| `CLOCKBMAL1_degradation` | `CLOCKBMAL1` | — | — |
| `mRNA_P_transcription` | — | `mRNA_P` | `FGRN`, `BMAL1N`, `PR` |
| `mRNA_P_decay` | `mRNA_P` | — | — |
| `P_translation` | — | `P` | `mRNA_P` |
| `P_degradation` | `P` | — | — |
| `mRNA_Rp_transcription` | — | `mRNA_Rp` | `FMRN` |
| `mRNA_Rp_decay` | `mRNA_Rp` | — | — |
| `Rp_translation` | — | `Rp` | `mRNA_Rp` |
| `Rp_degradation` | `Rp` | — | — |
| `P_receptor_binding` | `Rp` | `PR` | `P` |
| `PR_turnover` | `PR` | — | — |
| `HSD1_mRNA_transcription` | — | `HSD1_mRNA` | `FGRN`, `CLOCKBMAL1`, `P` |
| `HSD1_mRNA_decay` | `HSD1_mRNA` | — | — |
| `HSD1_translation` | — | `HSD1` | `HSD1_mRNA` |
| `HSD1_degradation` | `HSD1` | — | — |
| `HSD2_mRNA_transcription` | — | `HSD2_mRNA` | `FGRN`, `P` |
| `HSD2_mRNA_decay` | `HSD2_mRNA` | — | — |
| `HSD2_translation` | — | `HSD2` | `HSD2_mRNA` |
| `HSD2_degradation` | `HSD2` | — | — |

### Rate rules

None. All state derivatives are determined by reaction stoichiometry and kinetic laws.

## Verification

### Current reaction files

**Format checks passed for the default pair.** Antimony was compiled and compared with the paired SBML. The [export report](../../docs/validation_report.json) covers species, reaction participants, modifiers, kinetic laws, initial values, rules and events. No errors or warnings were recorded in these checks.

**All 128 derivative comparisons passed.** Reaction balances were compared with the [original rate rules](https://github.com/khang4dang/inflect-mechanistic-models/tree/dc571b4bda1428f08ae628699222a7a0134e0bdf/models/pierre_2017_hepato_hpa_renal) at the initial state and three seeded test states. The [balance report](../../docs/process_comparison.json) uses the absolute difference divided by one plus the absolute reference value.

| Scope | Comparisons | Largest scaled difference | Tolerance |
| --- | --- | --- | --- |
| Default model | 128 | 6.196e-16 | 1e-11 |

**Trajectory comparisons passed.** All states were sampled every 15 minutes in CVODE. The [trajectory report](../../docs/smoke_report.json) records the largest scaled differences between formats (tolerance 1e-7) and against the original rate-rule trajectories (tolerance 1e-6).

| Protocol | States | Hours | Samples | Between formats | Against original |
| --- | --- | --- | --- | --- | --- |
| Default model | 32 | 24 | 97 | 0 | 4.812e-14 |

### Extended protocol checks

The [extended comparison](../../docs/protocol_checks.json) used the same sampling interval and tolerances. Each scenario includes all dynamic states.

| Exports | Scenarios | Duration (h) | Between formats | Against original |
| --- | --- | --- | --- | --- |
| 1 | 4 | 72 | 0 | 2.646e-13 |

<!-- end generated inventory -->

### Archived numerical checks

All six archived 32-state SBML comparisons passed, with maximum scaled error 2.56e-8. A separate Linux check also passed all six cases. The archived comparison window was 48 hours.

### Remaining checks

The [detailed review](REMAINING_CHECKS.md) explains how each discrepancy affects the paper’s main conclusions and which evidence would resolve it.

| Check | Why it remains open and what would resolve it |
|---|---|
| Reproduce the seasonal waveform and phase | Changing initial cortisol over a fourfold range did not move the peak. Both BMAL1 loss formulations missed the autumn phase. The reference clock time, remaining starting states and exact forcing schedule are still needed. |
| Reconcile receptor and hormone units | The source combines µM, nM, and protein-normalized concentrations. The tested conversion did not recover the published rhythms. The original unit dictionary, protein reference, and concentration conversions are needed. |
| Match the daily cortisol budgets | All 1,208 seasonal integrations of the fluxes converged, but none of the five Figure 4 panels matched. The source cohort, production formula, integration window, cortisol-to-cortisone ratio, and boxplot definitions are needed. |
| Reproduce population sensitivity | The reconstructed filters accepted 44,332 of 65,536 parameter sets compared with 20,606 reported in the paper. The sampled vectors, starting states, filter order, and amplitude and phase definitions are needed to compare Figures S10 and S11. |

Study-specific assumptions and original source records are listed in [metadata.json](metadata.json).

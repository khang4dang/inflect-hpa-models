# Rao2019 — Allostatic adaptation and personalized physiological trade-offs in the circadian regulation of the HPA axis: a mathematical modeling approach

[Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/rao_2019_allostatic_hpa/README.md) · [Default Antimony](model.ant) · [Default SBML](model.xml) · [Remaining questions and checks](REMAINING_CHECKS.md)

Light and stress protocols are used to examine circadian HPA regulation and allostatic adaptation.

Rao R, Androulakis IP. Allostatic adaptation and personalized physiological trade-offs in the circadian regulation of the HPA axis: A mathematical modeling approach. Scientific Reports. 2019;9:11212. [DOI](https://doi.org/10.1038/s41598-019-47605-7).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

[Paper comparison](#paper-comparison) · [States](#states) · [Reactions](#reactions) · [Rate rules](#rate-rules) · [Verification](#verification) · [Remaining checks](#remaining-checks)

## Model and protocol

The default grid1 model uses the recorded parameter point, initial state, and author formulation for nuclear receptor loss. Dawn occurs at `7 + 24k` hours and dusk at `21 + 24k` hours through hour 117. A final light-off event occurs at hour 120. Variants include the printed nuclear-loss formulation and separate acute and periodic stress protocols.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

## Group records and replication

The October 2017 entrainment notes specify a time-varying input, ε × (1 + sin(2πt/τ)). They test adding it to CRH synthesis and, separately, multiplying CRH clearance by 1 + input. The March 2018 draft scales the drive to the free-running amplitude and tests eight consecutive peaks. The archived function also contains a light-mediated route. These are distinct experiments.

All 11,605 archived triples were matched to the female Figure 10 surfaces in Rao 2017 within 10⁻¹² in Euclidean distance. The stressed groups had no matching triples in the corresponding 2017 Figure 12 response cohorts at that tolerance. Figure 2c was therefore checked against both population choices.

## Paper comparison

The [paper, pp. 3–5](https://doi.org/10.1038/s41598-019-47605-7), supplementary Eq. S1 and Tables S1–S4 were compared with the [MATLAB archive](https://github.com/AndroulakisGrp/RR_Allostasis_HPA). The default uses the first archived grid point and initial vector. The first `Kp1` is about 6.537, consistent with Table S4 row 7 but above the Table S1 upper bound of 6.

| Term | Printed Eqs. 3, 5, 6 and 13 | Default export and MATLAB |
|---|---|---|
| Transit | Index 3 | Four light and five dark stages |
| Dark input in light-effect removal | Linear | Square of dark stage 4 |
| Nuclear complex loss | `rf × kre × DRN` | `kre × DRN`, with fraction `rf` recycled |

The variants labeled `printed` change only the nuclear-loss term. The 120-hour light protocol is shorter than the 6,000-hour MATLAB example. All 16 acute tests use the same initial vector and grid point, with four hours measured from onset. Phase-specific equilibration and selection under chronic stress would be needed for the population comparison. In the eight periodic tests, `literal0` uses time in the sinusoid and `literal1` uses the constant 1. These tests isolate the additive CRH input. The MATLAB entrainment procedure also routes the signal through the light response.

[Source checks and numerical results](../../docs/PAPER_REVIEW.md#rao2019)

## Reactions and signals

The default `GR_recycling` reaction returns part of the nuclear receptor pool to free receptor. The remaining loss is represented by `GR_unrecycled_loss`. In the stress variants, acute forcing modifies CRH production and the periodic protocol adds `CRH_external_drive`. Light and dark delays, the light effect, and the acute exposure integral `CORT_integral` retain rate rules where present.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets. The [variants](variants/) directory contains additional protocols.

- CRH, ACTH, corticosterone and receptor trajectories
- Protocol-dependent rhythm and recovery features

<!-- begin generated inventory -->

## Default model inventory

| States | Reaction species | Reactions | Rate rules | Assignment rules | Events |
| --- | --- | --- | --- | --- | --- |
| 17 | 7 | 14 | 10 | 0 | 11 |

Each state is counted once. Rate-rule targets are included in the state count. Assignment rules compute derived quantities, and events apply scheduled changes.

### States

| State ID | Initial value | Updated by |
| --- | --- | --- |
| `CRH` | 4.55265011249494 | Reactions |
| `ACTH` | 0.850798641069183 | Reactions |
| `CORT` | 3.80047820836364 | Reactions |
| `GRmRNA` | 21.0308038409883 | Reactions |
| `GR` | 406.130413216994 | Reactions |
| `DR` | 7.92945149558431 | Reactions |
| `DRN` | 8.16749764945107 | Reactions |
| `light1` | 0 | Rate rule |
| `light2` | 0 | Rate rule |
| `light3` | 0 | Rate rule |
| `light4` | 0 | Rate rule |
| `light_effect` | 2.03823511970357e-07 | Rate rule |
| `dark1` | 1 | Rate rule |
| `dark2` | 1 | Rate rule |
| `dark3` | 1 | Rate rule |
| `dark4` | 0.999999999999999 | Rate rule |
| `dark5` | 0.999999999999999 | Rate rule |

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
| `GR_unrecycled_loss` | `DRN` | — | — |

### Rate rules

| State ID | Derivative per hour |
| --- | --- |
| `light1` | `l0*(illumination-light1)` |
| `light2` | `l1*(light1-light2)` |
| `light3` | `l1*(light2-light3)` |
| `light4` | `l1*(light3-light4)` |
| `light_effect` | `l2*light4^2/(0.01+light4^2)-l1*light_effect*(1+25*dark4^2)` |
| `dark1` | `l1*(1-illumination-dark1)` |
| `dark2` | `l1*(dark1-dark2)` |
| `dark3` | `l1*(dark2-dark3)` |
| `dark4` | `l1*(dark3-dark4)` |
| `dark5` | `l1*(dark4-dark5)` |

### Other protocols

<details>

<summary>Show protocol files and inventory differences</summary>

Counts are per file. Protocols with the same state IDs, reaction IDs and rate-rule targets are grouped. Each link opens the corresponding Antimony file for the exact rate laws, inputs and events.

**17 states · 14 reactions · 10 rate rules**

Identifiers match the default model.

[light/grid1_author_permanent_delay10](variants/light/grid1_author_permanent_delay10/model.ant) · [light/grid1_author_permanent_delay12](variants/light/grid1_author_permanent_delay12/model.ant) · [light/grid1_author_transient_complement](variants/light/grid1_author_transient_complement/model.ant) · [light/grid1_author_transient_phase12](variants/light/grid1_author_transient_phase12/model.ant) · [light/grid2_author_nominal](variants/light/grid2_author_nominal/model.ant) · [light/grid2_author_permanent_delay10](variants/light/grid2_author_permanent_delay10/model.ant) · [light/grid2_author_permanent_delay12](variants/light/grid2_author_permanent_delay12/model.ant) · [light/grid2_author_transient_complement](variants/light/grid2_author_transient_complement/model.ant) · [light/grid2_author_transient_phase12](variants/light/grid2_author_transient_phase12/model.ant)

**17 states · 13 reactions · 10 rate rules**

Removed reactions `GR_unrecycled_loss`.

[light/grid1_printed_nominal](variants/light/grid1_printed_nominal/model.ant) · [light/grid1_printed_permanent_delay10](variants/light/grid1_printed_permanent_delay10/model.ant) · [light/grid1_printed_permanent_delay12](variants/light/grid1_printed_permanent_delay12/model.ant) · [light/grid1_printed_transient_complement](variants/light/grid1_printed_transient_complement/model.ant) · [light/grid1_printed_transient_phase12](variants/light/grid1_printed_transient_phase12/model.ant) · [light/grid2_printed_nominal](variants/light/grid2_printed_nominal/model.ant) · [light/grid2_printed_permanent_delay10](variants/light/grid2_printed_permanent_delay10/model.ant) · [light/grid2_printed_permanent_delay12](variants/light/grid2_printed_permanent_delay12/model.ant) · [light/grid2_printed_transient_complement](variants/light/grid2_printed_transient_complement/model.ant) · [light/grid2_printed_transient_phase12](variants/light/grid2_printed_transient_phase12/model.ant)

**18 states · 14 reactions · 11 rate rules**

Added states `CORT_integral`. Added rule targets `CORT_integral`.

[stress/acute_c1_t20_independent_increment_d0](variants/stress/acute_c1_t20_independent_increment_d0/model.ant) · [stress/acute_c1_t20_independent_increment_d1](variants/stress/acute_c1_t20_independent_increment_d1/model.ant) · [stress/acute_c1_t20_multiplicative_d0](variants/stress/acute_c1_t20_multiplicative_d0/model.ant) · [stress/acute_c1_t20_multiplicative_d1](variants/stress/acute_c1_t20_multiplicative_d1/model.ant) · [stress/acute_c1_t6_independent_increment_d0](variants/stress/acute_c1_t6_independent_increment_d0/model.ant) · [stress/acute_c1_t6_independent_increment_d1](variants/stress/acute_c1_t6_independent_increment_d1/model.ant) · [stress/acute_c1_t6_multiplicative_d0](variants/stress/acute_c1_t6_multiplicative_d0/model.ant) · [stress/acute_c1_t6_multiplicative_d1](variants/stress/acute_c1_t6_multiplicative_d1/model.ant) · [stress/acute_c2_t20_independent_increment_d0](variants/stress/acute_c2_t20_independent_increment_d0/model.ant) · [stress/acute_c2_t20_independent_increment_d1](variants/stress/acute_c2_t20_independent_increment_d1/model.ant) · [stress/acute_c2_t20_multiplicative_d0](variants/stress/acute_c2_t20_multiplicative_d0/model.ant) · [stress/acute_c2_t20_multiplicative_d1](variants/stress/acute_c2_t20_multiplicative_d1/model.ant) · [stress/acute_c2_t6_independent_increment_d0](variants/stress/acute_c2_t6_independent_increment_d0/model.ant) · [stress/acute_c2_t6_independent_increment_d1](variants/stress/acute_c2_t6_independent_increment_d1/model.ant) · [stress/acute_c2_t6_multiplicative_d0](variants/stress/acute_c2_t6_multiplicative_d0/model.ant) · [stress/acute_c2_t6_multiplicative_d1](variants/stress/acute_c2_t6_multiplicative_d1/model.ant)

**7 states · 15 reactions · 0 rate rules**

Removed states `dark1`, `dark2`, `dark3`, `dark4`, `dark5`, `light1`, `light2`, `light3`, `light4`, `light_effect`. Added reactions `CRH_external_drive`. Removed rule targets `dark1`, `dark2`, `dark3`, `dark4`, `dark5`, `light1`, `light2`, `light3`, `light4`, `light_effect`.

[stress/periodic_g1_literal0_a0.1](variants/stress/periodic_g1_literal0_a0.1/model.ant) · [stress/periodic_g1_literal0_a0](variants/stress/periodic_g1_literal0_a0/model.ant) · [stress/periodic_g1_literal1_a0.1](variants/stress/periodic_g1_literal1_a0.1/model.ant) · [stress/periodic_g1_literal1_a0](variants/stress/periodic_g1_literal1_a0/model.ant) · [stress/periodic_g2_literal0_a0.1](variants/stress/periodic_g2_literal0_a0.1/model.ant) · [stress/periodic_g2_literal0_a0](variants/stress/periodic_g2_literal0_a0/model.ant) · [stress/periodic_g2_literal1_a0.1](variants/stress/periodic_g2_literal1_a0.1/model.ant) · [stress/periodic_g2_literal1_a0](variants/stress/periodic_g2_literal1_a0/model.ant)

</details>

## Verification

### Current reaction files

**Format checks passed for all 44 pairs.** Antimony was compiled and compared with the paired SBML. The [export report](../../docs/validation_report.json) covers species, reaction participants, modifiers, kinetic laws, initial values, rules and events. No errors or warnings were recorded in these checks.

**All 2,736 derivative comparisons passed.** Reaction balances were compared with the [original rate rules](https://github.com/khang4dang/inflect-mechanistic-models/tree/dc571b4bda1428f08ae628699222a7a0134e0bdf/models/rao_2019_allostatic_hpa) at the initial state and three seeded test states. The [balance report](../../docs/process_comparison.json) uses the absolute difference divided by one plus the absolute reference value.

| Scope | Comparisons | Largest scaled difference | Tolerance |
| --- | --- | --- | --- |
| Default model | 68 | 2.445e-16 | 1e-11 |
| Default and 43 additional exports | 2,736 | 2.445e-16 | 1e-11 |

**Trajectory comparisons passed.** All states were sampled every 15 minutes in CVODE. The [trajectory report](../../docs/smoke_report.json) records the largest scaled differences between formats (tolerance 1e-7) and against the original rate-rule trajectories (tolerance 1e-6).

| Protocol | States | Hours | Samples | Between formats | Against original |
| --- | --- | --- | --- | --- | --- |
| Default model | 17 | 24 | 97 | 0 | 6.393e-14 |

### Extended protocol checks

The [extended comparison](../../docs/protocol_checks.json) used the same sampling interval and tolerances. Each scenario includes all dynamic states.

| Exports | Scenarios | Duration (h) | Between formats | Against original |
| --- | --- | --- | --- | --- |
| 44 | 44 | 4, 120 | 0 | 2.433e-09 |

<!-- end generated inventory -->

### Archived numerical checks

All 44 archived Antimony/SBML/CVODE comparisons passed, covering 20 light protocols and 24 acute or periodic stress protocols. Maximum scaled errors were 9.60e-9 and 1.51e-8, respectively.

### Remaining checks

The [detailed review](REMAINING_CHECKS.md) explains how each discrepancy affects the paper’s main conclusions and which evidence would resolve it.

| Check | Why it remains open and what would resolve it |
|---|---|
| Resolve differences between the archived code and the paper | The archive uses a squared darkness term and a different nuclear receptor loss law. The function and settings used for each figure are needed to select the appropriate formulation. |
| Reproduce population selection | All 11,605 archived parameter vectors ran. Under the reconstructed archive equations, 2,109 missed at least one stated calibration band. The archived bounds also differ from Table S1. Unrounded parameters and the original selection rules are needed to explain these differences. |
| Establish exact cohorts and forcing | All 11 readable Figure 2c means passed a 0.08 tolerance with the 2017 response groups. The original 2019 membership and strength normalization remain unresolved. Two of twelve partial entrainment comparisons passed. |
| Verify recovery after light shifts | Methods specify a 96-hour temporary inversion and a permanent 10-hour delay to 17:00. Figure 4b calls the latter an inversion. The stated threshold is a daily phase difference within three minutes between consecutive CORT peaks. Peak detection, phase wrapping and persistence need confirmation. None of the 24 archived Figure 4 surface comparisons passed. |

Study-specific assumptions and original source records are listed in [metadata.json](metadata.json).

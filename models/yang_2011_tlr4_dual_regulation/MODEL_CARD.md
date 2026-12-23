# Yang 2011 · Dual regulation of TLR4 signaling

[Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/yang_2011_tlr4_dual_regulation/README.md) · [Antimony](model.ant) · [SBML](model.xml) · [Remaining questions and checks](REMAINING_CHECKS.md)

Qian Yang, Steven E. Calvano, Stephen F. Lowry and Ioannis P. Androulakis. *A dual negative regulation model of Toll-like receptor 4 signaling for endotoxin preconditioning in human endotoxemia.* Mathematical Biosciences 232 (2011), 151–163. [DOI](https://doi.org/10.1016/j.mbs.2011.05.005) · [PMID 21624378](https://pubmed.ncbi.nlm.nih.gov/21624378/)

## Model and protocol

The question is whether a first inflammatory signal changes the response to a second one. A two-stage feedback mechanism is proposed. Binding to Toll-like receptor 4 (TLR4) activates IRAK and the downstream IKK and NF-κB signals. In parallel, PI3K and Akt increase production of the inhibitor IκBα. Akt also stimulates transcription of IRAK-M, a slower inhibitor of IRAK. This second route can retain a memory of the earlier signal after the circulating input has largely disappeared.

The primary response variable `P` represents a pro-inflammatory transcriptional program. `A` and `E` track anti-inflammatory and energetic programs. These are model signatures. A peak in `P` measures the simulated inflammatory response, with no direct survival or clinical outcome output. Some model states are related to experimental measurements in Figure 2. The activity states, including nuclear NF-κB and the activated kinases, are internal predictions.

The model contains 25 dynamic species, 55 reaction processes and one optional event. Time is in hours. Signals and input sizes are expressed in model units. In the default experiment, the initial `LPS` value of 1 represents the first normalized input. To follow one response, the default event is left inactive. In repeated-input experiments `second_input` is added to residual `LPS` at `challenge_hour`. The remaining 24 states continue without resetting. In the matched control, the initial value is set to zero and the same elapsed time precedes the later input.

## Paper comparison

A reconstruction of Equations 1–11 was tested against the model curves and the calibration symbols separately. The default preserves the proposed path from IRAK to IKK, with a shifted hormone subsystem inherited from earlier work. [The equation review](REMAINING_CHECKS.md) describes why these choices matter. The simulated response is reduced at a 24-hour interval and rises when IRAK-M is removed. The strong enhancement at short intervals and the sustained branch in Figure 7 were missed.

| Source | Representation |
|---|---|
| Eqs. 1–2, p. 153 | The logistic input is separated into a linear term, a quadratic saturation term and clearance. Receptor binding consumes free R. The input is not depleted by binding in Eq. 1. Transcript loss acts on its own transcript in the reconstruction. |
| Eqs. 3 and 9, pp. 153 and 155 | The Figure 1 pathway motivates IRAK-driven IKK activation. The printed self-input and an LPSR input are selectable alternatives. Equation 9 replaces the IκBα protein balance in Eq. 3. Its constant subtraction is represented explicitly. |
| Eq. 4, p. 153 | The same inflammatory, anti-inflammatory and energetic programs are retained throughout. Only the nuclear receptor signal entering anti-inflammatory induction is scaled to its nominal peak. |
| Eq. 5, p. 153 | Endogenous cortisol, its receptor system, epinephrine, adrenergic receptor states and cAMP are coupled to the transcriptional programs. The exogenous hormone inputs remain off. |
| Eqs. 6–8, 10–11, p. 155 | Akt stimulates IRAK-M transcription. IRAK-M inhibits IRAK activation. PI3K and Akt have distinct turnover times. The subtractive term in Eq. 8 is retained. |

### Inputs inherited from earlier models

The fixed and estimated values from Yang Tables 1–2 are compared with the executable constants in the [table audit](COMPARISON.md#table-1). The following choices fill missing definitions or represent alternative state conventions.

- [Foteinou and colleagues, 2010](https://pmc.ncbi.nlm.nih.gov/articles/PMC2888557/), Eqs. 7–13, Tables 1–2 and supplementary Tables S1–S2, supply candidate energetic and epinephrine couplings of 2.216 and 0.231, respectively. The initial values for the inherited states follow Table S2. The new kinase activities and IRAK-M start at zero, with IRAK-M transcript at one.
- The default uses `F − 1` for ligand binding and `1 + EPIR` in adrenergic turnover and cAMP production. The cAMP exponent and time constant are 5.509 and 0.053 hours. A [separate check](REMAINING_CHECKS.md#what-explains-the-five-adrenergic-entries-in-table-1) explains the five printed adrenergic values using a different resting reference for complex loss.
- [Jin and colleagues, 2003](https://doi.org/10.1124/jpet.103.053256), pp. 94–96, supply candidate receptor values. Messenger RNA synthesis is 2.9 and the initial messenger RNA and free receptor values are 25.8 and 540.7. Degradation and translation rates are derived as `2.9/25.8` and `0.0572 × 540.7/25.8`. The inhibition constant is 26.2, binding coefficient 0.00329, transport rate 0.63, nuclear exit rate 0.57 and recycling fraction 0.49. Jin gives receptor messenger RNA in fmol/g liver, receptor protein in fmol/mg protein and binding in L/(nmol·h). The conversion from Yang’s relative cortisol signal to the ligand concentration of that rat-liver study remains unspecified.
- The nuclear complex denominator `FRN_scale = 1.7400938771705472` was determined from the nominal model response. The peak of the raw `FR_N` signal over the first 24 hours was required to equal the scale used to drive `A`. This self-consistent value is held fixed across all scenarios. The repeat simulation checks this equality at 0.025-hour intervals.

## Verification

Run from the repository root with the packages in [requirements.txt](../../requirements.txt).

```sh
python models/yang_2011_tlr4_dual_regulation/comparison/replay.py --output outputs/yang2011
```

The [replay](comparison/replay.py) compiles Antimony, reads the supplied SBML separately, checks both documents with libSBML and runs each through RoadRunner. All 25 species are compared with [direct mathematical balances](comparison/reference.py) implemented independently in SciPy. Inputs are applied at exact event times. An analytical solution of the scalar input equation checks decay and jump sizes. The simulations use relative and absolute tolerances of 10⁻¹⁰ and 10⁻¹², a maximum step of 0.1 hours and output every 0.025 hours. Windows containing an input use the value after the event at that instant.

The 61 experiment labels correspond to 59 distinct settings. The two 24-hour delay cases recur in the Figure 6 pair. Each setting was run from both model formats and with the separate DOP853 equations. The maximum scaled error is the largest absolute difference divided by one plus the absolute reference value at that sample.

| Check | Result |
|---|---:|
| SBML Level 3 Version 2 consistency errors | 0 |
| Maximum scaled difference between formats | 0 |
| Maximum scaled difference from direct equations | 1.27 × 10⁻⁸ |
| Largest absolute error in the input trajectory | 4.50 × 10⁻⁹ or less |
| Largest absolute discrepancy in peak P between solvers | 1.82 × 10⁻⁸ or less |

The [results](comparison/results.json) contain each condition, peak, final response, signed minima and error measurements. Numerical agreement confirms that the process translations implement the selected equations consistently. The [published-curve checks](comparison/panel_audit.json) test a different question, namely whether that equation set reconstructs each reported result.

## Remaining checks

The highest priorities are the actual input to IKK in Eq. 3, the treatment of signed states and the definition of the second-response peak. The [detailed review](REMAINING_CHECKS.md) separates the model results that support the proposed mechanism from those still in disagreement with the paper.

<!-- begin generated inventory -->

## Default model inventory

| States | Reaction species | Reactions | Rate rules | Assignment rules | Events |
| --- | --- | --- | --- | --- | --- |
| 25 | 25 | 55 | 0 | 0 | 1 |

Each state is counted once. Rate-rule targets are included in the state count. Assignment rules compute derived quantities, and events apply scheduled changes.

### States

| State ID | Initial value | Updated by |
| --- | --- | --- |
| `LPS` | 1 | Reactions |
| `R` | 1 | Reactions |
| `LPSR` | 0 | Reactions |
| `mRNA_R` | 1 | Reactions |
| `IKK` | 0 | Reactions |
| `NFkBn` | 0 | Reactions |
| `mRNA_IkBa` | 1 | Reactions |
| `IkBa` | 0 | Reactions |
| `P` | 1 | Reactions |
| `A` | 1 | Reactions |
| `E` | 1 | Reactions |
| `F` | 1 | Reactions |
| `Rm` | 25.8 | Reactions |
| `RF` | 540.7 | Reactions |
| `FR` | 0 | Reactions |
| `FR_N` | 0 | Reactions |
| `EPI` | 1 | Reactions |
| `REPI` | 1 | Reactions |
| `EPIR` | 0 | Reactions |
| `cAMP` | 1 | Reactions |
| `IRAK` | 0 | Reactions |
| `mRNA_IRAKM` | 1 | Reactions |
| `IRAKM` | 0 | Reactions |
| `PI3K` | 0 | Reactions |
| `Akt` | 0 | Reactions |

### Reactions

A dash marks an empty role. Modifiers influence the rate without being consumed. Kinetic laws are listed by reaction ID in [model.ant](model.ant).

| Reaction ID | Reactant | Product | SBML modifiers |
| --- | --- | --- | --- |
| `LPS_growth` | — | `LPS` | — |
| `LPS_saturation` | `LPS` | — | — |
| `LPS_clearance` | `LPS` | — | — |
| `receptor_translation` | — | `R` | `mRNA_R` |
| `receptor_loss` | `R` | — | — |
| `receptor_binding` | `R` | `LPSR` | `LPS` |
| `receptor_dissociation` | `LPSR` | `R` | — |
| `complex_turnover` | `LPSR` | — | — |
| `receptor_transcription` | — | `mRNA_R` | `P` |
| `receptor_transcript_loss` | `mRNA_R` | — | — |
| `IKK_activation` | — | `IKK` | `IRAK`, `LPSR`, `IkBa` |
| `IKK_amplification` | — | `IKK` | `P` |
| `IKK_inactivation` | `IKK` | — | — |
| `NFkB_entry` | — | `NFkBn` | `IKK`, `IkBa` |
| `NFkB_exit` | `NFkBn` | — | `IkBa` |
| `IkBa_transcription` | — | `mRNA_IkBa` | `NFkBn` |
| `IkBa_transcript_loss` | `mRNA_IkBa` | — | — |
| `IkBa_translation` | — | `IkBa` | `mRNA_IkBa`, `Akt` |
| `IkBa_turnover` | `IkBa` | — | `IKK`, `NFkBn` |
| `IkBa_reference_offset` | `IkBa` | — | — |
| `inflammatory_induction` | — | `P` | `NFkBn`, `E`, `A` |
| `inflammatory_decay` | `P` | — | — |
| `anti_inflammatory_induction` | — | `A` | `cAMP`, `E`, `FR_N` |
| `anti_inflammatory_decay` | `A` | — | — |
| `energetic_induction` | — | `E` | `P`, `A` |
| `energetic_decay` | `E` | — | — |
| `cortisol_release` | — | `F` | `P` |
| `cortisol_clearance` | `F` | — | — |
| `GR_transcription` | — | `Rm` | `FR_N` |
| `GR_transcript_loss` | `Rm` | — | — |
| `GR_translation` | — | `RF` | `Rm` |
| `GR_turnover` | `RF` | — | — |
| `GR_binding` | `RF` | `FR` | `F` |
| `nuclear_transport` | `FR` | `FR_N` | — |
| `GR_recycling` | `FR_N` | `RF` | — |
| `unrecycled_loss` | `FR_N` | — | — |
| `epinephrine_release` | — | `EPI` | `P` |
| `epinephrine_clearance` | `EPI` | — | — |
| `adrenergic_synthesis` | — | `REPI` | — |
| `adrenergic_turnover` | `REPI` | — | — |
| `adrenergic_binding` | `REPI` | `EPIR` | `EPI` |
| `adrenergic_complex_loss` | `EPIR` | — | — |
| `cAMP_production` | — | `cAMP` | `EPIR` |
| `cAMP_turnover` | `cAMP` | — | — |
| `IRAK_activation` | — | `IRAK` | `LPSR`, `IRAKM` |
| `IRAK_inactivation` | `IRAK` | — | — |
| `IRAKM_transcription` | — | `mRNA_IRAKM` | `Akt`, `P` |
| `IRAKM_transcript_loss` | `mRNA_IRAKM` | — | — |
| `IRAKM_translation` | — | `IRAKM` | `mRNA_IRAKM` |
| `IRAKM_degradation` | `IRAKM` | — | — |
| `IRAKM_reference_offset` | `IRAKM` | — | — |
| `PI3K_activation` | — | `PI3K` | `LPSR` |
| `PI3K_inactivation` | `PI3K` | — | — |
| `Akt_activation` | — | `Akt` | `PI3K` |
| `Akt_inactivation` | `Akt` | — | — |

### Rate rules

None. All state derivatives are determined by reaction stoichiometry and kinetic laws.

### Numerical agreement between implementations

All 25 states were compared at 481 times over 24 hours. The largest scaled difference between Antimony and SBML was 0. Against separately coded balances integrated with DOP853, the maximum was 1.33e-07. [Numerical checks](../../docs/inflammation_checks.json) · [Comparison with the paper](COMPARISON.md)

<!-- end generated inventory -->

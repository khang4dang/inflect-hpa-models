# Foteinou 2009 · Corticosteroid modulation of systemic inflammation

[Antimony](model.ant) · [SBML](model.xml) · [Study protocols](../../protocols/foteinou_2009_corticosteroids/README.md) · [Figures and table](COMPARISON.md) · [Remaining questions and checks](REMAINING_CHECKS.md)

Foteinou PT, Calvano SE, Lowry SF, Androulakis IP. *In silico simulation of corticosteroids effect on an NFkB-dependent physicochemical model of systemic inflammation.* PLOS ONE 4(3), e4706 (2009). [Article](https://doi.org/10.1371/journal.pone.0004706) · [PMID 19274080](https://pubmed.ncbi.nlm.nih.gov/19274080/) · [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC2651450/)

**The self-limited response was recovered more closely than the persistent response.** Nine of the eleven Figure 2 curves met the comparison criteria with hourly sampling. In the untreated control shared by the corticosteroid experiments, the pro-inflammatory signal returned to 0.997 times its initial value after 24 hours. The paper shows continued elevation. A reduction in the first peak can be studied with this implementation. Whether treatment prevents a persistent response still depends on recovering that control.

## Model and protocol

The [indirect response model](../foteinou_2009_indirect/MODEL_CARD.md) is reviewed in Equation 1 of this paper. Equations 2–6 replace its single intracellular signal with activity of the kinase IKK, the nuclear fraction of NF-κB and the transcript and protein of its inhibitor IκBα. Activation of NF-κB increases pro-inflammatory transcription. NF-κB also stimulates production of its own inhibitor. The resulting balance between continuing activity and negative feedback determines how quickly the response subsides.

The corticosteroid model adds four receptor states. Free glucocorticoid receptor binds drug and the complex enters the nucleus. In Equation 8 the normalized nuclear complex stimulates IκBα transcription. A separate experiment in Figure 13 redirects this effect to anti-inflammatory production. The model predicts molecular signals and transcriptional responses. Organ function and clinical outcomes are outside the state variables.

### Sources, scales and initial conditions

| Source | Implementation |
|---|---|
| Table 1, p. 4 and Equation 6, p. 13 | All 27 published coefficients were transcribed. The omitted IκBα transcript loss coefficient was derived as 0.46 per hour from a basal transcript value of one. [All values](COMPARISON.md#table-1) are compared with the exported model. |
| Equations 2–6, pp. 12–13 | The time unit is one hour. The endotoxin signal `LPS`, receptor `R`, bound receptor `LPSR`, receptor transcript `mRNA_R`, IKK and the inhibitor states are on the model scales. `NFkBn` is a fraction. `P`, `A` and `E` describe pro-inflammatory, anti-inflammatory and energetic transcriptional patterns. |
| Equation 7, p. 14 and [Jin et al. (2003)](https://doi.org/10.1124/jpet.103.053256), Table 1 and Eqs. 1–7 | Receptor parameters come from a rat liver model. `Rm` starts at 25.8 fmol/g liver, `GR` at 540.7 fmol/mg protein, and the cytosolic and nuclear complexes `DR` and `DRN` at zero. The latter two share the receptor protein scale. |
| Equation 8, p. 15 and Figures 7–13 | Drug concentration `D` is in ng/mL. It is multiplied by 1000/374.4706 for the association rate in L/(nmol·h), using the molecular mass of [methylprednisolone](https://webbook.nist.gov/cgi/cbook.cgi?ID=C83432). The nuclear signal `DRNnorm` is dimensionless. |

The starting values were obtained by setting the untreated derivatives to zero. With no stimulus, the receptor and receptor transcript both equal 0.9480584. The inhibitor transcript equals one, while inhibitor protein, bound endotoxin receptor, IKK and nuclear NF-κB start at zero. The positive solution near one for (`P`, `A`, `E`) is (0.93879055, 0.92718385, 0.94748572). The exported files start immediately after the Figure 2 unit input. No initial value or rate was fitted to the plotted curves.

### Reactions and inputs

- The endotoxin equation is autonomous. Receptor binding transfers `R` into `LPSR`. The printed endotoxin balance has no binding loss.
- The fraction of NF-κB available for entry is `1 − NFkBn`. Stimulated transcription and protein synthesis are separate reactions. The constant subtraction in Equation 3 is retained as `IkBa_basal_offset`, so basal translation is cancelled when the transcript equals one.
- `R` is the endotoxin receptor. `GR` is the free glucocorticoid receptor. They are distinct pools. Nuclear receptor complexes are removed at the full rate, with 49% of the receptors returned to the free pool.
- The three assignment rules evaluate plasma exposure, receptor ligand concentration and normalized nuclear signal. Timed changes in the external input are applied by the replay script at the study boundaries. All intracellular states are carried across those boundaries.

## Verification

Run the [replay script](comparison/replay.py) with the [repository dependencies](../../requirements.txt) installed.

```bash
python models/foteinou_2009_corticosteroids/comparison/replay.py --output outputs/foteinou_corticosteroids
```

The Antimony export and the supplied SBML Level 3 Version 2 file were checked with libSBML and simulated separately with RoadRunner. All 28 cases passed in both formats. Across 96,748 recorded time points per format the largest absolute difference between formats was zero. Each run was also compared with a separate implementation of the scalar balances integrated by DOP853. The largest absolute difference divided by one plus the magnitude of the reference value was 5.12 × 10⁻⁸, below the 10⁻⁶ threshold. Both representations maintained the untreated equilibrium. The [results file](comparison/results.json) records settings, numerical errors, signal peaks, curve scores and file checksums.

The article PDF used for equation and figure checks has SHA-256 `3d2f265c9cb8f04aa52f391a4fb431d8c6b7ff5aef67f8e574c3d44ff0c8c636`. The Jin et al. parameter source has SHA-256 `b42bd7d8c839ea807c0d3b903268c9a8e4b3f3321860f91074b9114884964119`. Original implementation code is covered by the repository [license](../../LICENSE). Figure sources and digitized coordinates are attributed in the [comparison](COMPARISON.md).

<!-- begin generated inventory -->

## Default model inventory

| States | Reaction species | Reactions | Rate rules | Assignment rules | Events |
| --- | --- | --- | --- | --- | --- |
| 15 | 15 | 34 | 0 | 3 | 0 |

Each state is counted once. Rate-rule targets are included in the state count. Assignment rules compute derived quantities, and events apply scheduled changes.

### States

| State ID | Initial value | Updated by |
| --- | --- | --- |
| `LPS` | 1 | Reactions |
| `R` | 0.948058399768001 | Reactions |
| `LPSR` | 0 | Reactions |
| `mRNA_R` | 0.948058399768001 | Reactions |
| `IKK` | 0 | Reactions |
| `NFkBn` | 0 | Reactions |
| `mRNA_IkBa` | 1 | Reactions |
| `IkBa` | 0 | Reactions |
| `P` | 0.938790548799491 | Reactions |
| `A` | 0.927183850373721 | Reactions |
| `E` | 0.947485722987191 | Reactions |
| `Rm` | 25.8 | Reactions |
| `GR` | 540.7 | Reactions |
| `DR` | 0 | Reactions |
| `DRN` | 0 | Reactions |

### Reactions

A dash marks an empty role. Modifiers influence the rate without being consumed. Kinetic laws are listed by reaction ID in [model.ant](model.ant).

| Reaction ID | Reactant | Product | SBML modifiers |
| --- | --- | --- | --- |
| `LPS_growth` | — | `LPS` | — |
| `LPS_saturation` | `LPS` | — | — |
| `LPS_clearance` | `LPS` | — | — |
| `R_transcription` | — | `mRNA_R` | `P` |
| `R_transcript_decay` | `mRNA_R` | — | — |
| `R_translation` | — | `R` | `mRNA_R` |
| `R_degradation` | `R` | — | — |
| `R_binding` | `R` | `LPSR` | `LPS` |
| `R_dissociation` | `LPSR` | `R` | — |
| `R_complex_loss` | `LPSR` | — | — |
| `IKK_activation` | — | `IKK` | `LPSR`, `IkBa` |
| `IKK_feedback` | — | `IKK` | `P` |
| `IKK_inactivation` | `IKK` | — | — |
| `NFkB_nuclear_entry` | — | `NFkBn` | `IKK`, `IkBa` |
| `NFkB_nuclear_exit` | `NFkBn` | — | `IkBa` |
| `IkBa_transcription` | — | `mRNA_IkBa` | `NFkBn` |
| `IkBa_transcript_decay` | `mRNA_IkBa` | — | — |
| `IkBa_translation` | — | `IkBa` | `mRNA_IkBa` |
| `IkBa_basal_offset` | `IkBa` | — | — |
| `IkBa_degradation` | `IkBa` | — | `IKK`, `NFkBn` |
| `P_production` | — | `P` | `NFkBn`, `E`, `A` |
| `P_decay` | `P` | — | — |
| `A_production` | — | `A` | `P`, `E` |
| `A_decay` | `A` | — | — |
| `E_production` | — | `E` | `P`, `A` |
| `E_decay` | `E` | — | — |
| `GR_transcription` | — | `Rm` | `DRN` |
| `GR_transcript_decay` | `Rm` | — | — |
| `GR_translation` | — | `GR` | `Rm` |
| `GR_degradation` | `GR` | — | — |
| `GR_binding` | `GR` | `DR` | — |
| `GR_nuclear_entry` | `DR` | `DRN` | — |
| `GR_recycling` | `DRN` | `GR` | — |
| `GR_nuclear_loss` | `DRN` | — | — |

### Rate rules

None. All state derivatives are determined by reaction stoichiometry and kinetic laws.

### Numerical agreement between implementations

All 15 states were compared at 481 times over 24 hours. The largest scaled difference between Antimony and SBML was 0. Against separately coded balances integrated with DOP853, the maximum was 1.49e-09. [Numerical checks](../../docs/inflammation_checks.json) · [Comparison with the paper](COMPARISON.md)

<!-- end generated inventory -->

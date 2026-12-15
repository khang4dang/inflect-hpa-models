# Rao2019 — Allostatic adaptation and personalized physiological trade-offs in the circadian regulation of the HPA axis: a mathematical modeling approach

Light and stress protocols are used to examine circadian HPA regulation and allostatic adaptation.

Rao R, Androulakis IP. Allostatic adaptation and personalized physiological trade-offs in the circadian regulation of the HPA axis: A mathematical modeling approach. Scientific Reports. 2019;9:11212. [DOI](https://doi.org/10.1038/s41598-019-47605-7).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

## Model and protocol

The default grid1 model uses the recorded parameter point, initial state, and author formulation for nuclear receptor loss. Dawn occurs at `7 + 24k` hours and dusk at `21 + 24k` hours through hour 117. A final light-off event occurs at hour 120. Variants include the printed nuclear-loss formulation and separate acute and periodic stress protocols.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

## Reactions and signals

The default `GR_recycling` reaction returns part of the nuclear receptor pool to free receptor. The remaining loss is represented by `GR_unrecycled_loss`. In the stress variants, acute forcing modifies CRH production and the periodic protocol adds `CRH_external_drive`. Light and dark delays, the light effect, and the acute exposure integral `CORT_integral` retain rate rules where present.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets. The [variants](variants/) directory contains additional protocols.

- HPA/receptor trajectories
- Protocol-dependent rhythm and recovery features

## Verification

The [export report](../../docs/validation_report.json) covers the Antimony and SBML representations, initial values, identifiers, and events.

### Archived numerical checks

All 44 archived Antimony/SBML/CVODE comparisons passed, covering 20 light protocols and 24 acute or periodic stress protocols. Maximum scaled errors were 9.60e-9 and 1.51e-8, respectively.

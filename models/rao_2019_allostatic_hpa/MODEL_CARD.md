# Rao2019 — Allostatic adaptation and personalized physiological trade-offs in the circadian regulation of the HPA axis: a mathematical modeling approach

I use this module to study circadian HPA regulation, allostatic adaptation, and stress responses.

**Reference:** Rao R, Androulakis IP. Allostatic adaptation and personalized physiological trade-offs in the circadian regulation of the HPA axis: A mathematical modeling approach. Scientific Reports. 2019;9:11212. [DOI](https://doi.org/10.1038/s41598-019-47605-7).

## Model and protocol

The default grid1 author-law model uses the recorded parameter point and initial state. Dawn occurs at 7 + 24k hours and dusk at 21 + 24k hours through hour 117, followed by a terminal light-off event at hour 120. Stress protocols are stored as separate variants.

I keep the author-law and printed nuclear-loss formulations as separate interpretations. Each variant carries its own light and stress events.

**Units:** Time is measured in hours; hormone and receptor variables use the source model’s numerical scales.

## Files and outputs

I provide the default equations in `model.ant` and the matching SBML in `model.xml`. `module.json` lists outputs and schedules, and `interface.json` records states, parameters, initial values, and event targets. Additional paired protocols are stored under `variants/` where available.

- HPA/receptor trajectories
- Protocol-dependent rhythm and recovery features

## Verification

I check the paired Antimony/SBML files for matching equations, initial values, event semantics, and identifiers. Results are recorded in the [export validation report](../../docs/validation_report.json).

**Archived numerical checks:** All 44 archived Antimony/SBML/CVODE comparisons passed: 20 light protocols and 24 acute or periodic stress protocols. Maximum scaled errors were 9.60e-9 and 1.51e-8, respectively.

I keep the detailed source records and implementation notes in [metadata.json](metadata.json), with file origins and checksums in [provenance.json](provenance.json).

# Scherholz2020 — Modeling inter-sex and inter-individual variability in response to chronopharmacological administration of synthetic glucocorticoids

I use this module to study variability in HPA responses to timed synthetic glucocorticoid delivery.

**Reference:** Scherholz ML, Rao RT, Androulakis IP. Modeling inter-sex and inter-individual variability in response to chronopharmacological administration of synthetic glucocorticoids. Chronobiology International. 2020;37(2):281–296. Online 2019. [DOI](https://doi.org/10.1080/07420528.2019.1660357).

## Model and protocol

The default B3/IV model is a zero-drug reference with a recorded equilibrated state and daily light from hour 7 to 21. The paired files preserve full initial-value precision. B3/B4 variants and the F3 equation interpretation are identified separately.

I use the inherited candidates IC50 = 26.2 and KM = 0.1. Outputs include rodent corticosterone, receptor states, and normalized drug delivery and exposure states.

**Units:** Time is measured in hours; hormone and receptor variables use the source model’s numerical scales.

## Files and outputs

I provide the default equations in `model.ant` and the matching SBML in `model.xml`. `module.json` lists outputs and schedules, and `interface.json` records states, parameters, initial values, and event targets. Additional paired protocols are stored under `variants/` where available.

- Rodent corticosterone and HPA/receptor trajectories
- Normalized drug delivery and exposure states

## Verification

I check the paired Antimony/SBML files for matching equations, initial values, event semantics, and identifiers. Results are recorded in the [export validation report](../../docs/validation_report.json).

**Archived numerical checks:** All 18 archived B3/B4 SBML/CVODE/Radau/roundtrip comparisons passed after the initial-value serialization correction, with maximum scaled error 2.385e-9. The verification window was 48 hours. F3 has derivative-level checks.

I keep the detailed source records and implementation notes in [metadata.json](metadata.json), with file origins and checksums in [provenance.json](provenance.json).

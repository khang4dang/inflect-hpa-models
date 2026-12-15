# Scherholz2020 — Modeling inter-sex and inter-individual variability in response to chronopharmacological administration of synthetic glucocorticoids

The HPA response to timed synthetic glucocorticoid delivery is modeled across receptor and transit formulations.

Scherholz ML, Rao RT, Androulakis IP. Modeling inter-sex and inter-individual variability in response to chronopharmacological administration of synthetic glucocorticoids. Chronobiology International. 2020;37(2):281–296. Online 2019. [DOI](https://doi.org/10.1080/07420528.2019.1660357).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

## Model and protocol

The default B3/IV model is a zero-drug reference with a recorded equilibrated state. Light events repeat daily from hour 7 to 21, and dose events follow the selected protocol. The paired files preserve full initial-value precision. The inherited parameter candidates are `IC50 = 26.2` and `KM = 0.1`. B3 and B4 protocols are distinguished from the F3 equation interpretation.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

## Reactions and signals

The reactions `GR_CORT_binding` and `GR_GC_binding` describe endogenous and synthetic glucocorticoid binding to the same free receptor pool. Nuclear translocation, receptor recycling, and `GC_elimination` are separate processes. Oral variants include direct absorption or transit through five intermediate states. Light and dark delays and the light effect remain rate rules.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets. The [variants](variants/) directory contains additional protocols.

- Rodent corticosterone and HPA/receptor trajectories
- Normalized drug delivery and exposure states

## Verification

The [export report](../../docs/validation_report.json) covers the Antimony and SBML representations, initial values, identifiers, and events.

### Archived numerical checks

All 18 archived B3/B4 SBML/CVODE/Radau/roundtrip comparisons passed after the initial-value serialization correction, with maximum scaled error 2.385e-9. The verification window was 48 hours. F3 has derivative-level checks.

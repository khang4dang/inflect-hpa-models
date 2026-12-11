# Rao2018 — Modeling the influence of chronopharmacological administration of synthetic glucocorticoids

I use this module to study HPA responses to the timing and delivery of synthetic glucocorticoids.

**Reference:** Rao RT, Scherholz ML, Androulakis IP. Modeling the Influence of Chronopharmacological Administration of Synthetic Glucocorticoids on the Hypothalamic-Pituitary-Adrenal Axis. Chronobiology International. 2018;35(12):1619–1636. [DOI](https://doi.org/10.1080/07420528.2018.1498098).

## Model and protocol

The default H3R/IV model is a zero-drug reference. CRH, ACTH, and CORT start at one, with light initially off. The 72-hour schedule switches light on at hours 6, 30, and 54 and off at 18, 42, and 66. Time-zero additive events in other variants are incorporated into their initial values.

I keep nine equation/route layouts and 27 protocol exports. Routes include IV, fast oral, and slow oral delivery. Drug amounts use normalized model coordinates; equation alternatives retain their own transit, receptor-loss, and challenge definitions.

**Units:** Time is measured in hours; hormone and receptor variables use the source model’s numerical scales.

## Files and outputs

I provide the default equations in `model.ant` and the matching SBML in `model.xml`. `module.json` lists outputs and schedules, and `interface.json` records states, parameters, initial values, and event targets. Additional paired protocols are stored under `variants/` where available.

- Endogenous corticosterone and HPA/receptor states
- Normalized synthetic drug and delivery-compartment states

## Verification

I check the paired Antimony/SBML files for matching equations, initial values, event semantics, and identifiers. Results are recorded in the [export validation report](../../docs/validation_report.json).

**Archived numerical checks:** All 27 archived Antimony/libSBML/CVODE comparisons passed, with maximum scaled error 3.9732e-9.

I keep the detailed source records and implementation notes in [metadata.json](metadata.json), with file origins and checksums in [provenance.json](provenance.json).

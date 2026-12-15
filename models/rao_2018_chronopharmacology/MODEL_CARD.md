# Rao2018 — Modeling the influence of chronopharmacological administration of synthetic glucocorticoids

The timing and delivery of synthetic glucocorticoids are modeled alongside endogenous HPA dynamics.

Rao RT, Scherholz ML, Androulakis IP. Modeling the Influence of Chronopharmacological Administration of Synthetic Glucocorticoids on the Hypothalamic-Pituitary-Adrenal Axis. Chronobiology International. 2018;35(12):1619–1636. [DOI](https://doi.org/10.1080/07420528.2018.1498098).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

## Model and protocol

The default H3R/IV protocol is a zero-drug reference. CRH, ACTH, and CORT start at one with light initially off. The 72-hour schedule switches light on at hours 6, 30, and 54 and off at hours 18, 42, and 66. Additive doses at time zero are included in the initial values. Later doses are scheduled as events.

The 27 protocol exports cover nine combinations of equations and routes, including IV, fast oral, and slow oral delivery. Drug amounts use normalized model coordinates. Each variant retains its transit, receptor-loss, and challenge definitions.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

## Reactions and signals

Endogenous corticosterone and synthetic glucocorticoid binding are distinguished by `GR_CORT_binding` and `GR_GC_binding`. Oral variants include direct absorption or a sequence of transit reactions followed by delayed absorption. In the slow route, gut depletion and transit entry use different rate constants, as do transit exit and absorption. Light and dark delays, the light effect, and inactive delivery states retain their rate rules.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets. The [variants](variants/) directory contains additional protocols.

- Endogenous corticosterone and HPA/receptor states
- Normalized synthetic drug and delivery-compartment states

## Verification

The [export report](../../docs/validation_report.json) covers the Antimony and SBML representations, initial values, identifiers, and events.

### Archived numerical checks

All 27 archived Antimony/libSBML/CVODE comparisons passed, with maximum scaled error 3.9732e-9.

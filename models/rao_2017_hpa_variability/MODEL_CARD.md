# Rao2017 — Modeling the sex differences and interindividual variability in the activity of the hypothalamic-pituitary-adrenal axis

I use this module to study HPA dynamics with three-stage and four-stage light-transit formulations.

**Reference:** Rao RT, Androulakis IP. Modeling the Sex Differences and Interindividual Variability in the Activity of the Hypothalamic-Pituitary-Adrenal Axis. Endocrinology. 2017;158(11):4017–4037. [DOI](https://doi.org/10.1210/en.2017-00544).

## Model and protocol

The default three-stage model has 15 states and starts from the recorded equilibrated state. Light repeats daily from hour 7 to 21. ACTH and stress pulses use trigger times of 1e9 hours, with magnitudes 0.5 and 1. The four-stage variant has 17 states.

I use the declared parameter candidates KM = 0.1 and IC50 = 26.2. The model tracks CRH, ACTH, rodent corticosterone, glucocorticoid receptors, light transit, and stress.

**Units:** Time is measured in hours; hormone and receptor variables use the source model’s numerical scales.

## Files and outputs

I provide the default equations in `model.ant` and the matching SBML in `model.xml`. `module.json` lists outputs and schedules, and `interface.json` records states, parameters, initial values, and event targets. Additional paired protocols are stored under `variants/` where available.

- CRH, ACTH and rodent corticosterone
- Receptor transcript, free and bound receptor, nuclear bound receptor

## Verification

I check the paired Antimony/SBML files for matching equations, initial values, event semantics, and identifiers. Results are recorded in the [export validation report](../../docs/validation_report.json).

**Archived numerical checks:** Six representative Antimony/SBML comparisons passed in the archived verification records, with a 48-hour comparison window.

I keep the detailed source records and implementation notes in [metadata.json](metadata.json), with file origins and checksums in [provenance.json](provenance.json).

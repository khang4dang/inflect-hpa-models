# Pierre2017 — The Hepato-Hypothalamic-Pituitary-Adrenal-Renal Axis: Mathematical Modeling of Cortisol's Production, Metabolism, and Seasonal Variation

I use this 32-state module to study cortisol production, metabolism, clearance, and seasonal regulation.

**Reference:** Pierre K, Schlesinger N, Androulakis IP. The Hepato-Hypothalamic-Pituitary-Adrenal-Renal Axis: Mathematical Modeling of Cortisol’s Production, Metabolism, and Seasonal Variation. Journal of Biological Rhythms. 2017;32(5):469–484. [DOI](https://doi.org/10.1177/0748730417729929).

## Model and protocol

The default model uses the recorded initial state, the printed cytoplasmic BMAL-loss interpretation (nuclear_loss = 0), and numerical scales interface_scale = signal_scale = 1. The spring protocol uses nseason = 1 and daily light from hour 6 to 18.

I represent seasonal protocols through coordinated changes to photoperiod and the adrenal exponent. The HSD1 knockout protocol sets k8a to zero. The model connects endocrine dynamics, glucocorticoid receptors, peripheral clocks, inflammation, and cortisol/cortisone conversion.

**Units:** Time is measured in hours; hormone and receptor variables use the source model’s numerical scales.

## Files and outputs

I provide the default equations in `model.ant` and the matching SBML in `model.xml`. `module.json` lists outputs and schedules, and `interface.json` records states, parameters, initial values, and event targets. Additional paired protocols are stored under `variants/` where available.

- Cortisol and cortisone model trajectories
- HPA, receptor, peripheral clock and inflammatory model states

## Verification

I check the paired Antimony/SBML files for matching equations, initial values, event semantics, and identifiers. Results are recorded in the [export validation report](../../docs/validation_report.json).

**Archived numerical checks:** All six archived 32-state SBML comparisons passed, with maximum scaled error 2.56e-8. A separate Linux check also passed all six cases. The archived comparison window was 48 hours.

I keep the detailed source records and implementation notes in [metadata.json](metadata.json), with file origins and checksums in [provenance.json](provenance.json).

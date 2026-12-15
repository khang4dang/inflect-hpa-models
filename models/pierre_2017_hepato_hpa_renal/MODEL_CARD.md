# Pierre2017 — The Hepato-Hypothalamic-Pituitary-Adrenal-Renal Axis: Mathematical Modeling of Cortisol's Production, Metabolism, and Seasonal Variation

The 32-state model links seasonal changes in cortisol production to metabolism, clearance, inflammation, and peripheral clocks.

Pierre K, Schlesinger N, Androulakis IP. The Hepato-Hypothalamic-Pituitary-Adrenal-Renal Axis: Mathematical Modeling of Cortisol’s Production, Metabolism, and Seasonal Variation. Journal of Biological Rhythms. 2017;32(5):469–484. [DOI](https://doi.org/10.1177/0748730417729929).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

## Model and protocol

The default model uses the recorded initial state, the printed cytoplasmic BMAL-loss interpretation (`nuclear_loss = 0`), and numerical scales `interface_scale = signal_scale = 1`. The spring protocol sets `nseason = 1` with recurring light events at hours 6 and 18. Seasonal protocols vary photoperiod and the adrenal exponent together. The HSD1 knockout sets `k8a` to zero.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

## Reactions and signals

The reactions `HSD1_cortisone_to_cortisol` and `HSD2_cortisol_to_cortisone` connect peripheral cortisol and cortisone in opposite directions. Assignment rules calculate their enzyme-dependent rates, binding signals, and feedback terms. Receptor production, binding, nuclear import, and recycling are resolved separately for the central and peripheral pathways.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets.

- Cortisol and cortisone model trajectories
- HPA, receptor, peripheral clock and inflammatory model states

## Verification

The [export report](../../docs/validation_report.json) covers the Antimony and SBML representations, initial values, identifiers, and events.

### Archived numerical checks

All six archived 32-state SBML comparisons passed, with maximum scaled error 2.56e-8. A separate Linux check also passed all six cases. The archived comparison window was 48 hours.

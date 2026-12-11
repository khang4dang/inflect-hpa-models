# Li2024 — Computational modeling of the synergistic role of GCN2 and the HPA axis in regulating the integrated stress response in the central circadian timing system

I use this module to study GCN2, the integrated stress response, circadian dynamics, and the HPA axis.

**Reference:** Li Y, Lu L, Levy JL, Anthony TG, Androulakis IP. Computational modeling of the synergistic role of GCN2 and the HPA axis in regulating the integrated stress response in the central circadian timing system. Physiological Genomics. 2024;56(8):531–543. [DOI](https://doi.org/10.1152/physiolgenomics.00030.2024).

## Model and protocol

The default inherited-clock model has 500 eleven-state neurons and seven HPA/receptor states, for 5,507 states. Its 48-hour combined-intervention protocol changes the GCN2 pool at hour 12, applies stress at hours 18–21, changes the eIF2alpha pool at 24, sets ATF4 degradation to zero at 30, uncouples at 36, and recouples at 42. Light and stress events complete at hour 48.

I keep the literal-clock and inherited-clock equation interpretations as separate variants, using the final journal article and revised supplement as the source references. The neuronal population is synthetic.

**Units:** Time is measured in hours; hormone and receptor variables use the source model’s numerical scales.

## Files and outputs

I provide the default equations in `model.ant` and the matching SBML in `model.xml`. `module.json` lists outputs and schedules, and `interface.json` records states, parameters, initial values, and event targets. Additional paired protocols are stored under `variants/` where available.

- Neuronal clock and integrated-stress-response states
- CRH, ACTH, corticosterone and receptor states

## Verification

I check the paired Antimony/SBML files for matching equations, initial values, event semantics, and identifiers. Results are recorded in the [export validation report](../../docs/validation_report.json).

**Archived numerical checks:** Two full 500-cell archived exports passed comparisons for all 5,507 state trajectories, with maximum scaled difference about 2.30e-9. The archived transport checks cover 24 representative full and reduced-network cases.

I keep the detailed source records and implementation notes in [metadata.json](metadata.json), with file origins and checksums in [provenance.json](provenance.json).

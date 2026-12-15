# Li2024 — Computational modeling of the synergistic role of GCN2 and the HPA axis in regulating the integrated stress response in the central circadian timing system

The integrated stress response is coupled to the neuronal clock and HPA axis through GCN2 signaling.

Li Y, Lu L, Levy JL, Anthony TG, Androulakis IP. Computational modeling of the synergistic role of GCN2 and the HPA axis in regulating the integrated stress response in the central circadian timing system. Physiological Genomics. 2024;56(8):531–543. [DOI](https://doi.org/10.1152/physiolgenomics.00030.2024).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

## Model and protocol

The default inherited-clock model contains 500 synthetic neurons with eleven states each and seven shared HPA and receptor states, giving 5,507 states. The literal-clock and inherited-clock formulations are separate variants based on the final journal article and revised supplement.

The 48-hour protocol uses events to change the GCN2 pool at hour 12, apply stress from hours 18 to 21, change the eIF2α pool at hour 24, and set ATF4 degradation to zero at hour 30. Neurons are uncoupled at hour 36 and recoupled at hour 42. The light and stress schedule ends at hour 48.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

## Reactions and signals

Each neuron has reactions for GCN2 activation and deactivation, eIF2α phosphorylation and dephosphorylation, and ATF4 synthesis and degradation. For example, `cell0_GCN2_active_activation` and `cell0_eIF2a_P_phosphorylation` identify two steps in the first neuron. Assignment rules compute the coupling signals. Hormone production, clearance, receptor binding, nuclear import, and recycling are represented in the shared HPA subsystem.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets. The [variants](variants/) directory contains additional protocols.

- Neuronal clock and integrated-stress-response states
- CRH, ACTH, corticosterone and receptor states

## Verification

The [export report](../../docs/validation_report.json) covers the Antimony and SBML representations, initial values, identifiers, and events.

### Archived numerical checks

Two full 500-cell archived exports passed comparisons for all 5,507 state trajectories, with maximum scaled difference about 2.30e-9. The archived transport checks cover 24 representative full and reduced-network cases.

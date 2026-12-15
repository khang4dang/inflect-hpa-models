# Li2023 — SCN–HPA–periphery precursor

The adjacent precursor implementation connects the SCN and HPA axis to a population of peripheral clocks.

Li Y, Androulakis IP. The SCN-HPA-Periphery Circadian Timing System: Mathematical Modeling of Clock Synchronization and the Effects of Photoperiod on Jetlag Adaptation. Journal of Biological Rhythms. 2023;38(6):601–616. [DOI](https://doi.org/10.1177/07487304231188541).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

## Model and protocol

The full precursor contains 200 core cells, 600 shell cells, seven shared HPA states, four peripheral transport and receptor states, and 1,000 seven-state peripheral clocks. All 13,411 states start at one. A recurring light event sets dawn at hour zero and dusk at hour 12. Reduced networks are stored as separate variants.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

## Reactions and signals

Assignment rules calculate the coupling signals between neurons. The reactions `periphery_F_inflow` and `periphery_F_outflow` reproduce the lag between the central hormone signal and the peripheral response. Peripheral receptor binding and nuclear import are explicit processes. The nuclear receptor complex modulates transcriptional activation in each peripheral clock.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets. The [variants](variants/) directory contains additional protocols.

- SCN core/shell clock and transmitter states
- HPA/receptor and peripheral transport states
- Individual peripheral molecular clocks

## Verification

The [export report](../../docs/validation_report.json) covers the Antimony and SBML representations, initial values, identifiers, and events.

### Archived numerical checks

The archived 96-state test system passed three protocols and 2,304 scalar derivative checks. The full 13,411-state implementation is listed separately in the export report.

# Li2023 — SCN–HPA–periphery precursor

I use the adjacent precursor implementation in this module to study SCN, HPA, and peripheral-clock interactions.

**Reference:** Li Y, Androulakis IP. The SCN-HPA-Periphery Circadian Timing System: Mathematical Modeling of Clock Synchronization and the Effects of Photoperiod on Jetlag Adaptation. Journal of Biological Rhythms. 2023;38(6):601–616. [DOI](https://doi.org/10.1177/07487304231188541).

## Model and protocol

The full precursor contains 200 core cells, 600 shell cells, seven HPA states, four peripheral transport/receptor states, and 1,000 seven-state peripheral clocks, for 13,411 states. All states start at one. Light follows recurring LD12 with dawn at hour zero and dusk at hour 12.

I retain the precursor identity in the model metadata and keep reduced-network variants separately. Nuclear bound receptor multiplies transcriptional activation in the peripheral clock equations.

**Units:** Time is measured in hours; hormone and receptor variables use the source model’s numerical scales.

## Files and outputs

I provide the default equations in `model.ant` and the matching SBML in `model.xml`. `module.json` lists outputs and schedules, and `interface.json` records states, parameters, initial values, and event targets. Additional paired protocols are stored under `variants/` where available.

- SCN core/shell clock and transmitter states
- HPA/receptor and peripheral transport states
- Individual peripheral molecular clocks

## Verification

I check the paired Antimony/SBML files for matching equations, initial values, event semantics, and identifiers. Results are recorded in the [export validation report](../../docs/validation_report.json).

**Archived numerical checks:** The archived 96-state test system passed three protocols and 2,304 scalar derivative checks. The full 13,411-state export has the equation, initialization, event, and internal-structure checks recorded in the current package validation report.

I keep the detailed source records and implementation notes in [metadata.json](metadata.json), with file origins and checksums in [provenance.json](provenance.json).

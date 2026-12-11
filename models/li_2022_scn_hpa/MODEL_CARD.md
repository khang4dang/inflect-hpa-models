# Li2022 — Light-induced synchronization of the SCN coupled oscillators and implications for entraining the HPA axis

I use this module to connect a fixed 800-neuron SCN network with the HPA axis.

**Reference:** Li Y, Androulakis IP. Light-induced synchronization of the SCN coupled oscillators and implications for entraining the HPA axis. Frontiers in Endocrinology. 2022;13:960351. [DOI](https://doi.org/10.3389/fendo.2022.960351).

## Model and protocol

The full model contains 200 core and 600 shell neurons with eight states each, plus seven HPA/receptor states, for 6,407 states. All states start at one. The default protocol uses LD12, dawn at hour zero, light intensity 1, and kc = 1/150.

I freeze the graph and heterogeneous neuronal coefficients in the included inputs. Coupling proceeds from the neuronal network to the HPA subsystem. The small example has two core neurons, six shell neurons, and 71 states.

**Units:** Time is measured in hours; hormone and receptor variables use the source model’s numerical scales.

## Files and outputs

I provide the default equations in `model.ant` and the matching SBML in `model.xml`. `module.json` lists outputs and schedules, and `interface.json` records states, parameters, initial values, and event targets. Additional paired protocols are stored under `variants/` where available.

- Individual and ensemble clock/transmitter states
- CRH, ACTH, rodent corticosterone and receptor states

## Verification

I check the paired Antimony/SBML files for matching equations, initial values, event semantics, and identifiers. Results are recorded in the [export validation report](../../docs/validation_report.json).

The full export passed six all-equation derivative fixtures, with maximum absolute difference 3.0421e-14, and libSBML internal consistency with zero errors or warnings. The 71-state example passed all libSBML consistency categories and a 49-hour CVODE/DOP853 comparison over 197 samples, with maximum normalized error 1.6661e-8. Light transitions occurred at hours 12, 24, 36, and 48. See [validation.json](validation.json) and the [reference inputs](../../reference/li2022/README.md).

**Archived numerical checks:** The archived Python/C implementation passed 12 MATLAB derivative fixtures and independent 24-hour SCN/HPA comparisons. A separate 6,407-state, 2,400-hour independent-solver refinement passed its recorded checks.

I keep the detailed source records and implementation notes in [metadata.json](metadata.json), with file origins and checksums in [provenance.json](provenance.json).

# Li2022 — Light-induced synchronization of the SCN coupled oscillators and implications for entraining the HPA axis

A fixed network of 800 SCN neurons drives the HPA axis through the mean AVP signal from the shell.

Li Y, Androulakis IP. Light-induced synchronization of the SCN coupled oscillators and implications for entraining the HPA axis. Frontiers in Endocrinology. 2022;13:960351. [DOI](https://doi.org/10.3389/fendo.2022.960351).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

## Model and protocol

The 6,407 states comprise eight states per neuron across 200 core and 600 shell neurons, plus seven shared HPA and receptor states. All states start at one. The default 12-hour light and 12-hour dark cycle begins at dawn with light intensity 1 and `kc = 1/150`. A smaller [example](examples/) contains two core neurons, six shell neurons, and 71 states.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

## Reactions and signals

Cell-specific reactions describe clock transcription, protein synthesis, nuclear transport, degradation, and VIP or AVP turnover. Assignment rules calculate weighted coupling signals and `mean_shell_AVP` from the fixed graph and neuronal coefficients. The recurring `light_switch` event sets the light input. In the HPA subsystem, ACTH drives `hpa_CORT_production` and the receptor complex enters the nucleus through `hpa_DR_nuclear_import`.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets.

- Individual and ensemble clock/transmitter states
- CRH, ACTH, rodent corticosterone and receptor states

## Verification

The [export report](../../docs/validation_report.json) covers the Antimony and SBML representations, initial values, identifiers, and events. The full-network derivative checks and the 49-hour comparison for the 71-state example are documented in [validation.json](validation.json) and the [reference guide](../../reference/li2022/README.md).

### Archived numerical checks

The archived Python/C implementation passed 12 MATLAB derivative fixtures and independent 24-hour SCN/HPA comparisons. A separate 6,407-state, 2,400-hour independent-solver refinement passed its recorded checks.

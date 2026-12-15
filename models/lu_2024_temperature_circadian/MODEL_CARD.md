# Lu2024 — Mathematical modeling of temperature-induced circadian rhythms

The single-cell model links temperature sensing to the heat-shock response and circadian clock.

Lu L, Li Y, Schloss R, Androulakis IP. Mathematical modeling of temperature-induced circadian rhythms. Frontiers in Systems Biology. 2024;4:1256398. [DOI](https://doi.org/10.3389/fsysb.2024.1256398).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

## Model and protocol

The eleven states comprise seven molecular clock variables, active HSF1, inducible HSP, and two temperature signals. All states start at one. A recurring event switches temperature between 38.5 and 35.5 °C every 12 hours.

Time is measured in hours, temperature in degrees Celsius, and cell states use the source model’s numerical scales.

## Reactions and signals

The mathematical temperature signals `TS1` and `TS2` retain rate rules. HSF1 activation and deactivation, inducible HSP synthesis and degradation, and clock protein transport are named reactions. In particular, `actHSF1_activation` depends on `TS2`, and `mPerCry_transcription` depends on active HSF1 and inducible HSP.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets.

- Clock transcript/protein states
- Active HSF1, inducible HSP and temperature-sensing coordinates

## Verification

The [export report](../../docs/validation_report.json) covers the Antimony and SBML representations, initial values, identifiers, and events.

### Archived numerical checks

Six nominal export tests passed. A 4,800-hour settling run followed by a 72-hour CVODE/DOP853 comparison had maximum scaled error 3.16188e-7. The checks included the 12-hour temperature events.

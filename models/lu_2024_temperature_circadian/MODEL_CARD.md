# Lu2024 — Mathematical modeling of temperature-induced circadian rhythms

I use this single-cell module to study temperature-driven circadian and heat-shock responses.

**Reference:** Lu L, Li Y, Schloss R, Androulakis IP. Mathematical modeling of temperature-induced circadian rhythms. Frontiers in Systems Biology. 2024;4:1256398. [DOI](https://doi.org/10.3389/fsysb.2024.1256398).

## Model and protocol

The model has 11 states: seven molecular-clock coordinates, active HSF1, inducible HSP, and two temperature-sensing states. All states start at one. Temperature switches between 38.5 and 35.5 degrees Celsius every 12 hours.

This module supplies the temperature and circadian component of the collection. I track clock transcripts and proteins, HSF1, HSP, and temperature-sensing states.

**Units:** Time is measured in hours, temperature in degrees Celsius, and cell states use the source model’s numerical scales.

## Files and outputs

I provide the default equations in `model.ant` and the matching SBML in `model.xml`. `module.json` lists outputs and schedules, and `interface.json` records states, parameters, initial values, and event targets. Additional paired protocols are stored under `variants/` where available.

- Clock transcript/protein states
- Active HSF1, inducible HSP and temperature-sensing coordinates

## Verification

I check the paired Antimony/SBML files for matching equations, initial values, event semantics, and identifiers. Results are recorded in the [export validation report](../../docs/validation_report.json).

**Archived numerical checks:** Six nominal export tests passed. A 4,800-hour settling run followed by a 72-hour CVODE/DOP853 comparison had maximum scaled error 3.16188e-7. The checks included the 12-hour temperature events.

I keep the detailed source records and implementation notes in [metadata.json](metadata.json), with file origins and checksums in [provenance.json](provenance.json).

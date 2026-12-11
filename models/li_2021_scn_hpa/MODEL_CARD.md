# Li2021 — Light entrainment of the SCN circadian clock and implications for personalized alterations of corticosterone rhythms in shift work and jet lag

I use this 23-state module to connect SCN core and shell oscillators with HPA dynamics.

**Reference:** Li Y, Androulakis IP. Light entrainment of the SCN circadian clock and implications for personalized alterations of corticosterone rhythms in shift work and jet lag. Scientific Reports. 2021;11:17929. [DOI](https://doi.org/10.1038/s41598-021-97019-7).

## Model and protocol

All states start at one. The default light settings are light_intensity = 0.04, period = 24 hours, and photoperiod = 12 hours. Light first switches off at hour 12 and then follows the recurring schedule.

The model contains one eight-state core oscillator, one eight-state shell oscillator, and seven HPA/receptor states. Coupling proceeds from SCN AVP to the HPA subsystem. Jet-lag, shift-work, and staged coupling studies use explicit protocol schedules.

**Units:** Time is measured in hours; hormone and receptor variables use the source model’s numerical scales.

## Files and outputs

I provide the default equations in `model.ant` and the matching SBML in `model.xml`. `module.json` lists outputs and schedules, and `interface.json` records states, parameters, initial values, and event targets. Additional paired protocols are stored under `variants/` where available.

- Clock transcripts/proteins, VIP and AVP
- CRH, ACTH, rodent corticosterone and receptor states

## Verification

I check the paired Antimony/SBML files for matching equations, initial values, event semantics, and identifiers. Results are recorded in the [export validation report](../../docs/validation_report.json).

**Archived numerical checks:** Archived checks passed 60 derivative fixtures, with maximum scaled error 8.338e-16. The nominal DOP853/Radau comparison had maximum scaled error 4.1095e-8. Nominal Antimony/SBML transport was also executed.

I keep the detailed source records and implementation notes in [metadata.json](metadata.json), with file origins and checksums in [provenance.json](provenance.json).

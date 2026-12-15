# Li2021 — Light entrainment of the SCN circadian clock and implications for personalized alterations of corticosterone rhythms in shift work and jet lag

The SCN core and shell oscillators are coupled to the HPA axis through AVP.

Li Y, Androulakis IP. Light entrainment of the SCN circadian clock and implications for personalized alterations of corticosterone rhythms in shift work and jet lag. Scientific Reports. 2021;11:17929. [DOI](https://doi.org/10.1038/s41598-021-97019-7).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

## Model and protocol

This 23-state model combines an eight-state core oscillator, an eight-state shell oscillator, and seven HPA and receptor states. All states start at one. The defaults are `light_intensity = 0.04`, `period = 24` hours, and `photoperiod = 12` hours. The recurring light event first switches off at hour 12. Jet-lag, shift-work, and staged coupling studies use explicit protocol schedules.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

## Reactions and signals

Light induction of Per/Cry transcription is represented by `PerCry_mRNA_core_light_induction`. Clock protein translation, nuclear import and export, complex formation, and turnover are resolved separately. Shell transport retains a distinct gain and loss where the two state equations use different scaling factors. VIP and AVP each have production and clearance reactions. AVP modulates `CRH_clearance`, linking the clock to HPA signaling.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets.

- Clock transcripts/proteins, VIP and AVP
- CRH, ACTH, rodent corticosterone and receptor states

## Verification

The [export report](../../docs/validation_report.json) covers the Antimony and SBML representations, initial values, identifiers, and events.

### Archived numerical checks

The archived implementation passed 60 derivative fixtures, with maximum scaled error 8.338e-16. The nominal DOP853/Radau comparison had maximum scaled error 4.1095e-8. Nominal Antimony/SBML transport was also executed.

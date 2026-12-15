# Module interface, schema 1.0

The same folder structure and metadata fields are used across all ten modules. Each model retains its equations, parameter names, and biological variables.

| Entry | Contents |
|---|---|
| `catalog.json` | Model IDs, directories, state and reaction counts, and protocols |
| `module.json` | Model files, checksums, SBML version, outputs, time convention, schedule, and verification status |
| `interface.json` | Reaction species, rate-rule states, assignment variables, parameters, compartments, SBML attributes, and event targets |
| `model.ant` | Named reactions, kinetic laws, rules, and events for the default protocol |
| `model.xml` | Matching SBML equations, initialization, and events |
| `MODEL_CARD.md`, `metadata.json` | Model description, source references, assumptions, and verification records |

Each `module.json.outputs[]` entry contains an SBML `id`, its native unit attribute or `not_declared`, and an interpretation note. Output IDs are checked against the SBML model. The original identifiers and initial values are retained in `interface.json`. The `states` list includes species governed by reactions and the states listed in `rate_rule_targets`. Each species is placed in a fixed compartment of size one so that the numerical concentration change equals the sum of its signed reaction rates.

A single transfer connects two species when their loss and gain terms match. Separately scaled loss and gain terms are recorded as distinct reactions. For example, Li2021 uses independent shell rate multipliers. Hormones that regulate receptor binding without a corresponding hormone loss are represented as modifiers. Regulatory inputs may also be mediated by assignment rules, such as mean AVP in the SCN network.

The remaining rate rules describe light and dark delays, stress decay, integrated exposure, temperature signals, and inactive route placeholders. Scheduled doses and switches are applied as SBML events.

`schedule.max_supported_time_hours` gives the end of a finite event schedule; recurring or static schedules use `null`. The default Rao2018, Rao2019, and Li2024 schedules cover 72, 120, and 48 hours. Simulation test durations are recorded separately in the verification reports. Variants carry their own event schedules.

The runner starts at time zero with the complete exported initial state. It uses CVODE with relative tolerance `1e-8` and absolute tolerance `1e-10`, and returns `time` plus the declared output IDs. SBML events update their target parameters or states at the specified times. Outputs are saved to the ignored `outputs/` folder, with a fresh filename for each run.

Each module runs in a separate simulator instance. When modules are connected, namespaces, hormone identities, concentration scales, reference volumes, time units, input drivers, and feedback equations are defined explicitly. This keeps repeated names such as `CORT` and `CRH` associated with their own model states.

Li2022 uses a fixed graph, frozen neuronal coefficients, and recurring light events. Li2023 uses the adjacent precursor implementation. Lu2024 provides a nominal single cell. Each model card describes the corresponding default protocol and variants.

# Module interface, schema 1.0

I use the same file and metadata structure for all ten modules. Each model retains its equations, parameter names, and biological variables.

| Entry | Contents |
|---|---|
| `catalog.json` | Model IDs, directories, state counts, and protocols |
| `module.json` | Model files, checksums, SBML version, outputs, time convention, schedule, and verification status |
| `interface.json` | Rate-rule states, assignment variables, parameters, compartments, SBML attributes, and event targets |
| `model.ant` | Antimony equations for the default protocol |
| `model.xml` | Matching SBML equations, initialization, and events |
| `MODEL_CARD.md`, `metadata.json` | Model description, source references, assumptions, and verification records |

Each `module.json.outputs[]` entry contains an SBML `id`, its native unit attribute or `not_declared`, and an interpretation note. Output IDs are checked against the SBML model. I preserve the model's initial values and SBML types in `interface.json`. Rate-rule parameters represent integrated states and can be selected by their identifiers in RoadRunner.

`schedule.max_supported_time_hours` gives the end of a finite event schedule; recurring or static schedules use `null`. The default Rao2018, Rao2019, and Li2024 schedules cover 72, 120, and 48 hours. Simulation test durations are recorded separately in the verification reports. Variants carry their own event schedules.

The runner starts at time zero with the complete exported initial state. It uses CVODE with relative tolerance `1e-8` and absolute tolerance `1e-10`, and returns `time` plus the declared output IDs. SBML events update their target parameters or states at the specified times. Outputs are saved to the ignored `outputs/` folder, with a fresh filename for each run.

I run the models in separate simulator instances. To connect modules, I define their namespaces, hormone identities, concentration scales, reference volumes, time units, input drivers, and feedback equations explicitly. This keeps repeated names such as `CORT` and `CRH` associated with their own model states.

Li2022 uses a fixed graph, frozen neuronal coefficients, and recurring light events. Li2023 uses the adjacent precursor implementation. Lu2024 provides a nominal single cell. Each model card describes the corresponding default protocol and variants.

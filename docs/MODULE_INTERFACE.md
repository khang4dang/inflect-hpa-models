# Module interface, schema 1.0

The same folder structure and metadata fields are used across all 13 modules. Each model retains its equations, parameter names, and biological variables.

| Entry | Contents |
|---|---|
| `catalog.json` | Model IDs, directories, state and reaction counts, and protocols |
| `module.json` | Model files, checksums, SBML version, outputs, time convention, schedule, and verification status |
| `interface.json` | Reaction species, rate-rule states, assignment variables, parameters, compartments, SBML attributes, and event targets |
| `model.ant` | Named reactions, kinetic laws, rules, and events for the default protocol |
| `model.xml` | Matching SBML equations, initialization, and events |
| `MODEL_CARD.md`, `metadata.json` | Model description, source references, assumptions, and verification records |

The `collection` field in `catalog.json` groups the three systemic inflammation models under `inflammation` and the ten HPA and circadian models under `hpa`. Model IDs and folder paths remain independent of those labels. Each study has a separate parameter set and interpretation of its outputs.

The `study_protocols` list in each module and in the root catalog identifies the [available experiments](../protocols/README.md). Both formats are stored in `protocols/<model_id>/<protocol>/`. Use `--protocol <protocol>` with the runner to select that experiment. The named files supply all protocol parameters and events, including studies where only a coefficient changes. Counts in the module interface describe the default. The protocol tables give the corresponding experimental counts.

Each `module.json.outputs[]` entry contains an SBML `id`, its native unit attribute or `not_declared`, and an interpretation note. Output IDs are checked against the SBML model. The original identifiers and initial values are retained in `interface.json`. The `states` list includes species governed by reactions and the states listed in `rate_rule_targets`. Each species is placed in a fixed compartment of size one so that the numerical concentration change equals the sum of its signed reaction rates.

A single transfer connects two species when their loss and gain terms match. Separately scaled loss and gain terms are recorded as distinct reactions. For example, Li2021 uses independent shell rate multipliers. Hormones that regulate receptor binding without a corresponding hormone loss are represented as modifiers. Regulatory inputs may also be mediated by assignment rules, such as mean AVP in the SCN network.

In Rao2017, all continuous states are reaction species. The module ID remains `rao_2017_hpa_variability`. The SBML model ID of the default is now `rao2017_hpa`. The former default, `rao2017_3`, is available as a [comparison variant](../models/rao_2017_hpa_variability/variants/hpa/source_three_stage/model.ant). The new default begins at midnight before equilibration. The [challenge protocol](../models/rao_2017_hpa_variability/MODEL_CARD.md#independent-challenges) uses matched controls and independent runs. In other models, rate rules can describe delays, integrated exposure, temperature signals and inactive route placeholders. Scheduled doses and switches are applied as SBML events.

**Rao2017 reaction rates.** In the default module, `CRH_production` now reports ongoing synthesis alone. Use `CRH_production + CRH_stress_production` for the previous total synthesis rate. The new contribution is zero in the absence of a stress signal. The [pulse convention](../models/rao_2017_hpa_variability/MODEL_CARD.md#crh-production-during-acute-stress) uses `stress_amount = 1` and `ks = 40`. The exported state IDs and challenge inputs are unchanged.

`schedule.max_supported_time_hours` gives the end of a finite event schedule; recurring or static schedules use `null`. The default Rao2018, Rao2019, and Li2024 schedules cover 72, 120, and 48 hours. Simulation test durations are recorded separately in the verification reports. Variants carry their own event schedules.

The runner starts at time zero with the complete exported initial state. It uses CVODE with relative tolerance `1e-8` and absolute tolerance `1e-10`, and returns `time` plus the declared output IDs. SBML events update their target parameters or states at the specified times. Outputs are saved to the ignored `outputs/` folder, with a fresh filename for each run.

Each module runs in a separate simulator instance. When modules are connected, namespaces, hormone identities, concentration scales, reference volumes, time units, input drivers, and feedback equations are defined explicitly. This keeps repeated names such as `CORT` and `CRH` associated with their own model states.

In Rao2018, `CORT` is endogenous cortisol. In the rodent HPA models, `CORT` or `hpa_CORT` represents corticosterone. The [paper comparisons](PAPER_REVIEW.md) document each interpretation. Pierre2017 uses `Fcentral` and `Fperiphery` for cortisol. Lu2024 models a temperature-driven peripheral clock.

Li2022 uses a fixed graph, frozen neuronal coefficients, and recurring light events. Li2023 uses an expanded precursor. The Li2024 default uses a powered Bmal1 denominator. The [supplementary Eq. 12 variant](../models/li_2024_gcn2_hpa/MODEL_CARD.md#paper-comparison) uses the unpowered constant. Each model card describes the corresponding default protocol and variants.

# INFLECT mechanistic models

Thirteen papers by Ioannis P. (Yannis) Androulakis and collaborators are represented in reaction-based Antimony and SBML Level 3 Version 2. Each model can be run separately. The model cards link the equations, inputs and controls to the paper's figures and tables.

| Collection | Papers | Where to start |
|---|---:|---|
| [Systemic inflammation](#systemic-inflammation) | 3 | [Compare the indirect response, NF-κB and TLR4 models](docs/INFLAMMATION.md) |
| [HPA and circadian regulation](#hpa-and-circadian-regulation) | 10 | [Explore endocrine rhythms, stress, drug timing and biological clocks](#hpa-and-circadian-regulation) |

[Run a model](#run-a-model) · [30 study protocols](protocols/README.md) · [Original figures and replication results](docs/COMPARISONS.md) · [Verification](docs/VERIFICATION.md)

The [remaining questions](docs/REMAINING_CHECKS.md) explain which conclusions were recovered and where the simulations differ. The [equation review](docs/PAPER_REVIEW.md) traces the models to articles, supplements and available study implementations.

## How the processes are represented

In [Rao2017](models/rao_2017_hpa_variability/model.ant), ACTH stimulates corticosterone production. Production and clearance are defined as separate reactions.

```antimony
CORT_production: => CORT; kp3*ACTH;
CORT_clearance: CORT =>; Vd3*CORT/(Kd3+CORT);
```

In the [SBML file](models/rao_2017_hpa_variability/model.xml), ACTH is a modifier of production and CORT is its product. The free receptor is converted to a bound receptor by `GR_CORT_binding`, followed by nuclear translocation and recycling. Each process can be inspected or changed independently.

The simulator combines the reaction rates using their stoichiometry. In Rao2017, [ongoing and stress-induced CRH synthesis](models/rao_2017_hpa_variability/MODEL_CARD.md#crh-production-during-acute-stress) are separate reactions. Their sum gives total CRH production. Light and dark transit, light effects and stress clearance are also reactions. Other modules use rate rules for selected signals and integrated outputs. Scheduled changes such as drug doses and light switches are represented by events.

## Models

Select a count to open the corresponding list. The verification section in each model card records completed checks, remaining comparisons and the evidence needed to resolve them. For large networks, the cell index links to the full identifier lists.

### Systemic inflammation

| Model | States | Reactions | Rate rules | Default model and protocol | Study protocols |
|---|---:|---:|---:|---|---:|
| [Foteinou 2009 · Indirect response](models/foteinou_2009_indirect/MODEL_CARD.md) | [8](models/foteinou_2009_indirect/MODEL_CARD.md#states) | [19](models/foteinou_2009_indirect/MODEL_CARD.md#reactions) | [0](models/foteinou_2009_indirect/MODEL_CARD.md#rate-rules) | Indirect signaling with a unit resting state | [1 pair](protocols/foteinou_2009_indirect/README.md) |
| [Foteinou 2009 · Corticosteroids](models/foteinou_2009_corticosteroids/MODEL_CARD.md) | [15](models/foteinou_2009_corticosteroids/MODEL_CARD.md#states) | [34](models/foteinou_2009_corticosteroids/MODEL_CARD.md#reactions) | [0](models/foteinou_2009_corticosteroids/MODEL_CARD.md#rate-rules) | NF-κB feedback and corticosteroid receptors | [1 pair](protocols/foteinou_2009_corticosteroids/README.md) |
| [Yang 2011 · TLR4 signaling](models/yang_2011_tlr4_dual_regulation/MODEL_CARD.md) | [25](models/yang_2011_tlr4_dual_regulation/MODEL_CARD.md#states) | [55](models/yang_2011_tlr4_dual_regulation/MODEL_CARD.md#reactions) | [0](models/yang_2011_tlr4_dual_regulation/MODEL_CARD.md#rate-rules) | IRAK input to IKK with two inhibitory pathways | [1 pair](protocols/yang_2011_tlr4_dual_regulation/README.md) |

### HPA and circadian regulation

| Model | States | Reactions | Rate rules | Default model and protocol | Study protocols |
|---|---:|---:|---:|---|---:|
| [Rao2017](models/rao_2017_hpa_variability/MODEL_CARD.md) | [17](models/rao_2017_hpa_variability/MODEL_CARD.md#states) | [28](models/rao_2017_hpa_variability/MODEL_CARD.md#reactions) | [0](models/rao_2017_hpa_variability/MODEL_CARD.md#rate-rules) | Four-stage light and dark transit, partial receptor recycling and optional ACTH and stress pulses | [2 pairs](protocols/rao_2017_hpa_variability/README.md) |
| [Rao2018](models/rao_2018_chronopharmacology/MODEL_CARD.md) | [21](models/rao_2018_chronopharmacology/MODEL_CARD.md#states) | [15](models/rao_2018_chronopharmacology/MODEL_CARD.md#reactions) | [13](models/rao_2018_chronopharmacology/MODEL_CARD.md#rate-rules) | HPA/pharmacology, H3R IV zero-drug reference with a 72-hour schedule | [2 pairs](protocols/rao_2018_chronopharmacology/README.md) |
| [Rao2019](models/rao_2019_allostatic_hpa/MODEL_CARD.md) | [17](models/rao_2019_allostatic_hpa/MODEL_CARD.md#states) | [14](models/rao_2019_allostatic_hpa/MODEL_CARD.md#reactions) | [10](models/rao_2019_allostatic_hpa/MODEL_CARD.md#rate-rules) | Allostatic HPA dynamics, grid1 author-law reference with a 120-hour schedule | [1 pair](protocols/rao_2019_allostatic_hpa/README.md) |
| [Scherholz2020](models/scherholz_2020_sex_chronopharm/MODEL_CARD.md) | [15](models/scherholz_2020_sex_chronopharm/MODEL_CARD.md#states) | [15](models/scherholz_2020_sex_chronopharm/MODEL_CARD.md#reactions) | [7](models/scherholz_2020_sex_chronopharm/MODEL_CARD.md#rate-rules) | HPA/pharmacology, B3 IV zero-drug reference | [3 pairs](protocols/scherholz_2020_sex_chronopharm/README.md) |
| [Pierre2017](models/pierre_2017_hepato_hpa_renal/MODEL_CARD.md) | [32](models/pierre_2017_hepato_hpa_renal/MODEL_CARD.md#states) | [71](models/pierre_2017_hepato_hpa_renal/MODEL_CARD.md#reactions) | [0](models/pierre_2017_hepato_hpa_renal/MODEL_CARD.md#rate-rules) | Hepato-HPA-renal model with spring photoperiod | [4 pairs](protocols/pierre_2017_hepato_hpa_renal/README.md) |
| [Li2021](models/li_2021_scn_hpa/MODEL_CARD.md) | [23](models/li_2021_scn_hpa/MODEL_CARD.md#states) | [59](models/li_2021_scn_hpa/MODEL_CARD.md#reactions) | [0](models/li_2021_scn_hpa/MODEL_CARD.md#rate-rules) | Coupled SCN and HPA dynamics | [4 pairs](protocols/li_2021_scn_hpa/README.md) |
| [Li2022](models/li_2022_scn_hpa/MODEL_CARD.md) | [6,407](models/li_2022_scn_hpa/MODEL_CARD.md#states) | [16,014](models/li_2022_scn_hpa/MODEL_CARD.md#reactions) | [0](models/li_2022_scn_hpa/MODEL_CARD.md#rate-rules) | Fixed 800-neuron SCN network coupled to the HPA axis | [2 pairs](protocols/li_2022_scn_hpa/README.md) |
| [Li2023](models/li_2023_scn_hpa_periphery/MODEL_CARD.md) | [13,411](models/li_2023_scn_hpa_periphery/MODEL_CARD.md#states) | [33,022](models/li_2023_scn_hpa_periphery/MODEL_CARD.md#reactions) | [0](models/li_2023_scn_hpa_periphery/MODEL_CARD.md#rate-rules) | SCN, HPA and peripheral clocks expanded from related author code | [3 pairs](protocols/li_2023_scn_hpa_periphery/README.md) |
| [Lu2024](models/lu_2024_temperature_circadian/MODEL_CARD.md) | [11](models/lu_2024_temperature_circadian/MODEL_CARD.md#states) | [21](models/lu_2024_temperature_circadian/MODEL_CARD.md#reactions) | [2](models/lu_2024_temperature_circadian/MODEL_CARD.md#rate-rules) | Single-cell temperature, heat-shock, and circadian dynamics | [3 pairs](protocols/lu_2024_temperature_circadian/README.md) |
| [Li2024](models/li_2024_gcn2_hpa/MODEL_CARD.md) | [5,507](models/li_2024_gcn2_hpa/MODEL_CARD.md#states) | [13,013](models/li_2024_gcn2_hpa/MODEL_CARD.md#reactions) | [0](models/li_2024_gcn2_hpa/MODEL_CARD.md#rate-rules) | 500-cell GCN2/HPA intervention test with a powered denominator. [Supplementary Eq. 12 variant](models/li_2024_gcn2_hpa/MODEL_CARD.md#paper-comparison) | [3 pairs](protocols/li_2024_gcn2_hpa/README.md) |

The collection contains **158 matched Antimony and SBML pairs** across 13 defaults, 114 earlier variants, the Li 2022 small-network example and 30 study protocols. The table counts describe the defaults. Each study protocol lists its own counts, inputs and verification window.

## Files

```text
models/<model_id>/
  model.ant       # named reactions and kinetic laws
  model.xml       # matching SBML model
  module.json     # model files, outputs, schedule, and checksums
  interface.json  # states, parameters, initial values, and event targets
  metadata.json   # citation, model details, and verification records
  MODEL_CARD.md   # model description and protocol
  provenance.json
  COMPARISON.md   # original figures, tables and replication results
  REMAINING_CHECKS.md  # evidence for the central claims and open questions
  comparison/     # simulated results and plotting scripts
  variants/       # additional protocols, where available
  inventory/      # complete per-cell IDs for large networks
```

The [catalog](catalog.json) lists each module’s state and reaction counts. Antimony files contain the editable reactions and kinetic laws. Matching SBML files can be loaded into simulation and network analysis tools. Source citations and protocol details are given in each model card.

The same model IDs are used in the [study protocol folders](protocols/README.md). Each study guide explains the biological question, timing, control and measured outcome for each protocol. The [Rao 2017 worked example](protocols/rao_2017_hpa_variability/README.md#worked-example-for-one-individual) shows how a four-hour corticosterone response is calculated from paired runs.

```text
protocols/<model_id>/
  README.md
  <protocol>/model.ant
  <protocol>/model.xml
```

## Run a model

The following commands run the first 24 hours of Rao2017 in both formats using Python 3.12. The model starts before equilibration. See the [Rao2017 protocol](models/rao_2017_hpa_variability/MODEL_CARD.md#running-the-model) for the comparison day at hours 4,800–4,824.

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/run_model.py rao_2017_hpa_variability --format sbml --duration 24 --output outputs/rao2017.csv
.venv/bin/python scripts/run_model.py rao_2017_hpa_variability --format antimony --duration 24 --output outputs/rao2017_antimony.csv
```

To run a study protocol, add its name as shown below. The Rao 2018 fast oral schedule begins dosing after a 2,400 h settling interval and one untreated day.

```bash
.venv/bin/python scripts/run_model.py rao_2018_chronopharmacology --protocol oral --format sbml --duration 2472 --points 9889 --output oral_sbml.csv
.venv/bin/python scripts/run_model.py rao_2018_chronopharmacology --protocol oral --format antimony --duration 2472 --points 9889 --output oral_antimony.csv
```

The runner accepts every model ID in `catalog.json`, starts from the exported initial state at time zero, and writes the selected outputs to CSV. It checks the requested duration against finite event schedules. Large network models require more compilation time and memory than the Rao2017 example.

The [module interface](docs/MODULE_INTERFACE.md) describes state identifiers, units, and coupling conventions. Time is in hours. Variables retain the numerical scales of each source model.

## Verification

[Independent rate checks](docs/PAPER_REVIEW.md#numerical-evidence) cover the ten HPA and circadian studies. The [inflammation checks](docs/inflammation_checks.json) cover all 48 states in the three additional models under both reference and comparison conditions. The [extended simulations](docs/protocol_checks.json) cover 126 scenarios across 120 default and variant exports. The [verification report](docs/VERIFICATION.md) includes the full-size network trajectories, event checks, and results for all 27 study protocols.

The [export checks](docs/validation_report.json) compare reaction participants, modifiers, kinetic laws, initial values, rules, and events in both formats. The [balance checks](docs/process_comparison.json) use [independent equations](scripts/check_rao2017.py) for the updated Rao2017 default. The earlier Rao2017 variants and other exports are compared with the [original rate-rule implementation](https://github.com/khang4dang/inflect-mechanistic-models/tree/dc571b4bda1428f08ae628699222a7a0134e0bdf). The [trajectory checks](docs/smoke_report.json) compare all states of the seven smaller default models over 24 hours and five additional protocols over 48 to 72 hours.

The [comparison index](docs/COMPARISONS.md) links to each paper’s figures, tables, simulation results and remaining questions.

The [Rao2017 checks](docs/rao2017_checks.json) compare both formats with an independent solver for six examples, including four-hour ACTH and stress responses. The [population checks](models/rao_2017_hpa_variability/MODEL_CARD.md#female-populations-under-chronic-stress) distinguish the 37,372 Figure 10 surface points from the 2,366 stressed female cases in Figure 12. In a [separate check of 100 untreated individuals](models/rao_2017_hpa_variability/MODEL_CARD.md#individual-trajectories-in-the-later-dosing-study) from a later dosing study, both formats produced identical CORT values across all 24,000 samples.

The [Li2022 reference](reference/li2022/README.md) includes six full-network derivative fixtures and a 49-hour small-network comparison between RoadRunner and SciPy.

To repeat the inflammation checks from the repository root, run

```sh
python scripts/check_inflammation.py
python scripts/check_inflammation_replays.py
```

The [inflammation guide](docs/INFLAMMATION.md) gives the commands for reproducing the paper figures. For checks against the earlier HPA models, the original revision can be opened in a separate directory.

```bash
git worktree add --detach ../hpa-reference dc571b4bda1428f08ae628699222a7a0134e0bdf
.venv/bin/python scripts/validate_modules.py --all-variants --output docs/validation_report.json
.venv/bin/python scripts/check_rao2017.py > docs/rao2017_checks.json
.venv/bin/python scripts/compare_processes.py --reference ../hpa-reference --output docs/process_comparison.json
.venv/bin/python scripts/smoke_models.py --reference ../hpa-reference --output docs/smoke_report.json
.venv/bin/python scripts/check_protocols.py --reference ../hpa-reference --output docs/protocol_checks.json
.venv/bin/python scripts/check_study_protocols.py
.venv/bin/python scripts/check_comparisons.py
.venv/bin/python -m unittest discover -s tests -v
```

## Regeneration

The three inflammation defaults are maintained directly in Antimony. Run `python scripts/inflammation.py` to regenerate their named study protocols from those files.

The Rao2017 default is maintained directly in Antimony. Its SBML and the reaction files for earlier formulations can be regenerated with `.venv/bin/python scripts/convert_processes.py --reference ../hpa-reference`. The mappings for hormone and drug processes, clock models, and neuronal networks are defined in [hpa_processes.py](scripts/hpa_processes.py), [clock_processes.py](scripts/clock_processes.py), and [network_processes.py](scripts/network_processes.py). The Li2022 network can also be generated from the included inputs with `scripts/export_li2022.py`. After regeneration, `scripts/build_interfaces.py` updates the catalog and module descriptions.

Once the verification reports are current, run `.venv/bin/python scripts/build_model_cards.py` to refresh the model inventories and result tables. The archived checks and open questions are maintained separately in each card.

Each model’s `provenance.json` records the source references, protocol, and file checksums.

## License

The original model implementations and documentation are licensed under the [Apache License, Version 2.0](LICENSE). Referenced publications, data and third-party code retain their respective terms.

# INFLECT HPA models

Ten HPA-related models from papers by Yannis Androulakis and collaborators are provided as individual modules in Antimony and SBML Level 3 Version 2. Each module pairs a reaction network with its initial conditions, event schedules, and source references.

## How the processes are represented

In [Rao2017](models/rao_2017_hpa_variability/model.ant), ACTH stimulates corticosterone production. Production and clearance are defined as separate reactions.

```antimony
CORT_production: => CORT; kp3*ACTH;
CORT_clearance: CORT =>; Vd3*CORT/(Kd3+CORT);
```

In the [SBML file](models/rao_2017_hpa_variability/model.xml), ACTH is a modifier of production and CORT is its product. The free receptor is converted to a bound receptor by `GR_CORT_binding`, followed by nuclear translocation and recycling. Each process can be inspected or changed independently.

The simulator combines the reaction rates using their stoichiometry. Light delays, mathematical signals, and integrated outputs are retained as rate rules. Scheduled changes such as drug doses and light switches are represented by events.

## Models

| Model | States | Reactions | Rate rules | Default model and protocol |
|---|---:|---:|---:|---|
| [Rao2017](models/rao_2017_hpa_variability/MODEL_CARD.md) | 15 | 13 | 8 | HPA dynamics with three-stage light transit and recurring daily light |
| [Rao2018](models/rao_2018_chronopharmacology/MODEL_CARD.md) | 21 | 15 | 13 | HPA/pharmacology, H3R IV zero-drug reference with a 72-hour schedule |
| [Rao2019](models/rao_2019_allostatic_hpa/MODEL_CARD.md) | 17 | 14 | 10 | Allostatic HPA dynamics, grid1 author-law reference with a 120-hour schedule |
| [Scherholz2020](models/scherholz_2020_sex_chronopharm/MODEL_CARD.md) | 15 | 15 | 7 | HPA/pharmacology, B3 IV zero-drug reference |
| [Pierre2017](models/pierre_2017_hepato_hpa_renal/MODEL_CARD.md) | 32 | 71 | 0 | Hepato-HPA-renal model with spring photoperiod |
| [Li2021](models/li_2021_scn_hpa/MODEL_CARD.md) | 23 | 59 | 0 | Coupled SCN and HPA dynamics |
| [Li2022](models/li_2022_scn_hpa/MODEL_CARD.md) | 6,407 | 16,014 | 0 | Fixed 800-neuron SCN network coupled to the HPA axis |
| [Li2023](models/li_2023_scn_hpa_periphery/MODEL_CARD.md) | 13,411 | 33,022 | 0 | SCN, HPA, and peripheral clocks using the adjacent precursor implementation |
| [Lu2024](models/lu_2024_temperature_circadian/MODEL_CARD.md) | 11 | 21 | 2 | Single-cell temperature, heat-shock, and circadian dynamics |
| [Li2024](models/li_2024_gcn2_hpa/MODEL_CARD.md) | 5,507 | 13,013 | 0 | 500-cell GCN2/HPA model with a 48-hour combined-intervention protocol |

The collection contains 123 paired Antimony/SBML exports across the ten default models and their protocol variants. Li2022 also includes a small-network example.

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
  variants/      # additional protocols, where available
```

The [catalog](catalog.json) lists each module’s state and reaction counts. Antimony files contain the editable reactions and kinetic laws. Matching SBML files can be loaded into simulation and network analysis tools. Source citations and protocol details are given in each model card.

## Run a model

The following commands run Rao2017 in both formats using Python 3.12.

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/run_model.py rao_2017_hpa_variability --format sbml --duration 24 --output outputs/rao2017.csv
.venv/bin/python scripts/run_model.py rao_2017_hpa_variability --format antimony --duration 24 --output outputs/rao2017_antimony.csv
```

The runner accepts every model ID in `catalog.json`, starts from the exported initial state at time zero, and writes the selected outputs to CSV. It checks the requested duration against finite event schedules. Large network models require more compilation time and memory than the Rao2017 example.

The [module interface](docs/MODULE_INTERFACE.md) describes state identifiers, units, and coupling conventions. Time is in hours. Variables retain the numerical scales of each source model.

## Verification

The [export checks](docs/validation_report.json) compare reaction participants, modifiers, kinetic laws, initial values, rules, and events in both formats. The [balance checks](docs/process_comparison.json) compare each state derivative with the [original rate-rule implementation](https://github.com/khang4dang/inflect-hpa-models/tree/dc571b4bda1428f08ae628699222a7a0134e0bdf). The [trajectory checks](docs/smoke_report.json) compare all states of the seven smaller default models over 24 hours and five additional protocols over 48 to 72 hours.

The [Li2022 reference](reference/li2022/README.md) includes six full-network derivative fixtures and a 49-hour small-network comparison between RoadRunner and SciPy.

To repeat the checks from a Git checkout, the original revision can be opened in a separate directory.

```bash
git worktree add --detach ../hpa-reference dc571b4bda1428f08ae628699222a7a0134e0bdf
.venv/bin/python scripts/validate_modules.py --all-variants --output docs/validation_report.json
.venv/bin/python scripts/compare_processes.py --reference ../hpa-reference --output docs/process_comparison.json
.venv/bin/python scripts/smoke_models.py --reference ../hpa-reference --output docs/smoke_report.json
.venv/bin/python -m unittest discover -s tests -v
```

## Regeneration

The reaction files can be regenerated with `.venv/bin/python scripts/convert_processes.py --reference ../hpa-reference`. The mappings for hormone and drug processes, clock models, and neuronal networks are defined in [hpa_processes.py](scripts/hpa_processes.py), [clock_processes.py](scripts/clock_processes.py), and [network_processes.py](scripts/network_processes.py). The Li2022 network can also be generated from the included inputs with `scripts/export_li2022.py`. After regeneration, `scripts/build_interfaces.py` updates the catalog and module descriptions.

Each model’s `provenance.json` records the source references, protocol, and file checksums.

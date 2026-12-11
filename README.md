# INFLECT HPA models

I organize HPA-related models from papers by Yannis Androulakis and collaborators into ten individual modules in Antimony and SBML Level 3 Version 2. The collection covers HPA dynamics, circadian regulation, pharmacology, peripheral clocks, and temperature responses.

Each module includes its equations, parameters, initial conditions, event schedules, source references, and verification results. I use the same folder structure and runner across the collection.

## Models

| Model | States | Default model and protocol |
|---|---:|---|
| [Rao2017](models/rao_2017_hpa_variability/MODEL_CARD.md) | 15 | HPA dynamics with three-stage light transit and recurring daily light |
| [Rao2018](models/rao_2018_chronopharmacology/MODEL_CARD.md) | 21 | HPA/pharmacology, H3R IV zero-drug reference; 72-hour schedule |
| [Rao2019](models/rao_2019_allostatic_hpa/MODEL_CARD.md) | 17 | Allostatic HPA dynamics, grid1 author-law reference; 120-hour schedule |
| [Scherholz2020](models/scherholz_2020_sex_chronopharm/MODEL_CARD.md) | 15 | HPA/pharmacology, B3 IV zero-drug reference |
| [Pierre2017](models/pierre_2017_hepato_hpa_renal/MODEL_CARD.md) | 32 | Hepato-HPA-renal model with spring photoperiod |
| [Li2021](models/li_2021_scn_hpa/MODEL_CARD.md) | 23 | Coupled SCN and HPA dynamics |
| [Li2022](models/li_2022_scn_hpa/MODEL_CARD.md) | 6,407 | Fixed 800-neuron SCN network coupled to the HPA axis |
| [Li2023](models/li_2023_scn_hpa_periphery/MODEL_CARD.md) | 13,411 | SCN, HPA, and peripheral clocks using the adjacent precursor implementation |
| [Lu2024](models/lu_2024_temperature_circadian/MODEL_CARD.md) | 11 | Single-cell temperature, heat-shock, and circadian dynamics |
| [Li2024](models/li_2024_gcn2_hpa/MODEL_CARD.md) | 5,507 | 500-cell GCN2/HPA model with a 48-hour combined-intervention protocol |

The collection contains 123 paired Antimony/SBML exports across the ten default models and their protocol variants. Li2022 also includes a small-network example.

## Files

```text
models/<model_id>/
  model.ant       # equations in Antimony
  model.xml       # matching SBML model
  module.json     # model files, outputs, schedule, and checksums
  interface.json  # states, parameters, initial values, and event targets
  metadata.json   # citation, model details, and verification records
  MODEL_CARD.md   # model description and protocol
  provenance.json
  variants/      # additional protocols, where available
```

I use Antimony to edit equations and SBML to exchange models with simulation tools. Both files describe the same default model. The [catalog](catalog.json) lists all ten modules; each model card explains its protocol and source references.

## Run a model

Use Python 3.12 with the dependency versions in `requirements.txt`:

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/run_model.py lu_2024_temperature_circadian --format sbml --duration 24 --output outputs/lu2024.csv
.venv/bin/python scripts/run_model.py lu_2024_temperature_circadian --format antimony --duration 24 --output outputs/lu2024_antimony.csv
```

The runner accepts every model ID in `catalog.json`, starts from the exported initial state at time zero, and writes the selected outputs to CSV. It checks the requested duration against finite event schedules. Large network models require more compilation time and memory than the single-cell example.

I record the module structure, units, outputs, and coupling conventions in the [module interface](docs/MODULE_INTERFACE.md). Model time is in hours, and variables retain each source model's numerical scales. `interface.json` identifies ODE states represented by SBML rate-rule parameters as well as other model variables.

## Verification

I check the paired exports for matching equations, initial values, identifiers, and event semantics. The [validation report](docs/validation_report.json) records passing checks for all 123 pairs. The [trajectory report](docs/smoke_report.json) compares both formats over 24 hours for the seven smaller default models.

The [Li2022 reference](reference/li2022/README.md) documents six full-network derivative fixtures and a 49-hour small-network comparison between RoadRunner and SciPy.

```bash
.venv/bin/python scripts/validate_modules.py --all-variants --output docs/validation_report.json
.venv/bin/python scripts/smoke_models.py --output docs/smoke_report.json
.venv/bin/python -m unittest discover -s tests -v
```

## Sources and regeneration

I keep each paper's citation and DOI in its model card and record file origins and checksums in `provenance.json`. Protocol variants retain their own equations and schedules.

`scripts/assemble_existing_exports.py --source-root PATH` assembles the nine archived model collections from my replication workspace. `scripts/export_li2022.py` generates the Li2022 exports from the included inputs. `scripts/build_interfaces.py` rebuilds the catalog and interface metadata. The files needed to run the models are included in this repository.

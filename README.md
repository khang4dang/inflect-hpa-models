# INFLECT HPA model modules

**Current-status research snapshot — 11 December 2026.** Ten individual HPA-related model modules, each with human-readable Antimony and a paired SBML Level 3 Version 2 file. Includes circadian and peripheral-context models in the HPA portfolio. Scientific evidence was reviewed through 10 December; packaging and Li2022 export checks are recorded separately.

These are executable research reconstructions with explicit assumptions. None is designated a complete original-paper replication or a clinically validated model. **A consistent file interface does not establish compatible physical units or justify combining the hormone production of different models.**

## Module layout

Every directory under `models/` uses the same structure:

```text
models/<model_id>/
  model.ant       # selected canonical Antimony model
  model.xml       # matching SBML model
  module.json     # shared module schema, outputs, schedule, hashes and status
  interface.json  # exact SBML states, parameters, initial values and event targets
  metadata.json   # citation, assumptions, units, provenance and evidence status
  MODEL_CARD.md   # readable scientific scope and limitations
  variants/      # other archived paired hypotheses/protocols, where available
```

`catalog.json` is the machine-readable entry point. The default file in a module is a declared representative protocol, not a claim that all paper conditions have been authenticated. Variant files also use `model.ant` and `model.xml`; the canonical interface describes the top-level pair only. Existing exports retain unchanged equations. Packaging adds missing XML declarations and mirrors existing SBML model-wide unit declarations into Antimony where needed; original and packaged hashes plus these adjustments are recorded in `provenance.json`. Li2022 is a newly generated export with its own fixtures, exporter and validation record.

| Module | Canonical scope | Main retained limitation |
|---|---|---|
| [Rao2017](models/rao_2017_hpa_variability/MODEL_CARD.md) | 15-state three-stage light/HPA reconstruction | Source scales, initials and original cohorts unresolved |
| [Rao2018](models/rao_2018_chronopharmacology/MODEL_CARD.md) | 21-state H3R IV zero-drug reference | Finite 72 h schedule; other hypotheses/routes are variants |
| [Rao2019](models/rao_2019_allostatic_hpa/MODEL_CARD.md) | 17-state grid1 author-law nominal light reference | Finite 120 h light schedule; source-law and population questions remain |
| [Scherholz2020](models/scherholz_2020_sex_chronopharm/MODEL_CARD.md) | 15-state B3 IV zero-drug reference | Corrected precision export; B3/B4 evidence does not qualify F3 |
| [Pierre2017](models/pierre_2017_hepato_hpa_renal/MODEL_CARD.md) | 32-state spring/raw-interface reconstruction | Physical observation map and original cohorts unresolved |
| [Li2021](models/li_2021_scn_hpa/MODEL_CARD.md) | 23-state SCN/HPA model | Original population and paper-result qualification incomplete |
| [Li2022](models/li_2022_scn_hpa/MODEL_CARD.md) | 6,407-state fixed 800-neuron network | New baseline export; stochastic graph rewiring is outside this frozen module |
| [Li2023](models/li_2023_scn_hpa_periphery/MODEL_CARD.md) | 13,411-state adjacent precursor, LD12 | Exact-paper source identity and full-size trajectory verification remain open |
| [Lu2024](models/lu_2024_temperature_circadian/MODEL_CARD.md) | 11-state nominal thermal/circadian cell | Single cell; not every population instance |
| [Li2024](models/li_2024_gcn2_hpa/MODEL_CARD.md) | 5,507-state/500-cell inherited-clock combined protocol | Includes scheduled interventions; finite 48 h export, not an untreated baseline |

## Use

Use Python 3.12 and the recorded dependency versions:

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/run_model.py lu_2024_temperature_circadian --format sbml --duration 24 --output outputs/lu2024.csv
.venv/bin/python scripts/run_model.py lu_2024_temperature_circadian --format antimony --duration 24 --output outputs/lu2024_antimony.csv
```

The same command accepts every model id in `catalog.json`. It starts from the exported initial state at time zero and writes declared output columns. It refuses to exceed a finite canonical event schedule. Large network models require much more compilation time and memory than the nominal example. The runner does not settle a population, infer a patient, or reproduce all paper protocols.

Read [the interface contract](docs/MODULE_INTERFACE.md) before modifying parameters or connecting modules. Many models use **rate-rule parameters as ODE states**: `interface.json` lists rate-rule targets rather than assuming that all states are SBML species. Model time is numerically hours; native physical-unit annotations are incomplete for several exports. Rodent corticosterone is not silently relabeled as human cortisol.

## Verification and regeneration

```bash
.venv/bin/python scripts/validate_modules.py --all-variants --output docs/validation_report.json
.venv/bin/python scripts/smoke_models.py --output docs/smoke_report.json
.venv/bin/python -m unittest discover -s tests -v
```

[Export consistency](docs/validation_report.json) checks Antimony compilation, SBML parsing/internal consistency, identifiers, initial values, equations and event semantics. It does not perform full dimensional analysis. [Short trajectory checks](docs/smoke_report.json) compare both formats over 24 h for the seven small canonical models, using the same CVODE engine; this is not independent biological validation. Dedicated [Li2022 documentation](reference/li2022/README.md) records its new exporter, synthetic fixtures, equation comparisons and small-network checks. Full-network trajectory verification is not inferred from a successful conversion.

`scripts/assemble_existing_exports.py --source-root PATH` recreates the nine archived model collections from an existing replication workspace; that workspace is not needed to simulate this package. `scripts/build_interfaces.py` rebuilds catalog and interface metadata from the shipped models. Original workspaces and scientific results remain separate.

## Provenance and sharing

Each model card gives its DOI, equation/implementation identity, assumptions and verification limits. The provenance records name and hash archival evidence; those private working directories are not included in this package. Only reviewed model definitions, documentation, tools and explicitly identified synthetic Li2022 fixtures are included. BioGears integration, source PDFs, downloaded author archives, clinical records and patient-derived models are excluded.

The project license is **pending a team decision**; no open-source or upstream-code redistribution license is asserted. See [LICENSE_STATUS.md](LICENSE_STATUS.md). The GitHub repository is [khang4dang/inflect-hpa-models](https://github.com/khang4dang/inflect-hpa-models), public at the repository owner's request. Public availability does not grant a reuse license. Repository upload status is separate from the existence of this local package.

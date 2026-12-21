# Rao 2019 study protocols

[Model card](../../models/rao_2019_allostatic_hpa/MODEL_CARD.md) · [Figures and tables](../../models/rao_2019_allostatic_hpa/COMPARISON.md) · [All protocols](../README.md)

The October 2017 entrainment records describe two ways to force CRH. The separate [additive branch](../../models/rao_2019_allostatic_hpa/variants/stress/periodic_g1_literal0_a0.1/model.ant) drives production. The following branch modulates clearance. Both preserve the archived receptor turnover.

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| `periodic_clearance` | [model.ant](periodic_clearance/model.ant) | [model.xml](periodic_clearance/model.xml) | 7 | 15 | 0 | 0 | 2,400 |

- **periodic_clearance** — Increase basal CRH clearance by a separate reaction with relative rate ε × (1 + sin(2πt/τ)). Defaults are ε = 0.1 and τ = 24 h.

## Verification

The [forcing comparison](../../models/rao_2019_allostatic_hpa/comparison/forcing.py) evaluates eight consecutive intervals between corticosterone peaks under periodic production, periodic clearance and a constant control.

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

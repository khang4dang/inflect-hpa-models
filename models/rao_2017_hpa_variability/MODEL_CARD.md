# Rao2017 — Modeling the sex differences and interindividual variability in the activity of the hypothalamic-pituitary-adrenal axis

Three-stage and four-stage light-transit formulations connect the daily light cycle to HPA activity.

Rao RT, Androulakis IP. Modeling the Sex Differences and Interindividual Variability in the Activity of the Hypothalamic-Pituitary-Adrenal Axis. Endocrinology. 2017;158(11):4017–4037. [DOI](https://doi.org/10.1210/en.2017-00544).

[Metadata and implementation notes](metadata.json) · [Provenance and checksums](provenance.json)

## Model and protocol

The default 15-state model starts from the recorded equilibrated state. Daily light events switch on at hour 7 and off at hour 21. ACTH and stress pulse events have default trigger times of `1e9` hours and magnitudes of 0.5 and 1, respectively. The four-stage variant has 17 states. The parameter candidates are `KM = 0.1` and `IC50 = 26.2`.

Time is measured in hours. Hormone and receptor variables use the source model’s numerical scales.

## Reactions and signals

ACTH stimulates corticosterone production. The two Antimony reactions below describe production and saturable clearance independently.

```antimony
CORT_production: => CORT; kp3*ACTH;
CORT_clearance: CORT =>; Vd3*CORT/(Kd3+CORT);
```

Corticosterone also modulates `GR_CORT_binding`, which converts free receptor to bound receptor. Nuclear translocation and recycling are separate reactions. Rate rules describe the light and dark delay chains, the light effect, and stress decay.

## Files and outputs

The [Antimony](model.ant) and [SBML](model.xml) files describe the same reaction network. The [module definition](module.json) lists outputs and schedules. The [interface](interface.json) records states, parameters, initial values, and event targets. The [variants](variants/) directory contains additional protocols.

- CRH, ACTH and rodent corticosterone
- Receptor transcript, free and bound receptor, nuclear bound receptor

## Verification

The [export report](../../docs/validation_report.json) covers the Antimony and SBML representations, initial values, identifiers, and events.

### Archived numerical checks

Six representative Antimony/SBML comparisons passed in the archived verification records, with a 48-hour comparison window.

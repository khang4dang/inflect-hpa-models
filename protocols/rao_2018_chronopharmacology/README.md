# Rao 2018 study protocols

[Model card](../../models/rao_2018_chronopharmacology/MODEL_CARD.md) · [Figures and tables](../../models/rao_2018_chronopharmacology/COMPARISON.md) · [All protocols](../README.md)

The diurnal driver uses a 12 h light interval starting at 06:00, four light stages, four dark stages and full nuclear exit with partial receptor recycling. The remaining rate rule integrates the cortisol area. The fast oral driver includes an untreated day after 2,400 h of settling.

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| `diurnal` | [model.ant](diurnal/model.ant) | [model.xml](diurnal/model.xml) | 18 | 28 | 1 | 4 | 2,028 |
| `oral` | [model.ant](oral/model.ant) | [model.xml](oral/model.xml) | 19 | 29 | 1 | 4 | 2,472 |

- **diurnal** — Use an untreated baseline with configurable daily IV delivery and one CRH challenge. The Figure 9 test sets the challenge time separately for each run.
- **oral** — Replace the gut depot with a unit dose every 24 h from hour 2,424. Change dose_time to 2,424 plus the dosing hour.

## Verification

The [diurnal challenge](challenge.py) reproduced all 12 nominal responses with an area RMSE of 0.0000322. The default challenge is disabled until a pulse hour is assigned.

### Fast oral dosing

With the archived driver, 2,400 hours of equilibration are followed by a 24-hour untreated comparison day. Dosing then starts at hour 2,424 plus the clock hour. A unit dose replaces the gut depot every 24 hours. The circulating amount carries over. The absorption rate is 0.42 per hour, as set in the dosing driver, and elimination is 0.33 per hour.

The archived Figure 2 fast oral profile and the simulated concentrations differed by RMSE 6.29 × 10⁻¹⁰ across 48,100 plotted samples, including repeated timestamps. The first peak was 0.413007 at 2.70 h after dosing on the 0.05 h sample grid. The analytical peak time is 2.67958 h. Both formats agreed with the analytical concentration over the first day to within 10⁻⁷.

For Figure 4, the change in cortisol amplitude was calculated relative to the untreated profile. The RMSE across all 24 dose hours was 0.000123 percentage points, with a maximum difference of 0.000380 percentage points. The Antimony and SBML results were identical. The archived receptor and circadian equations were independently checked at 100 states and in five dosing cases, including no dose. The largest absolute derivative difference was 3.56 × 10⁻¹⁵, and the largest state error divided by one plus the absolute reference was 6.74 × 10⁻⁹.

[Oral replay](oral/response.py) · [Source checks](oral/source.json) · [Figure 2 errors](oral/complete_pk.json) · [Figure 4 errors](oral/figure4.json)

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

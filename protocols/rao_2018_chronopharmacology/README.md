# Rao 2018 study protocols

[Model card](../../models/rao_2018_chronopharmacology/MODEL_CARD.md) · [Figures and tables](../../models/rao_2018_chronopharmacology/COMPARISON.md) · [All protocols](../README.md) · [Remaining questions and checks](../../models/rao_2018_chronopharmacology/REMAINING_CHECKS.md)

**How do the timing of a CRH challenge and the timing of a daily drug dose affect cortisol?**

In this human model, `CORT` is endogenous cortisol and `GC` is the administered glucocorticoid. They compete for the same receptor pool. Daylight runs from 06:00 to 18:00. Four stages each delay the light and dark signals. The single rate rule accumulates cortisol exposure in `CORT_AUC`.

## Protocols

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| [`diurnal`](#diurnal) | [model.ant](diurnal/model.ant) | [model.xml](diurnal/model.xml) | 18 | 28 | 1 | 4 | 2,028 |
| [`oral`](#oral) | [model.ant](oral/model.ant) | [model.xml](oral/model.xml) | 19 | 29 | 1 | 4 | 2,472 |

### `diurnal`

**How does sensitivity to a single stimulus vary over the day?** The file starts untreated. Both the challenge and daily intravenous (IV) dosing are initially disabled. For Figure 9, 0.5 model units are added to CRH in each of 12 independent runs. The [challenge script](challenge.py) sets `pulse_hour` to 2,000, 2,002, …, 2,022. The first time is 08:00 on the model clock. Spacing the starts by two hours covers the full day without carrying an earlier challenge into the next trial.

For each start, the increase in `CORT_AUC` over the next four hours is measured and the same four-hour increase in the untreated run is subtracted. The manuscript describes a CRH stimulus and the supplement labels it ACTH. The saved nominal series supports CRH, with a root mean square error of 0.0000322 versus 0.141 even after fitting the ACTH dose. The separate IV option sets circulating `GC` to `dose` every 24 hours starting at `dose_time`.

**What happens after one midnight IV injection?** For [Figure 6](../../models/rao_2018_chronopharmacology/COMPARISON.md#figure-6), 2,400 hours of settling and a 24-hour reference day are followed by one unit of circulating drug at hour 2,424. The daily event is disabled for the first 24 hours. The initial drug amount decays as `exp(−0.33 × hours since injection)`. The final sample at hour 2,448 precedes any later dose. A separate untreated run covers the same hours.

The [simulation](diurnal/figure6.py) records the first interior peak and trough on a three-minute grid. Their difference is compared with the average untreated range between hours 480 and 2,400. At midnight that difference is also the maximum minus the minimum over the full 24 hours. For daily dosing, the systemic amount is reset every 24 hours and the late ranges are averaged from hour 4,400 to the end of the trial. Each new injection hour starts from an untreated simulation.

With the repository dependencies installed, run `python figure6.py` from the `diurnal` folder. The [saved results](diurnal/figure6.json) include both midnight traces, the single-dose drug profile and the comparison for each simulated hour. The [optional figure check](diurnal/compare_figure6.py) takes the original MATLAB Figure 6 and Figure 7 files as arguments and returns the [clock comparison](diurnal/clock_check.json). The actual dose hours were retained in the simulation plot.

### `oral`

**How does a daily dose change the size of the cortisol rhythm?** After 2,400 hours of settling and one untreated day, the first dose is given at hour 2,424 plus the chosen clock hour. The default is midnight. At each daily dose, the gut compartment (`GIT`) is set to 1. Circulating drug carries over. Absorption proceeds at 0.42 per hour and elimination at 0.33 per hour.

Two outcomes are measured in the [oral simulations](oral/response.py). Figure 2 follows circulating drug during the first day. Figure 4 compares the mean peak-to-trough cortisol range with the untreated range for each of 24 dose times. The untreated interval spans hours 480–2,400. The treated interval starts at hour 4,400 and ends at 4,800 plus the dosing hour. The 2,472-hour file check covers the first dosing days.

## Verification

The 2,028-hour trajectory check set `pulse_hour = 2000`. The [diurnal challenge](challenge.py) reproduced all 12 nominal responses. In the oral experiment, the archived Figure 2 fast oral profile and the simulated concentrations differed by RMSE 6.29 × 10⁻¹⁰ across 48,100 plotted samples, including repeated timestamps. The first peak was 0.413007 at 2.70 h after dosing on the 0.05 h sample grid. The analytical peak time is 2.67958 h. Both formats agreed with the analytical concentration over the first day to within 10⁻⁷.

For Figure 4, the RMSE across all 24 dose hours was 0.000123 percentage points, with a maximum difference of 0.000380 percentage points. The Antimony and SBML results were identical. The archived receptor and circadian equations were independently checked at 100 states and in five dosing cases, including no dose. The largest absolute derivative difference was 3.56 × 10⁻¹⁵, and the largest state error divided by one plus the absolute reference was 6.74 × 10⁻⁹.

[Oral replay](oral/response.py) · [Source checks](oral/source.json) · [Figure 2 errors](oral/complete_pk.json) · [Figure 4 errors](oral/figure4.json)

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

# Scherholz 2020 study protocols

[Model card](../../models/scherholz_2020_sex_chronopharm/MODEL_CARD.md) · [Figures and tables](../../models/scherholz_2020_sex_chronopharm/COMPARISON.md) · [All protocols](../README.md) · [Remaining questions and checks](../../models/scherholz_2020_sex_chronopharm/REMAINING_CHECKS.md)

**How do drug delivery and dosing time change the daily corticosterone rhythm?**

The same example individual receives 100 daily unit doses of a synthetic glucocorticoid. The first is given at hour 2,400 plus `dose_clock`, which defaults to midnight. Each route is simulated independently. The same hormone feedback parameters and light schedule are used throughout. The fourth stage of each delay chain controls the light effect, with a fifth stage retained in the dark chain.

### Which receptor enters the nucleus?

The same transfer is used in all three routes. Binding converts free `GR` to cytoplasmic `GRbound`. The complex enters the nucleus at `0.63 × GRbound` per hour. Nuclear complexes leave at `0.57 × GRboundN` per hour and 49% of the receptors return to the free pool.

The [Equation 7 test](receptor.py) compares both candidates for `R` with each nuclear exit rule, then checks the untreated first day in all three Antimony and SBML pairs. Run `python receptor.py` in this folder to regenerate the [results](receptor.json). The [equation review](../../models/scherholz_2020_sex_chronopharm/REMAINING_CHECKS.md#what-does-r-in-equation-7-represent) explains why only `GRbound` preserves the transfer in Equation 6.

## Protocols

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| [`iv`](#iv) | [model.ant](iv/model.ant) | [model.xml](iv/model.xml) | 18 | 29 | 0 | 3 | 4,800 |
| [`fast`](#fast) | [model.ant](fast/model.ant) | [model.xml](fast/model.xml) | 19 | 30 | 0 | 3 | 4,800 |
| [`slow`](#slow) | [model.ant](slow/model.ant) | [model.xml](slow/model.xml) | 24 | 37 | 0 | 3 | 4,800 |

### `iv`

**What happens when the drug reaches the circulation immediately?** At each intravenous dose, circulating drug (`GC`) is set to the prescribed amount. This replaces the previous circulating value. There is no gut absorption delay. The drug profile supplies a reference for the two oral routes at the same clock hour.

### `fast`

**How much does direct absorption from the gut delay the response?** At each dose the gut compartment (`GC_GIT`) is set to 1. Drug is absorbed directly into circulation, where any remaining drug from the previous dose is retained. The delay between administration and the `GC` peak can be compared with `iv`.

### `slow`

**What changes when delivery to the circulation is delayed further?** The same oral dose is placed in the gut. The signal passes through five transit stages. The fifth stage sets the delayed absorption rate, including the factor 1.005 used in the archived equations. Comparing `slow` with `fast` at the same dosing hour shows how the release profile changes drug exposure and the timing of hormonal feedback.

## How Figure 5 is calculated

For each individual, the untreated day from hour 2,328 up to 2,352 and the last treatment day from hour 4,776 up to 4,800 are sampled every 0.1 hours. The last sample of each day is at 23:54. Two changes are calculated from endogenous corticosterone (`CORT`).

- **Amplitude change** is 100 × (treated daily range / untreated daily range − 1). The range is the maximum minus the minimum. A negative value means the rhythm became smaller.
- **Peak shift** is the treated peak time minus the untreated peak time, expressed between −12 hours inclusive and +12 hours exclusive. A change from 23:00 to 01:00 is a two-hour delay.

For [Figure 5](../../models/scherholz_2020_sex_chronopharm/COMPARISON.md#figure-5), the results are summarized separately for 50 males and 50 females. Each route is evaluated at 00:00, 04:00, 08:00, 12:00, 16:00 and 20:00. A single file runs one individual at one dosing hour. The [population script](individual.py) plots the saved summaries by default. Repeating the individual simulations requires the parameter and pretreatment arrays described in that script.

## Verification

The [light balances](light_balances.json) were checked against the earlier signal equations. All three routes were rerun in both formats for 100 individuals and six dosing times. The 1,800 trajectories in each format gave identical summaries. Both Figure 5 criteria were met at 28 of 36 settings.

[Route checks](replay.py) · [Individual replay](individual.py) · [Mean curves](population.json) · [Individual summaries](individual.json)

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

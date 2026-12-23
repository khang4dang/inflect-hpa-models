# Study protocols

[All models](../README.md#models) · [Figures and tables](../docs/COMPARISONS.md) · [Verification](../docs/VERIFICATION.md) · [Remaining questions and checks](../docs/REMAINING_CHECKS.md)

A model describes how the system works. A **protocol** sets the conditions for a particular simulation. The 30 protocols below cover 13 papers by Yannis Androulakis and collaborators. Each is available in reaction-based Antimony and SBML Level 3 Version 2.

The choice of protocol follows the biological question. For example, in Rao 2017 an ACTH injection acts directly on the adrenal gland, while a stress pulse first stimulates CRH production. The same individual can be used for both simulations, with the same untreated day as a reference. [The worked example](rao_2017_hpa_variability/README.md#worked-example-for-one-individual) shows the resulting four-hour responses and how to calculate them.

## Choose a protocol

Select a study for the paired model files or a protocol name for the experiment, control and outcome. The names are also the values accepted by `--protocol`.

### Systemic inflammation

| Study | Protocols | What is compared |
|---|---|---|
| [Foteinou 2009 · Indirect response](foteinou_2009_indirect/README.md) | [`half_clearance`](foteinou_2009_indirect/README.md#half_clearance) | Figure 9 compares the reference input with slower clearance in the indirect response model. |
| [Foteinou 2009 · Corticosteroids](foteinou_2009_corticosteroids/README.md) | [`half_clearance`](foteinou_2009_corticosteroids/README.md#half_clearance) | Figure 3 tests the same change in the NF-κB model without drug. Drug experiments are in the paper replay. |
| [Yang 2011 · TLR4](yang_2011_tlr4_dual_regulation/README.md) | [`printed_ikk`](yang_2011_tlr4_dual_regulation/README.md#printed_ikk) | IKK self-input as printed in Equation 3 is compared with input from IRAK. |

### HPA and circadian regulation

| Study | Protocols | What is compared |
|---|---|---|
| [Rao 2017](rao_2017_hpa_variability/README.md) | [`noon_acth`](rao_2017_hpa_variability/README.md#noon_acth) · [`noon_stress`](rao_2017_hpa_variability/README.md#noon_stress) | Four-hour corticosterone responses to an ACTH injection and an upstream stress signal, each against the same individual without a pulse. |
| [Rao 2018](rao_2018_chronopharmacology/README.md) | [`diurnal`](rao_2018_chronopharmacology/README.md#diurnal) · [`oral`](rao_2018_chronopharmacology/README.md#oral) | The cortisol response to a single CRH challenge and the change in daily cortisol amplitude with repeated oral dosing. |
| [Rao 2019](rao_2019_allostatic_hpa/README.md) | [`periodic_clearance`](rao_2019_allostatic_hpa/README.md#periodic_clearance) | The timing and size of corticosterone rhythms when CRH clearance or production varies over the day. |
| [Scherholz 2020](scherholz_2020_sex_chronopharm/README.md) | [`iv`](scherholz_2020_sex_chronopharm/README.md#iv) · [`fast`](scherholz_2020_sex_chronopharm/README.md#fast) · [`slow`](scherholz_2020_sex_chronopharm/README.md#slow) | The effects of intravenous, fast oral and slow oral doses on corticosterone range and peak time across individuals. |
| [Pierre 2017](pierre_2017_hepato_hpa_renal/README.md) | [`winter`](pierre_2017_hepato_hpa_renal/README.md#winter) · [`summer`](pierre_2017_hepato_hpa_renal/README.md#summer) · [`autumn`](pierre_2017_hepato_hpa_renal/README.md#autumn) · [`spring_hsd1_off`](pierre_2017_hepato_hpa_renal/README.md#spring_hsd1_off) | Seasonal changes in cortisol relative to spring and the contribution of cortisol regeneration from cortisone. |
| [Li 2021](li_2021_scn_hpa/README.md) | [`advance`](li_2021_scn_hpa/README.md#advance) · [`day200`](li_2021_scn_hpa/README.md#day200) · [`transient`](li_2021_scn_hpa/README.md#transient) · [`weekly`](li_2021_scn_hpa/README.md#weekly) | Adjustment of the brain clock and corticosterone after an earlier light cycle, an eight-day inversion or repeated weekly reversals. |
| [Li 2022](li_2022_scn_hpa/README.md) | [`darkness`](li_2022_scn_hpa/README.md#darkness) · [`small_darkness`](li_2022_scn_hpa/README.md#small_darkness) | Constant darkness versus a regular light cycle in matched networks of 800 or 8 neurons. |
| [Li 2023](li_2023_scn_hpa_periphery/README.md) | [`hill9`](li_2023_scn_hpa_periphery/README.md#hill9) · [`small_hill9`](li_2023_scn_hpa_periphery/README.md#small_hill9) · [`small_restoration`](li_2023_scn_hpa_periphery/README.md#small_restoration) | Local gene regulation in 1,000 or 3 peripheral clocks and the effect of restoring a shared hormone signal in the smaller network. |
| [Lu 2024](lu_2024_temperature_circadian/README.md) | [`weekly_6_1`](lu_2024_temperature_circadian/README.md#weekly_6_1) · [`weekly_5_2`](lu_2024_temperature_circadian/README.md#weekly_5_2) · [`weekly_3_4`](lu_2024_temperature_circadian/README.md#weekly_3_4) | Timing of the heat-shock response and cellular clock with six, five or three reversed temperature days per week. |
| [Li 2024](li_2024_gcn2_hpa/README.md) | [`baseline`](li_2024_gcn2_hpa/README.md#baseline) · [`small_baseline`](li_2024_gcn2_hpa/README.md#small_baseline) · [`dd_stress`](li_2024_gcn2_hpa/README.md#dd_stress) | Regular light without a challenge in 500 or 3 neurons, plus a separate stress pulse in darkness with feedback enabled. |

## How to read the comparisons

- **Timing.** Hours are counted from the beginning of each simulation. At hour 4,812, for example, 200 days and 12 hours have elapsed. The clock time is noon. The first 24 hours of many files cover only the settling period.
- **Control.** The comparison should preserve the same individual or network, starting state and background conditions unless one of them is being tested. Each study page identifies the reference. A named protocol can use a different set of equations or inputs from the default file.
- **Network size.** A `small_` file allows individual cells and scheduled events to be inspected in a reduced network. Full and reduced versions of the same intervention are counted separately in the 30 protocols. Some protocols, such as `small_restoration`, have only a reduced implementation here.
- **Verified hours.** This column gives the duration checked for the exported files. The figure and table analyses may run longer, repeat an intervention at multiple clock times or combine many individuals. Those analyses are linked at the top of each study page.

### What the outputs mean

| Term | Interpretation |
|---|---|
| LPS, P, A and E | The input signal and the pro-inflammatory, anti-inflammatory and energetic states. The [inflammation guide](../docs/INFLAMMATION.md) explains study-specific scaling. |
| CRH → ACTH → adrenal hormone | Hypothalamic corticotropin-releasing hormone stimulates pituitary adrenocorticotropic hormone, which stimulates adrenal hormone production. |
| `CORT` and `GC` | `CORT` is the endogenous hormone, for example corticosterone in Rao 2017 and cortisol in Rao 2018. In the drug studies, `GC` tracks the administered glucocorticoid. |
| Excess area under the curve (ΔAUC) | Exposure over a stated time window in the challenged run minus exposure over the same window in its control. |
| Daily range and peak time | The maximum minus the minimum describes the size of the rhythm. The time of the maximum describes its timing. Individual papers also use fitted amplitudes or activity onsets where indicated. |
| Period and synchrony | Period measures the time between successive cycles. Synchrony measures how closely different cells oscillate together. Cells can have the same period and peak at different hours. |

## Run a named protocol

After [installation](../README.md#run-a-model), the following commands run the same Rao 2017 stress challenge in both formats from the repository root.

```bash
.venv/bin/python scripts/run_model.py rao_2017_hpa_variability --protocol noon_stress --format sbml --duration 4824 --points 19297 --output outputs/stress_sbml.csv
.venv/bin/python scripts/run_model.py rao_2017_hpa_variability --protocol noon_stress --format antimony --duration 4824 --points 19297 --output outputs/stress_antimony.csv
```

The [runner](../scripts/run_model.py) writes the time and the outputs listed in the study’s `module.json` to a new CSV file. Omitting `--protocol` selects the default model. The [catalog](../catalog.json) lists all model IDs and protocol names. The runner exports a subset of the states. For cell-level analysis, additional variables can be selected in a simulator using the identifiers in each model card. The figure comparisons link to the relevant analysis scripts.

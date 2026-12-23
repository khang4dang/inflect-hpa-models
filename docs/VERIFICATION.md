# Verification of the mechanistic models

**22 December 2026** · [Study protocols](../protocols/README.md) · [Figure and table comparisons](COMPARISONS.md) · [Equation review](PAPER_REVIEW.md) · [Remaining questions and checks](REMAINING_CHECKS.md)

## Files checked

The collection contains 158 Antimony/SBML pairs. The 13 defaults and 114 earlier variants are checked together. One small-network example and 30 study protocols have separate reports.

| Export group | Pairs | Checks |
|---|---:|---|
| [Defaults and earlier variants](validation_report.json) | 127 | Antimony compilation, SBML internal consistency, comparison of participants, modifiers, initial conditions, kinetic laws, rules and events |
| [Li 2022 example](example_check.json) | 1 | Paired export checks and [numerical fixtures](../models/li_2022_scn_hpa/validation.json) |
| [Study protocols](study_protocols.json) | 30 | Paired export checks, 27 direct trajectory comparisons and three full-network comparisons |

All 158 pairs contain named reactions. Two of the 30 study protocols use one rate rule for integrated cortisol exposure. Three use two rate rules for the Lu temperature signals. All other study protocols use zero rate rules. The model-specific files preserve the numerical scales used by the source studies. The export check covers the internal consistency of SBML. A separate dimensional check on the weekly Lu models reports 25 unit warnings per file for numerical literals.

## Numerical results

The scaled error is the absolute difference divided by one plus the absolute reference value.

| Test | Coverage | Result |
|---|---|---|
| [Systemic inflammation](inflammation_checks.json) | 6 pairs, 4 rate checks per state and 481 sampled times over 24 hours | Both formats gave identical trajectories. The largest scaled difference against DOP853 was 2.65 × 10⁻⁷. |
| [Independent equation checks](PAPER_REVIEW.md#numerical-evidence) | 46,275 rate comparisons across the original 125 files | Passed |
| [Original balances](process_comparison.json) | 135,212 comparisons | Maximum scaled difference 1.52 × 10⁻¹⁵ |
| [Extended trajectories](protocol_checks.json) | 126 scenarios across 120 exports | Both formats agreed exactly. Maximum scaled difference against reference 2.44 × 10⁻⁸ |
| [New study trajectories](study_protocols.json) | 27 protocols in RoadRunner | All sampled states agreed exactly between formats. The corresponding command-line runs also gave identical CSV output. |
| [Li 2022 darkness](../protocols/li_2022_scn_hpa/checks.json) | 6,407 states over 49 h | Maximum scaled difference 7.92 × 10⁻¹⁵ or less |
| [Li 2023 exponent 9](../protocols/li_2023_scn_hpa_periphery/checks.json) | 13,411 states over 61 h | Maximum scaled difference 6.68 × 10⁻¹³ or less |
| [Li 2024 nominal feedback](../protocols/li_2024_gcn2_hpa/checks.json) | 5,507 states over 48 h | Maximum scaled difference 1.01 × 10⁻⁹ or less |
| [Lu 2024 weekly schedules](../protocols/lu_2024_temperature_circadian/checks.json) | Three schedules, 11 states, 6,000 h each | Maximum scaled difference below 6.86 × 10⁻⁷ against LSODA |
| [Software checks](software_checks.json) | Unit tests, schedule limits and command-line simulations | Passed |

For the full networks, the exported SBML kinetic laws and stoichiometry were integrated against a separate implementation of the equations. The Li 2022 check used zero light. The Li 2023 light edges were imposed externally in both runs. The Li 2024 checks evaluated the scheduled events from SBML. The small networks exercise simulator event handling. These full-network tests cover all states. They do not measure RoadRunner compilation or integration of the three large files.

The [original Li 2022 network](../models/li_2022_scn_hpa/comparison/full.json), [Li 2023 precursor](../models/li_2023_scn_hpa_periphery/comparison/full.json) and [both Li 2024 intervention networks](../models/li_2024_gcn2_hpa/comparison/full.json) were also rerun. Their numerical reports were unchanged.

## Study findings

### Systemic inflammation

[Independent balances](../scripts/check_inflammation.py) were evaluated at the initial state and three seeded test states in each format. The nominal and comparison models therefore cover 384 state derivatives per format. The largest scaled rate error was 6.40 × 10⁻¹⁴ or less. The trajectory limit was 10⁻⁶ against DOP853 and 10⁻⁷ between formats. The autonomous input was also compared with its analytical solution.

The paper simulations covered [19 indirect-response cases](../models/foteinou_2009_indirect/comparison/results.json), [28 corticosteroid cases](../models/foteinou_2009_corticosteroids/comparison/results.json) and [59 distinct Yang runs](../models/yang_2011_tlr4_dual_regulation/comparison/results.json). A [separate three-case test](../models/foteinou_2009_corticosteroids/comparison/baseline.json) examined whether a unit resting state could explain the corticosteroid study’s untreated control. [Forty-four additional simulations](../models/foteinou_2009_corticosteroids/comparison/precision.json) test the Figure 7 production coefficient and resting losses. [Two Yang simulations](../models/yang_2011_tlr4_dual_regulation/comparison/inheritance.json) compare inherited equations against Figure 2. The [plot checks](inflammation_replays.json) compare all 27 regenerated plots and seven numerical reports with the packaged files byte for byte. [Figure comparisons](COMPARISONS.md#systemic-inflammation) evaluate whether the simulations recover the published results.

### HPA and circadian regulation

- [Rao 2017](../models/rao_2017_hpa_variability/MODEL_CARD.md) includes six examples, the 37,372 population records, 2,366 cases in the separate female response cohorts and 100 untreated individual profiles. The sampling and surface calculations were rerun.
- [Rao 2018](../protocols/rao_2018_chronopharmacology/README.md) includes the recovered CRH pulse, the untreated day before fast oral dosing and the [24 hours after one midnight injection](../protocols/rao_2018_chronopharmacology/diurnal/figure6.py). The first oral dose is at hour 2,424 plus the clock hour.
- [Rao 2019](../protocols/rao_2019_allostatic_hpa/README.md) includes periodic CRH clearance. Production and clearance forcing both produced eight consecutive 24 h peak intervals in the tested case.
- [Scherholz 2020](../protocols/scherholz_2020_sex_chronopharm/README.md) includes the 1,800 individual dosing simulations per format. Both Figure 5 criteria were met at 28 of 36 settings. The [Equation 7 comparison](../protocols/scherholz_2020_sex_chronopharm/receptor.py) tested free and bound receptors with both nuclear exit rules.
- [Pierre 2017](../protocols/pierre_2017_hepato_hpa_renal/README.md) includes the three additional seasonal schedules and a separate HSD1 transcription experiment. The population knockout timing remains unresolved.
- [Li 2021](../protocols/li_2021_scn_hpa/README.md) includes four light schedules verified against independent trajectories.
- [Li 2022](../protocols/li_2022_scn_hpa/README.md) includes darkness at both network sizes. Connectivity remains fixed.
- [Li 2023](../protocols/li_2023_scn_hpa_periphery/README.md) separates the exponent-9 sensitivity test from the coupling experiment. The definition of the core signal and the missing ACTH half-saturation constant remain open.
- [Li 2024](../protocols/li_2024_gcn2_hpa/README.md) separates the zero-feedback baseline in Table S1 from the dark stress pulse with feedback.
- [Lu 2024](../protocols/lu_2024_temperature_circadian/README.md) includes the weekly schedules. The nominal calibration replay and 72-member regressions are separate analyses.

## Reproduce the checks

Run the [default verification commands](../README.md#verification) and the [study-specific source checks](PAPER_REVIEW.md#reproduce-the-checks). From the repository root, the following commands verify the study protocols and figure inventory. The network scripts use NumPy and SciPy. Full Antimony compilation and SBML comparison can take several minutes.

```sh
python scripts/check_inflammation.py
python scripts/check_inflammation_replays.py
python scripts/check_study_protocols.py
python scripts/check_comparisons.py
python protocols/li_2022_scn_hpa/check.py
python protocols/li_2023_scn_hpa_periphery/check.py
python protocols/li_2024_gcn2_hpa/check.py
python protocols/lu_2024_temperature_circadian/check.py
python models/lu_2024_temperature_circadian/comparison/calibration.py
```

The [comparison index](COMPARISONS.md) records which panels use earlier simulation outputs. Plot regeneration uses those saved results. Replaying the original parameter searches and population analyses requires the corresponding study inputs.

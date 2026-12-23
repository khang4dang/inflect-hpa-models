# Verification of the HPA model collection

**21 December 2026** · [Study protocols](../protocols/README.md) · [Figure and table comparisons](COMPARISONS.md) · [Equation review](PAPER_REVIEW.md) · [Remaining questions and checks](REMAINING_CHECKS.md)

## Files checked

The collection contains 152 Antimony/SBML pairs. All 10 default modules were retained so the earlier results can be rerun. The archived protocols, published equations and sensitivity tests are identified separately. The 27 study protocols include eight pairs previously stored under `docs/`. Each is counted once.

| Export group | Pairs | Checks |
|---|---:|---|
| [Defaults and earlier variants](validation_report.json) | 124 | Antimony compilation, SBML internal consistency, comparison of participants, modifiers, initial conditions, kinetic laws, rules and events |
| [Li 2022 example](example_check.json) | 1 | Paired export checks and [numerical fixtures](../models/li_2022_scn_hpa/validation.json) |
| [Study protocols](study_protocols.json) | 27 | Paired export checks, 24 direct trajectory comparisons and three full-network comparisons |

All 152 pairs contain named reactions. Two of the 27 study protocols use one rate rule for integrated cortisol exposure. Three use two rate rules for the Lu temperature signals. All other study protocols use zero rate rules. The model-specific files preserve the numerical scales used by the source studies. The export check covers the internal consistency of SBML. A separate dimensional check on the weekly Lu models reports 25 unit warnings per file for numerical literals.

## Numerical results

The scaled error is the absolute difference divided by one plus the absolute reference value.

| Test | Coverage | Result |
|---|---|---|
| [Independent equation checks](PAPER_REVIEW.md#numerical-evidence) | 46,275 rate comparisons across the original 125 files | Passed |
| [Original balances](process_comparison.json) | 135,212 comparisons | Maximum scaled difference 1.52 × 10⁻¹⁵ |
| [Extended trajectories](protocol_checks.json) | 126 scenarios across 120 exports | Both formats agreed exactly. Maximum scaled difference against reference 2.44 × 10⁻⁸ |
| [New study trajectories](study_protocols.json) | 24 protocols in RoadRunner | All sampled states agreed exactly between formats. The corresponding command-line runs also gave identical CSV output. |
| [Li 2022 darkness](../protocols/li_2022_scn_hpa/checks.json) | 6,407 states over 49 h | Maximum scaled difference 7.92 × 10⁻¹⁵ or less |
| [Li 2023 exponent 9](../protocols/li_2023_scn_hpa_periphery/checks.json) | 13,411 states over 61 h | Maximum scaled difference 6.68 × 10⁻¹³ or less |
| [Li 2024 nominal feedback](../protocols/li_2024_gcn2_hpa/checks.json) | 5,507 states over 48 h | Maximum scaled difference 1.01 × 10⁻⁹ or less |
| [Lu 2024 weekly schedules](../protocols/lu_2024_temperature_circadian/checks.json) | Three schedules, 11 states, 6,000 h each | Maximum scaled difference below 6.86 × 10⁻⁷ against LSODA |
| [Software checks](software_checks.json) | Unit tests, schedule limits and command-line simulations | Passed |

For the full networks, the exported SBML kinetic laws and stoichiometry were integrated against a separate implementation of the equations. The Li 2022 check used zero light. The Li 2023 light edges were imposed externally in both runs. The Li 2024 checks evaluated the scheduled events from SBML. The small networks exercise simulator event handling. These full-network tests cover all states. They do not measure RoadRunner compilation or integration of the three large files.

The [original Li 2022 network](../models/li_2022_scn_hpa/comparison/full.json), [Li 2023 precursor](../models/li_2023_scn_hpa_periphery/comparison/full.json) and [both Li 2024 intervention networks](../models/li_2024_gcn2_hpa/comparison/full.json) were also rerun. Their numerical reports were unchanged.

## Study findings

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
python scripts/check_study_protocols.py
python scripts/check_comparisons.py
python protocols/li_2022_scn_hpa/check.py
python protocols/li_2023_scn_hpa_periphery/check.py
python protocols/li_2024_gcn2_hpa/check.py
python protocols/lu_2024_temperature_circadian/check.py
python models/lu_2024_temperature_circadian/comparison/calibration.py
```

The [comparison index](COMPARISONS.md) records which panels use earlier simulation outputs. Plot regeneration uses those saved results. Replaying the original parameter searches and population analyses requires the corresponding study inputs.

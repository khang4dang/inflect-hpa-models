# Comparison with the ten papers

**15 December 2026** · [Model index](../README.md#models) · [Reproduce the checks](#reproduce-the-checks)

The printed equations, available supplements and author implementations were compared with the ten HPA-related modules. Each model card identifies the source used for the exported rates, protocol differences and outstanding figure comparisons. Source file checksums are recorded under `paper_review` in each module’s metadata.

**All 124 SBML files passed 46,207 instantaneous rate comparisons** against separate calculations using the interpretations identified below. These files comprise 10 defaults, 113 variants and the small Li2022 example. A successful check means that the stated interpretation was implemented correctly at the tested states. Several papers and author implementations specify different equations.

## Which files to use

- **Human cortisol** is the meaning of `CORT` in [Rao2018](#rao2018). It denotes corticosterone in the other HPA modules that use this identifier. [Pierre2017](#pierre2017) uses separate central and peripheral cortisol variables.
- **For Li2024 supplementary Eq. 12**, use the [Antimony](../models/li_2024_gcn2_hpa/variants/full500/literal_supplement_combined/model.ant) or [SBML](../models/li_2024_gcn2_hpa/variants/full500/literal_supplement_combined/model.xml) version with the unpowered constant. Both 500-cell versions include interventions and a feedback override.
- **For Li2023**, the [expanded precursor](#li2023) implements the published architecture with equations from related author code. The final equation supplement and scheduling workbooks are still needed.

## Numerical evidence

| Comparison | Coverage | Largest difference | Criterion |
|---|---:|---:|---:|
| [HPA and pharmacology balances](hpa_balances.json) | 6,596 values, 91 SBML files | 2.13e-14 absolute | 1e-10 |
| [Single-cell and coupled clock balances](../scripts/check_clock_balances.py) | 7,540 values per format, 3 models | 5.05e-14 scaled | 1e-11 |
| [Network balances](network_balances.json) | 32,071 values, 30 SBML files | 1.14e-13 absolute | 1e-12 |
| [Reactions against previous rate rules](process_comparison.json) | 135,144 values, 124 files | 1.52e-15 scaled | 1e-11 |
| [Antimony against SBML trajectories](protocol_checks.json) | 124 scenarios, 119 exports | 0 scaled | 1e-7 |
| [Reaction trajectories against previous rate rules](protocol_checks.json) | Same 124 scenarios | 2.43e-9 scaled | 1e-6 |

Scaled differences divide the absolute difference by one plus the absolute reference value. The first three rows compare rates with separately implemented equations. The last three rows check the reaction conversion and file formats. The [format report](validation_report.json) covers all 123 default and variant pairs. The [Li2022 example](../models/li_2022_scn_hpa/validation.json) has its own format, derivative and trajectory checks.

For the HPA and pharmacology models, four synthetic states per file were tested at different times under light and dark input. A total of 4,788 parameter and initial-value occurrences were also checked in each format, including repeats across protocols. For the three smaller clock models, initial values and twelve perturbed states were evaluated for each combination of inputs. For the networks, every derivative was checked at one seeded positive state vector per file under the initial inputs.

CVODE trajectories were sampled every 15 minutes. All 119 default and variant files with fewer than 100 states were included. Two additional Rao2017 challenge tests and three additional Pierre2017 seasons brought the total to 124 scenarios. The four larger files received full-state derivative checks. Simulations of the current reaction files for these networks used reduced versions. Published figure and cohort comparisons are recorded separately in the model cards.

## Rao2017

[Equations and inputs](../models/rao_2017_hpa_variability/MODEL_CARD.md#paper-comparison) · [Remaining checks](../models/rao_2017_hpa_variability/MODEL_CARD.md#remaining-checks)

Both delay lengths passed 128 rate comparisons in total. Daily light and paired ACTH and stress pulses were tested over 48 hours. Table 2 supplies the ACTH impulse strength. The separate supplemental rhythm table, original cohort and physical scaling remain unresolved.

## Rao2018

[Equations and inputs](../models/rao_2018_chronopharmacology/MODEL_CARD.md#paper-comparison) · [Remaining checks](../models/rao_2018_chronopharmacology/MODEL_CARD.md#remaining-checks)

All 27 route, equation and dose combinations were tested through 72 hours, with 2,412 additional rate comparisons. The cortisol label was corrected. Isolated oral drug peaks were slightly earlier than those reported in Figure 2. The challenge description refers to different hormones in the text and the cited equation.

## Rao2019

[Equations and inputs](../models/rao_2019_allostatic_hpa/MODEL_CARD.md#paper-comparison) · [Remaining checks](../models/rao_2019_allostatic_hpa/MODEL_CARD.md#remaining-checks)

All 44 cases passed 2,736 rate comparisons. Light and periodic cases were simulated for 120 hours. Acute responses were followed for four hours. Printed and archived delay stages, dark feedback and receptor turnover differ. The variants named `printed` change receptor loss only.

## Scherholz2020

[Equations and inputs](../models/scherholz_2020_sex_chronopharm/MODEL_CARD.md#paper-comparison) · [Remaining checks](../models/scherholz_2020_sex_chronopharm/MODEL_CARD.md#remaining-checks)

All 18 B3/B4 cases were tested through 48 hours, with 1,320 additional rate comparisons. Both use bound receptor in Eq. 7. The identity of that receptor and the cohorts used in the final figures still need confirmation.

## Pierre2017

[Equations and inputs](../models/pierre_2017_hepato_hpa_renal/MODEL_CARD.md#paper-comparison) · [Remaining checks](../models/pierre_2017_hepato_hpa_renal/MODEL_CARD.md#remaining-checks)

Each format passed 6,656 rate comparisons including HSD1 inhibition. Four seasonal schedules were tested for 72 hours. The default follows the cytoplasmic BMAL1 term printed in Eq. 21. The nuclear degradation description in Table S4 and the phase mismatch in Figure 2 remain important for interpretation.

## Li2021

[Equations and inputs](../models/li_2021_scn_hpa/MODEL_CARD.md#paper-comparison) · [Remaining checks](../models/li_2021_scn_hpa/MODEL_CARD.md#remaining-checks)

Each format passed 598 rate comparisons against the nominal MATLAB equations. Daily light was tested over 72 hours. The code and printed parameter table differ on the binding rate and shell exponents. The activity threshold in the plotting code also differs from the Figure 4 caption.

## Li2022

[Equations and inputs](../models/li_2022_scn_hpa/MODEL_CARD.md#paper-comparison) · [Remaining checks](../models/li_2022_scn_hpa/MODEL_CARD.md#remaining-checks)

All 6,478 rates across the 800-neuron default and eight-neuron example passed. Connectivity was regenerated from the seeded geometry. The fixed network uses a recurring light cycle and one graph. Rewiring and seasonal trials in the paper require additional protocols.

## Li2023

[Equations and inputs](../models/li_2023_scn_hpa_periphery/MODEL_CARD.md#paper-comparison) · [Remaining checks](../models/li_2023_scn_hpa_periphery/MODEL_CARD.md#remaining-checks)

The expanded network and three reduced networks passed 13,699 rate checks against the precursor interpretation. Each reduced network was tested for 61 hours. The paper reports 1,000 peripheral cells and ±3% sampling. The export uses the precursor's offset sampling interval. The exact model construction and 175 schedules could not be confirmed.

## Lu2024

[Equations and inputs](../models/lu_2024_temperature_circadian/MODEL_CARD.md#paper-comparison) · [Remaining checks](../models/lu_2024_temperature_circadian/MODEL_CARD.md#remaining-checks)

Each format passed 286 rate comparisons. The 4,872-hour run included the settling interval and three further days. The nominal cell follows Eqs. 1–12. Population selection, averaging windows and phase alignment affect the later figures.

## Li2024

[Equations and inputs](../models/li_2024_gcn2_hpa/MODEL_CARD.md#paper-comparison) · [Remaining checks](../models/li_2024_gcn2_hpa/MODEL_CARD.md#remaining-checks)

All 11,894 rates across both 500-cell files and 22 smaller protocols passed under their declared equations. All 22 smaller protocols were simulated for 48 hours. The powered denominator is a reconstruction hypothesis. The supplement and earlier MATLAB code both use the unpowered constant. Feedback is 0.05 in the examples and zero in Table S1.

## Reproduce the checks

Use the [Python environment and reference checkout](../README.md#verification). For Rao2019 the published [MATLAB workspace](https://github.com/AndroulakisGrp/RR_Allostasis_HPA) or its repository ZIP is read locally. Without `--archive`, Rao2019 is explicitly marked as skipped. The other checks use the bundled model files and numerical inputs.

```bash
.venv/bin/python scripts/check_rao_sources.py --archive ../RR_Allostasis_minimal_workspace.mat
.venv/bin/python scripts/check_clock_balances.py
.venv/bin/python scripts/check_network_balances.py --output network_results.json
.venv/bin/python scripts/check_protocols.py --reference ../hpa-reference --output protocol_results.json
```

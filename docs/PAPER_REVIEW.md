# Comparison with the 13 papers

**22 December 2026** · [Figures and tables](COMPARISONS.md) · [Model index](../README.md#models) · [Reproduce the checks](#reproduce-the-checks) · [Remaining questions and checks](REMAINING_CHECKS.md)

The printed equations, available supplements and author implementations were compared with the three systemic inflammation and ten HPA and circadian modules. Each model card identifies the source used for the exported rates, protocol differences and outstanding figure comparisons. Source file checksums are recorded under `paper_review` in each module’s metadata.

**The 125 original SBML files passed 46,275 instantaneous rate comparisons** against separate calculations using the interpretations identified below. These files comprise 10 defaults, 114 variants and the small Li2022 example. A successful check means that the stated interpretation was implemented correctly at the tested states. Several papers and author implementations specify different equations.

The [study protocols](../protocols/README.md) add 30 paired exports across the 13 studies. Their [verification report](VERIFICATION.md) records the separate full-network and direct simulator checks.

## Systemic inflammation

Each study has a [paired comparison protocol](../protocols/README.md#systemic-inflammation). The [equation checks](inflammation_checks.json) cover the six reference and comparison models. The normalized inputs and initial conditions are described in the [inflammation guide](INFLAMMATION.md).

### Foteinou 2009 · Indirect response

The [later group simulation](../models/foteinou_2009_indirect/MODEL_CARD.md) uses 0.2114 for both basal receptor transcription and transcript loss. The coefficient 13.467 amplifies transcription in response to the activated intracellular signal. Recalculating the three response turnover coefficients preserves the unit resting state. The energy state is integrated as `E` and plotted as `1/E`. [Figures and tables](../models/foteinou_2009_indirect/COMPARISON.md) · [Open questions](../models/foteinou_2009_indirect/REMAINING_CHECKS.md)

### Foteinou 2009 · Corticosteroids

The [PLOS model](../models/foteinou_2009_corticosteroids/MODEL_CARD.md) represents IKK, NF-κB, IκBα and corticosteroid receptor trafficking separately. The missing transcript turnover coefficient is set to 0.46 per hour to maintain a unit resting transcript. Tests of the untreated response, starting state and drug conversion are separated so the drug effect can be evaluated against the correct control. [Figures and table](../models/foteinou_2009_corticosteroids/COMPARISON.md) · [Open questions](../models/foteinou_2009_corticosteroids/REMAINING_CHECKS.md)

### Yang 2011 · TLR4

The [default model](../models/yang_2011_tlr4_dual_regulation/MODEL_CARD.md) supplies IRAK to the activation term of IKK. A separate export retains the self-input printed in Equation 3. The comparisons also test input directly from the receptor complex. This route bypasses IRAK-M inhibition and changes the interpretation of the simulated removal of IRAK-M. [Figures and tables](../models/yang_2011_tlr4_dual_regulation/COMPARISON.md) · [Open questions](../models/yang_2011_tlr4_dual_regulation/REMAINING_CHECKS.md)

## Which files to use

- **Human cortisol** is the meaning of `CORT` in [Rao2018](#rao2018). It denotes corticosterone in the other HPA modules that use this identifier. [Pierre2017](#pierre2017) uses separate central and peripheral cortisol variables.
- **For Li2024 supplementary Eq. 12**, use the [Antimony](../models/li_2024_gcn2_hpa/variants/full500/literal_supplement_combined/model.ant) or [SBML](../models/li_2024_gcn2_hpa/variants/full500/literal_supplement_combined/model.xml) version with the unpowered constant. Both intervention versions include a feedback override. The [500-cell nominal baseline](../protocols/li_2024_gcn2_hpa/README.md) uses the unpowered constant and zero feedback from Table S1.
- **For Li2023**, the [expanded precursor](#li2023) implements the published architecture with equations from related author code. The [supplement and both workbooks](../models/li_2023_scn_hpa_periphery/COMPARISON.md#supplementary-tables) identify differences in feedback, HPA kinetics and the original schedule grid.

## Numerical evidence

| Comparison | Coverage | Largest difference | Criterion |
|---|---:|---:|---:|
| [HPA and pharmacology balances](hpa_balances.json) | 6,664 values, 92 SBML files | 1.78e-14 absolute | 1e-10 |
| [Single-cell and coupled clock balances](../scripts/check_clock_balances.py) | 7,540 values per format, 3 models | 5.05e-14 scaled | 1e-11 |
| [Network balances](network_balances.json) | 32,071 values, 30 SBML files | 1.14e-13 absolute | 1e-12 |
| [Reactions against reference balances](process_comparison.json) | 135,212 values, 125 files | 1.52e-15 scaled | 1e-11 |
| [Antimony against SBML trajectories](protocol_checks.json) | 126 scenarios, 120 exports | 0 scaled | 1e-7 |
| [Reaction trajectories against reference solutions](protocol_checks.json) | Same 126 scenarios | 2.44e-8 scaled | 1e-6 |

Scaled differences divide the absolute difference by one plus the absolute reference value. The first three rows compare rates with separately implemented equations. The last three rows check reaction balances and file formats. The updated Rao2017 default uses independent equations and LSODA trajectories. Other exports use the earlier rate-rule reference. The [format report](validation_report.json) covers all 124 default and variant pairs. The [Li2022 example](../models/li_2022_scn_hpa/validation.json) has its own format, derivative and trajectory checks.

For the HPA and pharmacology models, four synthetic states per file were tested at different times under light and dark input. A total of 4,839 parameter and initial-value occurrences were also checked in each format, including repeats across protocols. For the three smaller clock models, initial values and twelve perturbed states were evaluated for each combination of inputs. For the networks, every derivative was checked at one seeded positive state vector per file under the initial inputs.

CVODE trajectories were sampled every 15 minutes. All 120 default and variant files with fewer than 100 states were included. Three additional Rao2017 challenge tests and three additional Pierre2017 seasons brought the total to 126 scenarios. The four larger files received full-state derivative checks. Simulations of the current reaction files for these networks used reduced versions. Published figure and cohort comparisons are recorded separately in the model cards.

## Rao2017

[Equations and inputs](../models/rao_2017_hpa_variability/MODEL_CARD.md#paper-comparison) · [Figures and tables](../models/rao_2017_hpa_variability/COMPARISON.md) · [Remaining questions and checks](../models/rao_2017_hpa_variability/REMAINING_CHECKS.md)

The archived example uses four effective light and dark stages, a squared dark term and full nuclear exit. Of the receptor leaving the nucleus, 49% returns to the free pool. Both earlier paper interpretations are retained as comparison variants. All three pairs passed 196 instantaneous rate comparisons. [Six individual examples](rao2017_checks.json) were also run through hour 4,824 in both formats with untreated, ACTH and acute stress protocols.

**Acute stress.** The February 2017 equations give an initial signal of 40 in `1 + u`. In the supplementary notation `u = 40 × stressor`, so a pulse of 1 gives a 41-fold increase in synthesis at onset. The ongoing and acute [CRH production reactions](../models/rao_2017_hpa_variability/MODEL_CARD.md#crh-production-during-acute-stress) share nuclear feedback and the same chronic drive. Summing them recovers Eq. 15. The [tests](../tests/test_reaction_semantics.py) cover increments of 1 and 0.1 at all three chronic drives in each format.

**Population replay.** The archived coefficients and saved Figure 10 coordinates were used for an independent RK4 replay. Both reaction formats were checked over the final 48 hours for [all 37,372 cases](rao2017_population.json) using hour-4,776 starting states. The day beginning at 4,800 hours was compared with the published results. No response scale was fitted.

| Result | Male | Female |
|---|---:|---:|
| Baseline coordinates in Figures 3, 5 and 10 | 15,803 | 4,440 |
| Within all three Table 1 rhythm bands using A | 15,109 | 3,674 |
| Figure 7 CORT area divided by 24, population mean | 1.04090 | 2.44908 |
| Replayed mean CORT | 1.04116 | 2.44961 |
| Table S1 mean CORT | 1.0236 | 2.4171 |
| Figure 9 noon ACTH response / replay | 0.8340 / 0.9010 | 1.9213 / 1.9481 |
| Figure 13 noon stress response / replay | 1.2730 / 1.3702 | 1.8919 / 1.9287 |

The replay used equal weights for distinct plotted coordinates. The saved female parameter matrices contain repeated points and omit other vertices. The baseline means in Figure 4 agree with Table S1. Their difference from Figure 7 remains unresolved.

**Individual responses and fitted surfaces.** For stressed females, [least squares fits](../scripts/check_rao2017_surfaces.py) of `kp3` to the 836 and 1,530 Figure 12 points predicted the corresponding 3,956 and 8,546 Figure 10 points. With `x` and `y` denoting standardized `Kp1` and `Kp2`, the basis was `1, x, y, x², xy, y², x²y, xy², y³`. Standardization used only each Figure 12 group. The maximum absolute [prediction error](rao2017_surfaces.json) was below 2 × 10⁻¹⁴. Cyclically shifting the `kp3` values before fitting increased that error to 0.332 and 0.533. The regression describes surface geometry and is separate from the hormone dynamics.

The Figure 12 groups best reproduced the [female rhythms and variability in S1 and S2](../models/rao_2017_hpa_variability/MODEL_CARD.md#female-populations-under-chronic-stress). The [paired simulation check](rao2017_cohorts.json) compared both reaction formats with an independent numerical replay for all 2,366 individuals. Across the 24 stressed responses in Figure 11, using Figure 12 coordinates reduced the root mean square error of the means from 0.02671 to 0.01231 and of the bar half-widths from 0.03719 to 0.00469. A common stress jump of 1 with a matched chronic control reproduced 15,378 of 15,433 Figure 12 noon classifications across the full comparison.

**Sampling.** The [ordered-coordinate check](rao2017_sampling.json) covers 11 groups across Figures 10 and 12. The 15,803 male baseline points separate into four groups, each with a different polynomial relationship between the feedback parameters and adrenal response. The [candidate sampling intervals](../models/rao_2017_hpa_variability/MODEL_CARD.md#population-inputs) are included in the Antimony and SBML parameter notes. All reaction laws, event assignments and initial values were retained.

**Later dosing study.** The [April 2019 baseline curves](../models/rao_2017_hpa_variability/MODEL_CARD.md#individual-trajectories-in-the-later-dosing-study) for [Scherholz, Rao and Androulakis](https://pmc.ncbi.nlm.nih.gov/articles/PMC7054177/) were compared with both formats over simulation hours 2,328–2,351.9. The [100 individual runs](rao2017_individuals.json) gave CORT RMSE of 0.00000960 for males and 0.0000401 for females. The 2017 population comparison uses a different day and selection.

**Remaining differences.** Reweighting alone could not recover the joint hormone profiles in Figure 6 or all 12 baseline challenge means within either sex. Figure 10 areas declined across the tested edge cutoffs. All six printed areas were smaller than the corresponding projections on the original feedback axes. The [population and response comparisons](../models/rao_2017_hpa_variability/MODEL_CARD.md#population-and-response-discrepancies) identify the data and calculations still needed.

## Rao2018

[Equations and inputs](../models/rao_2018_chronopharmacology/MODEL_CARD.md#paper-comparison) · [Figures and tables](../models/rao_2018_chronopharmacology/COMPARISON.md) · [Remaining questions and checks](../models/rao_2018_chronopharmacology/REMAINING_CHECKS.md)

All 27 route, equation and dose combinations were tested through 72 hours, with 2,412 additional rate comparisons. The cortisol label was corrected. The [midnight IV check](../models/rao_2018_chronopharmacology/COMPARISON.md#figure-6) reproduced a 19.72% fall in amplitude over 24 hours after one injection and a 12.16% rise with daily dosing. Isolated oral drug peaks were slightly earlier than those reported in Figure 2. The recovered nominal CRH challenge reproduced all 12 Figure 9 responses with RMSE 0.0000322. The ACTH alternative gave 0.141 after amplitude fitting.

## Rao2019

[Equations and inputs](../models/rao_2019_allostatic_hpa/MODEL_CARD.md#paper-comparison) · [Figures and tables](../models/rao_2019_allostatic_hpa/COMPARISON.md) · [Remaining questions and checks](../models/rao_2019_allostatic_hpa/REMAINING_CHECKS.md)

All 44 cases passed 2,736 rate comparisons. Light and periodic cases were simulated for 120 hours. Acute responses were followed for four hours. Printed and archived delay stages, dark feedback and receptor turnover differ. The variants named `printed` change receptor loss only.

## Scherholz2020

[Equations and inputs](../models/scherholz_2020_sex_chronopharm/MODEL_CARD.md#paper-comparison) · [Figures and tables](../models/scherholz_2020_sex_chronopharm/COMPARISON.md) · [Remaining questions and checks](../models/scherholz_2020_sex_chronopharm/REMAINING_CHECKS.md)

All 18 B3/B4 cases were tested through 48 hours, with 1,320 additional rate comparisons. Equation 6 and all three dosing functions identify the transported species in Eq. 7 as `GRbound`. [Substituting free receptor](../protocols/scherholz_2020_sex_chronopharm/receptor.json) generates nuclear complexes even when both ligands are absent. The 100-member replay reproduced both mean shifts at 28 of 36 Figure 5 settings.

## Pierre2017

[Equations and inputs](../models/pierre_2017_hepato_hpa_renal/MODEL_CARD.md#paper-comparison) · [Figures and tables](../models/pierre_2017_hepato_hpa_renal/COMPARISON.md) · [Remaining questions and checks](../models/pierre_2017_hepato_hpa_renal/REMAINING_CHECKS.md)

Each format passed 6,656 rate comparisons including HSD1 inhibition. Four seasonal schedules were tested for 72 hours. The default follows the cytoplasmic BMAL1 term printed in Eq. 21. The nuclear degradation description in Table S4 and the phase mismatch in Figure 2 remain important for interpretation.

## Li2021

[Equations and inputs](../models/li_2021_scn_hpa/MODEL_CARD.md#paper-comparison) · [Figures and tables](../models/li_2021_scn_hpa/COMPARISON.md) · [Remaining questions and checks](../models/li_2021_scn_hpa/REMAINING_CHECKS.md)

Each format passed 598 rate comparisons against the nominal MATLAB equations. Daily light was tested over 72 hours. The code and printed parameter table differ on the binding rate and shell exponents. The activity threshold in the plotting code also differs from the Figure 4 caption.

## Li2022

[Equations and inputs](../models/li_2022_scn_hpa/MODEL_CARD.md#paper-comparison) · [Figures and tables](../models/li_2022_scn_hpa/COMPARISON.md) · [Remaining questions and checks](../models/li_2022_scn_hpa/REMAINING_CHECKS.md)

All 6,478 rates across the 800-neuron default and eight-neuron example passed. Connectivity was regenerated from the seeded geometry. The full fixed network passed a 49 h trajectory check with externally scheduled light changes. Rewiring and seasonal trials in the paper require additional protocols.

## Li2023

[Equations and inputs](../models/li_2023_scn_hpa_periphery/MODEL_CARD.md#paper-comparison) · [Figures and tables](../models/li_2023_scn_hpa_periphery/COMPARISON.md) · [Remaining questions and checks](../models/li_2023_scn_hpa_periphery/REMAINING_CHECKS.md)

The expanded network and three reduced networks passed 13,699 rate checks against the precursor interpretation. Each reduced network was tested for 61 hours. The paper reports 1,000 peripheral cells and ±3% sampling. The export uses the precursor's offset sampling interval. All 175 schedules were recovered. The 13,411-state reaction system and independent precursor equations agreed to within 1.71 × 10⁻¹³ over 61 h with scheduled light changes.

## Lu2024

[Equations and inputs](../models/lu_2024_temperature_circadian/MODEL_CARD.md#paper-comparison) · [Figures and tables](../models/lu_2024_temperature_circadian/COMPARISON.md) · [Remaining questions and checks](../models/lu_2024_temperature_circadian/REMAINING_CHECKS.md)

Each format passed 286 rate comparisons. The 4,872-hour run included the settling interval and three further days. The nominal cell follows Eqs. 1–12. A [6,000 h calibration replay](../models/lu_2024_temperature_circadian/COMPARISON.md#nominal-calibration-replay) gave a 16.81 h peak. All 72 virtual individuals were recovered and 16 of 16 Table 2 coefficients met tolerance. The Figure S3 averaging window and cell selection remain open.

## Li2024

[Equations and inputs](../models/li_2024_gcn2_hpa/MODEL_CARD.md#paper-comparison) · [Figures and tables](../models/li_2024_gcn2_hpa/COMPARISON.md) · [Remaining questions and checks](../models/li_2024_gcn2_hpa/REMAINING_CHECKS.md)

All 11,894 rates across both 500-cell files and 22 smaller protocols passed under their declared equations. All 22 smaller protocols were simulated for 48 hours. The [two 500-cell reaction networks](../models/li_2024_gcn2_hpa/COMPARISON.md#full-intervention-check) passed 2,213,814 state comparisons over 48 h, including eight scheduled interventions per formulation. The powered denominator is a reconstruction hypothesis. The supplement and earlier MATLAB code both use the unpowered constant. Feedback is 0.05 in the examples and zero in Table S1.

## Reproduce the checks

Use the [Python environment and reference checkout](../README.md#verification). For Rao2019 the published [MATLAB workspace](https://github.com/AndroulakisGrp/RR_Allostasis_HPA) or its repository ZIP is read locally. Without `--archive`, Rao2019 is explicitly marked as skipped. The six Rao2017 examples use the bundled files. The separate population checks below require the corresponding arrays.

```bash
.venv/bin/python scripts/check_rao2017.py
.venv/bin/python scripts/check_rao_sources.py --archive ../RR_Allostasis_minimal_workspace.mat
.venv/bin/python scripts/check_clock_balances.py
.venv/bin/python scripts/check_network_balances.py --output network_results.json
.venv/bin/python scripts/check_protocols.py --reference ../hpa-reference --output protocol_results.json
```

The [Figure 10 replay](../scripts/check_rao2017_population.py), [Figure 12 replay](../scripts/check_rao2017_cohorts.py), [surface comparison](../scripts/check_rao2017_surfaces.py), [sampling reconstruction](../scripts/check_rao2017_sampling.py) and [later individual comparison](../scripts/check_rao2017_individuals.py) describe the required external arrays in their headers. With those inputs under `$DATA`, run the following from the repository root.

```bash
.venv/bin/python scripts/check_rao2017_population.py --series "$DATA/series" --figure7 "$DATA/figure7.csv"
.venv/bin/python scripts/check_rao2017_cohorts.py --s1 "$DATA/S1.npz" --s2 "$DATA/S2.npz"
.venv/bin/python scripts/check_rao2017_surfaces.py --figure10 "$DATA/figure10.npz" --figure12 "$DATA/figure12.npz"
.venv/bin/python scripts/check_rao2017_sampling.py --figure10 "$DATA/figure10.npz" --figure12 "$DATA/figure12.npz"
.venv/bin/python scripts/check_rao2017_individuals.py --male "$DATA/male.npz" --female "$DATA/female.npz"
```

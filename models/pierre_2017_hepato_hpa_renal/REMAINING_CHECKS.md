# Pierre 2017 · Remaining questions and checks

[All ten papers](../../docs/REMAINING_CHECKS.md) · [Model card](MODEL_CARD.md) · [Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/pierre_2017_hepato_hpa_renal/README.md)

**Larger winter oscillations were recovered. The claim that one subgroup maintains nearly normal cortisol after loss of a metabolic enzyme was not reproduced.** The distinction matters for the [paper’s proposed link between seasonal rhythms, enzyme activity and susceptibility to inflammation](https://doi.org/10.1177/0748730417729929). A model can reproduce the order of the seasons and still predict a different response when a specific pathway is disrupted.

## Why cortisol can change even at the same adrenal output

ACTH stimulates the adrenal gland to produce cortisol. The model adds a second source. In peripheral tissue, 11β-HSD1 converts less active cortisone back to cortisol. A second enzyme, 11β-HSD2, converts cortisol to cortisone. Receptor feedback, a cellular clock and an inflammatory signal called `P` influence the daily rhythms. The same cortisol level could therefore arise from different contributions of adrenal secretion and local regeneration.

The [paper](https://pubmed.ncbi.nlm.nih.gov/28946788/) asks whether these contributions change with the seasons and whether individuals with different enzyme rhythms depend on regeneration to different degrees. The experimental distinction is important. Removing HSD1 should reveal that dependence even when the untreated cortisol curves look alike.

## Questions that matter most

### 1. Is the group with small enzyme rhythms protected from losing HSD1?

To test dependence on cortisol regeneration, the activity of the gene for HSD1 is switched off in the model. This experiment is called a knockout. In [Figures 5–8](COMPARISON.md#figure-5), group 1 has small daily swings in both enzymes. The paper describes little change in its peak cortisol after the simulated knockout, with larger reductions in the other groups. That result would suggest a relatively independent source of cortisol in group 1.

The knockout was implemented by setting `k8a = 0`, as specified in the supplement. This stops production of new HSD1 messenger RNA. Existing RNA and protein decay over time. In the population calculation each individual's seasonal control state was carried into a matched knockout run at midnight, followed by 2,880 hours of simulation. The original switch time and settling interval are unknown. The separate [72-hour example](../../protocols/pierre_2017_hepato_hpa_renal/README.md#spring_hsd1_off) starts with transcription already disabled.

For each individual, the peak after knockout was divided by the untreated peak. The same operation was performed for the trough. A ratio of 1 means no change. The following medians were calculated directly from the [saved individual ratios](comparison/fold.json) and [group labels](comparison/population.json) used in the replication figures.

| Reconstructed group | Individuals | Spring peak ratio | Spring trough ratio |
|---|---:|---:|---:|
| 1, both amplitudes low | 86 | 0.541 | 1.063 |
| 2, HSD1 high and HSD2 low | 70 | 0.468 | 1.209 |
| 3, HSD1 low and HSD2 high | 82 | 0.478 | 1.258 |
| 4, both amplitudes high | 64 | 0.408 | 1.340 |

**The relative ordering is partly supported. The size of the effect differs substantially.** Group 1 had the smallest median peak reduction, but its peak still fell by about 46%. Its median trough rose slightly, whereas a decrease was described for that group. All eight spring control and knockout mean curves in Figure 7 and all four activation curves in Figure 8 missed the graphical criteria. These results challenge the interpretation of a nearly unaffected subgroup in this reconstruction. Whether the same discrepancy holds for the paper's individuals depends on how those groups were selected.

<details>
<summary>Calculate the spring ratios from the files in this repository</summary>

Run from the repository root. The season order in [the plotting code](comparison/report.py) is winter, spring, summer and autumn. The stored cluster labels start at zero.

```python
import json
from pathlib import Path
import numpy as np

folder = Path("models/pierre_2017_hepato_hpa_renal/comparison")
labels = np.array(json.loads((folder / "population.json").read_text())["labels"])
ratios = np.array(json.loads((folder / "fold.json").read_text()))
for group in range(4):
    spring = ratios[labels == group, 1, :]
    print(group + 1, len(spring), np.median(spring, axis=0).round(3))
```

</details>

### 2. Where did the population start to differ, and are four groups supported?

The supplement uses the spring rhythm in [Pierre et al. 2016, Figure 3A](https://pmc.ncbi.nlm.nih.gov/articles/PMC5243227/#F3) as the reference. The required amplitude is within 5% and peak time within one hour. The hormone periods and the requirement for the highest cortisol amplitude in winter further restrict inclusion. Because the winter ordering is itself a selection criterion, its presence among retained individuals cannot independently confirm that prediction.

The exact 2016 numerical curve was unavailable. A reconstructed spring reference with a peak-to-trough range of 0.932 and peak near 04:48 was used for the population run. A separate reading of two cycles from the 2016 graph gave a range of approximately 1.82–1.93 and a peak between 8.65 and 9.58 hours. Rechecking all 65,536 saved baseline decisions against the uncertainty in both readings left at most two possible candidates and none that passed across the entire interval. This was a **baseline-only** test. It demonstrates that substituting a different reference can change the population before knockout is even tested.

| Selection step | Paper | Simulation with the replacement spring reference |
|---|---:|---:|
| Starting sets of 16 parameters | 65,536 | 65,536 |
| Passed the hormone-period criteria after knockout | 828 | 530 |
| Retained the same group across four seasons with four groups specified | 741 | 302 |

The two enzyme amplitudes were standardized within each season so that a larger numerical scale would not dominate the grouping. When four groups were specified, the groups were labeled by their low or high enzyme amplitudes. A separate test asked how many groups the data themselves favored. The gap statistic compares the observed clustering with random points spread over a similar region. With 32 random reference samples, an axis-aligned region favored two groups in each season. A region aligned to the principal axes of the data favored one. Neither test selected four.

None of the 44 parameter medians in [Table S1](COMPARISON.md#supplementary-table-s1) or 96 regression entries in [Table S2](COMPARISON.md#supplementary-table-s2) matched at printed precision. The first records needed are the original spring reference, sampled parameter vectors and pass/fail decisions at each stage. The original knockout state, cluster-count settings, random starts and individual labels would then allow the grouping and regression steps to be checked separately.

### 3. What supports the proposed winter increase in inflammatory activity?

The winter and summer simulations change two inputs together. Daylight decreases from 16 to 8 hours and the exponent controlling how ACTH stimulates cortisol production increases from 0.75 to 1.5. That exponent changes the shape of the adrenal response. At low ACTH the effect can differ from that at high ACTH.

With the study's paired settings, cortisol and the inflammatory mediator `P` had larger daily swings in winter. For example, the [nominal trajectories](comparison/simulated.json) give peak-to-trough ranges for `P` of about 1.57 in winter and 0.46 in summer. The **daily mean** of `P` was slightly lower in winter. Larger swings therefore support a claim about rhythm amplitude. They do not establish higher average inflammation throughout winter.

A separate check crossed four day lengths with four adrenal exponents, two interpretations of BMAL1 degradation and two initial states. With the exponent held fixed, shortening the day increased the fitted amplitude of `P` in eight comparisons and reduced it in eight. These are comparisons of model settings. The direction depends on the adrenal response, so the winter result cannot be attributed to short daylight alone. Independent seasonal ACTH, cortisol, enzyme and inflammatory measurements would help separate the contributions.

### 4. Why do the timing and daily cortisol budgets disagree?

[Figure 2](COMPARISON.md#testing-the-phase-discrepancy) tests the timing of eight signals. Supplementary Eq. 21 removes nuclear BMAL1 at a rate proportional to **cytoplasmic** BMAL1. Table S4 describes nuclear degradation, for which a rate proportional to the nuclear pool would be expected. Both readings were tested over 100 days with three initial cortisol concentrations. In spring the peak moved only from 04:50 to 04:45. Neither reading brought any of the eight autumn peak times within 45 minutes of the graph. The last two days agreed closely between cycles and the two file formats agreed. The model's time origin, light transitions, complete starting state and original plotted time series are needed.

All four autumn flux curves in [Figure 3](COMPARISON.md#figure-3) missed their comparison criteria. For [Figure 4](COMPARISON.md#figure-4), the displayed adrenal formula omits the inflammatory multiplier in Eq. 3. All 1,208 daily integrations converged. Eight combinations of production formula, cortisol-to-cortisone ratio and boxplot calculation were checked. None recovered the five panels. The reconstructed median adrenal contribution was highest in winter and the median regeneration highest in summer, consistent with those specific directions. The original flux definitions, cohort and integration window are needed to reconcile the magnitudes.

## Other checks

- **Concentration scales and binding.** The 32 equations and Table S4 mix micromolar, nanomolar and protein-normalized quantities. Peripheral receptor removal and complex formation have different coefficients, 0.00329 and 1. They were retained as separate rates. A conversion using factors of 1,000 and 0.001 did not recover the rhythms. The original concentration definitions and protein reference are needed before treating those fluxes as one binding reaction.
- **Sensitivity.** All 128 local perturbations ran, and 56 of 64 pairs met the daily-cycle and feature checks. In [Figures S10–S11](COMPARISON.md#figure-s10), 44,332 sets met the ACTH and cortisol period screen versus 20,606 reported. Restricting the sample to repeating full-state trajectories and testing two ways of measuring time differences across midnight did not recover the global panels. The original samples, exclusion order and definitions of cortisone amplitude and phase are needed.
- **Time scales.** [Figure S12](COMPARISON.md#figure-s12) labels curves by species. Eq. 35 supplies time scales for coupled modes, each of which can involve several species. The spectrum was computed and sorted. Assigning each curve to a particular molecule requires the original mapping rule.

# Rao 2017 · Remaining questions and checks

[All ten papers](../../docs/REMAINING_CHECKS.md) · [Model card](MODEL_CARD.md) · [Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/rao_2017_hpa_variability/README.md)

**The main pattern is reproducible. The prediction about which individuals are most sensitive depends on how the population is constructed.** In the [rat HPA study by Rao and Androulakis](https://pmc.ncbi.nlm.nih.gov/articles/PMC5695828/), several combinations of feedback and adrenal sensitivity can produce a similar daily corticosterone rhythm. When sustained stimulation is increased, a smaller surface of combinations maintains the target rhythm. The mean response to a new stressor also rises. Both trends were recovered. One important difference emerged when adrenal sensitivity was compared with the stress response **within** each female group.

## How the proposed mechanism works

The hypothalamus releases CRH, which stimulates pituitary ACTH. ACTH stimulates the adrenal gland to produce corticosterone (CORT). Corticosterone binds to its receptor. The nuclear complex then inhibits further CRH and ACTH production. An individual is represented by three numbers in these reactions.

| Parameter | What a higher value means at the same input |
|---|---|
| `Kp1` | Weaker inhibition of CRH by the nuclear complex |
| `Kp2` | Weaker inhibition of ACTH by the same complex |
| `kp3` | More corticosterone produced for a given ACTH concentration |

The sexes share the equations. Simulated individuals are grouped by how well their fitted daily CORT mean, amplitude and peak time meet the male or female criteria in [Table 1](COMPARISON.md#table-1). Higher female CORT is therefore part of the selection. The parameter combinations, upstream hormones and responses to challenges provide additional tests of the mechanism.

## Questions that matter most

### 1. Is greater adrenal sensitivity a reliable indicator of a stronger response to stress?

[Figure 12](COMPARISON.md#figure-12) links higher `kp3` to a stronger response to a noon stressor. This matters because it is the basis for using adrenal sensitivity to identify which simulated individuals are more vulnerable to sensitization. There are two different questions. Does a more stressed **group** respond more strongly on average? Among individuals at **the same chronic drive**, do those with higher `kp3` respond more strongly?

A noon stress pulse was applied independently to each simulated individual. The area under the untreated CORT curve over the next four hours was subtracted from the area with the pulse. To separate the group and individual questions, a rank correlation was calculated within each sex and drive. A value near +1 means individuals with higher `kp3` usually have a larger four-hour excess CORT area. A negative value means the ordering tends to run the other way. The first column uses the ordered response categories stored in the original Figure 12 graphics. The other columns use the continuous response from the same model equations, first with those archived coordinates and then with newly sampled individuals. The five categories rank responses from the smallest to the largest, so some distinct continuous responses share a category. These correlations are additional checks of the paper’s interpretation.

| Sex and CRH drive | Archived response class | Replay at archived coordinates | Newly sampled population |
|---|---:|---:|---:|
| Male, 1× | +0.96 | +0.99 | +0.95 |
| Male, 1.5× | +0.96 | +0.98 | +0.95 |
| Male, 2× | +0.92 | +0.98 | +0.93 |
| Female, 1× | +0.80 | +0.86 | +0.32 |
| Female, 1.5× | +0.73 | +0.74 | **−0.12** |
| Female, 2× | +0.64 | +0.52 | **−0.25** |

**The archived groups support the association. The two newly sampled stressed female groups do not.** The new female mean response still rises from 2.216 to 2.937 to 3.341. Pooling all three female groups even gives a positive correlation of +0.65. Pooling hides the different ordering within each group. Converting the new responses to the same five classes also left both stressed female associations negative.

This comparison shows sensitivity to which combinations of feedback and adrenal parameters are included. All three vary together. It does not identify the effect of changing only `kp3` in one individual. The most useful records would be the original accepted triples **before surface fitting**, the inclusion and weighting rules, and individual noon responses. They would allow the same comparison before and after selection and surface fitting.

<details>
<summary>How the additional rank comparison was calculated</summary>

Spearman correlations were calculated separately in each row. The six archived groups contained 4,000, 3,598, 1,029, 4,440, 836 and 1,530 points in table order. The new groups contained 1,910, 1,936, 1,685, 1,879, 1,997 and 1,943 individuals. The archived categories and individual arrays are separate source inputs. The last column can be recalculated after [running the replication scripts](COMPARISON.md#run-the-replication) from the repository root.

```python
import numpy as np
from scipy.stats import spearmanr

for sex in range(2):
    for drive in range(3):
        with np.load(f"outputs/rao2017/d{sex}{drive}.npz") as group:
            kp3 = group["x"][:, 2]
            noon = group["stress"][3]  # 00, 04, 08, 12, 16, 20, 24 hours
            print(sex, drive, len(kp3), round(float(spearmanr(kp3, noon).statistic), 2))
```

</details>

### 2. Does chronic stress reduce the range of mechanisms that preserve a normal rhythm?

In [Figure 10](COMPARISON.md#figure-10), chronic stress multiplies lowercase `kp1`, the basal CRH production rate, by 1, 1.5 or 2. At each level, combinations of `Kp1`, `Kp2` and `kp3` that maintain the target CORT rhythm are selected again. The area covered by those combinations is used as a measure of regulatory flexibility. This is a comparison among populations. Following a particular individual would require a rule for how that individual’s parameters adapt.

| Surface area, baseline → intermediate → high | Paper caption | Saved triangles in original coordinates | New sample, maximum edge 0.5 |
|---|---|---|---|
| Male | 0.3736 → 0.1278 → 0.1080 | 2.3542 → 1.1710 → 0.7735 | 2.0443 → 1.2564 → 0.8024 |
| Female | 0.7702 → 0.5108 → 0.2216 | 3.2576 → 1.5335 → 1.0886 | 4.0718 → 2.9396 → 2.4879 |

The decrease survived changes to triangle edge limits and scaling by the widths in Table 1. **The absolute areas remain unexplained.** The saved male baseline surface projects onto an area of 2.21977 in the original feedback plane. A surface covering that footprint must have at least that area. The printed 0.3736 therefore requires a different scale, footprint or calculation. The dots alone have zero area. The original axis transformation, input coordinates, retained triangle indices and area formula would resolve this difference. [Surface analysis](MODEL_CARD.md#population-and-response-discrepancies) · [Independent calculation](comparison/report.py)

### 3. Which population produced the reported sex differences and variability?

The two-stage search is central because different sets of individuals can have very similar CORT curves. Table 1 caps `Kp1` at 6, yet 2,694 of 4,440 female baseline coordinates exceed 6. The archived function and feedback curves support the axis labels. The [ordered coordinates](MODEL_CARD.md#sampling-and-fitted-surfaces) instead suggest multiple sampling runs with different bounds. The documented 50,000 draws refer to the first stage. The original second-stage counts, `kp3` bounds, reuse of samples across drives and acceptance weights remain unknown.

The [independent search](comparison/simulate.py) started with the same 32,768 Sobol points per drive, followed by local sampling and equal weighting of accepted individuals. Baseline median `kp3` was 0.423 in males and 0.758 in females. Median `Kp1` was 1.217 versus 4.832, while `Kp2` was 4.543 versus 2.145. The female group therefore showed greater adrenal sensitivity and weaker feedback at the hypothalamus, with the opposite ordering at the pituitary. The paper discusses this distinction, which is lost if feedback is summarized as one quantity.

Both mean peak times agreed within 0.03 hours. Female amplitude was 2.0120 versus 2.2100 in [Table S1](COMPARISON.md#table-s1). Five fitting grids, two integration steps and rounding allowances were tested. No common set of nonnegative weights on the replayed Figure 10 points recovered the female Figure 4 means and bands together with Table S1. The same difficulty affected the three hormones together in Figure 6 for both sexes. The male CORT-only result remains inconclusive. In the saved Figure 7 graphics, the ACTH arrays duplicate CRH. The original hormone traces, fitted curves, normalization and figure-specific individual IDs are needed.

### 4. Are the challenge magnitudes and reference profiles correct?

The [noon example](../../protocols/rao_2017_hpa_variability/README.md#worked-example-for-one-individual) shows how a four-hour response is obtained by subtracting a matched untreated run. An ACTH increment of 0.5 gave a root mean square error of 0.05593 over 12 response means, compared with 0.23698 for 0.4. The physical unit of the increment remains unspecified.

For acute stress, the development equations give an initial input of 40. This corresponds to a unit pulse multiplied by 40 in supplementary Eq. 15. Across 36 means the error was 0.0327 with a unit pulse and 0.8990 with 0.1. Using the same chronic drive in the control gave the closest agreement. With Figure 12 coordinates, 15,378 of 15,433 noon categories agreed. The [stressed female groups](MODEL_CARD.md#female-populations-under-chronic-stress) also fit Figures S1–S2 more closely than the Figure 10 points.

The baseline male noon stress response was still 1.3702 using Figure 10 points, compared with 1.2730 in the paper. Restricting the points to Table 1 matches gave 1.3563. No common weighting recovered all 12 baseline challenge means within either sex. The original pulse and control code, individual response arrays and integration grid would separate timing and area calculations from population differences.

## Other checks

- **Receptor recycling.** In printed Eq. 13 the fraction 0.49 slows nuclear exit. In the archived implementation all complexes exit at the full rate and only 49% of receptors return. The latter gives the fraction its stated biological role. In 1,000 tested baseline points per sex, 952 male and 809 female rhythms met Table 1 with full exit. Applying the printed loss term gave zero matches in both fixed samples. [Reaction comparison](MODEL_CARD.md#receptor-recycling-and-loss)
- **Light and units.** Four active stages for light and its complement, a squared dark signal and light constant 0.1 are supported by the archived implementation. The supplement leaves the stage indexing ambiguous and prints a linear dark term. The receptor mRNA inhibition constant 26.2 agrees with the [earlier receptor model](https://pmc.ncbi.nlm.nih.gov/articles/PMC4207287/). Experimental CORT was divided by the male fitted mean of 102. Simulated CORT was fitted directly. The amplitude used for selection is the peak above the fitted mean, `A`. Using `2A` excluded every baseline surface point tested.
- **Settling and numerical accuracy.** Two starting states agreed within the scaled tolerance of 10⁻⁶ by hour 6,000 for 37,360 of 37,372 points and by hour 9,600 for the remaining 12. The [reaction files and independent solver](MODEL_CARD.md#population-check-of-the-reaction-model) agreed on the replayed trajectories. The comparison day and the original calibration stopping rule still matter for slowly converging cases.

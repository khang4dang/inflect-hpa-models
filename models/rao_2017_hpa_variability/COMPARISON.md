# Rao and Androulakis (2017) · Paper and replication

[Study protocols](../../protocols/rao_2017_hpa_variability/README.md) · [All comparisons](../../docs/COMPARISONS.md) · [Remaining questions and checks](REMAINING_CHECKS.md)

[Article and supplement](https://doi.org/10.1210/en.2017-00544) · [Model card](MODEL_CARD.md) · [Run the replication](#run-the-replication) · [Numerical results](comparison/results.json)

**Paper** — Main figures 1–13 from [Rao and Androulakis (2017)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5695828/) are displayed directly from PubMed Central. Figures S1–S3 are cropped from the authors’ final supplementary figure PDFs. The original artwork is excluded from the repository’s Apache license. Figures © 2017 Endocrine Society. Table values are transcribed from the paper and supplement.

**Replication** — The [simulation code](comparison/simulate.py) generated six populations from new parameter samples. The [report script](comparison/report.py) produced the plots and numerical summaries. The two columns retain their own axes and legends. Select a panel to enlarge it.

The daily CORT peaks were reproduced within 0.03 h of the reported average for both sexes. Female amplitude was lower by 0.1980. The area decreased with chronic stress in both sexes, although the numerical scale in [Figure 10](#figure-10) remains unresolved.

[Figures 1–2](#figures-1-and-2) · [Figures 3–8](#figure-3) · [Figures 9–13](#figure-9) · [Supplementary figures](#figure-s1) · [Tables 1, 2 and S1](#table-1)

## Figures 1 and 2

| Figure 1 · Hypothesis | Figure 2 · Signaling network |
|---|---|
| ![Original Figure 1](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3791/5695828/cda1a08b081c/en.2017-00544f1.jpg) | ![Original Figure 2](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3791/5695828/766ddc156fa4/en.2017-00544f2.jpg) |

| Paper schematic | Implementation in [Antimony](model.ant) and [SBML](model.xml) |
|---|---|
| 1 · Gonadal steroid effects on hypothalamic and pituitary feedback | The effects are represented by `Kp1` and `Kp2`. Both control inhibition by nuclear receptor complexes. |
| 1 · Adrenal sensitivity | `kp3` multiplies ACTH in the CORT production reaction. Sex is assigned from the resulting rhythm. |
| 2 · Light → hypothalamus → pituitary → adrenal gland | Four stages each of light and darkness regulate CRH clearance. CRH stimulates ACTH production and ACTH stimulates CORT production. |
| 2 · Feedback | CORT binds GR. The complex enters the nucleus, represses CRH, ACTH and GR mRNA production, and releases a fraction of GR for recycling. |

## Figure 3

**Baseline parameter spaces.** In the replication, the three coordinates are shown in two projections. Blue denotes male and red denotes female. The simulated female points are more concentrated near the low end of `Kp1`.

| [Figure 3 · Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC5695828/#F3) | Replication |
|---|---|
| ![Original Figure 3](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3791/5695828/94f85dfee440/en.2017-00544f3.jpg) | ![Simulation for Figure 3](comparison/simulation_fig3.png) |

## Figure 4

**Baseline corticosterone.** A 24-hour cosine was fitted to each individual. Peak timing agrees closely. The female curve has a smaller peak-to-mean excursion in the replication. [Table S1](#table-s1) gives the fitted values.

| [Figure 4 · Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC5695828/#F4) | Replication |
|---|---|
| ![Original Figure 4](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3791/5695828/27abd9a1f3fc/en.2017-00544f4.jpg) | ![Simulation for Figure 4](comparison/simulation_fig4.png) |

## Figure 5

**Mean ACTH across the baseline parameter spaces.** Each point is colored by its daily mean ACTH. In the replication, both projections are shown for each sex. Each simulation color bar indicates the ACTH range in that group.

| [Figure 5 · Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC5695828/#F5) | Replication |
|---|---|
| ![Original Figure 5](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3791/5695828/75408973c929/en.2017-00544f5.jpg) | ![Simulation for Figure 5](comparison/simulation_fig5.png) |

## Figure 6

**Daily hormone rhythms.** CRH and ACTH peak before CORT. The simulated CRH and ACTH distributions are narrower, particularly in females. Selecting on CORT alone leaves differences in upstream activity.

| [Figure 6 · Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC5695828/#F6) | Replication |
|---|---|
| ![Original Figure 6](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3791/5695828/764eb9c1fd00/en.2017-00544f6.jpg) | ![Simulation for Figure 6](comparison/simulation_fig6.png) |

## Figure 7

**Daily hormone exposure.** Each replication bar gives the percentage of individuals in a simulated AUC interval. The archived ACTH panels contain the same arrays as the CRH panels for both sexes. On the right, each hormone was integrated separately using 96 quarter-hour samples. The original ACTH distribution remains unresolved.

| [Figure 7 · Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC5695828/#F7) | Replication |
|---|---|
| ![Original Figure 7](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3791/5695828/2770d2366d45/en.2017-00544f7.jpg) | ![Simulation for Figure 7](comparison/simulation_fig7.png) |

## Figure 8

**Nuclear CORT–GR complexes.** Both groups reach a minimum near midday. The simulated bands were computed from individual DR(N) cosine fits.

| [Figure 8 · Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC5695828/#F8) | Replication |
|---|---|
| ![Original Figure 8](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3791/5695828/028d0257aed7/en.2017-00544f8.jpg) | ![Simulation for Figure 8](comparison/simulation_fig8.png) |

## Figure 9

**ACTH injection.** At each clock hour, 0.5 was added to ACTH in a separate run. The untreated four-hour CORT area at the same clock time was subtracted from the treated area. Female means exceed male means at all six distinct times. The panels compare response means and error bars. The fitted guide curves appear only in the paper.

| [Figure 9 · Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC5695828/#F9) | Replication |
|---|---|
| ![Original Figure 9](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3791/5695828/263ad912ec09/en.2017-00544f9.jpg) | ![Simulation for Figure 9](comparison/simulation_fig9.png) |

## Figure 10

**Adaptation to chronic stress.** Basal CRH production was multiplied by 1, 1.5 or 2. Parameter combinations were reselected at each drive using the same CORT criteria. The result describes how much parameter space supports the target rhythm across populations. It does not track one individual through increasing stress.

| [Figure 10 · Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC5695828/#F10) | Replication |
|---|---|
| ![Original Figure 10](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3791/5695828/f939f21c5fa1/en.2017-00544f10.jpg) | ![Simulation for Figure 10](comparison/simulation_fig10.png) |

| Group | Paper area (a.u.) | Simulated area | Simulated individuals |
|---|---:|---:|---:|
| Male · baseline | 0.3736 | 2.0443 | 1,910 |
| Male · intermediate | 0.1278 | 1.2564 | 1,936 |
| Male · high | 0.1080 | 0.8024 | 1,685 |
| Female · baseline | 0.7702 | 4.0718 | 1,879 |
| Female · intermediate | 0.5108 | 2.9396 | 1,997 |
| Female · high | 0.2216 | 2.4879 | 1,943 |

Delaunay triangles were formed in the `Kp1`–`Kp2` plane. Their three-dimensional areas were summed in unscaled coordinates after discarding triangles with an edge longer than 0.5. The decline persists at cutoffs of 0.25 and 1.0. The original axis scaling and triangle selection are unknown. Both columns represent surface areas. Individual dots have zero mathematical area.

## Figure 11

**Acute stress after chronic adaptation.** A unit stress pulse was applied independently at each time. Within each group, the four-hour response was measured against a matched run at the same chronic drive. The largest mean response occurred at noon.

| [Figure 11 · Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC5695828/#F11) | Replication |
|---|---|
| ![Original Figure 11](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3791/5695828/d0cd27b6f6b0/en.2017-00544f11.jpg) | ![Simulation for Figure 11](comparison/simulation_fig11.png) |

| Noon ΔAUC | Paper, approximately | Simulated |
|---|---:|---:|
| Male · 1× | 1.273 | 1.631 |
| Male · 1.5× | 1.596 | 1.882 |
| Male · 2× | 1.807 | 2.133 |
| Female · 1× | 1.892 | 2.216 |
| Female · 1.5× | 2.585 | 2.937 |
| Female · 2× | 3.132 | 3.341 |

## Figure 12

**Response to a noon pulse.** The paper shows the original categories in grayscale. Simulated four-hour responses were standardized across the three drives within each sex. The 20th, 40th, 60th and 80th percentiles of a standard normal distribution define five classes from purple (lowest) to yellow (highest). The independent cohorts have different coordinates, so individual points cannot be paired.

| [Figure 12 · Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC5695828/#F12) | Replication |
|---|---|
| ![Original Figure 12](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3791/5695828/19058db86174/en.2017-00544f12.jpg) | ![Simulation for Figure 12](comparison/simulation_fig12.png) |

## Figure 13

**Sex differences in the baseline acute response.** The baseline groups from Figure 11 are compared directly. Both simulations peak at noon, with a larger female response. The simulated noon difference is 0.585, compared with approximately 0.619 in the paper.

| [Figure 13 · Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC5695828/#F13) | Replication |
|---|---|
| ![Original Figure 13](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3791/5695828/5a80102eaa46/en.2017-00544f13.jpg) | ![Simulation for Figure 13](comparison/simulation_fig13.png) |

In Figures 9 and 13, the simulated sexes differed at each distinct time by the Kruskal–Wallis test (p < 0.01). In Figure 11, the three-drive test within each sex also gave p < 0.01 at each time. These tests describe the sampled populations. Hour 24 repeats midnight and was excluded from testing. [Results](comparison/results.json) include the unadjusted p-values.

## Figure S1

**Intermediate stress, 1.5× CRH drive.** Mean CORT remained within the target bands after reselection. The simulated female amplitude remained lower than the paper curve.

| Figure S1 · Original supplement | Replication |
|---|---|
| ![Original Figure S1](comparison/original_figS1.png) | ![Simulation for Figure S1](comparison/simulation_figS1.png) |

## Figure S2

**High stress, 2× CRH drive.** Both groups retained the daily rhythm. Fewer combinations of the three sensitivities supported this rhythm as measured by surface area.

| Figure S2 · Original supplement | Replication |
|---|---|
| ![Original Figure S2](comparison/original_figS2.png) | ![Simulation for Figure S2](comparison/simulation_figS2.png) |

## Figure S3

**Stress response and ongoing CRH synthesis.** The upper simulation rows show the responses from Figure 11. The lower rows separate the paper’s secondary axis for CRH synthesis. The rates were computed before the pulse as the population mean of `kp1 × chronic_factor × Kp1 / (Kp1 + DRN)`.

| Figure S3 · Original supplement | Replication |
|---|---|
| ![Original Figure S3](comparison/original_figS3.png) | ![Simulation for Figure S3](comparison/simulation_figS3.png) |

## Table 1

The original criteria are compared with the implemented inclusive intervals. Amplitude is the peak minus the fitted mean. Phase is the clock hour of the peak.

| Criterion | Paper | Replication code |
|---|---:|---:|
| Male mean | 1 ± 0.2 | 0.80–1.20 |
| Male amplitude | 1.01 ± 0.19 | 0.82–1.20 |
| Male phase | 21.3 ± 0.3 | 21.0–21.6 |
| Female mean | 2.40 ± 0.14 | 2.26–2.54 |
| Female amplitude | 2.20 ± 0.42 | 1.78–2.62 |
| Female phase | 20.7 ± 0.9 | 19.8–21.6 |
| Kp1 | 0–6 | 0.1–20 |
| Kp2 | 0–20 | 0.1–6 |
| kp3 | 0–1.5 | 0–1.5 |

The feedback bounds follow the [archived baseline coordinates](MODEL_CARD.md#population-inputs), including female Kp1 values above 6. The same search box was used for all drives. The narrower bounds inferred for stressed male surfaces were not imposed.

## Table 2

These are common inputs. Values in the replication column are read from [model.ant](model.ant). The first eight constants retain the archived precision. Both derived rates are shown at the precision used in the simulation.

| Parameter | Paper | Replication input |
|---|---:|---:|
| k_p1 | 0.3819 µMh-1 | `kp1` = 0.3819258416340674 |
| V_d1 | 0.3492 µMh-1 | `Vd1` = 0.34916011565704164 |
| K_d1 | 4.3875 µM | `Kd1` = 4.3875119800207045 |
| k_p2 | 0.4561 µMh-1 | `kp2` = 0.4561193283381277 |
| V_d2 | 1.0015 µMh-1 | `Vd2` = 1.0014944511645296 |
| K_d2 | 0.8488 µM | `Kd2` = 0.8487514793456011 |
| V_d3 | 0.7245 µMh-1 | `Vd3` = 0.7244995811445261 |
| K_d3 | 0.1807 µM | `Kd3` = 0.1807432851289637 |
| GR(0) | 540.7 nmol L−1 mg protein−1 | `GR` = 540.7 |
| GR_mRNA(0) | 25.8 fmolg−1 | `GRmRNA` = 25.8 |
| k_syn_GRm | 2.9 fmolg−1 h−1 | `ksyn_mrna` = 2.9 |
| r_f | 0.49 | `rf` = 0.49 |
| k_re | 0.57 h-1 | `kre` = 0.57 |
| k_on | 0.00329 L nmol−1 h−1 | `kon` = 0.00329 |
| k_deg,GRm | k_syn_GRm/GR_mRNA(0) | `kdeg_mrna` = 0.112403101 |
| k_deg,GR | 0.0572 h-1 | `kdeg_receptor` = 0.0572 |
| k_syn,GR | GR0.k_deg,GR/ GR_mRNA(0) | `ksyn_receptor` = 1.19876124 |
| k_T | 0.63 h-1 | `kT` = 0.63 |
| k_imp | 0.5 | `ACTH_amount` = 0.5 |
| k_stress.out | 6.79 h-1 | `kstress_out` = 6.79 |
| k_s | 40 | `ks` = 40 |

## Table S1

Baseline mean ± sample standard deviation across individuals. Each accepted parameter set received equal weight.

| Feature | Paper | Replication | Difference in means |
|---|---:|---:|---:|
| Male mean | 1.0236 ± 0.0885 | 1.0321 ± 0.0909 | +0.0085 |
| Male amplitude | 1.0273 ± 0.0978 | 0.9967 ± 0.0997 | -0.0306 |
| Male phase (h) | 21.2775 ± 0.1666 | 21.2951 ± 0.1718 | +0.0176 |
| Female mean | 2.4171 ± 0.0850 | 2.4073 ± 0.0772 | -0.0098 |
| Female amplitude | 2.2100 ± 0.1991 | 2.0120 ± 0.1590 | -0.1980 |
| Female phase (h) | 20.6952 ± 0.5133 | 20.6753 ± 0.4942 | -0.0199 |

## Run the replication

The [population sampler](comparison/simulate.py) and [RK4 integrator](comparison/rk4.c) implement the equations independently of the Antimony and SBML solvers. The [report script](comparison/report.py) produces 14 standalone simulated figures and a JSON file with group sizes, rhythm statistics, response means and standard deviations, surface areas and tests. The paper figures are displayed separately from these outputs.

Run from the repository root on Linux with GCC, OpenMP, NumPy, SciPy and Matplotlib. The reference run used NumPy 2.5.5 and SciPy 1.18.1.

```bash
module=models/rao_2017_hpa_variability/comparison
export OMP_NUM_THREADS=3
python "$module/simulate.py" outputs/rao2017
MPLBACKEND=Agg python "$module/report.py" outputs/rao2017
```

1. The same 32,768 scrambled Sobol points (seed 177) were screened at each drive. Two rounds of local sampling were centered on promising points for each sex. Up to 2,100 candidates per group were carried forward after preliminary screening at hour 480.
2. After 4,800 hours, the largest absolute 24-hour change across the seven hormone and receptor states had to be below 0.001. CORT was fitted at 96 equally spaced times and filtered by Table 1. The final counts depend on the sampling scheme and cap.
3. Each challenge was restarted from the corresponding untreated state. Responses were integrated at 80 steps per hour. Error bars on the right show one sample standard deviation.
4. The six saved groups were rerun with `--accepted`. Parameter triples, state trajectories, fitted features and challenge responses matched the arrays used for these plots exactly.

The original sampling and weighting procedure remains unresolved. The [model card](MODEL_CARD.md#verification) reports a separate check using archived coordinates to isolate numerical agreement between model formats.

# Li2024 · Paper and replication

[Study protocols](../../protocols/li_2024_gcn2_hpa/README.md) · [All comparisons](../../docs/COMPARISONS.md) · [Remaining questions and checks](REMAINING_CHECKS.md)

[Model card](MODEL_CARD.md) · [Antimony](model.ant) · [SBML](model.xml) · [Simulation methods](comparison/NOTES.md)

Li Y, Lu L, Levy JL, Anthony TG, Androulakis IP. Computational modeling of the synergistic role of GCN2 and the HPA axis in regulating the integrated stress response in the central circadian timing system. Physiological Genomics. 2024;56(8):531–543. [DOI](https://doi.org/10.1152/physiolgenomics.00030.2024).

## Evidence from the study records

The March 2023 notes and Chapter 4 of Yannuo Li’s May 2023 dissertation describe a single neuronal population. Core and shell neurons share the same equations, with local coupling by distance. The uncoupled, self-coupled and mutually coupled experiments differ in which transmitter signals reach each neuron. The reviewed records do not provide the final 500 neuronal positions, cell-specific parameter samples or starting states.

| Question | Study records | Interpretation for replication |
|---|---|---|
| How much GCN2 was present? | Dissertation Table A4 gives 20 nM. The [published supplement](https://doi.org/10.6084/m9.figshare.25805098.v1) gives 10 nM in Table S1, row 2. | The nominal published pool is 10 nM. A change to 20 nM doubles it. |
| What constitutes a knockout? | The March 10 note assigns 10% of nominal to both knockout labels. Dissertation Figure 25 distinguishes half the nominal amount from zero. | With the published pool, the half and full knockouts correspond to 5 and 0 nM. |
| When was the pool changed? | The March 27 pilot changed the GCN2 pool on day 9 after initial settling. Dissertation Figure 26 tracks how the period changes as oscillations damp in darkness. | The pilot explains why successive peak intervals were followed. Its onset time remains specific to that experiment. |
| Which clock constants changed? | Table A4 gives 0.30 for PER–CRY formation. Final Table S1, row 23 gives 0.33. Both tables give 2.16 nM³ for Bmal1 activation and an exponent of 3. | The model uses 0.33 before cell variation. The units support adding 2.16 directly to the cube of nuclear PER–CRY in the [published-equation variant](variants/full500/literal_supplement_combined/model.ant). |
| How was stress scaled? | Dissertation Eq. 7 multiplies CRH production by stress and kp1. Supplementary Eq. 16 adds ks. | With Table S1 values the coefficient multiplying stress is 0.6 × 0.38 = 0.228. A conversion for the coefficient varied in the main article is unspecified. |
| When was light advanced? | Dissertation Figure 27 describes 20 days on a 12 h light and 12 h dark cycle followed by a six-hour advance on day 21 for the actograms. The waveform panels place the shift at 1,200 h. | The two time references are recorded separately. The 48 h example checks the switching behavior. |


### Full intervention check

[Both 500-cell formulations](comparison/full.py) were evaluated for 48 hours with the same synthetic neuronal population. The [published equation](variants/full500/literal_supplement_combined/model.ant) uses the unpowered constant. The [default hypothesis](model.ant) raises it to the third power. Regeneration from Antimony reproduced the paired SBML in each case.

The exported reaction expressions and stoichiometry were evaluated against a separate implementation of the equations with tighter integration tolerances. Eight scheduled events changed light, pools, stress, degradation or coupling. All 2,518 event assignments per formulation were included. Each trajectory was sampled every 15 minutes with eight additional pre-event measurements. The [numerical report](comparison/full.json) records the differences divided by one plus the absolute reference value.

| Denominator term | States | State comparisons | Maximum scaled difference |
|---|---:|---:|---:|
| k4b | 5,507 | 1,106,907 | 8.80 × 10⁻⁹ |
| k4b³ | 5,507 | 1,106,907 | 8.65 × 10⁻⁹ |

The 48 h protocol tests the exported interventions. The paper comparisons use the longer experiments described in the [simulation notes](comparison/NOTES.md).

### Graphical abstract

![Original graphical abstract](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f93e/11687962/c9cda9f555e1/pg-00030-2024r01.jpg)


The paper panels use original artwork. The simulation panels show results from the replication code. Original artwork retains its source licensing.

## Figure 1

| Paper | Replication |
|---|---|
| ![Original Figure 1](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f93e/11687962/ecbb6239b9a3/physiolgenomics.00030.2024_f001.jpg) | Essential amino acid deficiency is coupled to the SCN through glucocorticoid signaling and the GCN2 pathway. The original panel describes the mechanism. |

## Figure 2

Ten fixed neurons are displayed from each 500-cell run. All four coupling panels under both equations violate the envelope test comparing visible source extrema with the range of all 500 simulated cells. The identities of the published ten cells are unknown.

| Paper | Replication |
|---|---|
| ![Original Figure 2](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f93e/11687962/835efa8d1516/physiolgenomics.00030.2024_f002.jpg) | ![Replication Figure 2](comparison/simulation_fig2.png) |

## Figure 3

At total GCN2 of 10, 5 and 0, published amplitudes are 1.52, 0.89 and 0.14. Simulated ranges are 0.675, 0.222 and 0.146 for the printed equation and 0.951, 0.449 and 0.144 for the powered alternative. Only the powered alternative knockout passed the waveform test.

| Paper | Replication |
|---|---|
| ![Original Figure 3](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f93e/11687962/e4d490517ef4/physiolgenomics.00030.2024_f003.jpg) | ![Replication Figure 3](comparison/simulation_fig3.png) |

## Figure 4

All 12 constant-darkness trajectories damped below a final 48 h range of 0.000001. The first 200 h after intervention and available peak intervals are shown. The persistent late periods in the paper were absent.

| Paper | Replication |
|---|---|
| ![Original Figure 4](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f93e/11687962/14f8888ae9a6/physiolgenomics.00030.2024_f004.jpg) | ![Replication Figure 4](comparison/simulation_fig4.png) |

## Figure 5

Under the powered alternative, 336 pulses covered seven feedback strengths, two stimuli and 24 phases. All four comparisons failed. The printed equation had no measurable baseline phase in darkness. The plot uses feedback 0.1 and absolute area over the periodic 24 h cycle.

| Paper | Replication |
|---|---|
| ![Original Figure 5](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f93e/11687962/7a5eb9780e56/physiolgenomics.00030.2024_f005.jpg) | ![Replication Figure 5](comparison/simulation_fig5.png) |

## Figure 6

The waveform comparison uses the 1,200 h shift in C and D. Only 19/79 wild-type and 17/79 knockout readings were resolved. The day-21 actograms in A and B use a different time origin and are omitted here.

| Paper | Replication |
|---|---|
| ![Original Figure 6](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f93e/11687962/dbb503879f1b/physiolgenomics.00030.2024_f006.jpg) | ![Replication Figure 6](comparison/simulation_fig6.png) |

## Figure 7

Both nominal cases and 108 perturbations yielded recovery times. Baseline was 7 days with the printed equation and 10 days with the powered alternative. Both the relative change shown here and Equation 23 elasticity failed the comparison.

| Paper | Replication |
|---|---|
| ![Original Figure 7](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f93e/11687962/5f28eb94e17a/physiolgenomics.00030.2024_f007.jpg) | ![Replication Figure 7](comparison/simulation_fig7.png) |

## Figure 8

All 308 grid conditions were run. For either equation, 0/41 readable active-phase values and 25/40 inactive-phase values met the 10% color-span tolerance. Panels use individual scales to display the simulated ranges.

| Paper | Replication |
|---|---|
| ![Original Figure 8](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f93e/11687962/09dc0174b767/physiolgenomics.00030.2024_f008.jpg) | ![Replication Figure 8](comparison/simulation_fig8.png) |

## Figure 9

Each equation was evaluated on 300 draws. Zero in either cohort passed the five-peak ZT12 ± 2 h screen. The scatterplots show all draws before screening. The original sampling bounds and retained individuals remain unresolved.

| Paper | Replication |
|---|---|
| ![Original Figure 9](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f93e/11687962/fa16658d9316/physiolgenomics.00030.2024_f009.jpg) | ![Replication Figure 9](comparison/simulation_fig9.png) |

## Supplementary Table S1

Initial parameter values in the [500-neuron model](model.ant) and its [published-equation variant](variants/full500/literal_supplement_combined/model.ant) were compared against the [64 published entries](https://doi.org/10.6084/m9.figshare.25805098.v1). The model column gives the initial value or the minimum–maximum across 500 neurons, before interventions. Values are shown on the numerical scales of the source table.

| Rows | Parameters | Paper | Model |
|---|---|---|---|
| 1–3 | kGCN2 / GCN2T / kd,GCN2 | 3 / 10 / 4 | 3 / 10 / 4 |
| 4–6 | keIF2α / eIF2αT / kd,eIF2α | 0.25 / 15 / 10 | 0.25 / 15 / 10 |
| 7–9 | kATF4 / kd,ATF4 / K | 3 / 3 / 1.3 | 3 / 3 / 1.3 |
| 10–12 | d / kvs1 / kdv1 | 0.5 / 1 / 4 | 0.5 / 1 / 4 |
| 13–14 | kfb / lis | 0 / 0.0325 | 0.05 / 0.0325 |
| 15–17 | v1bm / k1bm / k1im | 9 / 1 / 0.56 | 8.595–9.133945 / 0.955–1.014883 / 0.5348–0.5683344 |
| 18–20 | vc1 / cm / pm | 1 / 2 / 3 | 1 / 2 / 3 |
| 21–22 | k1dm / vl | 0.18 / 1 | 0.1719–0.1826789 / 1 |
| 23–24 | k2bm / qm | 0.33 / 2 | 0.31515–0.3349113 / 2 |
| 25–27 | k2dm / k2tm / k3tm | 0.1 / 0.36 / 0.02 | 0.0955–0.1014883 / 0.3438–0.3653578 / 0.0191–0.02029766 |
| 28–30 | k3dm / v4bm / k4bm | 0.18 / 1 / 2.16 | 0.1719–0.1826789 / 0.955–1.014883 / 2.0628–2.192147 |
| 31–32 | rm / k4dm | 3 / 1.1 | 3 / 1.0505–1.116371 |
| 33–35 | k5bm / k5dm / k5tm | 0.24 / 0.09 / 0.45 | 0.2292–0.2435437 / 0.08595–0.09133945 / 0.42975–0.4566973 |
| 36–37 | k6tm / k6dm | 0.06 / 0.18 | 0.0573–0.06089297 / 0.1719–0.1826789 |
| 38–40 | k6pm / k7pm / k7dm | 0.09 / 0.003 / 0.13 | 0.08595–0.09133945 / 0.002865–0.003044648 / 0.12415–0.1319348 |
| 41–43 | ks / kp1 / Kp1 | 0.6 / 0.38 / 6.54 | 0.6 / 0.38 / 6.54 |
| 44–46 | Vd1 / Kd1 / vcoe | 0.35 / 4.39 / 3 | 0.35 / 4.39 / 3 |
| 47–50 | kp2 / Kp2 / Vd2 / Kd2 | 0.46 / 1.63 / 1 / 0.85 | 0.46 / 1.63 / 1 / 0.85 |
| 51–53 | kp3 / Vd3 / Kd3 | 0.73 / 0.72 / 0.18 | 0.73 / 0.72 / 0.18 |
| 54–55 | R0 / Rm(0) | 540.7 / 25.8 | 540.7 / 25.8 |
| 56–58 | ksyn,Rm / IC50,Rm / ksyn,R | 2.9 / 26.2 / 1.2 | 2.9 / 26.2 / 1.2 |
| 59–61 | rf / kre / kon | 0.49 / 0.57 / 0.003 | 0.49 / 0.57 / 0.003 |
| 62–64 | kdeg,R / kdeg,Rm / kT | 0.06 / 0.11 / 0.63 | 0.06 / 0.11 / 0.63 |

Across 24 Antimony and SBML pairs, 43,216 initial parameter values were checked. The maximum absolute difference between formats was 1.8e-15. Twenty clock parameters have cell-specific multipliers in the interval 0.955–1.015. The only other departure from the nominal inputs is row 13. All examples begin with `kfb = 0.05`, enabling the CORT feedback that is absent at the published nominal value of zero.

# Li2022 · Paper and replication

[Study protocols](../../protocols/li_2022_scn_hpa/README.md) · [All comparisons](../../docs/COMPARISONS.md) · [Remaining questions and checks](REMAINING_CHECKS.md)

[Model card](MODEL_CARD.md) · [Antimony](model.ant) · [SBML](model.xml) · [Simulation methods](comparison/NOTES.md)

Li Y, Androulakis IP. Light-induced synchronization of the SCN coupled oscillators and implications for entraining the HPA axis. Frontiers in Endocrinology. 2022;13:960351. [DOI](https://doi.org/10.3389/fendo.2022.960351).

## Evidence from the study records

The September 2021 prototype already used cytoplasmic PER–CRY protein to drive VIP production. In the core feedback term, the VIP signal was halved only in the numerator. Both choices were retained in the [published MATLAB equations](https://github.com/IPAndroulakis/SCN_HPA_photoperiod/blob/be22e68b9d5dd1272824f4ad1733937a013e483a/Probablity_dependent_model_properties.m#L556-L580).

The prototype used ten core positions, an initial vector of eight values and a zero distance threshold. Under its strict distance test, no neighbors qualify and the average has a zero denominator. Its parameter multipliers span 0.975–1. The later 200-core and 600-shell network is supported by the dissertation and the released code. The later multiplier range of 0.955–1.015 was retained for replication.

The manuscript draft defines phase relative to midnight at the 50th peak, period from the mean interpeak interval and synchrony over 50 days. The MATLAB phase calculation uses the last detected peak. These definitions can select different peaks in a free-running simulation. The study records reviewed did not establish a numerical convergence threshold or resolve the weak-coupling coefficient in Figure 7.

### Full fixed-network trajectory

The [49-hour trajectory check](comparison/full.py) evaluated the kinetic laws and stoichiometry of all 16,014 SBML reactions. The [MathML evaluator](../../scripts/fixed_network.py) groups reactions with matching arithmetic and applies the weighted coupling rules as a sparse matrix. The [independent NumPy model](../../reference/li2022/reference.py) was integrated on the same 12-hour light and darkness intervals. This isolates the continuous dynamics from simulator event handling.

[All 6,407 states at 197 time points](comparison/full.json) agreed within 1.71 × 10⁻¹³ in absolute terms. The largest difference divided by 1 + absolute reference value was 8.26 × 10⁻¹⁵. The six derivative fixtures and the 71-state RoadRunner comparison also passed. Figure 10 changes the graph during simulation and is a separate experiment.


The paper panels use original artwork. The simulation panels show results from the replication code. Original artwork retains its source licensing.

## Figure 1

| Paper | Replication |
|---|---|
| ![Original Figure 1](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3ad6/9648564/eda218726b4b/fendo-13-960351-g001.jpg) | The shell AVP population mean couples the core–shell oscillator network to CRH clearance. |

## Figure 2

Actual simulated network geometries are shown for two 200-core, 600-shell examples. Blue marks the core and red the shell. A sample of 160 core-to-shell links is displayed per graph.

| Paper | Replication |
|---|---|
| ![Original Figure 2](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3ad6/9648564/d5850608c82f/fendo-13-960351-g002.jpg) | ![Replication Figure 2](comparison/simulation_fig2.png) |

## Figure 3

The fixed-geometry source protocol with distance threshold 2.24 recovered 34 of 36 means. Shell synchrony differed for core sizes 5 and 10. The earlier varying-geometry study passed 30 of 36.

| Paper | Replication |
|---|---|
| ![Original Figure 3](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3ad6/9648564/c500a1643217/fendo-13-960351-g003.jpg) | ![Replication Figure 3](comparison/simulation_fig3.png) |

## Figure 4

Distance thresholds were divided by three as in the source plotting code. All seven distance markers passed. Preserving the final state across ten serial trials per probability recovered all 11 probability means.

| Paper | Replication |
|---|---|
| ![Original Figure 4](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3ad6/9648564/a13fefa91911/fendo-13-960351-g004.jpg) | ![Replication Figure 4](comparison/simulation_fig4.png) |

## Figure 5

All 360 calculated integer bin counts matched the six histograms. Each panel contains 180 shell neurons.

| Paper | Replication |
|---|---|
| ![Original Figure 5](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3ad6/9648564/6e4e7e3a2d0a/fendo-13-960351-g005.jpg) | ![Replication Figure 5](comparison/simulation_fig5.png) |

## Figure 6

All six mean waveforms, 36 supplementary Table 2 entries and 12 histogram series passed under the reconstructed observation rules. The original adaptive peak calculation reuses earlier denominators and duplicates an intra-core series. Ten curves are distinct. Histograms are shown by bin number.

| Paper | Replication |
|---|---|
| ![Original Figure 6](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3ad6/9648564/10ee77fce806/fendo-13-960351-g006.jpg) | ![Replication Figure 6](comparison/simulation_fig6.png) |

## Figure 7

Literal coupling labels passed 16 of 35 points in darkness and 7 of 35 under 12-hour light. In a separate test on eight networks, fitting one weak coefficient of 0.0025 at AVP coupling 4 recovered all six remaining mean targets, with only two individual evaluation curves passing.

| Paper | Replication |
|---|---|
| ![Original Figure 7](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3ad6/9648564/8340ffbbf117/fendo-13-960351-g007.jpg) | ![Replication Figure 7](comparison/simulation_fig7.png) |

## Figure 8

All four core VIP and shell AVP mean profiles passed without phase alignment. Normalized RMS errors were 0.0071–0.0116. Individual cell traces are omitted.

| Paper | Replication |
|---|---|
| ![Original Figure 8](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3ad6/9648564/7b360e7743a5/fendo-13-960351-g008.jpg) | ![Replication Figure 8](comparison/simulation_fig8.png) |

## Figure 9

With the SCN signals read as Per/Cry mRNA, the probability network matched 40 of 40 metrics and 15 of 15 waveforms. The corresponding literal transmitter calculation with mean peak phase passed 20 of 40 metrics. CORT was unchanged.

| Paper | Replication |
|---|---|
| ![Original Figure 9](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3ad6/9648564/9ce1752df9d8/fendo-13-960351-g009.jpg) | ![Replication Figure 9](comparison/simulation_fig9.png) |

## Figure 10

The plots show medians and interquartile ranges over 50 realizations per condition. Of 45 median comparisons, 44 were within 0.08. At 16 h of daylight the extended run to hour 9,600 passed four mean contrasts and five of six adjacent-window checks.

| Paper | Replication |
|---|---|
| ![Original Figure 10](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3ad6/9648564/897ef725e257/fendo-13-960351-g010.jpg) | ![Replication Figure 10](comparison/simulation_fig10.png) |

## Supplementary Table 1

The [published values](https://www.frontiersin.org/journals/endocrinology/articles/10.3389/fendo.2022.960351/full#supplementary-material) and [model inputs](model.ant) are listed in the same order. The clock constants include scales of 1.02 for the core and 1.036 for the shell, before each neuron’s Sobol multipliers.

| Rows | Parameters | Paper | Model |
|---|---|---|---|
| 1–3 | v1bm, k1bm, k1im | 9.18, 1.02, 0.57 | 9.18, 1.02, 0.5712 |
| 4–6 | vc1, cm, pm | 5, 8, 8 | 5, 8, 8 |
| 7–9 | k1dm, vl, Kl | 0.12, 0.25, 50 | 0.1224, 0.25, 50 |
| 10–12 | k2bm, qm, k2dm | 0.31, 2, 0.05 | 0.306, 2, 0.051 |
| 13–15 | k2tm, k3tm, k3dm | 0.24, 0.02, 0.12 | 0.2448, 0.0204, 0.1224 |
| 16–19 | v4bm, k4bm, rm, k4dm | 3.67, 2.2, 3, 0.77 | 3.672, 2.2032, 3, 0.765 |
| 20–22 | k5bm, k5dm, k5tm | 0.24, 0.06, 0.46 | 0.2448, 0.0612, 0.459 |
| 23–25 | k6tm, k6dm, k6pm | 0.06, 0.12, 0.09 | 0.0612, 0.1224, 0.0918 |
| 26–27 | k7pm, k7dm | 0.003, 0.01 | 0.00306, 0.00918 |
| 28–29 | kvs1, kdv1 | 1.5, 1.5 | 1.5, 1.5 |
| 30–32 | v1be, k1be, k1ie | 10.26, 1.14, 0.64 | 9.324, 1.036, 0.58016 |
| 33–35 | vc2, ce, pe | 10, 6, 9 | 5, 6, 8 |
| 36–39 | k1de, k2be, qe, k2de | 0.14, 0.34, 2, 0.06 | 0.12432, 0.3108, 2, 0.0518 |
| 40–42 | k2te, k3te, k3de | 0.27, 0.02, 0.13 | 0.24864, 0.02072, 0.12432 |
| 43–46 | v4be, k4be, re, k4de | 4.1, 2.46, 3, 0.85 | 3.7296, 2.23776, 3, 0.777 |
| 47–49 | k5be, k5de, k5te | 0.27, 0.07, 0.51 | 0.24864, 0.06216, 0.4662 |
| 50–52 | k6te, k6de, k6pe | 0.07, 0.14, 0.1 | 0.06216, 0.12432, 0.09324 |
| 53–54 | k7pe, k7de | 0.003, 0.01 | 0.003108, 0.009324 |
| 55–56 | kvs2, kdv2 | 1, 1 | 1.5, 1.5 |
| 57–58 | kp1, kc | 0.38, 0.007 | 0.38192584, 0.0066666667 |
| 59–62 | Kp1, Vd1, Kd1, vcoe | 6.54, 0.35, 4.39, 8 | 6.5367191, 0.34916012, 4.387512, 8 |
| 63–66 | kp2, Kp2, Vd2, Kd2 | 0.46, 1.63, 1, 0.85 | 0.45611933, 1.6279458, 1.0014945, 0.84875148 |
| 67–69 | kp3, Vd3, Kd3 | 0.73, 0.72, 0.18 | 0.72812286, 0.72449958, 0.18074329 |
| 70–73 | ksyn_GRm, ksyn_GR, rf, kre | 2.9, 1.2, 0.49, 0.57 | 2.9, 1.1987612, 0.49, 0.57 |
| 74–77 | kon, kdeg_GR, kdeg_GRm, kT | 0.03, 0.06, 0.11, 0.63 | 0.00329, 0.0572, 0.1124031, 0.63 |
| 78–79 | dcore, dshell | 0.5, 0.5 | 0.5, 0.5 |
| 80–82 | Dmax, Sdistance, Kdistance | 2.8, 4.6, 3.4 | Outside the fixed network |
| 83–85 | PPmax, nprobability, Pmin | 16, 4, 0.01 | Outside the fixed network |

The shell constants in rows 30–56 follow the [MATLAB implementation](https://github.com/IPAndroulakis/SCN_HPA_photoperiod/blob/be22e68b9d5dd1272824f4ad1733937a013e483a/Probablity_dependent_model_properties.m#L509-L637). In row 74 the receptor binding rate is 0.00329 compared with 0.03 in print. Rows 80–85 govern seasonal changes to the network. The exported network holds the core-to-shell connection probability at 0.3.

## Supplementary Table 2

Each triplet gives the values for no coupling, coupling within each region, then coupling both within and between regions. The comparison uses the 800-neuron network simulations in constant darkness. The default light cycle in the exported model is 12 h light and 12 h dark.

| Measure | Paper | Simulation | Within tolerance |
|---|---|---|---|
| VIP ensemble average amplitude (a.u.) | 0.2452 / 1.632 / 1.632 | 0.24502 / 1.6316 / 1.6316 | 3/3 |
| Synchronization level in the core | 0.0051 / 0.4947 / 0.4947 | 0.0050936 / 0.49392 / 0.49392 | 3/3 |
| VIP ensemble average period (h) | 24.21 / 24.05 / 24.05 | 24.213 / 24.051 / 24.051 | 3/3 |
| The standard deviation of period in the core (h) | 0.2347 / 0.0442 / 0.0442 | 0.23467 / 0.044112 / 0.044112 | 3/3 |
| VIP ensemble average phase | 12.52 / 3.69 / 3.69 | 12.521 / 3.6872 / 3.6872 | 3/3 |
| The standard deviation of phase in the core | 7.28 / 1.19 / 1.19 | 7.2679 / 1.1677 / 1.1677 | 3/3 |
| AVP ensemble average amplitude (a.u.) | 0.1887 / 1.1528 / 1.7365 | 0.1887 / 1.1529 / 1.7366 | 3/3 |
| Synchronization level in the shell | 0.0038 / 0.2458 / 0.5954 | 0.0038437 / 0.24503 / 0.59281 | 3/3 |
| AVP ensemble average period (h) | 23.84 / 23.69 / 23.82 | 23.838 / 23.686 / 23.821 | 3/3 |
| The standard deviation of period in the shell (h) | 0.2276 / 0.1808 / 0.361 | 0.22762 / 0.18077 / 0.36075 | 3/3 |
| AVP ensemble average phase | 12.09 / 3.58 / 4.44 | 11.856 / 3.5546 / 4.3785 | 3/3 |
| The standard deviation of phase in the shell | 6.92 / 1.37 / 1.11 | 6.9187 / 1.3766 / 1.1696 | 3/3 |

Treating every phase as hours, as labeled, gives **27 of 36** values within tolerance. The [phase calculation](https://github.com/IPAndroulakis/SCN_HPA_photoperiod/blob/be22e68b9d5dd1272824f4ad1733937a013e483a/Probablity_dependent_model_properties.m#L196-L224) uses 2π times the last peak time modulo 24 h divided by the mean cell period. Interpreting the two coupled columns as radians and the uncoupled column as hours gives **35 of 36**. At 1,200–2,400 h the uncoupled AVP amplitude was 0.11523 versus 0.1887.

The values above use the later interval of 2,400–3,600 h for the uncoupled network. That interval was selected using the two amplitudes and two synchronization levels. All eight uncoupled period and phase measures passed when checked afterward, bringing the total to **36 of 36**. The observation interval was inferred because the original uncoupled workspace was unavailable.

Tolerances were 25% for amplitude, 0.08 for synchronization, 0.25 h for mean period, 0.10 h for period standard deviation, 1.5 h for mean phase and 0.5 h for phase standard deviation. Phase tolerances were converted by multiplying by 2π/24 for the coupled columns.

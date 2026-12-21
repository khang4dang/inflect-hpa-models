# Li 2023 peripheral oscillator simulations

[report.py](report.py) regenerates the panels and refits the regressions from eight compact JSON files with Python, NumPy, Matplotlib and Pillow. The runs use an independent implementation of the authors’ [SCN–HPA photoperiod precursor](https://github.com/IPAndroulakis/SCN_HPA_photoperiod). The 175 simulated schedules combine five initial and final light durations with seven time-zone shifts. Blank heatmap cells indicate unresolved recovery.

| Figure | Comparison |
|---|---|
| 1 | SCN core and shell activity regulates the HPA axis through AVP. Glucocorticoid signaling couples the HPA output to peripheral oscillators. This panel describes the connections. |
| 2 | For 1,000 uncoupled cells, simulated period was 24.697 ± 0.236 h, matching 24.70 ± 0.24 h after rounding. Last-peak phase modulo 24 h gave 3.304 ± 1.818 rad against 3.10 ± 1.76. Observation time and phase definition remain open. |
| 3 | Across 210 light conditions, strict entrainment was confirmed at 120/133 visible SCN points, 39/56 HPA points and 15/29 peripheral points. Gray background points show the tested grid. |
| 4 | Nine CORT waveforms peak 0.90–1.15 h early. None of the nine phase comparisons met the 0.25 h tolerance and one amplitude met the 5% tolerance. Annual forcing and normalization remain unresolved for panel b. |
| 5 | Final peak distributions are shown for four seasons with 1,000 cells each. For nine photoperiods, seven ensemble amplitudes were within 5% and phase errors were 1.24–2.40 h. |
| 6 | The 60-day ensemble traces show four transitions. Extending the seasonal runs to 90 days gave 8.68 and 27.68 days for shortening and lengthening light, against 18 and 27 days. Six-hour advance and delay recovered in 20.44 and 30.86 days, reversing the reported ordering. |
| 7 | Fifty simulated ±6 h schedules yield 100 phase and recovery values. Three recoveries remain unresolved and 31 of the 97 scored values agree with the published maps. |
| 8 | Separate regressions use 75 advances and 75 delays for phase, 75 advances and 62 delays for confirmed recovery. The simulations match 11 of 12 published slope directions and all 12 significance decisions at *p* < 0.05. For recovery after an advance, each additional hour of destination daylight gave a slope of +0.12 days in the simulations and −0.13 days in the paper. Neither estimate was statistically significant. Recovery increased by 2.30 days per hour advanced and 3.92 days per hour delayed after adjusting for the two light durations. |
| S1 | The paper switches coupling on at hour 400 and off at 1600. The simulation starts at restoration and follows sustained coupling. Restoring glucocorticoid coupling increased synchrony to 0.989 by day 60. The uncoupled control remained near 0.001. |
| S2 | For the 129 conditions with locked core Per/Cry rhythms, the SCN was continued from the saved 100th cycle through two additional light cycles. The plots show the cycle 102 peak-to-trough range of each ensemble mean divided by its own maximum across the grid. |
| S3 | For 8 and 16 h of light, final-day cell distributions and two-hour sliding synchrony were computed from all 1,000 cells. The bands span the 5th to 95th percentiles. |
| S4 | Rolling 48 h peripheral synchrony was calculated for the four Figure 6 transitions. The advance recovers faster in the precursor, reversing the published order. The protein trajectories were unavailable. |
| S5 | Schedule schematic. The simulation encodes advance as negative and delay as positive. This reverses the caption’s sign convention while keeping direction labels. |
| S6 | Ten maps summarize phase and recovery after 3 h and 9 h advances and delays and all 25 crossings of 12 h. Phase displacement for a 12 h crossing is reported as the magnitude of the workbook’s negative shift, using 12 h plus the destination minus origin stationary peak time. |
| S7 | The 175 schedules are included. Each point requires a confirmed recovery. The 12 h crossings are plotted separately and excluded from the Figure 8 directional regressions. |

## Neurotransmitter amplitudes in Figure S2

The entrainment test on cycles 81–100 required core period error and change between half-windows of at most 0.02 h and an unwrapped peak-phase span of at most 0.5 h. Each continuation reused all eight SCN states in each of 200 core and 600 shell cells. The precursor has no downstream feedback to the SCN, so only those 6,400 states were integrated. Light and dark each lasted half a cycle. DOP853 was restarted at each light switch with relative and absolute tolerances of 10⁻⁹ and 10⁻¹¹. Sampling used 120 equal intervals per half-cycle.

[amplitudes.json](amplitudes.json) contains period, light intensity, core VIP and shell AVP ranges for cycle 101, then the two ranges for cycle 102. [report.py](report.py) applies the normalization and plots these simulated results. The choice of window and normalization is specific to this comparison.

VIP reached its largest range at a 25 h cycle and intensity 0.22. AVP peaked at 23.5 h and intensity 0.12. Between cycles 101 and 102, the range changed by more than 10% in 1 VIP and 35 AVP cases. This dependence on the observation cycle is stronger in the shell. Repeating five evenly spaced grid entries with twice the sampling density and 100-fold tighter tolerances changed the final ranges by at most 0.0059%.

## How the travel simulations were scored

Each origin and destination uses a 200-core, 600-shell SCN and 1,000 peripheral oscillators, with coupling strength 1.8. States are carried through the light shift. The new network uses destination photoperiod connectivity. Each row of [schedules.json](schedules.json) holds origin light hours, destination light hours, light delay, absolute phase displacement and recovery days. The 12 h row is an undirected crossing. The stationary phase displacement is scored independently of the transition trajectory.

Over the 90-day run, every remaining peak from the first recovered peak must fall within one hour of the independent target, with at least three peaks retained. Final phase drift over 240 hours must be at most 0.25 h in the transition and the target. A null indicates unresolved recovery. The 25 new runs include a [48 h DOP853 and RK45 comparison](twelve_hours.json) under the final periodic forcing.

Download [Supplementary Table 2](https://doi.org/10.25384/sage.23826558) into this directory. Run the following commands with NumPy and SciPy installed. The refit uses the published observations. The paired errors compare them with the precursor simulations.

```sh
python read_table2.py sj-xlsx-2-*.xlsx > schedules.csv
python audit_jetlag.py schedules.csv
python paired.py schedules.csv
```

# Li 2023 peripheral oscillator simulations

[report.py](report.py) regenerates the panels and refits the regressions from seven compact JSON files with Python, NumPy, Matplotlib and Pillow. The runs use an independent implementation of the authors’ [SCN–HPA photoperiod precursor](https://github.com/IPAndroulakis/SCN_HPA_photoperiod). The 175 simulated schedules combine five initial and final light durations with seven time-zone shifts. Blank heatmap cells indicate unresolved recovery.

| Figure | Comparison |
|---|---|
| 1 | SCN core and shell activity regulates the HPA axis through AVP. Glucocorticoid signaling couples the HPA output to peripheral oscillators. This panel describes the connections. |
| 2 | For 1,000 uncoupled cells, simulated period was 24.697 ± 0.236 h, matching 24.70 ± 0.24 h after rounding. Last-peak phase modulo 24 h gave 3.304 ± 1.818 rad against 3.10 ± 1.76. Observation time and phase definition remain open. |
| 3 | Across 210 light conditions, strict entrainment was confirmed at 120/133 visible SCN points, 39/56 HPA points and 15/29 peripheral points. Gray background points show the tested grid. |
| 4 | Nine CORT waveforms peak 0.90–1.15 h early. None of the nine phase comparisons met the 0.25 h tolerance and one amplitude met the 5% tolerance. Annual forcing and normalization remain unresolved for panel b. |
| 5 | Final peak distributions are shown for four seasons with 1,000 cells each. For nine photoperiods, seven ensemble amplitudes were within 5% and phase errors were 1.24–2.40 h. |
| 6 | The 60-day ensemble traces show four transitions. Extending the seasonal runs to 90 days gave 8.68 and 27.68 days for shortening and lengthening light, against 18 and 27 days. Six-hour advance and delay recovered in 20.44 and 30.86 days, reversing the reported ordering. |
| 7 | Fifty simulated ±6 h schedules yield 100 phase and recovery values. Three recoveries remain unresolved and 31 of the 97 scored values agree with the published maps. |
| 8 | Separate regressions use 75 advances and 75 delays for phase, 75 advances and 62 delays for confirmed recovery. All 12 slope directions and significance classifications agree. Recovery increased by 2.30 days per hour advanced and 3.92 days per hour delayed after adjusting for the two light durations. |
| S1 | The paper switches coupling on at hour 400 and off at 1600. The simulation starts at restoration and follows sustained coupling. Restoring glucocorticoid coupling increased synchrony to 0.989 by day 60. The uncoupled control remained near 0.001. |
| S2 | VIP and AVP ensemble amplitudes were omitted from the saved 210-condition grid. The entrainment masks in Figure 3 cannot recover these amplitudes. |
| S3 | For 8 and 16 h of light, final-day cell distributions and two-hour sliding synchrony were computed from all 1,000 cells. The bands span the 5th to 95th percentiles. |
| S4 | Rolling 48 h peripheral synchrony was calculated for the four Figure 6 transitions. The advance recovers faster in the precursor, reversing the published order. The protein trajectories were unavailable. |
| S5 | Schedule schematic. The simulation encodes advance as negative and delay as positive. This reverses the caption’s sign convention while keeping direction labels. |
| S6 | Ten maps summarize phase and recovery after 3 h and 9 h advances and delays and all 25 crossings of 12 h. Phase displacement for a 12 h crossing is reported as the magnitude of the workbook’s negative shift, using 12 h plus the destination minus origin stationary peak time. |
| S7 | The 175 schedules are included. Each point requires a confirmed recovery. The 12 h crossings are plotted separately and excluded from the Figure 8 directional regressions. |

## How the travel simulations were scored

Each origin and destination uses a 200-core, 600-shell SCN and 1,000 peripheral oscillators, with coupling strength 1.8. States are carried through the light shift. The new network uses destination photoperiod connectivity. Each row of [schedules.json](schedules.json) holds origin light hours, destination light hours, light delay, absolute phase displacement and recovery days. The 12 h row is an undirected crossing. The stationary phase displacement is scored independently of the transition trajectory.

Over the 90-day run, every remaining peak from the first recovered peak must fall within one hour of the independent target, with at least three peaks retained. Final phase drift over 240 hours must be at most 0.25 h in the transition and the target. A null indicates unresolved recovery. The 25 new runs include a [48 h DOP853 and RK45 comparison](twelve_hours.json) under the final periodic forcing.

Download [Supplementary Table 2](https://doi.org/10.25384/sage.23826558) into this directory. Run the following commands with NumPy and SciPy installed. The refit uses the published observations. The paired errors compare them with the precursor simulations.

```sh
python read_table2.py sj-xlsx-2-*.xlsx > schedules.csv
python audit_jetlag.py schedules.csv
python paired.py schedules.csv
```

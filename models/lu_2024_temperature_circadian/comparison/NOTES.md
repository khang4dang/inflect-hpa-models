# Lu 2024 temperature and peripheral clock simulations

[report.py](report.py) uses Python, NumPy, SciPy, Matplotlib and Pillow to regenerate the figures from compact simulation results and refit the four Table 2 regressions. The independent implementation used the released parameter sets for 1,000-cell studies and 72 virtual individuals with 500 cells each. The [synthetic cohort](synthetic.json) contains the three model predictors, mean synchrony for the nominal, 6/7, 5/7 and 3/7 schedules, and a separate 100-day nominal mean. All 16 regression coefficients and their significance classifications meet the comparison criteria.

| Figure | Comparison |
|---|---|
| 1 | Temperature acts through TS1 and TS2, activated HSF1 and heat-shock protein feedback to regulate the peripheral clock. This panel represents the network. |
| 2 | All six simulated waveforms and three phase markers met their comparison criteria. PER/CRY peaks 16.8 h after warming. Per/Cry and Bmal1 mRNA peak 2.1 and 11.2 h after cooling. The Per/Cry mRNA peak still differs from the experimental target by 3.11 h. |
| 3 | Synchrony builds faster than it dissipates under all 36 paired definitions. The released analysis uses 72 h windows, while the text gives 720 h. The threshold behind the reported 30 and 45 days remains open. Phase and period bars show one standard deviation. |
| 4 | Seven inputs include disabled HSF1 signaling and constant temperature. For these two conditions normalized waveform errors in B are 0.00183 and 0.00188. Only 29/49 readings could be scored, just below 60% coverage. Across Figures 3 and 4, four of eight waveform groups and four of nine dispersion series met their criteria. |
| 5 | Four alternating schedules were simulated after 50 nominal days. Gray shows log-scaled counts of cell peaks in half-hour bins. Red marks ensemble peaks. Figures 5 and 6 together yielded 258 agreements among 262 identifiable markers, with insufficient coverage for individual fixed-day series. |
| 6 | The 1 °C and 5 °C temperature ranges were compared on reversed days of each weekly schedule. Red indicates 5 °C and blue 1 °C. Overlapping published markers limit fixed-day comparisons. |
| 7 | The 72 virtual individuals were simulated under three weekly schedules. Identifiable centers agreed within 0.03. The 3/7 and 5/7 schedules met coverage with 68 and 63 centers, while 6/7 had 40 of the 44 required. |
| A1 | The plotted temperature inputs use 12 h warm and cool intervals. Two weeks are shown from hour 2,400. Rotation follows absolute simulation time, so a switch can fall within a cycle. |
| S1 | Five mean temperatures from 32 to 40 °C were tested. The active HSF1 comparison passed with 30/35 readable values. Only 9/35 mRNA values were readable. |
| S2 | All 105 period and temperature combinations were simulated. The visible phase coordinates agreed at 90/105 locations. The model produced 15 additional points. Direct MATLAB replay confirmed the additional point at 3 °C and 23.4 h. |
| S3 | All 72 virtual individuals are displayed with 100-day means. A separate test using the first 47 selected rows matched 131/131 readable colors but only 4/16 Table 2 coefficients. The original S3 cohort and nominal averaging window remain unresolved. |

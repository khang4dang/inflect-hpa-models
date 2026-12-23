# H4A simulation outputs

The independent H4A fit used the baseline in Figures 6 and 7 and the Figure 7 IV profiles at 01 and 15 h. IV profiles at 09 and 22 h were withheld. The fitted light and receptor coefficients and normalized input of 0.961549 are in [simulated.json](simulated.json). Chronic runs extended to hour 4,800. A 24 h peak-to-trough range and the signed peak shift relative to untreated cortisol were measured. Negative shifts indicate advances.

[report.py](report.py) integrates the isolated unit-dose model for Figure 2 and regenerates the other plots from saved simulation results. Run with Python, NumPy, SciPy, Matplotlib and Pillow. The JSON contains rounded simulation outputs. Rows of daily and strength arrays represent percent amplitude change, peak shift in hours and percent area change. Columns are dose hours 0–23. Cortisol traces were sampled every 30 minutes. Single oral doses were integrated separately with DOP853 starting at the settled untreated state. The code regenerates plots from the exported results. Parameter fitting and population of the simulation archive are separate steps.

| Figure | Comparison |
|---|---|
| 1 | Four-stage light and dark delays, competitive receptor binding, full nuclear turnover and partial recycling were used in H4A. |
| 2 | Fast and slow peaks at 2.68 and 8.33 h compare with 2.75 and 8.4 h reported. |
| 3 | Daily IV doses from 60 to 228 h. Only the treated and untreated cortisol curves are shown. |
| 4 | All six amplitude and phase curves passed the digitized comparison. Raw RMS errors ranged from 0.56 to 1.64 pixels across 20–23 readable points per curve. |
| 5 | RMS distances of 7.28 and 8.87 pixels for IV and slow oral exceeded the comparison criterion. Some markers overlapped. |
| 6 | Neither H4A window matched the single-dose curve as labeled. See the [recovered IV analysis](../COMPARISON.md#figure-6) for the separate midnight check and hour assignments. RMS errors were 146.73 pixels after aligning to the dose and 115.06 pixels over the first calendar day. |
| 7 | Hourly IV responses and selected cortisol profiles are shown. Two treated profiles contributed to fitting. |
| 8 | IV amplitude and timing checks passed across 11 strength levels. RMS error was 2.06 pixels. |
| 9 | The fitted CRH pulse was 0.505403 model units. Four-hour cortisol responses were evaluated at 12 challenge hours. The untreated and IV15 profiles passed the image comparison. One IV01 marker was unresolved. |
| S1 | Withdrawal after 276 h and daily 08 h dosing are shown separately. Only parts of the original traces could be isolated. |
| S2 | A single dose was evaluated over the next 24 hours for each route and compared with chronic dosing. |
| S3 | Selected simulated profiles correspond to 01, 09, 15 and 22 h. They provide a common clock comparison across routes. |
| S4, S6, S7 | Of 1,584 source points, 477 were readable. Seven of 66 curves passed the primary comparison. |
| S5 | Amplitude RMSE was 1.05 percentage points for fast oral and 3.07 for slow oral. Timing was within one hour for 20 of 20 and 15 of 16 readable labels. |
| S8–S10 | Of 11 area–amplitude relationships per route, 7 IV, 5 fast oral and 4 slow oral curves passed. Marker identity by clock hour remains uncertain. |

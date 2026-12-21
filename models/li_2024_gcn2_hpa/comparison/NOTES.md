# Li 2024 network and stress simulations

[report.py](report.py) regenerates the panels from five compact JSON files using Python, NumPy, Matplotlib and Pillow. Each run used 500 neurons with a reconstructed population and shared HPA axis. The printed Equation 12 uses k4b in the denominator. The alternative hypothesis raises k4b to the exponent r. The earlier SCN–HPA MATLAB code uses the unpowered constant. Both were tested because the original neuron draws, initialization and equation choice remain unresolved.

| Figure | Comparison |
|---|---|
| 1 | Essential amino acid deficiency is coupled to the SCN through glucocorticoid signaling and the GCN2 pathway. The original panel describes the mechanism. |
| 2 | Ten fixed neurons are displayed from each 500-cell run. All four coupling panels under both equations violate the envelope test comparing visible source extrema with the range of all 500 simulated cells. The identities of the published ten cells are unknown. |
| 3 | At total GCN2 of 10, 5 and 0, published amplitudes are 1.52, 0.89 and 0.14. Simulated ranges are 0.675, 0.222 and 0.146 for the printed equation and 0.951, 0.449 and 0.144 for the powered alternative. Only the powered alternative knockout passed the waveform test. |
| 4 | All 12 constant-darkness trajectories damped below a final 48 h range of 0.000001. The first 200 h after intervention and available peak intervals are shown. The persistent late periods in the paper were absent. |
| 5 | Under the powered alternative, 336 pulses covered seven feedback strengths, two stimuli and 24 phases. All four comparisons failed. The printed equation had no measurable baseline phase in darkness. The plot uses feedback 0.1 and absolute area over the periodic 24 h cycle. |
| 6 | The waveform comparison uses the 1,200 h shift in C and D. Only 19/79 wild-type and 17/79 knockout readings were resolved. The day-21 actograms in A and B use a different time origin and are omitted here. |
| 7 | Both nominal cases and 108 perturbations yielded recovery times. Baseline was 7 days with the printed equation and 10 days with the powered alternative. Both the relative change shown here and Equation 23 elasticity failed the comparison. |
| 8 | All 308 grid conditions were run. For either equation, 0/41 readable active-phase values and 25/40 inactive-phase values met the 10% color-span tolerance. Panels use individual scales to display the simulated ranges. |
| 9 | Each equation was evaluated on 300 draws. Zero in either cohort passed the five-peak ZT12 ± 2 h screen. The scatterplots show all draws before screening. The original sampling bounds and retained individuals remain unresolved. |

# Li 2021 simulation panels

Two sets of calculations are distinguished. The original MATLAB procedures were run against all 2,404 parameter triples in [Light-SCN-HPA](https://github.com/IPAndroulakis/Light-SCN-HPA). Separately, event-aware integrations were used to check the state dynamics and sensitivity to observation times. Exact agreement with a stored output and agreement with a visible trace were tested separately.

Run [report.py](report.py) with Python, Matplotlib, NumPy and Pillow. The plots are generated from compact outputs of the earlier simulations. In the three joint files, rows contain light sensitivity, VIP coupling, AVP coupling, recovery index in days, alternating period offset, core phase-delay index and transient displacement in hours. The recovery files contain the five selected component responses. The actogram files store consecutive active intervals as start and end indices on a quarter-hour grid.

| Figure | Comparison |
|---|---|
| 1 | The SCN core communicates with the shell through VIP. AVP couples the shell to the hormonal response. |
| 2 | Independent DOP853 trajectories are shown. Five of seven sampled curves met the criterion. Shell Per/Cry and Bmal1 mRNA missed it. The bottom panel scales each output to its maximum. |
| 3 | The independent phase-response calculation placed 19 of 25 points within 0.1 h of the graph. RMS error was 0.087 h. |
| 4 | Independent actograms use the code threshold of 90% maximum plus 10% mean in each 48 h window. The peptide interpretation passed 4 of 12 component-stage checks. Replacing both peptide observations with Per/Cry transcripts passed 12 of 12 after the discrepancy was identified. The original plotted columns remain unresolved. |
| 5 | All 54 sampled boundaries from the independent run were within 0.15 h. Across 5,060 conditions, the original adaptive solver output matched 10 of 10 count differences, dense observations 9 of 10 and the independent implementation 8 of 10. |
| 6 | The original MATLAB replay reproduced all three sampled envelope and nominal series. All 2,404 released cases are plotted. Only 318 met a pointwise 20% criterion as applied to these traces. |
| 7 | Independent VIP, AVP and CORT activity onsets are shown around the day-200 advance. The second panel shows onset shifts from the pre-advance mean. The initial reading matched 13 of 27 points. Horizontal tick alignment was subsequently questioned, leaving exact marker identities unresolved. |
| 8 | The original code selected 1,908 cases. Five means and ten range endpoints met their image criteria. The source’s missing-crossing indexing changes one core recovery value relative to per-person indexing. Both values fall below the inclusion threshold. |
| 9 | The original replay recovered all 2,404 stored recovery values and core phase-delay indices. Only 421 independent recovery estimates agreed within 0.1 day. Negative source indices are retained as computational outputs and have no interpretation as elapsed recovery durations. |
| 10 | The original 8-day inversion calculation reproduced the stored transient displacements. The plot retains the original displacement convention, including values approaching 24 h. |
| 11 | Independent actograms are shown for groups A and B. The original code uses an inclusive 0.1 h cutoff for group B. The respective groups contain 1,732 and 672 cases. |
| 12 | All 9,616 outcomes from the original coupled analyses agreed with the released table within 1e-9 before rounding. The display filters and strict 0.05 h cutoff retained 1,673 group A and 648 group B cases. The panels show the three pairwise projections. |

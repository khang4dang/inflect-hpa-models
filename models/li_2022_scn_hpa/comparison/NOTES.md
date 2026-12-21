# Li 2022 network studies

[report.py](report.py) regenerates the plots from five compact JSON files of calculated quantities using Python, NumPy, Matplotlib and Pillow. The panels combine earlier network integrations and separate replays of the authors’ [MATLAB procedures](https://github.com/IPAndroulakis/SCN_HPA_photoperiod). The fixed reference export represents one network. The population-size, coupling and switching studies used separate topologies and schedules.

| Figure | Comparison |
|---|---|
| 1 | The shell AVP population mean couples the core–shell oscillator network to CRH clearance. |
| 2 | Actual simulated network geometries are shown for two 200-core, 600-shell examples. Blue marks the core and red the shell. A sample of 160 core-to-shell links is displayed per graph. |
| 3 | The fixed-geometry source protocol with distance threshold 2.24 recovered 34 of 36 means. Shell synchrony differed for core sizes 5 and 10. The earlier varying-geometry study passed 30 of 36. |
| 4 | Distance thresholds were divided by three as in the source plotting code. All seven distance markers passed. Preserving the final state across ten serial trials per probability recovered all 11 probability means. |
| 5 | All 360 calculated integer bin counts matched the six histograms. Each panel contains 180 shell neurons. |
| 6 | All six mean waveforms, 36 supplementary Table 2 entries and 12 histogram series passed under the reconstructed observation rules. The original adaptive peak calculation reuses earlier denominators and duplicates an intra-core series. Ten curves are distinct. Histograms are shown by bin number. |
| 7 | Literal coupling labels passed 16 of 35 points in darkness and 7 of 35 under 12-hour light. In a separate test on eight networks, fitting one weak coefficient of 0.0025 at AVP coupling 4 recovered all six remaining mean targets, with only two individual evaluation curves passing. |
| 8 | All four core VIP and shell AVP mean profiles passed without phase alignment. Normalized RMS errors were 0.0071–0.0116. Individual cell traces are omitted. |
| 9 | With the SCN signals read as Per/Cry mRNA, the probability network matched 40 of 40 metrics and 15 of 15 waveforms. The corresponding literal transmitter calculation with mean peak phase passed 20 of 40 metrics. CORT was unchanged. |
| 10 | The plots show medians and interquartile ranges over 50 realizations per condition. Of 45 median comparisons, 44 were within 0.08. At 16 h of daylight the extended run to hour 9,600 passed four mean contrasts and five of six adjacent-window checks. |

# Rao 2019 archive replay

The independent simulations used the parameter triples in [RR_Allostasis_HPA](https://github.com/AndroulakisGrp/RR_Allostasis_HPA). The baseline replay followed the archived equations. All 11,605 rows were retained when calculating baseline and challenge statistics, including 2,109 outside one or more calibration intervals. The original population search remains unresolved.

Run [report.py](report.py) with Python, NumPy, Pillow and Matplotlib to regenerate the simulation panels from the saved [numerical results](simulated.json). The plotting script reads compact outputs from the prior runs. Parameter surfaces are projected onto Kp1 and Kp2. For display, 350 evenly spaced row indices were selected per group. Unqualified predictions are omitted from the corresponding color maps. Aggregate checks use the full available populations.

| Figure | Comparison |
|---|---|
| 1 | Chronic stress increases basal CRH drive. The two feedback sensitivities and adrenal sensitivity vary across parameter sets. |
| 2 | The simulated CORT band midpoint had a 3.35-pixel RMS error. Of six acute inputs, multiplicative stress of 1 gave the lowest mean-response RMSE, 0.0663, but missed the comparison criterion. The simulation shows this case. Mean noon four-hour responses were 1.995, 2.723 and 3.243. Noon classes use five bins based on pooled sample standard deviation. |
| 3 | The plotted boundaries use full intrinsic CORT range. Archived nominal rows 8, 6 and 3 (Table S4 rows 8, 5 and 2) are shown above. Nominal row 6, intermediate row 5 and high row 5 are shown below. Only 2 of 12 partial comparisons across full and half range passed. The row assignments and normalization are conditional. The conceptual recovery sketches are omitted. |
| 4 | Temporary inversion is modeled as 96 hours of complementary light input. For a permanent 10 h delay, recovery is the first successive pair of peak times agreeing to within three minutes in clock phase. None of 24 surface comparisons passed across alternative protocols, metrics and cohorts. |
| 5 | The conceptual architecture synthesizes the preceding results. It has no independent numerical output. |
| S1 | The first nominal sample is shown over 48 hours after matching the CORT trough. No independent time offset was applied to CRH or ACTH. None of the nine candidate profiles met all period and waveform criteria. |
| S2 | The magnitude of the leading nontrivial relaxation exponent was estimated for 2,847 of 3,588 nominal rows. Fitted regression coefficients differ from Table S2. |
| S3 | The late intrinsic CORT peak-to-trough range is shown for the unforced oscillator. The numerical and periodicity checks passed for 3,092 of 3,588 nominal rows. |

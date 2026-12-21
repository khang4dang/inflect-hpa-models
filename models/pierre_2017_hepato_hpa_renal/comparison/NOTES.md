# Pierre 2017 simulation outputs

The seasonal plots use the printed cytoplasmic BMAL1 loss term, unconverted numerical concentrations and a 32-state reconstruction. Winter, spring, summer and autumn combine photoperiods of 8, 12, 16 and 10 hours with adrenal exponents of 1.5, 1, 0.75 and 1.2. Population plots use a separate conditional screen. Following knockout, 530 cases were retained and 302 kept the same cluster assignment across all seasons. The paper reports 828 and 741, respectively. The four stable clusters contain 86, 70, 82 and 64 cases.

Run [report.py](report.py) with NumPy, Matplotlib and Pillow to regenerate the plots. The six JSON files contain rounded outputs from the independent runs. Seasonal trajectories, cluster profiles and ACTH means were sampled every 0.4 h. Sensitivity results follow the parameter numbers in Table S3. The plots preserve discrepancies with the source.

| Figure | Comparison |
|---|---|
| 1 | The 32-state network links central hormonal feedback, peripheral metabolism, inflammatory signaling and the molecular clock. |
| 2 | All eight autumn peak phases missed the 0.75 h criterion. Switching to nuclear BMAL1 degradation also missed all eight. |
| 3 | The four fluxes are plotted against peripheral cortisol and time. All four autumn time series missed the sparse image criterion under both BMAL1 loss laws. |
| 4 | All 1,208 daily flux integrations converged. None of five panels matched the paper. The replication uses the printed ACTH-dependent flux, cortisol-to-cortisone area ratio and minimum-to-maximum whiskers. |
| 5 | Enzyme amplitudes are peak minus trough for each season. Colors distinguish the four stable clusters in the 302-case population. |
| 6 | The ratios compare individual cortisol maxima and minima after HSD1 knockout with their matched controls. |
| 7 | Spring means use paired untreated and knockout cortisol trajectories. The eight mean curves missed the image criterion. |
| 8 | Spring HSD1 activation is shown as mean ± sample SD. All four mean curves missed the image criterion. |
| S1 | The four light inputs are centered on noon and applied as daily steps. |
| S2 | The spring activation flux is plotted against cortisone, with HSD1 and cortisone trajectories split at noon. |
| S3 | The spring inactivation flux is plotted against peripheral cortisol, with HSD2 and cortisol trajectories split at noon. |
| S4 | Spring k8a, k10a and k12d values are grouped by stable cluster. |
| S5 | Each box summarizes the knockout-to-control peak cortisol ratio within a season and cluster. |
| S6 | The same cases are compared by trough cortisol ratio. |
| S7 | Spring ACTH means were computed from the 302 matched control and knockout histories. The individual maximum ratios were checked against the saved fold changes. |
| S8 | Amplitude sensitivity is shown for eligible perturbation pairs. Of 64 parameter–season combinations, 56 passed the pair checks. Missing bars indicate unresolved pairs. |
| S9 | Phase sensitivity uses the same pair selection. None of the eight local sensitivity panels across S8 and S9 met the graphical criterion. |
| S10 | The global screen retained 44,332 of 65,536 samples, compared with 20,606 reported. The plotted amplitude indices use the retained sample. |
| S11 | Phase indices use circular distances on the same retained sample. Differences in membership affect both global comparisons. |
| S12 | Spring time scales were calculated from local Jacobian spectra. The plotted curves are sorted at each time. A correspondence between eigenmodes and individual species was unavailable. |

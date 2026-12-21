# Earlier Scherholz screening results

These figures document the **earlier independent parameter screen**. The newly located experimental-design files were not used in this screen. No female parameter sets met the screening criteria. All panels with a sex label describe the small male groups only.

The same 8,192 scrambled Sobol samples (seed 7201) were transformed for each of four combinations of feedback bounds and chronic drive. In P20, upper bounds of 6, 20 and 1.5 for Kp1, Kp2 and kp3 gave nine nominal and six chronically stressed male cases. In P72, exchanging the two feedback bounds yielded six nominal and zero stressed male cases. Only P20 is plotted.

Of 882 treatments across both designs, 39 required extension to 2,880 h. Of these, 21 settled and 18 remained non-daily. Group statistics requiring unresolved members are left blank. Dose extrema are taken over available complete groups. Bars and bands show sample SD across individuals. Phase differences are wrapped before arithmetic averaging.

Run [report.py](report.py) with Python, NumPy, Matplotlib and Pillow to regenerate the plots from [simulated.json](simulated.json). The saved outputs include cohort summaries from the prior integrations and individual responses at selected times. The clock series are ordered from 00 to 20 h at four-hour intervals. Baseline traces are spaced by 0.4 h.

| Figure | Earlier screen |
|---|---|
| 1 | The HPA axis, synthetic drug delivery and receptor competition are represented by model reactions. |
| 2 | Nine nominal male rhythms were averaged. The mean CORT curve missed the raw image criterion with 4.78 pixels RMS error. |
| 3 | Independent unit-input integrations peaked at 2.68 h for fast oral and 8.33 h for slow oral dosing. The paper reports 2.8 and 8.4 h. |
| 4 | The final two days after daily IV dosing at 04 h were compared with the untreated male rhythm. Only endogenous CORT is plotted. |
| 5 | The three routes were evaluated over six clock times. One fast and one slow oral time lacked a complete group. |
| 6 | The 04 and 16 h responses are indexed by simulated male individual. The sex comparison remains unavailable in this screen. |
| 7 | Daily IV extrema were calculated for 0.1, 1 and 10 times the nominal dose. All six clock times were available. |
| 8 | The nominal male nuclear receptor complex mean differed from the reference by 105.63 pixels RMS. |
| 9 | The six chronic male profiles were evaluated at the same dose times and routes. One time was incomplete for each oral route. |
| 10 | All six clock times contributed to the male IV extrema at each strength under chronic drive. |
| S1 | The nine qualifying nominal male triples are shown in projection with adrenal sensitivity encoded by color. |
| S2 | Individual nominal male responses to the slow formulation at 08 and 20 h are shown where daily settling was verified. |
| S3 | Nominal slow-release extrema use five complete clocks at 1× and all six at 0.1× and 10×. |
| S4 | Six male triples met the CORT conditions under increased CRH drive. |
| S5 | Individual chronic male responses are shown for the 04 and 16 h IV protocols. |
| S6 | Individual chronic male responses are shown for slow-release dosing at 08 and 20 h. |
| S7 | Chronic slow-release extrema use five complete clocks at 1× and all six at 0.1× and 10×. |

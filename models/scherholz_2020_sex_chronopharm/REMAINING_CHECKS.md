# Scherholz 2020 · Remaining questions and checks

[All ten papers](../../docs/REMAINING_CHECKS.md) · [Model card](MODEL_CARD.md) · [Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/scherholz_2020_sex_chronopharm/README.md)

**At the study’s reference dose, the largest average reduction in corticosterone amplitude was smaller in simulated females for all three routes.** This supports the direction of the sex difference reported by [Scherholz and colleagues](https://doi.org/10.1080/07420528.2019.1660357) for the selected rat populations. The proposed explanation involving receptor feedback and the response to high doses under chronic stress require separate checks.

## Why the same drug exposure can produce different responses

In this rat model, the hypothalamus releases corticotropin-releasing hormone (CRH), which signals the pituitary to release adrenocorticotropic hormone (ACTH). ACTH tells the adrenal glands to produce corticosterone. When corticosterone binds to glucocorticoid receptors, the resulting complexes enter the cell nucleus and reduce further production of CRH and ACTH. This closes the feedback loop.

A synthetic glucocorticoid can activate the same feedback, suppressing the animal's own hormone production. The drug can enter the circulation directly through a bolus injection, be absorbed rapidly from the gut or reach the circulation after a delay. Each route places the strongest drug effect at a different point in the daily rhythm.

The reference dose, called the nominal dose, is set to one in the model. The other two doses are one tenth and ten times this value. For each route, the model assigns the same drug delivery and elimination rates to both sexes. Individuals differ in three regulatory parameters. Two set the strength of feedback at the hypothalamus and pituitary. The third sets adrenal sensitivity to ACTH. Each combination of these values is called a parameter triple. The sex comparison asks whether differences in these regulatory settings alone can change the response to the same exposure.

## Questions that matter most

### 1. How closely did the sex differences and dosing times agree?

The [Figure 5 replay](COMPARISON.md#repeated-dosing-in-the-recovered-population) used the recovered 50 male and 50 female parameter sets. After 100 untreated days, 100 daily doses were simulated separately for each route and dosing hour. The peak-to-trough range of endogenous corticosterone was compared with each individual's untreated range. Percentage changes were averaged within each sex. For example, if the difference between the daily high and low falls from 2 to 1.5, the amplitude has fallen by 25%. This measures the size of the daily swing. A separate measurement is needed to determine whether the daily peak occurred earlier or later.

| Route | Largest mean reduction in males | Largest mean reduction in females |
|---|---:|---:|
| Intravenous (IV) | 27.75% at 04:00 | 7.14% at 04:00 |
| Fast oral | 23.92% at 00:00 | 12.91% at 04:00 |
| Slow oral | 32.01% at 20:00 | 11.51% at 20:00 |

These [maxima across six dosing hours](../../protocols/scherholz_2020_sex_chronopharm/individual.json) describe group means. The same ordering need not hold for every individual or hour. For example, slow oral dosing at noon reduced the male mean amplitude by 3.73% and increased the female mean by 1.68%.

The 100 individuals were each simulated at six dosing hours for three routes, giving 1,800 trajectories in each format. Antimony and SBML gave identical summaries. Both amplitude and peak-time changes agreed with the original plotting values within 0.01 percentage points and 0.01 hours at 28 of 36 settings. Timing was less consistent at the remaining settings. For females receiving slow oral drug at 20:00, the paper showed a 0.99-hour advance and the replay a 1.25-hour delay. At midnight, the peak shift differed by 3.606 hours.

In the [replay](../../protocols/scherholz_2020_sex_chronopharm/individual.py), hormone concentrations were sampled every six minutes. The time of the highest sampled value was compared with the untreated peak using the shortest difference around the clock. A change from 23:00 to 01:00 counts as a two-hour delay. When two peaks have similar heights, choosing a different peak can move the measured time by hours even if the amplitude changes very little. The original peak detector and individual peak indices are needed to test whether peak selection or midnight wrapping explains these disagreements.

### 2. Does chronic stress change the effect of a high dose?

[Figure 10](COMPARISON.md#figure-10) reports suppression at every IV dosing hour in chronically stressed males at ten times the nominal dose, with induction observed in females. Here, induction means an increase in the daily range of the animal's own corticosterone.

The [earlier screen](comparison/NOTES.md) searched independently for parameter sets that reproduced the untreated rhythms. With upper bounds of 6, 20 and 1.5 on the two feedback parameters and adrenal sensitivity, 8,192 candidate combinations yielded nine baseline and six stressed males. At the tenfold IV dose, the six qualifying stressed males showed mean reductions of 15.30–34.57% across the six hours. No female sets qualified in that screen. The male result is consistent with the paper. The predicted female response remains untested in that comparison.

High stress was modeled by doubling basal CRH synthesis. The recovered high-stress response panels in [Figures S5 and S6](COMPARISON.md#figure-s5) share all 50 female parameter triples with S4, but only 32 of 50 male triples. The male S4 plot reused the positions of individuals selected from the baseline list. A separate draw was used for the response panels. The next comparison should identify the selection used for each of Figures 7, 9 and 10 and repeat all three strengths with those groups.

### 3. Could the exclusion of irregular rhythms affect the comparison?

The [21,600 saved treatment checks](COMPARISON.md#population-selection-and-treatment-schedule) covered three strengths, six dosing times, three routes and four groups. For each treatment, at least 20 peaks were required. Over the retained sequence of peaks, the average absolute difference between the observed peak interval and 24 hours had to stay within 0.1 hour.

A single failed schedule excluded that individual across routes. An individual could therefore be left out of the IV results because of an irregular response to oral dosing. Of 100 candidates per group, 97 males were retained under each condition, compared with 54 baseline and 50 stressed females. Results therefore describe a more heavily selected female group. Repeating the peak test with the original detector would show which exclusions can be reproduced.

Separately, 39 of 882 treatments in the earlier screen initially failed to repeat daily. Extending the simulations to 2,880 hours resolved 21. Group summaries requiring any of the 18 remaining cases were left blank. These counts come from different populations.

## Other checks

### What does `R` in Equation 7 represent?

**The archived model identifies `R` as `GRbound`, the hormone-bound receptor in the cytoplasm.** In [Section 3.1 and Equations 6 and 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC7054177/#FD6), free receptor (`GR`) first binds corticosterone or the synthetic drug. The resulting complex (`GRbound`) can then enter the nucleus, where it is tracked as `GRboundN`. The symbol `R` is undefined in the printed nuclear equation.

Equation 6 subtracts `kT × GRbound` from the cytoplasmic complex. That same amount must appear in Equation 7 for the transfer to conserve receptor. The archived IV, fast oral and slow oral functions all subtract `kT × FR_h` from the cytoplasmic complex and add it to the nuclear complex. In those functions `FR_h` is the variable corresponding to `GRbound`. All three [study protocols](../../protocols/scherholz_2020_sex_chronopharm/README.md) already use that transfer.

The [equation check](../../protocols/scherholz_2020_sex_chronopharm/receptor.py) kept Equation 6 fixed and substituted each candidate into the inflow of Equation 7. At initialization the free receptor pool is 540.7, while corticosterone, drug and both complexes are zero. Using free receptor would immediately add 0.63 × 540.7 = 340.641 nuclear complex units per hour. Nothing would leave the cytoplasmic complex pool to supply that influx. In the untreated example this produces excessive feedback and almost eliminates corticosterone during the first day.

| Candidate in Equation 7 | Initial nuclear influx per hour | Nuclear complex at 1 hour | Nuclear complex at 24 hours |
|---|---:|---:|---:|
| `GRbound` | 0 | 0.000234 | 8.275 |
| `GR` | 340.641 | 266.974 | 29,925.071 |

These [initialization checks](../../protocols/scherholz_2020_sex_chronopharm/receptor.json) use the archived nuclear exit rate. They illustrate the behavior of the equations before treatment. The values describe the first day from the starting conditions, before the daily rhythm has settled.

### Where does the 49% recycling fraction belong?

A separate difference concerns the loss term in Equation 7. The printed equation multiplies nuclear loss by the recycling fraction, giving an effective loss rate of 0.49 × 0.57 = 0.2793 per hour. The archived functions remove nuclear complexes at 0.57 per hour. Of the receptors leaving the nucleus, 49% return to the free cytoplasmic pool and 51% are lost. This gives the archived nuclear equation

`d(GRboundN)/dt = 0.63 × GRbound − 0.57 × GRboundN`.

Both exit rules were tested with each interpretation of `R`. Free receptor still generated nuclear complexes without prior binding under either rule. The B3 and B4 examples preserve the printed loss term with three and four transit stages, respectively. The population simulations use the full exit rate from the archived code.

### Does receptor feedback explain the sex difference?

[Figure 8](COMPARISON.md#figure-8) reports higher nuclear complex levels in untreated females despite higher corticosterone. Weaker suppression by a given nuclear signal could help explain the smaller treatment effect in females. Identifying the transported species resolves the equation, while the size of this difference requires a population comparison. The earlier male nuclear-complex curve differed from the published image by a root mean square distance of 105.63 pixels. The next check is to compare settled nuclear complex profiles in the selected male and female groups using the archived exit and recycling terms.

### Did the three routes deliver comparable exposure?

The [archived slow-release equations](COMPARISON.md#supplementary-table-1) use five stages to represent delayed absorption and multiply delivery to the circulation by 1.005. The area under each drug concentration curve over 24 hours measures total exposure. Both oral routes agreed with IV within 0.6% on this measure. Sampled oral peaks occurred at 2.7 and 8.3 hours, each 0.1 hour earlier than reported. The original time indices would help resolve this difference.

The light response also differs between implementations. The archived model uses 25 times the square of the fourth delayed darkness signal to accelerate the loss of the light effect. The printed examples use a linear term with a coefficient of 24. Both the untreated and treated rhythms should be checked using the same light equations to isolate the effect of drug exposure.

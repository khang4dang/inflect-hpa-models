# Foteinou 2009 · Remaining questions and checks for the indirect response model

[Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC3045970/) · [Model card](MODEL_CARD.md) · [Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/foteinou_2009_indirect/README.md)

**The model reproduces the distinction between an attenuated response and a sustained response in the repeated-input examples. The claim that halving the loss of the intracellular signal can itself sustain inflammation remains unsupported in this reconstruction.** In Figure 10 the published signal is still rising near the end of the day. In the repeated calculation it has almost disappeared.

## Why the signal can outlast the stimulus

The external stimulus, lipopolysaccharide (LPS), binds to Toll-like receptor 4. The receptor complex initiates an intracellular signal, called DR* in the paper, which can stimulate its own production. A second feedback loop involves the anti-inflammatory transcriptional response, which inhibits signal formation. As these processes develop at different rates, the same input can have different effects depending on the receptor and feedback states at that time.

This distinction matters for interpreting two claims in the paper. Persistent stimulation can maintain inflammation because LPS itself remains present. Alternatively, the paper proposes that internal signaling can maintain inflammation even after LPS has disappeared. The [Figure 9](COMPARISON.md#figure-9) and [Figure 10](COMPARISON.md#figure-10) checks separate these mechanisms.

## Questions that matter most

### 1. Does the stated change in signal loss explain Figure 10?

The paper describes reducing `k4`, the coefficient for loss of DR*, by about half. The stated half-value of 0.165 per hour was tested using the group replay's other coefficients and initial state. The pro-inflammatory response reached 9.79 at 2.45 h but was down to 1.23 at 24 h. DR* was down to 0.0132. Eight readings of the published DR* curve after hour 22 averaged 25.04.

There is an additional check on the proposed mechanism. Once the receptor complex has become negligible, the self-activation term can contribute at most 3 signal units per hour. At a DR* level of 25, a loss coefficient of 0.165 removes about 4.13 units per hour. A continued increase at that level would therefore require a remaining source of signal or a different loss or feedback term. This argument applies after the receptor input fades. Earlier in the response, the receptor complex also contributes to signal production.

The discrepancy persisted with both reaction formats and with two independently integrated sets of the same balances. Changing the graph sampling from hourly to every three minutes did not recover the sustained rise. The later group driver reproduces the reference experiment only. The original Figure 10 settings for signal loss, feedback and the initial states are needed to distinguish a parameter difference from an equation difference.

### 2. Does the clearance experiment in Figure 9 use the published coefficient?

The LPS equation is independent of all receptor and transcription variables. For positive LPS at equilibrium, the published expression gives `LPS = 1 − k_lps_2 / k_lps_1`. Halving 6.79 while retaining 4.5 therefore fixes the persistent value at 0.24556. The exact analytical trajectory and both numerical implementations agree.

The last eight hours of the published LPS curve give a mean of 0.33918 across 32 readable positions. Both results support the presence of a sustained stimulus. The size of that residual stimulus differs enough to affect free receptor and pro-inflammatory response as well. Adjusting the energy display, initiating the receptor at another value or changing the anti-inflammatory feedback cannot repair the independent LPS balance. The original two LPS coefficients and the plotted quantity for this run would resolve the discrepancy.

### 3. How strongly do the repeated-input results support the proposed memory effect?

Each comparison includes a control with the same later input and no earlier input. The maximum of the pro-inflammatory transcriptional state was measured from the later input through hour 24. In Figure 11 the first input reduced this maximum by 38.70%. In Figure 12 the reduction was 92.01%. In Figure 13 the maximum increased by a factor of 6.80. A maximum at hour 24 is the largest value observed within the experiment. It need not be a local peak.

Two interpretations of the captions were tested. The second input was either added to residual LPS or assigned as a new value. These conventions gave the same counts of matched curves. The difference in residual LPS is especially small after a four-hour interval. The published plots therefore provide little leverage for identifying the original assignment.

All sixteen curves in Figures 11–12 met the image comparison limits. For Figure 13, the control signal missed one limit when hourly samples were joined by straight segments. All eight curves agreed using the finer grid. The response pattern is supported for these particular examples. The timing and magnitude of the two inputs both differ across the figures, so the panels alone cannot isolate a timing effect at a fixed input magnitude. The model predicts a normalized transcriptional response, with no measured survival endpoint.

## Other checks

### Which terms were clarified by the later group replay?

Table 2 lists 13.467 for basal production of the TLR4 transcript and 0.211 for its loss. Taken literally, the unstimulated transcript level would be about 63.82. The group driver instead initializes the transcript and free receptor at one. The same turnover coefficient, 0.2114, is used for basal input and loss, while 13.467 multiplies DR* in the inducible part. The earlier [Niotis thesis](https://doi.org/10.7282/T3P849WZ), Equation 32, also identifies a linear induction term. The later group code supplies the evidence for the shared basal and loss coefficient.

In the [alternative calculation](comparison/results.json), the basal input alone was changed to 13.467, the induction gain was retained, and the corresponding unstimulated receptor and transcript levels were used. The pro-inflammatory state at 24 h was 72.59, compared with 1.003 in the reference replay. The distinction is large enough to change the qualitative outcome.

In Table 1(e) the final factor of `A` would cancel the inhibition by `A`. The paper's text describes inhibitory feedback. The [authors' subsequent article](https://doi.org/10.1371/journal.pone.0004706) and the group replay both retain inhibition. Removing this inhibition alone changed the reference pro-inflammatory peak from 7.92 to 8.24. The two readings were compared separately from the basal-input test.

The group replay also uses `1/E` for the displayed energetic response and recalculates the loss coefficients for the three response states to maintain a unit baseline. The public model follows these choices. The evidence establishes what was done in the later replay. The original figure-generation scripts would show whether the same choices were used throughout the 2009 study.

### Why does a simulated line agree while some observed values still differ?

Figure 7 contains model lines and symbols for experimental summaries. Seven of the eight lines met the sampled comparison limits. The fast transient in bound receptor had only two separable positions. Its apparent maximum illustrates a resolution issue. The full three-minute simulation reaches 0.2496 at 0.30 h. The largest hourly value is only 0.1135. These are samples of the same solution.

The four summary columns in the group archive were compared with the 23 visible symbols in the published figure. Every readable symbol fell within two vertical pixels of the corresponding summary after the reciprocal energy transformation. The last anti-inflammatory value lies below the plotted lower limit, consistent with only five readable symbols in that panel. The separate [summary errors](comparison/aggregate_errors.json) use all six times for each variable.

The same four series were found in the archived autonomic model. The receptor transcript and the pro-inflammatory, anti-inflammatory and energy columns matched at all six times, giving 24 identical values before the reciprocal energy transformation. Both implementations display reciprocal energy. The repeated values establish the relationship between the two data files. They represent one set of observations.

The archived indirect-response driver contains one 24-hour trajectory. The later autonomic model replaces DR* with an explicit NF-κB pathway. Its sustained responses cannot establish which DR* loss coefficient produced Figure 10. A later study also changed receptor replenishment, which can affect how much free receptor remains for a second input. That later value was excluded from the repeated-input comparison.

Only the early pro-inflammatory response met both error limits against those six-time-point summaries. The receptor transcript, anti-inflammatory and energetic responses differed more. Close agreement with the paper's simulated lines therefore supports reconstruction of the model behavior more strongly than agreement with every observation used to build it.

### What remains for Figures 1–5?

The public [GSE3284 experiment](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE3284) provides processed arrays. The original-platform records were checked and complete candidate time series were identified. The later group table contains the four reduced responses needed for Figure 7. It does not preserve the membership of the 5,093 selected probe sets, their 224 motif assignments or the random reference distribution behind the significance threshold. Repeating the three-pattern selection requires those inputs or a documented reconstruction of the preprocessing and selection rules. The three modeled responses can be compared with the reported ordering even while the independent gene-clustering analysis remains open.

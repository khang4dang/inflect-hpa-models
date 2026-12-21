# Li 2022 · Remaining questions and checks

[All ten papers](../../docs/REMAINING_CHECKS.md) · [Model card](MODEL_CARD.md) · [Figures and tables](COMPARISON.md) · [Study protocols](../../protocols/li_2022_scn_hpa/README.md)

**The seasonal simulations support stronger synchronization and larger corticosterone (CORT) rhythms under shorter days.** In the [replication data](comparison/simulated.json), increasing daylight from 8 to 16 h reduced shell synchrony from 0.849 to 0.444 and CORT amplitude from 0.214 to 0.102 in model units. Two mechanistic claims in [Li and Androulakis (2022)](https://doi.org/10.3389/fendo.2022.960351) remain sensitive to the implementation. These concern how competing signals regulate the shell and whether changing connections during a run improves synchrony.

## How to interpret the comparisons

The brain’s central clock contains many cells, each with its own molecular rhythm. Two networks can have the same average daily period but quite different outputs. If cells peak at nearly the same time, the average has a large daily rise and fall. If the peak times are spread through the day, the average can be nearly flat. The synchronization index compares variation in the population average with the average variation of individual cells. A value near one means most of that rhythmic variation survives averaging.

The [default model](MODEL_CARD.md#model-and-protocol) fixes the links between 200 core and 600 shell neurons. This lets the effect of removing light be tested on exactly the same cells in the [darkness experiment](../../protocols/li_2022_scn_hpa/README.md). The seasonal study changes both daylight and the probability of links between the two regions. A third experiment changes which cells are connected during a run. Each addresses a different question about what makes the system synchronize.

## Questions that matter most

### 1. Which signal links seasonal changes in the brain clock to the HPA axis?

In the suprachiasmatic nucleus (SCN), light acts on core neurons, which signal to the shell through vasoactive intestinal peptide (VIP). Mean shell arginine vasopressin (AVP) increases clearance of corticotropin-releasing hormone (CRH) in the hypothalamic–pituitary–adrenal (HPA) axis. A broader distribution of cellular peak times can reduce the population signal even when individual cells continue oscillating.

All four mean VIP and AVP curves in [Figure 8](COMPARISON.md#figure-8) agreed without shifting their timing. In [Figure 9](COMPARISON.md#figure-9), measuring the transmitters and averaging peak phases gave **20 of 40** matching metrics. Reading the SCN outputs as Per/Cry mRNA gave **40 of 40** metrics and **15 of 15** waveforms. For example, at 8 h daylight the plotted core amplitude is about 1.517. The simulation gives 2.020 for VIP and 1.513 for Per/Cry mRNA. CORT was unchanged because only the recorded outputs were changed. The original plotted columns and phase calculation would establish whether the seasonal curves describe clock transcripts or secreted signals.

This model ends at hormone and receptor dynamics. The proposed connection to seasonal inflammation would require a separate comparison with inflammatory measurements.

### 2. When does stronger coupling within the shell prevent adjustment to the core?

[Figure 7](COMPARISON.md#figure-7) varies local AVP coupling while changing the strength of incoming VIP. The balance matters because shell cells may synchronize with one another while following the core less closely. Using the plotted coefficients directly matched 16 of 35 points in darkness and 7 of 35 under 12 h light. Dividing the labels by three under 12 h light, motivated by the 50-core to 150-shell population ratio, improved agreement to 30 of 35.

In a follow-up with eight independently drawn networks, the stronger coupling condition matched all eight reference curves. Under weak coupling, none of the eight matched. Later observation windows still matched only two to four of seven weak-coupling points. Fitting one common coefficient of 0.0025 at AVP coupling 4 recovered the six other means, but only two of eight individual curves agreed throughout. This value is a replication estimate. The source light schedule, coefficient conversion, network draws and settling criterion before the 50-day observation window are needed to identify the original experiment.

### 3. Did the connections actually change in Figure 10?

The [released loop](https://github.com/IPAndroulakis/SCN_HPA_photoperiod/blob/be22e68b9d5dd1272824f4ad1733937a013e483a/Shift_frequency_probability_Rsyn.m#L244-L270) resets the random seed inside every interval. At fixed connection probability this repeats the same links. States also carry across trials. The caption mentions core synchrony, yet the changed connections run from core to shell. Without feedback to the core, changing these links alone cannot change core dynamics.

The [separate switching experiment](COMPARISON.md#figure-10) used new graphs and measured shell Per/Cry synchrony. Across 50 realizations per condition, 44 of 45 medians were within 0.08. At 14 h of daylight the median rose from 0.250 with fixed links to 0.371 with hourly switching. At 16 h the initial mean difference of 0.0549 between hours 1,200 and 2,400 exceeded the 0.05 criterion for little effect. Extending to 9,600 h brought all four later mean contrasts within tolerance, but only five of six checks for stability between windows passed. The long-day result remains sensitive to observation time. The original link sequence, trial resets and measured region would resolve the ambiguity.

### 4. Why can a randomly connected network use fewer links?

With a distance threshold, nearby shell neurons can receive many signals while more distant neurons receive none. Assigning each possible connection a probability spreads the same number of links across more cells. The paper defines efficiency by the number of links needed to achieve a given synchrony. This is a measure of wiring, with metabolic cost inferred indirectly.

All three comparisons at matched average connection counts supported the predicted advantage. Carrying states through ten trials recovered all 11 probability means in [Figure 4](COMPARISON.md#figure-4). The seven distance markers agreed after dividing the threshold by three as in the source plot, compared with the stated maximum of 2.8. All 360 [Figure 5](COMPARISON.md#figure-5) bin counts agreed.

For [Figure 3](COMPARISON.md#figure-3), fixing the positions of neurons improved agreement from 30 to 34 of 36 means. With only two core cells, mean synchrony was about 0.50 when disconnected and 0.95 when connected. The geometry of a single pair can dominate that comparison. Shell synchrony still differed with 5 and 10 core neurons. Original coordinates, random draws and trial outputs are needed for those two means.

## Other checks

- **Phase units and settling.** [Supplementary Table 2](COMPARISON.md#supplementary-table-2) gave 27 of 36 matches with all phases in hours, 35 with radians for coupled columns, then 36 using hours 2,400–3,600 for uncoupled cells. That window was selected using the amplitudes and synchrony. The draft uses peak 50 and MATLAB uses the last detected peak. In darkness the rhythm can drift relative to midnight, so a different peak can yield a different phase. The [Figure 6](COMPARISON.md#figure-6) source analysis also reuses some earlier denominators and plots one intra-core series twice. The original observation window, peak arrays and histogram calculations would distinguish these choices.
- **Equations and simulation.** The [MATLAB-based export](MODEL_CARD.md#paper-comparison) uses protein-driven VIP, halves local input only in the transcription numerator, adds one to shell neighbor counts and makes CORT production proportional to adrenocorticotropic hormone (ACTH). Printed Eq. 21 instead approaches a ceiling at high ACTH. The printed CRH clearance expression adds an inner 1. In the code the multiplier is `1 + 8 × mean_shell_AVP`, so clearance returns to its basal value when AVP is zero. Receptor binding is 0.00329 versus 0.03 in print. Full nuclear exit with 49% recycled gives a different receptor lifetime from removing only the recycled fraction. The equations used to generate the seasonal panels would resolve which version to compare against.
- **Numerical verification.** The [49 h comparison](comparison/full.json) covered 6,407 states with externally timed light. Full-network RoadRunner compilation, native light events and global SBML consistency remain to be checked. The default graph stays fixed when day length changes.

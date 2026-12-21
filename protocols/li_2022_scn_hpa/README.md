# Li 2022 study protocols

[Model card](../../models/li_2022_scn_hpa/MODEL_CARD.md) · [Figures and tables](../../models/li_2022_scn_hpa/COMPARISON.md) · [All protocols](../README.md) · [Remaining questions and checks](../../models/li_2022_scn_hpa/REMAINING_CHECKS.md)

**What happens to the brain clock and hormone rhythms when daylight is removed?**

Both networks are kept in constant darkness from hour zero. Initial light and the intensity used at every later dawn are set to zero. The internal timer still alternates between day and night every 12 hours, so a scheduled dawn leaves the network dark. For each network size, the same connections, cell parameters and starting states are retained in its light–dark control.

## Protocols

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| [`darkness`](#darkness) | [model.ant](darkness/model.ant) | [model.xml](darkness/model.xml) | 6,407 | 16,014 | 0 | 1 | 49 |
| [`small_darkness`](#small_darkness) | [model.ant](small_darkness/model.ant) | [model.xml](small_darkness/model.xml) | 71 | 174 | 0 | 1 | 49 |

### `darkness`

**How does the full clock network behave without a daily light cue?** The suprachiasmatic nucleus (SCN) is represented by 200 core and 600 shell neurons. The [full reference](../../models/li_2022_scn_hpa/model.ant) alternates 12 hours of light with 12 hours of darkness. Comparing each cell’s Per/Cry peak timing between the two runs shows whether the neurons remain aligned. The mean shell signal (`mean_shell_AVP`) regulates CRH clearance, linking the network to `hpa_ACTH` and `hpa_CORT`.

### `small_darkness`

**Does the same light switch work in a network small enough to inspect cell by cell?** Two core and six shell neurons receive the same zero-light schedule. The paired control is the [eight-neuron light–dark example](../../models/li_2022_scn_hpa/examples/small.ant). The 71 states can be followed across each scheduled dawn in both formats. Keeping the network size fixed within the comparison separates the effect of darkness from differences in connectivity.

## Interpreting the time window

The 49-hour runs cover two complete days and the following scheduled dawn. They check the light input and early trajectories. Estimating the period without light and the long-term alignment of the cells requires many cycles. [Supplementary Table 2](../../models/li_2022_scn_hpa/COMPARISON.md#supplementary-table-2) compares longer simulations in darkness with no coupling, coupling within regions, and coupling both within and between regions.

## Verification

All states were checked at 197 time points for each network. For the full network, SBML reaction rates were evaluated under zero light and compared with a separate integration of the reference equations. The smaller network also tests recurring events in both formats.

[Study check](check.py) · [Numerical results](checks.json)

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

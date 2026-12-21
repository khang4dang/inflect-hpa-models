# Li 2024 study protocols

[Model card](../../models/li_2024_gcn2_hpa/MODEL_CARD.md) · [Figures and tables](../../models/li_2024_gcn2_hpa/COMPARISON.md) · [All protocols](../README.md) · [Remaining questions and checks](../../models/li_2024_gcn2_hpa/REMAINING_CHECKS.md)

**How does a short stress signal reach the brain clock through hormonal feedback?**

These GCN2 and HPA experiments use the Bmal1 transcription equation printed in supplementary Eq. 12, with `k4b` entering the denominator directly. They use the same synthetic neuron parameters as the corresponding published-equation variants. A feedback coefficient, `kfb`, controls how strongly circulating `CORT` stimulates production of the neuronal signal `V`. Setting `kfb` to zero leaves the receptor feedback within the HPA axis active.

## Protocols

| Protocol | Antimony | SBML | States | Reactions | Rate rules | Events | Verified hours |
|---|---|---|---:|---:|---:|---:|---:|
| [`baseline`](#baseline) | [model.ant](baseline/model.ant) | [model.xml](baseline/model.xml) | 5,507 | 13,013 | 0 | 1 | 48 |
| [`small_baseline`](#small_baseline) | [model.ant](small_baseline/model.ant) | [model.xml](small_baseline/model.xml) | 40 | 91 | 0 | 1 | 48 |
| [`dd_stress`](#dd_stress) | [model.ant](dd_stress/model.ant) | [model.xml](dd_stress/model.xml) | 40 | 91 | 0 | 2 | 48 |

### `baseline`

**What does the full network do under regular light without a stress challenge?** All 500 neurons experience alternating 12-hour light and dark intervals, starting in light. The stress multiplier stays at 1 and `kfb` remains at the Table S1 value of 0. The 48-hour run follows clock activity and hormone concentrations without the sequence of interventions in the [default model](../../models/li_2024_gcn2_hpa/MODEL_CARD.md#model-and-protocol).

### `small_baseline`

**Can the baseline equations and light switches be checked neuron by neuron?** The same lighting, stress multiplier and zero feedback coefficient are used with three neurons. Light changes at hours 12, 24, 36 and 48. The 40 states include each neuron’s clock and stress response plus the shared HPA states. This run provides a small light–dark reference for changes to those equations.

### `dd_stress`

**What is the effect of a three-hour stress pulse in constant darkness?** In this illustrative three-neuron test, DD means constant darkness. Light is held at zero and `kfb` at 0.05. At hour 18, `stress_input` increases from 1 to 5, multiplying the CRH production term. At hour 21 it returns to 1. The subsequent changes in ACTH and `CORT` can feed back to the neurons through the factor `1 + kfb × CORT` in production of `V`.

To isolate the pulse, a second dark run is made with `pulse_strength = 1` and `kfb = 0.05`. Differences in `CRH`, `ACTH`, `CORT` and `mean_V` can then be attributed to the challenge. To isolate hormonal feedback, the same dark pulse can be repeated with `kfb = 0`. A direct comparison with `small_baseline` changes light, feedback and stress together.

The [Figure 5 analysis](../../models/li_2024_gcn2_hpa/COMPARISON.md#figure-5) separately tests two stimuli at 24 phases and seven feedback strengths using the alternative equation with a powered denominator. The single pulse here has a specified elapsed start time.

## Verification

Both baseline sizes and the dark pulse were checked against independently evaluated equations through hour 48. The full network uses a direct evaluation of SBML events and kinetic laws. The reduced files were also integrated with RoadRunner.

[Study check](check.py) · [Numerical results](checks.json)

[Format and trajectory report](../../docs/study_protocols.json) · [Verification methods](../../docs/VERIFICATION.md)

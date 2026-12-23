# Yang 2011 · TLR4 signaling study protocols

[Model card](../../models/yang_2011_tlr4_dual_regulation/MODEL_CARD.md) · [Figures and tables](../../models/yang_2011_tlr4_dual_regulation/COMPARISON.md) · [Remaining questions and checks](../../models/yang_2011_tlr4_dual_regulation/REMAINING_CHECKS.md) · [All protocols](../README.md)

**What carries the signal from the receptor to IKK?**

The pathway in Figure 1 places IRAK upstream of IKK. The activation term printed in Equation 3 instead uses IKK itself. With a zero initial value, all terms in that printed balance vanish. Comparing the two equations isolates the importance of this connection before a second input or any change to the inhibitory pathways.

| Experiment | Antimony | SBML | States | Reactions | Rate rules | Verified hours |
|---|---|---|---:|---:|---:|---:|
| Default | [model.ant](../../models/yang_2011_tlr4_dual_regulation/model.ant) | [model.xml](../../models/yang_2011_tlr4_dual_regulation/model.xml) | 25 | 55 | 0 | 24 |
| [`printed_ikk`](#printed_ikk) | [model.ant](printed_ikk/model.ant) | [model.xml](printed_ikk/model.xml) | 25 | 55 | 0 | 24 |

### `printed_ikk`

In the reference reconstruction, `drive_IRAK = 1` and `drive_IKK = 0`. The named comparison switches those two coefficients. Both start with zero IKK and nuclear NF-κB. The receptor, PI3K/Akt, IRAK-M, endocrine feedback and all initial values are preserved. This isolates Equation 3 while the same interpretation of the remaining equations is used in both runs.

IRAK responds in both cases. With the printed input, IKK and nuclear NF-κB remain zero over the 24-hour window. The maximum of `P` is 1.00. With IRAK supplying the input, the peak reaches 6.41. The comparison identifies why the printed self-input cannot generate the proposed activation from the stated initial condition.

### Running the two experiments

After [installation](../../README.md#run-a-model), run these commands from the repository root. Either command accepts `--format antimony`. The default is SBML.

```sh
python scripts/run_model.py yang_2011_tlr4_dual_regulation --duration 24 --points 481 --output outputs/yang_default.csv
python scripts/run_model.py yang_2011_tlr4_dual_regulation --protocol printed_ikk --duration 24 --points 481 --output outputs/yang_printed_ikk.csv
```

Both curves were sampled every three minutes for 24 hours. For each export, all state trajectories and rates were compared with [independent balances](../../scripts/check_inflammation.py). The [verification report](../../docs/inflammation_checks.json) includes the endpoints and the largest scaled errors.

### Paper figures

The separate figure script compares first and second responses across the published schedules. It also tests a direct input from the receptor complex and changes to the two regulatory branches. A peak after the later input is compared with the peak in the corresponding single-input control.

```sh
python models/yang_2011_tlr4_dual_regulation/comparison/replay.py --output outputs/yang_figures
```

[Simulation code](../../models/yang_2011_tlr4_dual_regulation/comparison/replay.py) · [Saved results](../../models/yang_2011_tlr4_dual_regulation/comparison/results.json) · [Systemic inflammation studies](../../docs/INFLAMMATION.md)

# Foteinou 2009 · Indirect response study protocols

[Model card](../../models/foteinou_2009_indirect/MODEL_CARD.md) · [Figures and tables](../../models/foteinou_2009_indirect/COMPARISON.md) · [Remaining questions and checks](../../models/foteinou_2009_indirect/REMAINING_CHECKS.md) · [All protocols](../README.md)

**What changes when the inflammatory signal clears more slowly?**

The reference in Figure 7 has a short input followed by a delayed inflammatory response. Figure 9 asks whether changing clearance alone is sufficient to maintain a signal. The signal is represented by the normalized state `LPS`. It controls receptor binding. Receptor complexes activate the intracellular signal `DRstar`, which changes the response indices `P`, `A` and `E`.

| Experiment | Antimony | SBML | States | Reactions | Rate rules | Verified hours |
|---|---|---|---:|---:|---:|---:|
| Default | [model.ant](../../models/foteinou_2009_indirect/model.ant) | [model.xml](../../models/foteinou_2009_indirect/model.xml) | 8 | 19 | 0 | 24 |
| [`half_clearance`](#half_clearance) | [model.ant](half_clearance/model.ant) | [model.xml](half_clearance/model.xml) | 8 | 19 | 0 | 24 |

### `half_clearance`

The sole change is `k_lps_2` from 6.79 to 3.395 per hour. The other 23 parameter entries of the group rerun and the initial state are held fixed. In both simulations the response indices start at one, with no bound receptor or active signaling complex. In the absence of an input, the three response indices remain at one.

The nominal signal falls toward zero. In the comparison its positive equilibrium is 1 − 3.395 / 4.5 = 0.24556. The sampled Figure 9 plateau is about 0.339. The model therefore preserves a signal, with a lower plateau than plotted. The energy state `E` is returned by the runner. The paper comparison uses the reciprocal `1/E`.

### Running the two experiments

After [installation](../../README.md#run-a-model), run these commands from the repository root. Either command accepts `--format antimony`. The default is SBML.

```sh
python scripts/run_model.py foteinou_2009_indirect --duration 24 --points 481 --output outputs/indirect_default.csv
python scripts/run_model.py foteinou_2009_indirect --protocol half_clearance --duration 24 --points 481 --output outputs/indirect_half_clearance.csv
```

Both curves were sampled every three minutes for 24 hours. For each export, all state trajectories and rates were compared with [independent balances](../../scripts/check_inflammation.py). The [verification report](../../docs/inflammation_checks.json) includes the endpoints and the largest scaled errors.

### Paper figures

For the repeated-input figures the second response is compared with a control receiving only the later input. The timing of that input, the comparison window and the treatment of residual signal are specified in the figure script.

```sh
python models/foteinou_2009_indirect/comparison/replay.py --out outputs/indirect_figures
```

[Simulation code](../../models/foteinou_2009_indirect/comparison/replay.py) · [Saved results](../../models/foteinou_2009_indirect/comparison/results.json) · [Systemic inflammation studies](../../docs/INFLAMMATION.md)

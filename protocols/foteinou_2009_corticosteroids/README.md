# Foteinou 2009 · Corticosteroids study protocols

[Model card](../../models/foteinou_2009_corticosteroids/MODEL_CARD.md) · [Figures and tables](../../models/foteinou_2009_corticosteroids/COMPARISON.md) · [Remaining questions and checks](../../models/foteinou_2009_corticosteroids/REMAINING_CHECKS.md) · [All protocols](../README.md)

**Does a sustained input maintain NF-κB activity?**

The untreated model in Figure 2 supplies the control. Figure 3 changes how long the inflammatory signal persists. Unlike the indirect model, the response passes through IKK, nuclear NF-κB and its inhibitor IκBα. The corticosteroid concentration is zero in this particular experiment, so any change can be attributed to the altered input and the feedback it triggers.

| Experiment | Antimony | SBML | States | Reactions | Rate rules | Verified hours |
|---|---|---|---:|---:|---:|---:|
| Default | [model.ant](../../models/foteinou_2009_corticosteroids/model.ant) | [model.xml](../../models/foteinou_2009_corticosteroids/model.xml) | 15 | 34 | 0 | 24 |
| [`half_clearance`](#half_clearance) | [model.ant](half_clearance/model.ant) | [model.xml](half_clearance/model.xml) | 15 | 34 | 0 | 24 |

### `half_clearance`

The clearance coefficient `k_lps2` changes from 6.79 to 3.395 per hour. Both runs start from the same reconstructed resting state with the nominal inflammatory input. The two versions of the inflammatory model share the same equation for `LPS`. Their initial values for the response variables and downstream feedback equations differ.

At hour 24 the pro-inflammatory index `P` is 0.9366 in the nominal simulation and 2.2742 with slower clearance. These values describe the transcriptional response in model units. The drug experiments require a separate untreated comparison at the same starting input.

### Running the two experiments

After [installation](../../README.md#run-a-model), run these commands from the repository root. Either command accepts `--format antimony`. The default is SBML.

```sh
python scripts/run_model.py foteinou_2009_corticosteroids --duration 24 --points 481 --output outputs/steroids_default.csv
python scripts/run_model.py foteinou_2009_corticosteroids --protocol half_clearance --duration 24 --points 481 --output outputs/steroids_half_clearance.csv
```

Both curves were sampled every three minutes for 24 hours. For each export, all state trajectories and rates were compared with [independent balances](../../scripts/check_inflammation.py). The [verification report](../../docs/inflammation_checks.json) includes the endpoints and the largest scaled errors.

### Paper figures

The paper-specific simulation script also runs the corticosteroid experiments and tests the alternative interpretations of the drug and receptor signals. For the high initial input, the untreated response subsides. That result limits what can be concluded about drug protection.

```sh
python models/foteinou_2009_corticosteroids/comparison/replay.py --output outputs/steroids_figures
```

[Simulation code](../../models/foteinou_2009_corticosteroids/comparison/replay.py) · [Saved results](../../models/foteinou_2009_corticosteroids/comparison/results.json) · [Systemic inflammation studies](../../docs/INFLAMMATION.md)

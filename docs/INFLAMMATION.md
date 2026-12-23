# Systemic inflammation

[All models](../README.md#models) · [Study protocols](../protocols/README.md#systemic-inflammation) · [Verification](VERIFICATION.md) · [Remaining questions](REMAINING_CHECKS.md#systemic-inflammation)

The three papers ask how a brief signal can change inflammatory activity hours later. The first describes the downstream response through a single activated signal. The second represents NF-κB and its inhibitor explicitly and tests corticosteroid effects. The third asks which feedback pathways carry the influence of an earlier signal into a later response.

| Paper and question | Model files | Study results |
|---|---|---|
| [Foteinou 2009 · Indirect response](../models/foteinou_2009_indirect/MODEL_CARD.md) · When does a second input produce a smaller response? | [Antimony](../models/foteinou_2009_indirect/model.ant) · [SBML](../models/foteinou_2009_indirect/model.xml) | [Figures 1–13 and Tables 1–2](../models/foteinou_2009_indirect/COMPARISON.md) · [Remaining checks](../models/foteinou_2009_indirect/REMAINING_CHECKS.md) |
| [Foteinou 2009 · Corticosteroids](../models/foteinou_2009_corticosteroids/MODEL_CARD.md) · Can receptor feedback prevent a persistent response? | [Antimony](../models/foteinou_2009_corticosteroids/model.ant) · [SBML](../models/foteinou_2009_corticosteroids/model.xml) | [Figures 1–13 and Table 1](../models/foteinou_2009_corticosteroids/COMPARISON.md) · [Remaining checks](../models/foteinou_2009_corticosteroids/REMAINING_CHECKS.md) |
| [Yang 2011 · TLR4](../models/yang_2011_tlr4_dual_regulation/MODEL_CARD.md) · Can two regulatory pathways explain the timing of tolerance? | [Antimony](../models/yang_2011_tlr4_dual_regulation/model.ant) · [SBML](../models/yang_2011_tlr4_dual_regulation/model.xml) | [Figures 1–10 and Tables 1–2](../models/yang_2011_tlr4_dual_regulation/COMPARISON.md) · [Remaining checks](../models/yang_2011_tlr4_dual_regulation/REMAINING_CHECKS.md) |

## What the comparisons establish

**Indirect response.** A later group simulation set the unperturbed response indices to one, recalculated their turnover rates and displayed the reciprocal of the energy state. These choices clarify the baseline and plotting convention. The 16 sampled simulation curves in [Figures 11 and 12](../models/foteinou_2009_indirect/COMPARISON.md#figure-11) met the stated limits. The prolonged responses in Figures 9 and 10 remain discrepant.

**Corticosteroids.** Nine of eleven [Figure 2](../models/foteinou_2009_corticosteroids/COMPARISON.md#figure-2) curves met the criteria at hourly sampling. The untreated control in [Figure 7](../models/foteinou_2009_corticosteroids/COMPARISON.md#figure-7) recovered with the published table values. A [separate test](../models/foteinou_2009_corticosteroids/REMAINING_CHECKS.md#what-did-the-later-matlab-files-clarify) used the basal production coefficient from a related autonomic model. The untreated signal remained elevated while the treated signal recovered. All nine readable curves met the criteria in that comparison.

**TLR4 feedback.** In the [timing comparison](../models/yang_2011_tlr4_dual_regulation/COMPARISON.md#figure-4), the peak after a 24-hour interval was 37.3% of the delayed-only control. Removing IRAK-M increased that peak from 2.131 to 6.305. This supports a contribution from IRAK-M to the smaller second response. The strong enhancement at short intervals was missed. The [printed Equation 3](../protocols/yang_2011_tlr4_dual_regulation/README.md#printed_ikk) is provided alongside the IRAK-driven version so the proposed pathway can be tested directly.

**How the studies are connected.** The two Foteinou implementations share 24 aggregate measurements. The later autonomic code clarifies the inhibitor turnover and provides a candidate coefficient for the Figure 7 comparison. A second [adrenergic formulation](../models/yang_2011_tlr4_dual_regulation/REMAINING_CHECKS.md#what-explains-the-five-adrenergic-entries-in-table-1) accounts for all five values in Yang’s Table 1. The additional comparisons below keep the main study files unchanged.

## How to read the outputs

Time is measured in hours. `LPS` is the normalized lipopolysaccharide signal. `P`, `A` and `E` track transcriptional programs related to inflammation, counter-regulation and metabolism. A model state can differ from the value displayed in the paper. For example, the first Foteinou simulation saves `E` and displays `1/E`. Each study uses its own reference values. A ratio to the matching control within a study is more informative than comparing absolute peak heights across studies.

The [numerical check](inflammation_checks.json) covers each default and one contrast. The two Foteinou contrasts use the same change in the clearance coefficient. Their input trajectories agree, while the responses reflect different downstream mechanisms. In Yang the contrast changes which species stimulates IKK. All three comparisons use a 24-hour window with 481 samples.

## Reproduce the results

After [installation](../README.md#run-a-model), run the following commands from the repository root. The scripts load both exported formats, run the simulations, check the trajectories and regenerate 27 simulation plots in the three output directories.

```sh
python scripts/check_inflammation.py
python models/foteinou_2009_indirect/comparison/replay.py --out outputs/indirect
python models/foteinou_2009_corticosteroids/comparison/replay.py --output outputs/steroids
python models/foteinou_2009_corticosteroids/comparison/baseline.py --output outputs/steroids/baseline.json
python models/foteinou_2009_corticosteroids/comparison/precision.py --output outputs/steroids/precision.json
python models/yang_2011_tlr4_dual_regulation/comparison/replay.py --output outputs/yang
python models/yang_2011_tlr4_dual_regulation/comparison/inheritance.py --output outputs/yang/inheritance.json
```

The [verification script](../scripts/check_inflammation_replays.py) runs the figure scripts in a temporary directory and checks the 27 plots and seven numerical reports against the saved files. Exact image comparisons use the versions in [requirements.txt](../requirements.txt).

For a single CSV, use the [shared runner](../scripts/run_model.py). The example selects the equation printed by Yang and colleagues.

```sh
python scripts/run_model.py yang_2011_tlr4_dual_regulation --protocol printed_ikk --format sbml --duration 24 --points 481 --output outputs/yang_printed.csv
```

The original figures are linked at the article hosts. The [Yang comparison](../models/yang_2011_tlr4_dual_regulation/COMPARISON.md) includes the digitized positions and recomputes the curve scores. Foteinou's gene clustering and Yang's bootstrap analysis require additional source data and processing choices. Their comparison entries identify those requirements.

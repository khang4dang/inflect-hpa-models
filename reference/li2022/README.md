# Li2022 inputs and numerical reference

The [Li2022 reaction network](../../models/li_2022_scn_hpa/MODEL_CARD.md) is generated from the parameters, network geometry, and directed coupling weights in this directory. Synthetic state vectors and their derivatives are supplied for verification.

The implementation follows the equations in the [SCN_HPA_photoperiod repository](https://github.com/IPAndroulakis/SCN_HPA_photoperiod) associated with Li and Androulakis (2022), DOI [10.3389/fendo.2022.960351](https://doi.org/10.3389/fendo.2022.960351). The three hashes in [inputs.json](inputs.json) identify the independent source files used to generate the numerical fixtures.

## Inputs

- `full_inputs.npz` contains 200 core and 600 shell neurons for a total of 6,407 dynamic states.
- `small_inputs.npz` contains two core and six shell neurons for a total of 71 dynamic states.
- The two `*_reference_rhs.npz` files each contain three positive synthetic state vectors and six derivative vectors evaluated at light levels 0 and 1. The derivatives were calculated with an independent NumPy/SciPy implementation.

Both networks include cell-specific coefficients and three coupling matrices in compressed sparse row format. The graph was generated with connection probability 0.3 and the documented MT19937 draw order. Neuronal coefficients preserve the Sobol-derived values from MATLAB. Changing `photoperiod` leaves the graph and coefficients fixed.

## Reactions and coupling

Each neuron has separate reactions for transcription, translation, nuclear transport, complex formation, and degradation. For example, `core_0_PERCRY_nuclear_import` transfers cytoplasmic PER/CRY to the nuclear pool in the first core neuron. Cytoplasmic PER/CRY drives VIP production in the core and AVP production in the shell.

Assignment rules calculate the weighted signals that couple cells. Within the core, sums are divided by the number of connections. Shell and core-to-shell averages use the number of connections plus one. The mean shell AVP signal modulates CRH clearance. ACTH stimulates corticosterone production through `hpa_CORT_production`. Binding, nuclear translocation, recycling, and loss of the glucocorticoid receptor are represented by distinct reactions.

All dynamic states start at one. The recurring `light_switch` event alternates twelve hours of light and twelve hours of darkness, with dawn at time zero, light intensity 1, and coupling `kc = 1/150`. Time is measured in hours. Concentrations use the dimensionless coordinates of the source model.

## Generate and test

The following commands regenerate both networks and run the Li2022 checks from the repository root.

```sh
python scripts/export_li2022.py --size both
python -m unittest discover -s tests -p 'test_li2022_export.py' -v
```

## Verification

The net rate of change for each of the 6,407 states is calculated from its reaction rates and stoichiometry, then compared with the six independent derivative fixtures. The checks also cover the SBML structure and agreement between Antimony and SBML on reaction definitions, initial values, and events.

The 71-state example is used for libSBML consistency checks and a 49-hour comparison between RoadRunner and the SciPy integrator in [reference.py](reference.py). The comparison includes 197 samples with light transitions at hours 12, 24, 36, and 48. The reference integrator restarts at each event and clips small negative numerical excursions to zero. The SBML kinetic laws retain the source expressions.

[Validation results](../../models/li_2022_scn_hpa/validation.json)

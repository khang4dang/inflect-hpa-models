# Li2022 inputs and numerical reference

I use the files in this directory to generate and check the Li2022 module. They contain model parameters, generated network geometry, directed coupling weights, and synthetic equation fixtures.

The implementation follows the **author-equation branch** of Li and Androulakis (2022), DOI [10.3389/fendo.2022.960351](https://doi.org/10.3389/fendo.2022.960351), with conventions checked against the [SCN_HPA_photoperiod repository](https://github.com/IPAndroulakis/SCN_HPA_photoperiod). `inputs.json` records three source-file hashes for the independent reference used to generate the fixtures.

## Inputs

`full_inputs.npz` contains 200 core and 600 shell neurons, giving 6,407 dynamic states. `small_inputs.npz` contains two core and six shell neurons, giving 71 states. Both files include per-neuron coefficients and three coupling matrices in CSR form.

I freeze the graph using connection probability 0.3 and the documented MT19937 draw order. The neuronal coefficients preserve the source MATLAB Sobol-derived values. The included inputs support re-exporting with Python.

`*_reference_rhs.npz` stores three positive synthetic state vectors and six derivative vectors evaluated at light levels 0 and 1. I generated these derivatives with the independent NumPy/SciPy implementation. `reference.py` supplies the separate implementation used for numerical integration.

## Generate and test

Run from the repository root:

```sh
python scripts/export_li2022.py --size both
python -m unittest discover -s tests -p 'test_li2022_export.py' -v
```

The default model uses LD12, dawn at time zero, light intensity 1, coupling `kc=1/150`, and initial values of 1 for all dynamic states. Core intrapopulation averages divide by degree; shell and core-to-shell averages divide by degree + 1. VIP and AVP production depend on cytoplasmic PER/CRY protein. HPA dynamics use the author-branch coefficients and linear ACTH-driven CORT production. Time is in hours, and concentrations use the source model's dimensionless coordinates.

## Verification

I compare every differential equation in the full 6,407-state export against six independent derivative fixtures and check the Antimony/SBML equations, initial values, and events for agreement. I also check the full export's internal SBML structure and state/rate coverage.

For the 71-state example, I check all libSBML consistency categories and compare a 49-hour RoadRunner trajectory against event-segmented SciPy integration. The comparison covers 197 samples and light transitions at 12, 24, 36, and 48 hours. Results are recorded in [validation.json](../../models/li_2022_scn_hpa/validation.json).

The exported graph and neuronal coefficients stay fixed when `photoperiod` changes. The reference integrator clips tiny negative solver undershoots to support the nonnegative state domain; the exported SBML retains the specified differential equations.

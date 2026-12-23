"""Compare two inherited parameter conventions against Yang Figure 2.

Only the nominal experiment is examined. All changes are made to temporary
instances of the two model formats. No coefficients are fitted to the figure.
"""
from argparse import ArgumentParser
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from reference import BASAL, STATES, balances
from replay import models
from score import BASE, compare

GRID = np.arange(961)/40
ADR = dict(k1_REPI=2.6566, k_REPI_EPI=.6491, k2_REPI=2.2134, k3_EPIR=2.5)
ADR["k0_REPI"] = ADR["k1_REPI"]*(1+ADR["k_REPI_EPI"])+ADR["k2_REPI"]
PRINTED = [6.594, 2.657, .649, 2.213, 2.500]
ORDER = ["k0_REPI", "k1_REPI", "k_REPI_EPI", "k2_REPI", "k3_EPIR"]

# Shared coefficients from the related autonomic model. Recompute turnover
# at unit activity for the variables balanced in that implementation.
SHARED = dict(
    kin_mr=.091431, k_mr_P=1.7402, kout_mr=.091431*(1+1.7402),
    knf1=16.294, knf2=1.1861, kin_mi=.46337, kout_mi=.46337, k_mi_nf=13.273,
    kin_P=.033116, k_P_nf=29.741, k_P_E=9.0505, kout_P=.033116*(1+9.0505),
    kin_A=.46089, kout_A=.46089*(1+.145)*(1+.534), FRN_scale=2.2733,
    k_E_P=2.21, kout_E=.08*(1+2.21),
    kin_F=.8425, k_F_P=.2562, kout_F=.8425*(1+.2562),
    kdeg=.112, ksyn_R=1.199,
    kin_EPI=5.9209, k_EPI_P=.2305, kout_EPI=5.9209*(1+.2305),
    n_cAMP=5.5088, tau_cAMP=.0525,
)


def direct(t, y, wider):
    rate = balances(t, y, 'base', 1)
    (_, _, _, mr, k, n, mi, i, p, a, e, f, rm, g, _, fn, ep, re, er, c) = y[:20]
    binding = 2.6566*(1+.6491*ep)*re
    basal = 2.6566*(1+.6491)
    rate[17] = basal + 2.2134*(1-re) - binding
    rate[18] = binding - basal - 2.5*er
    if wider:
        rate[3] = .091431*(1+1.7402*p-2.7402*mr)
        rate[5] = 16.294*k*(1-n)/(1+i) - 1.1861*n*i
        rate[6] = .46337*(1+13.273*n-mi)
        rate[8] = .033116*((1+29.741*n)*(1+9.0505*e)/a-10.0505*p)
        rate[9] = .46089*((1+.145*c)*(1+.534*e)*(1+.401*fn/2.2733)-1.145*1.534*a)
        rate[10] = .08*((1+2.21*p)/a-3.21*e)
        rate[11] = .8425*(1+.2562*p-1.2562*f)
        rate[12] = 2.9*26.2/(26.2+fn) - .112*rm
        rate[13] = 1.199*rm+.49*.57*fn-.00329*(f-1)*g-.0572*g
        rate[16] = 5.9209*(1+.2305*p-1.2305*ep)
        rate[19] = ((1+er)**5.5088-c)/.0525
    return rate


def nominal(engines, wider, points):
    params = {**ADR, **(SHARED if wider else {})}
    initial = [1., *BASAL[1:]]
    ref = solve_ivp(direct, (0,24), initial, method='DOP853', args=(wider,),
                    t_eval=GRID, rtol=1e-11, atol=1e-13, max_step=.05)
    if not ref.success:
        raise ArithmeticError(ref.message)
    traces = []
    for rr in engines:
        rr.resetToOrigin()
        for key, value in params.items():
            rr[key] = value
        traces.append(np.asarray(rr.simulate(0,24,len(GRID),selections=STATES)))
    error = float(np.max(np.abs(np.array(traces)-ref.y.T)/(1+np.abs(ref.y.T))))
    np.testing.assert_allclose(*traces, rtol=0, atol=1e-7)
    if not np.isfinite(error) or error > 1e-6:
        raise ArithmeticError(error)
    data = dict(zip(STATES, traces[1].T, strict=True))
    data['E'] = 1/data['E']
    data['FRN'] = data['FR_N']/data['FR_N'].max()
    result = dict(parameters=params, max_scaled_error=error,
                  max_format_difference=float(np.max(abs(traces[0]-traces[1]))),
                  P_peak=float(data['P'].max()), P_24h=float(data['P'][-1]),
                  nuclear_peak=float(data['FR_N'].max()),
                  initial_complex_rate=float(direct(0, initial, wider)[18]))
    for part in ('figure2','calibration'):
        scores = {k:compare(rows, GRID[::2], data[k][::2], BASE[k], part=='calibration')
                  for k, rows in points[part].items()}
        result[part] = scores
        result[part+'_counts'] = {s:sum(row['status']==s for row in scores.values())
                                  for s in ('pass','fail','insufficient')}
    return result


def evaluate():
    np.testing.assert_allclose([round(ADR[key], 3) for key in ORDER], PRINTED, atol=1e-12)
    points = json.loads(Path(__file__).with_name('readings.json').read_text())
    engines = list(models())
    for rr in engines:
        # Basal binding and loss of the complex are separate terms.
        rr.setKineticLaw('adrenergic_complex_loss','k3_EPIR*EPIR+k1_REPI*(1+k_REPI_EPI)')
        rr.integrator.relative_tolerance = 1e-10
        rr.integrator.absolute_tolerance = 1e-12
    return dict(table_1=dict(order=ORDER, printed=PRINTED),
                adrenergic_only=nominal(engines,False,points),
                shared_terms=nominal(engines,True,points))


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    file = parser.parse_args().output
    file.parent.mkdir(parents=True,exist_ok=True)
    file.write_text(json.dumps(evaluate(),indent=2,allow_nan=False)+'\n')

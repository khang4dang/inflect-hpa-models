"""Check weekly single-cell reactions against a separate implementation.

Source: IPAndroulakis/Temperature-induced-CR at 21dc726dc729c5bc15895d388090028aba79e4b6,
Codes/Temp_HSF1_PCG_code.m, lines 5–15, 948–980 and 1211–1266.
Run python check.py in this directory after generating the profiles.
"""
import argparse
import json
from pathlib import Path

import libsbml
import numpy as np
import roadrunner
from scipy.integrate import solve_ivp

from generate import HERE, SCHEDULES, compile_antimony, profile

STATES = 'mPerCry PerCry nucPerCry mBmal1 Bmal1 nucBmal1 ClockBmal1 actHSF1 indHSP TS1 TS2'.split()
HOURS = 6000
TIMES = np.linspace(0, HOURS, 40001)  # Original output grid, in hours.
LIMIT = 1e-5


def source_temperature(t, days):
    # The original MATLAB uses <= at reversals. Take the temperature just
    # inside each interval, when the event has set the new value.
    warm = (t % 24) < 12
    reversed_now = (t > 2400) & ((t / 24) % 7 <= days)
    return np.where(warm ^ reversed_now, 38.5, 35.5)


def rates(t, y, temperature):
    m, p, pn, b, c, cn, cb, h, s, u, v = y
    return (
        9*(cb+.01)*(1+39.9689*h/(1.0723+h+s/cb))/(1+(pn/.56)**8+cb+.01)-.12*m,
        .3*m**2-.05*p-.24*p+.02*pn,
        .24*p-.02*pn-.12*pn,
        3.6*pn**3/(2.16**3+pn**3)-.75*b,
        .24*b-.06*c-.45*c+.06*cn,
        .45*c-.06*cn-.12*cn-.09*cn+.003*cb,
        .09*cn-.003*cb-.09*cb,
        .3343*(20.8923-h)*(1+27.1731*v/(3.676+v))/s-20.6516*h,
        8.718*h/s-2.3686*s,
        .13*37+.65*(temperature-37)-.65*u,
        8*u**3/(20**3+u**3)-.45*v,
    )


def reference(days):
    """Integrate each constant-temperature half-day from the last endpoint."""
    values = np.empty((len(TIMES), len(STATES)))
    values[0] = 1
    for i, hour in enumerate(range(0, HOURS, 12)):
        temperature = float(source_temperature(hour+6., days))
        interval = slice(i*80+1, i*80+81)
        result = solve_ivp(rates, (hour, hour+12), values[i*80], method='LSODA',
                           args=(temperature,), t_eval=TIMES[interval], rtol=1e-11, atol=1e-13)
        if not result.success:
            raise RuntimeError(result.message)
        values[interval] = result.y.T
    return values


def simulate(xml, days):
    r = roadrunner.RoadRunner(xml)
    r.integrator.absolute_tolerance = 1e-12
    r.integrator.relative_tolerance = 1e-11
    r.integrator.maximum_num_steps = 1000000
    r.timeCourseSelections = ['time', 'T', 'next_switch'] + STATES
    result = np.array(r.simulate(0, HOURS, len(TIMES)))
    np.testing.assert_allclose(result[:, 0], TIMES, rtol=0, atol=1e-8)
    np.testing.assert_array_equal(result[:, 1], source_temperature(TIMES+.001, days))
    np.testing.assert_array_equal(result[:, 2], 12*(1+np.arange(len(TIMES))//80))
    assert np.isfinite(result).all() and result[:, 3:].min() >= 0
    return result[:, 3:]


def check(nominal, days):
    folder = HERE/f'weekly_{days}_{7-days}'
    ant = (folder/'model.ant').read_text()
    assert ant == profile(nominal, days)
    xml = (folder/'model.xml').read_text()
    doc = libsbml.readSBMLFromString(xml)
    assert doc.getLevel() == 3 and doc.getVersion() == 2
    doc.checkConsistency()
    errors = [doc.getError(i) for i in range(doc.getNumErrors())]
    assert all(e.getSeverity() < libsbml.LIBSBML_SEV_ERROR for e in errors)
    m = doc.getModel()
    assert (m.getNumSpecies(), m.getNumReactions(), m.getNumRules(), m.getNumEvents()) == (11, 21, 2, 1)
    compiled = simulate(compile_antimony(ant), days)
    shipped = simulate(xml, days)
    ref = reference(days)
    formats = np.max(abs(compiled-shipped)/(1+abs(shipped)))
    gap = np.maximum(abs(shipped-ref), abs(compiled-ref))
    scaled = np.max(gap/(1+abs(ref)))
    assert formats < 1e-10 and scaled < LIMIT, (formats, scaled)
    return dict(max_scaled_gap_between_formats=float(formats),
                max_scaled_gap_against_LSODA=float(scaled),
                max_absolute_gap_against_LSODA=float(gap.max()),
                temperature_mismatches=0, event_clock_mismatches=0,
                sbml_errors=0, sbml_warnings=len(errors),
                first_normal_day_start_h=2400+(days-2)*24)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', type=Path, default=HERE.parents[1]/'models'/HERE.name, help='Nominal model directory')
    nominal = (parser.parse_args().base/'model.ant').read_text()
    checks = dict(hours=HOURS, observed_times=len(TIMES), output_step_h=.15, states=len(STATES),
                  half_day_events=HOURS//12, onset_h=2400, scaled_error_limit=LIMIT,
                  scope='Nominal single cell, absolute week, right-hand temperature at switches')
    for days in SCHEDULES:
        checks[f'weekly_{days}_{7-days}'] = check(nominal, days)
    (HERE/'checks.json').write_text(json.dumps(checks, indent=2)+'\n')
    print(json.dumps(checks, indent=2))


if __name__ == '__main__':
    main()

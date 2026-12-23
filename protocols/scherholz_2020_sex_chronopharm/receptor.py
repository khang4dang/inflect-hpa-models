"""Check Equation 7 against all three dosing models before drug administration.

Run from any directory. Alternative equations are tested in memory.
"""
import json
from pathlib import Path

import antimony
import numpy as np
import roadrunner

ROOT = Path(__file__).resolve().parent
TRANSFER = 'GR_nuclear_translocation: GRbound => GRboundN; kT*GRbound;'
LOSS = 'GR_unrecycled_loss: GRboundN =>; (1-rf)*kre*GRboundN;'
# Keep the printed cytoplasmic loss in Equation 6 fixed in both tests.
FREE = '''test_out: GRbound =>; kT*GRbound;
  test_in: => GRboundN; kT*GR;'''


def compile_antimony(source):
    antimony.clearPreviousLoads()
    if antimony.loadAntimonyString(source) < 1:
        raise RuntimeError(antimony.getLastError())
    return antimony.getSBMLString(None)


def run(sbml):
    rr = roadrunner.RoadRunner(sbml)
    rr.integrator.relative_tolerance = 1e-10
    rr.integrator.absolute_tolerance = 1e-12
    assert rr['GRboundN'] == rr['GRbound'] == rr['CORT'] == rr['GC'] == 0
    initial_rate = rr["GRboundN'"]
    y = np.array(rr.simulate(0, 24, 481, selections=['time', 'GR', 'GRbound', 'GRboundN', 'CORT', 'GC']))
    assert np.isfinite(y).all() and np.max(np.abs(y[:, 5])) == 0
    return initial_rate, y


def main():
    original = (ROOT/'iv/model.ant').read_text()
    results = {}
    for exit_rule in ('full_exit', 'fractional_exit'):
        for receptor in ('GRbound', 'GR'):
            s = original if exit_rule == 'full_exit' else original.replace(LOSS, '')
            if receptor == 'GR':
                s = s.replace(TRANSFER, FREE)
            rate, y = run(compile_antimony(s))
            expected = 0.0 if receptor == 'GRbound' else 0.63 * 540.7
            np.testing.assert_allclose(rate, expected, rtol=0, atol=1e-10)
            if exit_rule == 'full_exit' and receptor == 'GRbound':
                reference = y
            results[exit_rule + '_' + receptor] = dict(
                initial_nuclear_rate=rate, nuclear_at_1h=y[20, 3],
                nuclear_at_24h=y[-1, 3], corticosterone_at_24h=y[-1, 4])
    for route in ('iv', 'fast', 'slow'):
        model = ROOT/route
        source = (model/'model.ant').read_text()
        assert source.count(TRANSFER) == source.count(LOSS) == 1
        for sbml in (compile_antimony(source), (model/'model.xml').read_text()):
            rate, y = run(sbml)
            assert rate == 0
            np.testing.assert_allclose(y, reference, rtol=0, atol=1e-8)
    Path('receptor.json').write_text(json.dumps(results, indent=2, allow_nan=False)+'\n')


if __name__ == '__main__':
    main()

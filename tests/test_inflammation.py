"""Check controlled contrasts and observable behavior, independent of the plot code."""
from pathlib import Path
import json
import unittest

import numpy as np
import roadrunner

ROOT = Path(__file__).resolve().parents[1]
INDIRECT = "foteinou_2009_indirect"
STEROID = "foteinou_2009_corticosteroids"
YANG = "yang_2011_tlr4_dual_regulation"


def run(key, signals, protocol=None, **parameters):
    path = ROOT / "models" / key if protocol is None else ROOT / "protocols" / key / protocol
    sim = roadrunner.RoadRunner(str(path / "model.xml"))
    sim.integrator.relative_tolerance = 1e-9
    sim.integrator.absolute_tolerance = 1e-11
    for name, value in parameters.items():
        sim[name] = value
    return np.array(sim.simulate(0, 24, 481, selections=signals))


class InflammationTests(unittest.TestCase):
    def test_registry(self):
        modules = json.loads((ROOT / "catalog.json").read_text())["models"]
        group = {m["id"] for m in modules if m["collection"] == "inflammation"}
        self.assertTrue({INDIRECT, STEROID, YANG}.issubset(group))
        for m in modules:
            if m["id"] not in group:
                continue
            self.assertEqual(m["rate_rules"], 0)
            mod = json.loads((ROOT / m["module"]).read_text())
            self.assertEqual(m["states"], len(mod["outputs"]))
            self.assertEqual(m["study_protocols"], mod["study_protocols"])

    def test_indirect_unforced_equilibrium(self):
        result = run(INDIRECT, ["LPS", "R", "mRNA_R", "LPSR", "DRstar", "P", "A", "E"], LPS=0)
        expected = [0, 1, 1, 0, 0, 1, 1, 1]
        np.testing.assert_allclose(result, np.broadcast_to(expected, result.shape), atol=1e-8, rtol=0)

    def test_clearance_contrast(self):
        for protocol, target in [(None, 0), ("half_clearance", 1 - 3.395 / 4.5)]:
            x, y = (run(k, ["LPS", "P"], protocol) for k in (INDIRECT, STEROID))
            np.testing.assert_allclose(x[:, 0], y[:, 0], rtol=0, atol=1e-7)
            self.assertAlmostEqual(x[-1, 0], target, places=7)
            self.assertGreater(np.max(abs(x[:, 1] - y[:, 1])), .1)

    def test_ikk_activator(self):
        states = ["IRAK", "IKK", "NFkBn"]
        printed = run(YANG, states, "printed_ikk")
        self.assertGreater(printed[:, 0].max(), 0)
        np.testing.assert_allclose(printed[:, 1:], 0, atol=1e-12)
        self.assertTrue((run(YANG, states).max(axis=0) > 0).all())

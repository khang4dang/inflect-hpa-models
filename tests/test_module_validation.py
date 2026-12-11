"""Synthetic corruption checks for the package's export-consistency validator."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

import antimony
import libsbml


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_modules.py"
SPEC = importlib.util.spec_from_file_location("validate_modules", SCRIPT)
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)

SOURCE = """model synthetic()
compartment cell=1;
species X in cell;
X=1;
var k=0.1;
X'=-k*X;
pulse: at time>=2, t0=false: X=X+1;
end
"""


class ModuleValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.directory = Path(self.temp.name)
        (self.directory / "model.ant").write_text(SOURCE)
        antimony.clearPreviousLoads()
        self.assertGreaterEqual(antimony.loadAntimonyString(SOURCE), 0)
        self.document = libsbml.readSBMLFromString(antimony.getSBMLString("synthetic"))
        (self.directory / "module.json").write_text(json.dumps({"outputs": [{"id": "X"}]}))

    def tearDown(self):
        antimony.clearPreviousLoads()
        self.temp.cleanup()

    def validate(self):
        libsbml.writeSBMLToFile(self.document, str(self.directory / "model.xml"))
        return validator.validate_module(self.directory)

    def test_consistent_pair_passes(self):
        result = self.validate()
        self.assertEqual(result["status"], "pass", result)
        self.assertEqual(result["metadata_outputs_checked"], ["X"])

    def test_changed_rate_law_fails(self):
        self.document.getModel().getRule(0).setMath(libsbml.parseL3Formula("-2*k*X"))
        result = self.validate()
        self.assertEqual(result["status"], "fail")
        self.assertTrue(any("rateRule.X" in issue.get("location", "") for issue in result["issues"]))

    def test_changed_event_semantics_fails(self):
        self.document.getModel().getEvent(0).getTrigger().setPersistent(False)
        result = self.validate()
        self.assertEqual(result["status"], "fail")
        self.assertTrue(any(issue.get("location", "").endswith("trigger_flags")
                            for issue in result["issues"]))

    def test_only_initial_roundoff_is_tolerated(self):
        species = self.document.getModel().getSpecies("X")
        species.setInitialConcentration(1 + 2e-15)
        self.assertEqual(self.validate()["status"], "pass")
        species.setInitialConcentration(1.00001)
        result = self.validate()
        self.assertEqual(result["status"], "fail")
        self.assertTrue(any(issue["code"] == "initial_value_mismatch" for issue in result["issues"]))

    def test_unknown_output_fails(self):
        (self.directory / "module.json").write_text(json.dumps({"outputs": [{"id": "absent"}]}))
        result = self.validate()
        self.assertEqual(result["status"], "fail")
        self.assertTrue(any(issue["code"] == "unknown_metadata_output" for issue in result["issues"]))

    def test_nonfinite_initial_value_fails_with_json_report(self):
        self.document.getModel().getSpecies("X").setInitialConcentration(float("nan"))
        result = self.validate()
        self.assertEqual(result["status"], "fail")
        json.dumps(validator._json_safe(result), allow_nan=False)

    def test_sbml_only_global_units_are_visible(self):
        self.document.getModel().setTimeUnits("second")
        result = self.validate()
        self.assertEqual(result["status"], "pass", result)
        self.assertTrue(any(issue["location"] == "TimeUnits" for issue in result["warnings"]))


if __name__ == "__main__":
    unittest.main()

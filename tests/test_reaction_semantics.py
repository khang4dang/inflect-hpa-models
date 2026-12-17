"""Verify network roles that would be lost in a net-rate-only translation."""
from pathlib import Path
import math
import unittest

import antimony
import roadrunner
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def model_data(folder):
    root = ET.parse(ROOT / "models" / folder / "model.xml")
    for item in root.iter():
        item.tag = item.tag.split("}")[-1]
    return root.find("model")


def roles(model, reaction):
    r = model.find(f"listOfReactions/reaction[@id='{reaction}']")
    return tuple({ref.get("species") for ref in r.findall("listOf" + role + "/*")}
                 for role in ("Reactants", "Products", "Modifiers"))


class ReactionSemantics(unittest.TestCase):
    def test_rao_hormone_stimulation_and_receptor_cycle(self):
        m = model_data("rao_2017_hpa_variability")
        self.assertEqual(roles(m, "CORT_production"), (set(), {"CORT"}, {"ACTH"}))
        self.assertEqual(roles(m, "CORT_clearance"), ({"CORT"}, set(), set()))
        self.assertEqual(roles(m, "GR_CORT_binding"), ({"GR"}, {"DR"}, {"CORT"}))
        self.assertEqual(roles(m, "GR_nuclear_translocation"), ({"DR"}, {"DRN"}, set()))
        self.assertEqual(roles(m, "GR_recycling"), ({"DRN"}, {"GR"}, set()))
        self.assertEqual(roles(m, "GR_unrecycled_loss"), ({"DRN"}, set(), set()))
        self.assertEqual(roles(m, "CRH_production"), (set(), {"CRH"}, {"DRN"}))
        self.assertEqual(roles(m, "CRH_stress_production"), (set(), {"CRH"}, {"stressor", "DRN"}))
        self.assertEqual(roles(m, "light_effect_production"), (set(), {"light_effect"}, {"light4"}))
        self.assertEqual(roles(m, "light_effect_clearance"), ({"light_effect"}, set(), {"dark4"}))
        self.assertEqual(roles(m, "stress_clearance"), ({"stressor"}, set(), set()))

    def test_rao_individual_feedback_and_adrenal_response(self):
        """Use synthetic triples to test the role of each input at a fixed state."""
        folder = ROOT / "models" / "rao_2017_hpa_variability"
        antimony.clearPreviousLoads()
        self.assertGreaterEqual(antimony.loadAntimonyFile(str(folder / "model.ant")), 0,
                                antimony.getLastError())
        exported = antimony.getSBMLString(antimony.getMainModuleName())
        for name, xml in [("antimony", exported), ("sbml", (folder / "model.xml").read_text())]:
            rr = roadrunner.RoadRunner(xml)
            for k1, k2, k3, drive in [(15., .8, .45, 1.), (7., 2., .6, 1.5), (3., 4., .9, 2.)]:
                with self.subTest(format=name, triple=(k1, k2, k3), drive=drive):
                    rr.resetToOrigin()
                    rr["Kp1"], rr["Kp2"], rr["kp3"] = k1, k2, k3
                    rr["chronic_factor"] = drive
                    rr["DRN"], rr["CRH"], rr["ACTH"], rr["stressor"] = 3., 2., .7, .1
                    ongoing = .3819258416340674 * drive * k1 / (k1 + 3.)
                    self.assertAlmostEqual(rr["CRH_production"], ongoing, delta=1e-12)
                    self.assertAlmostEqual(rr["CRH_stress_production"], 4*ongoing, delta=1e-12)
                    self.assertAlmostEqual(rr["ACTH_production"],
                                           .4561193283381277 * 2 * k2 / (k2 + 3.), delta=1e-12)
                    self.assertAlmostEqual(rr["CORT_production"], .7*k3, delta=1e-12)

    def test_rao_crh_pulse_and_decay(self):
        folder = ROOT / "models" / "rao_2017_hpa_variability"
        antimony.clearPreviousLoads()
        self.assertGreaterEqual(antimony.loadAntimonyFile(str(folder / "model.ant")), 0,
                                antimony.getLastError())
        exported = antimony.getSBMLString(antimony.getMainModuleName())
        for name, xml in [("antimony", exported), ("sbml", (folder / "model.xml").read_text())]:
            rr = roadrunner.RoadRunner(xml)
            rr.integrator.relative_tolerance = 1e-10
            rr.integrator.absolute_tolerance = 1e-12
            for factor in (1, 1.5, 2):
                for dose in (1, 0.1):
                    with self.subTest(format=name, factor=factor, dose=dose):
                        rr.resetToOrigin()
                        rr["chronic_factor"] = factor
                        rr["stress_time1"] = 1.
                        if dose != 1:
                            rr["stress_amount"] = dose
                        trace = rr.simulate(0, 2, 9, selections=[
                            "time", "stressor", "DRN", "CRH_production", "CRH_stress_production"])
                        for t, pulse, nuclear, ongoing, acute in trace:
                            expected = 0. if t < 1 else dose*math.exp(-6.79*(t-1))
                            baseline = rr["kp1"]*factor*rr["Kp1"]/(rr["Kp1"]+nuclear)
                            self.assertAlmostEqual(pulse, expected, delta=1e-8)
                            self.assertAlmostEqual(ongoing, baseline, delta=1e-10)
                            self.assertAlmostEqual((ongoing+acute)/baseline, 1+40*expected, delta=1e-7)

    def test_rao_transit_and_protocols(self):
        folder = ROOT / "models" / "rao_2017_hpa_variability"
        for path in folder.rglob("model.xml"):
            with self.subTest(path=path.relative_to(folder)):
                model = model_data(path.parent)
                self.assertFalse(model.findall("listOfRules/rateRule"))
                self.assertEqual(len(model.findall("listOfEvents/event")), 6)
                n = 3 if path.parent.name == "source_three_stage" else 4
                for signal in ("light", "dark"):
                    for i in range(1, n):
                        self.assertEqual(roles(model, f"{signal}_transit_{i}{i+1}"),
                                         ({f"{signal}{i}"}, {f"{signal}{i+1}"}, set()))
                if path.parent == folder:
                    self.assertEqual(len(model.findall("listOfSpecies/species")), 17)
                    self.assertEqual(len(model.findall("listOfReactions/reaction")), 28)

    def test_pierre_enzyme_modifiers_and_opposing_transfers(self):
        m = model_data("pierre_2017_hepato_hpa_renal")
        self.assertEqual(roles(m, "HSD1_cortisone_to_cortisol"), ({"E"}, {"Fperiphery"}, {"HSD1"}))
        self.assertEqual(roles(m, "HSD2_cortisol_to_cortisone"), ({"Fperiphery"}, {"E"}, {"HSD2"}))


if __name__ == "__main__":
    unittest.main()

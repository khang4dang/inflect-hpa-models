"""Verify network roles that would be lost in a net-rate-only translation."""
from pathlib import Path
import unittest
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
        delays = {r.get("variable") for r in m.findall("listOfRules/rateRule")}
        self.assertIn("light1", delays)
        self.assertTrue(delays.isdisjoint({"ACTH", "CORT", "GR", "DR", "DRN"}))

    def test_pierre_enzyme_modifiers_and_opposing_transfers(self):
        m = model_data("pierre_2017_hepato_hpa_renal")
        self.assertEqual(roles(m, "HSD1_cortisone_to_cortisol"), ({"E"}, {"Fperiphery"}, {"HSD1"}))
        self.assertEqual(roles(m, "HSD2_cortisol_to_cortisone"), ({"Fperiphery"}, {"E"}, {"HSD2"}))


if __name__ == "__main__":
    unittest.main()

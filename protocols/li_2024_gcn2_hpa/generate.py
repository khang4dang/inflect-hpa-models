"""Generate Li 2024 nominal and dark-pulse protocols from the literal reaction models.

Run this script from the repository root. With no arguments all three pairs are
written. Supply protocol directory names to regenerate individual pairs.
"""
from pathlib import Path
import re
import sys
import antimony

ROOT = Path("models/li_2024_gcn2_hpa/variants")
OUTPUT = Path(__file__).resolve().parent
TEMPLATES = {
    "baseline": ROOT / "full500/literal_supplement_combined/model.ant",
    "small_baseline": ROOT / "small_events/literal_supplement_stress_pulse/model.ant",
    "dd_stress": ROOT / "small_events/literal_supplement_stress_pulse/model.ant",
}


def generate(protocol):
    pulse = protocol == "dd_stress"
    expected_cells = 500 if protocol == "baseline" else 3
    source = TEMPLATES[protocol].read_text()
    assert source.count("_Bmal1_mRNA_transcription:") == expected_cells
    assert "p0_k4b+cell0_nuclear_PER_CRY^p0_r" in source
    source = source.split("\nat(time>=", 1)[0]
    source = source.replace("model li_network()", f"model li2024_{protocol}()")
    # Use one editable feedback coefficient shared across the population.
    source, count = re.subn(r"^p\d+_kfb=[0-9.]+;\n", "", source, flags=re.M)
    assert count == expected_cells
    source, count = re.subn(r"\bp\d+_kfb\b", "kfb", source)
    assert count == expected_cells
    if pulse:
        # Supplement section 1.2.2 sets DD, pulse duration and relative strength.
        # Hour 18 and the feedback value are illustrative settings for one trial.
        source = source.replace("light_input=1.0;", "light_input=0;")
        schedule = """
// One pulse in constant darkness. Time and pulse duration are in hours.
kfb=0.05;
pulse_start=18;
pulse_duration=3;
pulse_strength=5;
stress_on: at(time>=pulse_start), t0=false: stress_input=pulse_strength;
stress_off: at(time>=pulse_start+pulse_duration), t0=false: stress_input=1;
"""
    else:
        schedule = """
// Table S1 row 13. Stress remains at 1. Dawn is at hour zero.
kfb=0;
var next_switch=12;
light_switch: at(time>=next_switch), t0=false: light_input=1-light_input, next_switch=next_switch+12;
"""
    source = source + "\n" + schedule + "end\n"
    antimony.clearPreviousLoads()
    if antimony.loadAntimonyString(source) < 1:
        raise RuntimeError(antimony.getLastError())
    xml = antimony.getSBMLString(None)
    assert xml.count("<species ") == expected_cells*11+7
    target = OUTPUT/protocol
    target.mkdir(exist_ok=True)
    (target/"model.ant").write_text(source)
    (target/"model.xml").write_text(xml)
    print(f"{protocol} generated", flush=True)


if __name__ == "__main__":
    for protocol in sys.argv[1:] or TEMPLATES:
        generate(protocol)

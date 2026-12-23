"""Study registry and controlled contrasts for the systemic inflammation collection.

Run this script to rebuild each contrast from its default reaction model.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
INDIRECT = "foteinou_2009_indirect"
STEROID = "foteinou_2009_corticosteroids"
TLR4 = "yang_2011_tlr4_dual_regulation"

# Each named experiment changes only the listed settings in the original model.
CONTRASTS = {
    INDIRECT: ("half_clearance", {"k_lps_2": (6.79, 3.395)}),
    STEROID: ("half_clearance", {"k_lps2": (6.79, 3.395)}),
    TLR4: ("printed_ikk", {"drive_IRAK": (1, 0), "drive_IKK": (0, 1)}),
}
OUTPUTS = {
    INDIRECT: "LPS mRNA_R R LPSR DRstar P A E".split(),
    STEROID: "LPS R LPSR mRNA_R IKK NFkBn mRNA_IkBa IkBa P A E Rm GR DR DRN".split(),
    TLR4: ("LPS R LPSR mRNA_R IKK NFkBn mRNA_IkBa IkBa P A E F Rm RF FR FR_N "
           "EPI REPI EPIR cAMP IRAK mRNA_IRAKM IRAKM PI3K Akt").split(),
}


def contrast_source(key):
    source = (ROOT / "models" / key / "model.ant").read_text()
    name, changes = CONTRASTS[key]
    # Preserve the model equations, names, state order and sampling conventions.
    source = re.sub(r"(?m)^//[^\n]*\n", "", source, count=0)
    source = f"// {key} study contrast: {name}. See ../README.md. Time in hours.\n" + source
    for param, (original, new) in changes.items():
        pattern = rf"\b{param}\s*=\s*([0-9.]+);"
        values = re.findall(pattern, source)
        if len(values) != 1 or float(values[0]) != original:
            raise ValueError(f"Unexpected source value for {param} in {key}")
        source = re.sub(pattern, f"{param} = {new};", source)
    return source


def write_contrasts():
    import antimony

    for key, (name, _) in CONTRASTS.items():
        folder = ROOT / "protocols" / key / name
        folder.mkdir(parents=True, exist_ok=True)
        source = contrast_source(key)
        antimony.clearPreviousLoads()
        if antimony.loadAntimonyString(source) < 1:
            raise RuntimeError(antimony.getLastError())
        (folder / "model.ant").write_text(source)
        (folder / "model.xml").write_text(antimony.getSBMLString(antimony.getMainModuleName()))
        print(key, name)


if __name__ == "__main__":
    write_contrasts()

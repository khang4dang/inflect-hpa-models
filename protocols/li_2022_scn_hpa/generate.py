"""Set both the initial light and the recurring dawn intensity to zero."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL = HERE.parents[1]/"models"/HERE.name


def dark(source, extension):
    text = source.read_text()
    for name in ("light_intensity", "light"):
        assignment = f"{name}=1;" if extension=="ant" else f'parameter id="{name}" value="1"'
        if text.count(assignment) != 1:
            raise ValueError(f"Expected one {name} in {source}")
        text = text.replace(assignment, assignment.replace("1", "0"))
    return text.replace("fixed_ld12", "fixed_dd").replace("LD12;", "constant darkness;")


if __name__ == "__main__":
    for label, source in [("darkness", MODEL/"model"), ("small_darkness", MODEL/"examples/small")]:
        out = HERE/label
        out.mkdir(exist_ok=True)
        for ext in ["ant","xml"]:
            (out/f"model.{ext}").write_text(dark(source.with_suffix("."+ext),ext))

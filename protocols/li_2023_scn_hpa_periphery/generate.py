"""Regenerate the Li 2023 sensitivity pairs from the repository root.

The only change to each source file is the peripheral PER/CRY exponent
in Per/Cry transcription. The paired MathML retains the source units.
"""
import re
import sys
from pathlib import Path

MODEL = Path('models/li_2023_scn_hpa_periphery')
HERE = Path(__file__).resolve().parent
SOURCES = {'hill9': (MODEL,1000), 'small_hill9': (MODEL/'variants/small_verified/LD12',3)}
ANT = re.compile(r'(\(peripheral_(\d+)_PERCRYN/0\.56\)\^)8\b')
XML = re.compile(r'(<power/>\s*<apply>\s*<divide/>\s*'
                 r'<ci>\s*peripheral_(\d+)_PERCRYN\s*</ci>\s*'
                 r'<cn[^>]*>\s*0\.56\s*</cn>\s*</apply>\s*<cn[^>]*>\s*)8(?=\s*</cn>)')


def transformed(name,ext):
    directory, count = SOURCES[name]
    source = (directory/f'model.{ext}').read_text()
    pattern = {'ant': ANT, 'xml': XML}[ext]
    matches = list(pattern.finditer(source))
    assert [int(m.group(2)) for m in matches] == list(range(count))
    for match in matches:
        reaction = f'peripheral_{match.group(2)}_PerCry_mRNA_transcription'
        start = source.rfind('\n' if ext=='ant' else '<reaction ',0,match.start())
        assert start>=0 and reaction in source[start:match.start()]
    return pattern.sub(lambda m: m.group(1)+'9',source)


if __name__=='__main__':
    for name in sys.argv[1:] or SOURCES:
        dest = HERE/name
        dest.mkdir(exist_ok=True)
        for ext in ('ant','xml'):
            (dest/f'model.{ext}').write_text(transformed(name,ext))

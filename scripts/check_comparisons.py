"""Check published figure coverage, replication panels, tables and local links."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Main, supplemental, appendix, tables and figures without a simulation panel.
PAPERS = {
    'Foteinou2009Indirect': (13, 0, 0, 2, {'1','2','3','4','5','6'}),
    'Foteinou2009Corticosteroids': (13, 0, 0, 1, {'1'}),
    'Yang2011TLR4': (10, 0, 0, 2, {'1','3'}),
    'Rao2017': (13, 3, 0, 3, {'1','2'}),
    'Rao2018': (9, 10, 0, 1, {'1'}),
    'Rao2019': (5, 3, 0, 4, {'1','5'}),
    'Scherholz2020': (10, 7, 0, 1, {'1'}),
    'Pierre2017': (8, 12, 0, 4, {'1'}),
    'Li2021': (12, 0, 0, 1, {'1'}),
    'Li2022': (10, 0, 0, 2, {'1'}),
    'Li2023': (8, 7, 0, 3, {'1','S5'}),
    'Li2024': (9, 0, 0, 1, {'1'}),
    'Lu2024': (7, 3, 1, 2, {'1'}),
}


def check_links(path):
    for link in re.findall(r'\]\((?!https?://|#)([^)]+)\)', path.read_text()):
        dest = (path.parent / link.split('#')[0]).resolve()
        if not dest.is_relative_to(ROOT) or not dest.exists():
            raise ValueError(f'Broken link in {path}: {link}')
        if dest.suffix == '.png':
            with dest.open('rb') as stream:
                if stream.read(8) != b'\x89PNG\r\n\x1a\n':
                    raise ValueError(f'Invalid PNG: {dest}')


def main():
    catalog = json.loads((ROOT/'catalog.json').read_text())['models']
    index = ROOT / 'docs/COMPARISONS.md'
    for f in (index, ROOT/'docs/INFLAMMATION.md', ROOT/'docs/REMAINING_CHECKS.md', ROOT/'README.md', ROOT/'docs/PAPER_REVIEW.md', ROOT/'docs/VERIFICATION.md', ROOT/'protocols/README.md', ROOT/'docs/MODULE_INTERFACE.md'):
        check_links(f)
    if set(PAPERS) != {row['name'] for row in catalog}:
        raise ValueError('Catalog and review inventory differ')
    totals = dict(originals=0, plotted=0, without_simulation=0, tables=0)
    for row in catalog:
        key = row['name']
        folder = ROOT / row['path']
        page = folder / 'COMPARISON.md'
        for f in (page, folder/'MODEL_CARD.md', folder/'REMAINING_CHECKS.md', ROOT/'protocols'/row['id']/'README.md', *(folder/'comparison').glob('*.md')):
            check_links(f)
        if f"../{row['path']}/COMPARISON.md" not in index.read_text():
            raise ValueError(f'{key} missing from the index')
        main, supp, appendix, tables, diagrams = PAPERS[key]
        expected = {prefix + str(n) for prefix,count in [('',main),('S',supp),('A',appendix)]
                    for n in range(1,count+1)}
        md = page.read_text()
        originals = re.findall(r'!\[Original Figure ([SA]?\d+)\]\(',md)
        plotted = set(re.findall(r'comparison/simulation_fig([SA]?\d+)[a-z]?\.png',md))
        headers = re.findall(r'^#{2,3} (?:Supplementary )?(?:[Tt]able [S0-9]|parameter table)',md,re.M)
        if len(originals) != len(expected) or set(originals) != expected:
            raise ValueError(f'{key} missing or duplicate originals: {expected ^ set(originals)}')
        if plotted != expected - diagrams:
            raise ValueError(f'{key} unexpected simulation coverage: {plotted ^ (expected - diagrams)}')
        if len(headers) != tables:
            raise ValueError(f'{key} table count {len(headers)} should be {tables}')
        totals['originals'] += len(originals)
        totals['plotted'] += len(plotted)
        totals['without_simulation'] += len(diagrams)
        totals['tables'] += len(headers)
        print(key, len(originals), 'figures,', len(headers), 'tables')
    print(totals)


if __name__ == '__main__':
    main()

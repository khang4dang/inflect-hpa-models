"""Convert Li 2023 Supplementary Table 2 into 175 schedule rows.

Download the original XLSX workbook from https://doi.org/10.25384/sage.23826558
and run python read_table2.py sj-xlsx-2-*.xlsx > schedules.csv
"""
import argparse
import csv
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile


def read_workbook(path):
    """Read the original shared-string worksheet without Excel dependencies."""
    with ZipFile(path) as book:
        strings = [''.join(item.itertext()) for item in ET.fromstring(book.read('xl/sharedStrings.xml'))]
        sheet = ET.fromstring(book.read('xl/worksheets/sheet1.xml'))
    rows = []
    for row in sheet.findall('.//{*}row'):
        fields = []
        for cell in row.findall('{*}c'):
            value = cell.findtext('{*}v')
            if value is not None:
                fields.append(strings[int(value)] if cell.get('t') == 's' else value)
        if fields:
            rows.append(fields)
    return rows


def schedules(path):
    rows = read_workbook(path)
    if len(rows) != 49:
        raise ValueError('Expected seven blocks with five rows and two headers each')
    for start in range(0, 49, 7):
        header, *grid, footer = rows[start:start+7]
        if len(header) != 2 or not header[0].startswith('Phase shift') or not header[1].startswith('Transition time'):
            raise ValueError('Missing phase or transition heading')
        crossing = int(re.search(r'(\d+)\s*h\b', header[0]).group(1))
        if 'delay' in header[0]:
            crossing *= -1
        if footer != [f'PP_A {h}' for h in range(8, 17, 2)] * 2:
            raise ValueError('Unexpected origin columns')
        for destination, row in zip(range(16, 7, -2), grid):
            if len(row) != 12 or row[0] != row[6] or row[0] != f'PP_B {destination}':
                raise ValueError('Unexpected destination rows')
            for i, origin in enumerate(range(8, 17, 2)):
                yield origin, destination, crossing, float(row[1+i]), int(row[7+i])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('workbook', type=Path)
    data = list(schedules(parser.parse_args().workbook))
    if {r[2] for r in data} != {-3, 3, -6, 6, -9, 9, 12}:
        raise ValueError('Incomplete schedule grid')
    output = csv.writer(sys.stdout)
    output.writerow(['photoperiod_origin', 'photoperiod_destination',
                     'advance_h_12_ambiguous', 'phase_shift_raw', 'transition_days'])
    output.writerows(data)

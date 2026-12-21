"""Build the three Lu 2024 weekly temperature schedules from the nominal cell."""
import argparse
from pathlib import Path
import antimony

HERE = Path(__file__).resolve().parent
SCHEDULES = (6, 5, 3)
EVENT = 'temperature_switch: at (time >= next_switch), t0=false: T = 74-T, next_switch = next_switch+12;'


def profile(nominal, days):
    """Use the right-hand temperature on each half-day of the absolute week."""
    if nominal.count(EVENT) != 1 or nominal.count('lu2024_temperature_nominal()') != 1:
        raise ValueError('Unexpected nominal temperature protocol')
    event = f"""// Lu et al. 2024, Figure 7. Nominal cell, {days} reversed and {7-days} normal days.
  // The week starts at hour 0. At 2,400 h the week is already two days old.
  // Switch values are the right-hand limits of the source square waves.
  reversed_days = {days};
  reversed_days has dimensionless;
  temperature_switch: at (time >= next_switch), t0=false: T = 37 + piecewise(1.5, next_switch - 24*floor(next_switch/24) < 12, -1.5) * piecewise(-1, next_switch >= 2400 && next_switch - 168*floor(next_switch/168) < 24*reversed_days, 1), next_switch = next_switch+12;"""
    return nominal.replace('lu2024_temperature_nominal()', f'lu2024_weekly_{days}_{7-days}()').replace(EVENT, event)


def compile_antimony(text):
    antimony.clearPreviousLoads()
    if antimony.loadAntimonyString(text) < 0:
        raise ValueError(antimony.getLastError())
    xml = antimony.getSBMLString(antimony.getMainModuleName())
    if not xml:
        raise ValueError(antimony.getLastError())
    return xml


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', type=Path, default=HERE.parents[1]/'models'/HERE.name, help='Nominal model directory')
    base = parser.parse_args().base
    nominal = (base/'model.ant').read_text()
    for days in SCHEDULES:
        ant = profile(nominal, days)
        xml = compile_antimony(ant)
        directory = HERE/f'weekly_{days}_{7-days}'
        directory.mkdir(exist_ok=True)
        (directory/'model.ant').write_text(ant)
        (directory/'model.xml').write_text(xml)


if __name__ == '__main__':
    main()

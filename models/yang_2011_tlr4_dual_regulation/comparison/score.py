"""Compare simulated outputs with digitized Yang figure readings.

Use readings.json by default or supply a separate set. Figure 2 lines use
state,status,time_h,value. Figures 4–10 use figure,panel,branch,status,
time_or_delay_h,value. Branch is solid, dashed or ratio. Calibration symbols
are a JSON list of state,time_h,value records with null for unreadable points.
"""
from pathlib import Path
import csv
import json
import numpy as np
from panels import BASE, PANELS, curves, nominal


def compare(rows, x, y, limits, calibration=False):
    used = [(t,v) for t,v in rows if v is not None]
    result = dict(n=len(used),rmse_over_span=None,max_over_span=None,status='insufficient')
    if not used:
        return result
    t,v = np.array(used,dtype=float).T
    if t.min() < x[0] or t.max() > x[-1]:
        raise ValueError('Source time outside the model time range')
    delta=(np.interp(t,x,y)-v)/(limits[1]-limits[0])
    rmse=float(np.sqrt(np.mean(delta**2)))
    maximum=float(np.max(abs(delta)))
    result.update(rmse_over_span=rmse,max_over_span=maximum)
    if (len(used)==len(rows) if calibration else len(np.unique(t))>=8):
        result['status']='pass' if rmse<=.05 and maximum<=.10 else 'fail'
    return result


def evaluate(traces,summary,files):
    if files:
        f2, calibration, other = files
        points = {'figure2':{}, 'calibration':{}, 'interventions':{}}
        for file, section, column in [(f2,'figure2','time_h'),(other,'interventions','time_or_delay_h')]:
            with file.open() as stream:
                for row in csv.DictReader(stream):
                    if row['status'] != 'resolved':
                        continue
                    key = row['state'] if section == 'figure2' else f"F{row['figure']}_{row['panel']}_{row['branch']}"
                    points[section].setdefault(key, []).append([float(row[column]),float(row['value'])])
        for row in json.loads(calibration.read_text()):
            points['calibration'].setdefault(row['state'], []).append([row['time_h'],row['value']])
    else:
        points = json.loads(Path(__file__).with_name('readings.json').read_text())
    report={'figure2':{},'calibration':{},'interventions':{}}
    # The source comparison uses the 0.05 h grid, every second replay sample.
    d=traces['nominal']
    for key,limits in BASE.items():
        x,y=d['time'][::2],nominal(d,key)[::2]
        rows=points['figure2'].get(key,[])
        report['figure2'][key]=compare(rows,x,y,limits)
        marks=points['calibration'].get(key,[])
        if marks:
            report['calibration'][key]=compare(marks,x,y,limits,True)
            report['calibration'][key]['expected']=len(marks)
    for figure,panels in PANELS.items():
        for key,limits in panels.items():
            if key.startswith('ratio'):
                data={'ratio':(summary['delay_hours'],summary['peak_ratios'])}
            else:
                state,solid,dashed=curves(figure,key)
                data={branch:(traces[run]['time'][::2],traces[run][state][::2])
                      for branch,run in [('solid',solid),('dashed',dashed)]}
            for branch,(x,y) in data.items():
                rows=points['interventions'].get(f'F{figure}_{key}_{branch}',[])
                report['interventions'][f'F{figure}_{key}_{branch}']=compare(rows,x,y,limits)
    return report

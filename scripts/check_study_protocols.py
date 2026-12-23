"""Verify the paired study protocols. Run from the repository root.

The three full-network reaction trajectories have study-specific check.py
scripts. Full-file Antimony and SBML comparisons take several minutes.
"""
import argparse
import shutil
import tempfile
import json
import xml.etree.ElementTree as ET
from pathlib import Path
import antimony
import numpy as np

from smoke_models import simulate
from validate_modules import validate_module

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT/'protocols'
LARGE = {'darkness':6407, 'hill9':13411, 'baseline':5507}
HOURS = {'half_clearance':24,'printed_ikk':24,'noon_acth':4824,'noon_stress':4824,'diurnal':2028,'oral':2472,
         'periodic_clearance':2400,'small_restoration':1704,'small_darkness':49,
         'small_hill9':61,'small_baseline':48,'dd_stress':48,'day200':7200}
DEFAULT = {'scherholz_2020':4800,'lu_2024':6000,'li_2021':2880,'pierre_2017':72}
SEASON = {'spring_hsd1_off':(6,18,1),'winter':(8,16,1.5),'summer':(4,20,.75),'autumn':(7,17,1.2)}
SIGNALS = {'small_restoration':['kv'], 'small_darkness':['light'],
           'dd_stress':['light_input','stress_input'], 'small_baseline':['light_input','stress_input']}


def schedule_test(group, name, y, x):
    t = y['time']
    # Check strictly inside intervals so endpoint conventions cannot change the result.
    if name == 'half_clearance':
        k = 'k_lps_2' if group.endswith('indirect') else 'k_lps2'
        assert x[k] == 3.395
        expected = 1.105 / (4.5 - 3.395*np.exp(-1.105*t))
        np.testing.assert_allclose(y['LPS'], expected, atol=1e-7, rtol=0)
    elif name == 'printed_ikk':
        assert x['drive_IKK'] == 1 and x['drive_IRAK'] == 0
        assert np.max(y['IRAK']) > 0
        np.testing.assert_allclose(y['IKK'], 0, atol=1e-12)
    elif name in SEASON:
        dawn,dusk,n = SEASON[name]
        ix=(t%1==.5)
        hour=t[ix]%24
        np.testing.assert_equal(y['light_input'][ix], (hour>=dawn)&(hour<dusk))
        assert x['nseason']==n
        if name=='spring_hsd1_off':
            assert x['k8a']==0
    elif name=='noon_acth':
        i=4812*4
        assert y['ACTH'][i]-y['ACTH'][i-1] > .4 and x['ACTH_amount']==.5
    elif name=='noon_stress':
        np.testing.assert_allclose(y['stressor'][4812*4+1], np.exp(-6.79*.25),rtol=1e-6)
    elif name=='diurnal':
        assert y['CRH'][8000]-y['CRH'][7999] > .4
    elif name=='oral':
        assert y['GIT'][4*2424-1]==0 and x['dose_time']==2424
        for hour in [2424,2448]:
            np.testing.assert_allclose(y['GIT'][4*hour+1], np.exp(-.42*.25),rtol=1e-6)
    elif group.startswith('scherholz_'):
        depot='GC' if name=='iv' else 'GC_GIT'
        assert y[depot][9601]>.8 and y[depot][9599]==0
    elif name=='small_restoration':
        ix=(t%1==.5)
        np.testing.assert_equal(y['kv'][ix],1.8*((t[ix]>=400)&(t[ix]<1600)))
    elif name=='small_darkness':
        assert not np.any(y['light'])
    elif name=='dd_stress':
        ix=t%1==.5
        assert not np.any(y['light_input'])
        np.testing.assert_equal(y['stress_input'][ix],1+4*((t[ix]>18)&(t[ix]<21)))
    elif name=='small_baseline':
        ix=t%1==.5
        np.testing.assert_equal(y['light_input'][ix],t[ix]%24<12)
        assert x['kfb']==0
    elif group.startswith('lu_'):
        days=int(name.split('_')[1])
        ix=t%1==.5
        h=t[ix]
        np.testing.assert_equal(y['T'][ix], np.where((h%24<12)^((h>=2400)&(h%168<24*days)),38.5,35.5))


def check(folder, cached=None):
    name=folder.name
    group=folder.parent.name
    key=folder.relative_to(BASE).as_posix()
    print(key,flush=True)
    if cached:
        import hashlib
        for kind,suffix in [('antimony','ant'),('sbml','xml')]:
            assert cached['sha256'][kind]==hashlib.sha256((folder/f'model.{suffix}').read_bytes()).hexdigest()
        assert cached['module']==key
        result=cached
    else:
        result=validate_module(folder,label=key,require_metadata=False)
    if result['status']!='pass' or not result['counts']['reactions']:
        raise ValueError(result)
    root = ET.parse(folder/'model.xml').getroot()
    assert (root.get('level'),root.get('version'))==('3','2')
    states=[s.attrib['id'] for s in root.findall('./{*}model/{*}listOfSpecies/{*}species')]
    rules=[s.attrib['variable'] for s in root.findall('.//{*}rateRule')]
    states.extend(r for r in rules if r not in states)
    result['rate_rules']=rules
    result['states']=len(states)
    if name in LARGE:
        assert len(states)==LARGE[name]
        evidence=json.loads((folder.parent/'checks.json').read_text())[name]
        assert evidence['states']==len(states)
        result['full_network_check']=group+'/checks.json'
        return result
    settings={p.get('id'):float(p.get('value','nan')) for p in root.findall('./{*}model/{*}listOfParameters/{*}parameter')}
    selections=['time']+states+SIGNALS.get(name,[])
    if name in SEASON:
        selections+=['light_input']
    if group.startswith('lu_'):
        selections+=['T']
    hours=HOURS.get(name) or next(h for k,h in DEFAULT.items() if group.startswith(k))
    params={'pulse_hour':2000} if name=='diurnal' else {}
    assert len(set(selections))==len(selections)
    antimony.clearPreviousLoads()
    if antimony.loadAntimonyString((folder/'model.ant').read_text())<1:
        raise ValueError(antimony.getLastError())
    a=simulate(antimony.getSBMLString(None),hours,selections,params)
    b=simulate(str(folder/'model.xml'),hours,selections,params)
    gap=float(np.max(abs(a-b)/(1+abs(b))))
    assert gap < 1e-7
    schedule_test(group,name,dict(zip(selections,b.T)),settings)
    result['trajectory']=dict(hours=hours,samples=len(a),max_scaled_difference=gap,overrides=params)
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=ROOT/'docs/study_protocols.json')
    parser.add_argument('--large-reports',type=Path,help='Reuse full-file results only after both digests match')
    args=parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        example=ROOT/'models/li_2022_scn_hpa/examples'
        for ext in ('ant','xml'):
            shutil.copy(example/('small.'+ext),Path(tmp)/('model.'+ext))
        sample=validate_module(tmp,label='li_2022_scn_hpa/examples/small',require_metadata=False)
        assert sample['status']=='pass'
        (args.output.parent/'example_check.json').write_text(json.dumps(sample,indent=2,ensure_ascii=False)+'\n')
    results=[]
    for folder in sorted(set(f.parent for ext in ('ant','xml') for f in BASE.rglob('model.'+ext))):
        cached=None
        if args.large_reports and folder.name in LARGE:
            cached=json.loads((args.large_reports/(folder.name+'.json')).read_text())
        results.append(check(folder,cached))
    report=dict(status='pass',pairs=len(results),trajectory_tolerance=1e-7,protocols=results)
    args.output.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')

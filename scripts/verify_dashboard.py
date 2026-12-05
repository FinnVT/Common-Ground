"""Independent source-fidelity and package checks (no browser dependencies)."""
import csv,json,math,random,re
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def read(p,key):
    with p.open() as f: return {r[key].split('.')[0].zfill(11):r for r in csv.DictReader(f)}
web=read(ROOT/'docs/data/tracts.csv','id')
source=read(ROOT/'data/processed/tract_food_access_health_merged.csv','geoid')
raw=read(ROOT/'data/raw/cdc_places_2025.csv','TractFIPS')
assert web.keys()==source.keys()
num=lambda x:float(x) if x else None
for key in random.Random(42).sample(sorted(web),20):
    w,s,r=web[key],source[key],raw[key]
    for measure,field in [('diabetes','DIABETES'),('obesity','OBESITY'),('heart','CHD')]:
        assert num(w[measure])==num(s[field+'_CrudePrev'])==num(r[field+'_CrudePrev'])
        ci=re.findall(r'\d+(?:\.\d+)?',r[field+'_Crude95CI'])
        assert [num(w[measure+'Low']),num(w[measure+'High'])]==([float(x) for x in ci] if ci else [None,None])
    assert num(w['poverty'])==num(s['PovertyRate'])
    assert w['county']==key[:5]
for w in web.values():
    if w['vehicle']: assert 0<=float(w['vehicle'])<=100
    if w['vehicleInvalid']=='1': assert not w['vehicle']
assert sum(w['vehicleInvalid']=='1' for w in web.values())==40
cohort=[w for w in web.values() if w['unpopulated']=='0.0' and w['institution']=='0.0' and all(w[k] for k in ['diabetes','obesity','poverty'])]
assert len(cohort)==77137
for st in ['KY','PA']: assert all(not w['diabetes'] for w in web.values() if w['state']==st)
audit=json.loads((ROOT/'docs/data/audit.json').read_text())
for g in audit['groupMeans']:
    rows=[w for w in cohort if float(w['lowIncome'])==g['lowIncome'] and float(w['lowAccess'])==g['lowAccess']]
    assert len(rows)==g['n']
    assert math.isclose(sum(float(w['diabetes']) for w in rows)/len(rows),g['diabetes'],abs_tol=1e-10)
html=(ROOT/'docs/index.html').read_text()
for path in re.findall(r'(?:src|href)="([^"#]+)"',html):
    if not path.startswith('http'): assert (ROOT/'docs'/path.split('?')[0]).is_file(),path
mapdata=json.loads((ROOT/'docs/data/counties-10m.json').read_text())
assert mapdata['type']=='Topology' and len(mapdata['objects']['counties']['geometries'])>3000
countyids={g['id'] for g in mapdata['objects']['counties']['geometries']}
unmapped=sorted({w['county'] for w in web.values()}-countyids)
result={'sourceSpotChecks':20,'uniqueTracts':len(web),'defaultCohort':len(cohort),'invalidVehicleRatiosFlagged':40,'unmappedCountyIds':unmapped,'analyticalStateUnits':len({w['state'] for w in cohort}),'result':'PASS'}
print(json.dumps(result,indent=2))
(ROOT/'output').mkdir(exist_ok=True)
(ROOT/'output/dashboard-verification.json').write_text(json.dumps(result,indent=2)+'\n')

"""Reproducible, standard-library-only export; run from any directory."""
import csv, json, re, math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/data'
OUT.mkdir(parents=True,exist_ok=True)
def number(s):
    try:
        v=float(s)
        return v if math.isfinite(v) else None
    except (ValueError,TypeError): return None
with (ROOT/'data/raw/cdc_places_2025.csv').open() as f:
    raw={r['TractFIPS'].split('.')[0].zfill(11):r for r in csv.DictReader(f)}
fields={'diabetes':'DIABETES_CrudePrev','obesity':'OBESITY_CrudePrev','heart':'CHD_CrudePrev','poverty':'PovertyRate','income':'MedianFamilyIncome','households':'OHU2020','noVehicleCount':'TractHUNV','population':'POP2020','urban':'Urban','lowIncome':'LowIncomeTracts','lowAccess':'SD_SRAM_LA1and10','lila':'SD_SRAM_LILATracts_1And10','institution':'high_group_quarters_flag','unpopulated':'is_unpopulated'}
rows=[]
invalid_vehicle=0
with (ROOT/'data/processed/tract_food_access_health_merged.csv').open() as f:
    for r in csv.DictReader(f):
        g=r['geoid'].zfill(11)
        row={'id':g,'state':r['StateAbbr'],'stateName':r['StateDesc'],'county':g[:5],'countyName':r['CountyName']}
        row.update({k:number(r[v]) for k,v in fields.items()})
        row['vehicle']=round(row['noVehicleCount']/row['households']*100,8) if row['households'] and row['noVehicleCount'] is not None else None
        row['vehicleInvalid']=int(row['vehicle'] is not None and not 0 <= row['vehicle'] <= 100)
        if row['vehicleInvalid']:
            invalid_vehicle+=1
            row['vehicle']=None
        for key,source in [('diabetes','DIABETES'),('obesity','OBESITY'),('heart','CHD')]:
            ci=[float(x) for x in re.findall(r'\d+(?:\.\d+)?',raw[g].get(source+'_Crude95CI',''))]
            row[key+'Low'],row[key+'High']=(ci if len(ci)==2 else [None,None])
            assert row[key]==number(raw[g][source+'_CrudePrev'])
        rows.append(row)
assert len(rows)==82646 and len({r['id'] for r in rows})==len(rows)
with (OUT/'tracts.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
valid=[r for r in rows if not r['unpopulated'] and not r['institution'] and all(r[k] is not None for k in ['diabetes','obesity','poverty'])]
stats={'invalidVehicleRates':invalid_vehicle,'joinedTracts':len(rows),'defaultTracts':len(valid),'excludedDefault':len(rows)-len(valid),'states':len({r['state'] for r in rows}),'groupMeans':[]}
for income in [0,1]:
    for access in [0,1]:
        g=[r for r in valid if r['lowIncome']==income and r['lowAccess']==access]
        stats['groupMeans'].append({'lowIncome':income,'lowAccess':access,'n':len(g),'diabetes':sum(r['diabetes'] for r in g)/len(g)})
(OUT/'audit.json').write_text(json.dumps(stats,indent=2)+'\n')
print(json.dumps(stats,indent=2))

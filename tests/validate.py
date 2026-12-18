"""Run from repository root with path to the Microsoft json-schemas checkout and theme schema."""
import json,re,sys,base64,csv,hashlib
from pathlib import Path
import pandas as pd
from referencing import Registry,Resource
from referencing.jsonschema import DRAFT7
from jsonschema import Draft7Validator
read=lambda p:json.loads(Path(p).read_text(encoding='utf-8-sig'))
reg=Registry()
for f in (Path(sys.argv[1])/'fabric').rglob('schema*.json'):
    s=read(f)
    if '$id' not in s: continue
    for url in {s['$id'],'https://developer.microsoft.com/json-schemas/'+f.relative_to(sys.argv[1]).as_posix()}:
        reg=reg.with_resource(url,Resource.from_contents(s,default_specification=DRAFT7))
root=Path('powerbi')
count=0;bad=0
for f in sorted(root.rglob('*')):
    if not f.is_file() or f.suffix not in ['.json','.pbip','.pbir','.pbism']:continue
    data=read(f)
    if '$schema' not in data:continue
    count+=1
    for e in Draft7Validator(reg.contents(data['$schema']),registry=reg).iter_errors(data):
        if bad<8:print(f,e.json_path,e.message[:200])
        bad+=1
print(count,'schema documents checked, errors',bad)
theme=read(root/'Loom.json')
for e in Draft7Validator(read(sys.argv[2])).iter_errors(theme):
    print(e.json_path,e.message[:200]);bad+=1
assert not bad
print('Theme PASS')
rep=root/read(root/'Loom.pbip')['artifacts'][0]['report']['path']
sm=rep/read(rep/'definition.pbir')['datasetReference']['byPath']['path']
model=read(sm/'model.bim')['model']
refs={};frames={}
for t in model['tables']:
    k=t['name']; refs[k]={x['name'] for x in t['columns']+t.get('measures',[])}
    m='\n'.join(t['partitions'][0]['source']['expression'])
    assert m==Path('docs/queries/'+k+'.pq').read_text()
    raw=json.loads(base64.b64decode(''.join(re.findall(r'"([A-Za-z0-9+/=]+)"',m.split('Rows =')[0]))))
    if k!='Metrics':
        fname='data/'+k+'.csv'
        with open(fname) as src:
            cols,*payload=csv.reader(src)
            assert payload==raw and cols==[x['name'] for x in t['columns']]
        frames[k]=pd.read_csv(fname)
for r in model['relationships']:
    fk=frames[r['fromTable']][r['fromColumn']];pk=frames[r['toTable']][r['toColumn']]
    assert pk.is_unique and pk.notna().all() and fk.isin(pk).all() and r['isActive'] and r['crossFilteringBehavior']=='oneDirection'
for k,keys in [('Trade',['DateKey','Market','Identity']),('Cohort',['Market','Depth','Band'])]:assert not frames[k].duplicated(keys).any()
assert len(frames['Calendar'])==730
print('Embedded rows, keys, relationship directions PASS')
for t in model['tables']:
    for m in t.get('measures',[]):
        for table,k in re.findall(r"(?:'([^']+)')?\[([^\]]+)\]",m['expression']):
            assert k in refs[table or 'Metrics'],(k,table)
print('DAX references PASS')
for res in read(rep/'definition/report.json')['resourcePackages']:
    for item in res['items']:
        obj=read(rep/'StaticResources'/res['name']/item['path'])
        if item['type']=='CustomTheme':assert obj==theme
p=rep/'definition/pages';order=read(p/'pages.json')['pageOrder']
n=0;binding=0
for page in order:
    f=p/page;meta=read(f/'page.json');vis=[];ids=set()
    for path in f.glob('visuals/*/visual.json'):
        v=read(path);ids.add(v['name']);z=v['position'];n+=1
        x,y,w,h=[z[k] for k in ['x','y','width','height']]
        assert x>=0 and y>=0 and x+w<=1600 and y+h<=900
        for a,b,c,d in vis:assert x+w<=a or x>=c or y+h<=b or y>=d
        vis.append((x,y,x+w,y+h))
        for role,info in v['visual'].get('query',{}).get('queryState',{}).items():
            for proj in info['projections']:
                item=next(iter(proj['field'].values()));tab=item['Expression']['SourceRef']['Entity'];col=item['Property']
                assert col in refs[tab] and proj['queryRef']==tab+'.'+col
                binding+=1
    assert len(ids)==13 and all(z['source'] in ids and z['target'] in ids for z in meta['visualInteractions'])
print(len(order),'pages,',n,'containers,',binding,'bindings, resources, links and layout PASS')

"""Generate a portable TMSL model and a measure reference from the same definitions."""
from pathlib import Path
import base64,csv,json,textwrap,uuid
root=Path('powerbi')
sm=root/'Loom.SemanticModel'
report=root/'Loom.Report'
def write(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def schema(key,ver='1.0.0'):
    return {'$schema':'https://developer.microsoft.com/json-schemas/fabric/'+key+'/'+ver+'/schema.json'}
def uid(key):return str(uuid.uuid5(uuid.NAMESPACE_URL,'loom/'+key))
money='£#,0.00;(£#,0.00);£0.00'
pct='0.00%;-0.00%;0.00%'
num='#,0'
diff='+0.00%;-0.00%;0.00%'
pp='+0.00" pp";-0.00" pp";0.00" pp"'
ms=[]
def add(name,expr,fmt,folder,definition,act):
    m=dict(name=name,expression=expr,displayFolder=folder,description=definition,lineageTag=uid(name))
    if fmt:m['formatString']=fmt
    ms.append((m,act))
def build():
    write(root/'Loom.pbip',dict(**schema('pbip/pbipProperties'),version='1.0',artifacts=[{'report':{'path':'Loom.Report'}}],settings={'enableAutoRecovery':True}))
    write(report/'definition.pbir',dict(**schema('item/report/definitionProperties','2.0.0'),version='4.0',datasetReference={'byPath':{'path':'../Loom.SemanticModel'}}))
    write(sm/'definition.pbism',dict(**schema('item/semanticModel/definitionProperties'),version='4.0',settings={}))
    tables=[];rels=[]
    for f in [*sorted(Path('data').glob('*.csv')),None]:
        name=f.stem if f else 'Metrics'
        if f:
            with f.open() as fp:
                r=csv.reader(fp); names=next(r); rows=list(r)
        else:names=['Marker'];rows=[['1']]
        cols=[];types=[]
        for k in names:
            dtype='dateTime' if k=='Date' else 'string' if k in ['Market','Identity','Depth','Band','Month','Quarter'] else 'int64'
            col=dict(name=k,dataType=dtype,sourceColumn=k,summarizeBy='none',lineageTag=uid(name+'.'+k),isHidden=name in ['Trade','Cohort','Metrics'] or k in ['Position','DateKey','MonthNo','Year','Date','Quarter'])
            if k=='Date':col.update(isKey=True,formatString='dd MMM yyyy')
            if k=='Month':col.update(sortByColumn='MonthNo')
            if k in ['Band','Depth'] and name==k:col.update(sortByColumn='Position')
            cols.append(col)
            types.append('{"'+k+'", '+dict(int64='Int64.Type',string='type text',dateTime='type date')[dtype]+'}')
        payload=base64.b64encode(json.dumps(rows,separators=(',',':')).encode()).decode()
        parts=',\n        '.join('"'+s+'"' for s in textwrap.wrap(payload,12000))
        m='let\n    Encoded = Text.Combine({\n        '+parts+'\n    }),\n    Rows = Json.Document(Binary.FromText(Encoded, BinaryEncoding.Base64)),\n    Source = Table.FromRows(Rows, '+json.dumps(names).replace('[','{').replace(']','}')+'),\n    Typed = Table.TransformColumnTypes(Source, {'+', '.join(types)+'}, "en-GB")\nin\n    Typed'
        Path('docs/queries').mkdir(exist_ok=True)
        Path('docs/queries/'+name+'.pq').write_text(m)
        tb=dict(name=name,lineageTag=uid('table.'+name),columns=cols,partitions=[dict(name=name,mode='import',source=dict(type='m',expression=m.splitlines()))])
        if name=='Metrics':tb['measures']=[m for m,a in ms]
        if name=='Calendar':
            tb['dataCategory']='Time'
            tb['hierarchies']=[dict(name='Reporting date',levels=[dict(name=n,ordinal=i,column=n) for i,n in enumerate(['Year','Quarter','Month','Date'])])]
        tables.append(tb)
    for fact,dims in [('Trade',['Calendar','Market','Identity']),('Cohort',['Market','Band','Depth'])]:
        for dim in dims:
            k='DateKey' if dim=='Calendar' else dim
            rels.append(dict(name=uid(fact+'-'+dim),fromTable=fact,fromColumn=k,toTable=dim,toColumn=k,fromCardinality='many',toCardinality='one',crossFilteringBehavior='oneDirection',isActive=True))
    model=dict(culture='en-GB',sourceQueryCulture='en-GB',defaultPowerBIDataSourceVersion='powerBI_V3',tables=tables,relationships=rels,annotations=[dict(name='PBI_TimeIntelligenceEnabled',value='0')])
    write(sm/'model.bim',dict(name='Loom',compatibilityLevel=1600,model=model))
    Path('docs/measures.dax').write_text('DEFINE\n'+'\n'.join("    MEASURE 'Metrics'["+m['name']+"] = "+m['expression'] for m,a in ms)+'\nEVALUATE ROW("Sales", [Net 2011], "Change", [Net change], "Repeat", [Repeat rate])\n')
    write(Path('docs/measure_metadata.json'),ms)
for yy in [2011,2010]:
    for k,title,fmt,desc,act in [('Gross','Gross',money,'Positive merchandise lines in pounds','Assess sales volume before reversals'),('Credits','Credits',money,'Magnitude of negative merchandise lines in pounds','Investigate unusually large cancellations'),('Orders','Orders',num,'Distinct positive invoices','Plan order handling capacity')]:
        add(f'{title} {yy}',f"CALCULATE(SUM('Trade'[{k}]), 'Calendar'[Year] = {yy})"+('/100' if k!='Orders' else ''),fmt,'Trading',desc,act)
    add(f'Net {yy}',f'[Gross {yy}] - [Credits {yy}]',money,'Trading','Gross less credits in the posting period','Locate growth or contraction')
    add(f'Credit rate {yy}',f'DIVIDE([Credits {yy}], [Gross {yy}])',pct,'Quality','Credits divided by gross sales','Compare reversal intensity with the same months')
    add(f'Basket {yy}',f'DIVIDE([Gross {yy}], [Orders {yy}])',money,'Trading','Gross pounds per positive invoice','Distinguish changes in order size from volume')
add('Net change','IF(NOT ISBLANK([Net 2011]) || NOT ISBLANK([Net 2010]), [Net 2011] - [Net 2010])',money,'Growth','Change in comparable net sales','Rank market contributions by pounds')
add('Net growth','DIVIDE([Net change], [Net 2010])',diff,'Growth','Relative change from 2010','Compare growth across markets with different scale')
add('Order growth','DIVIDE([Orders 2011] - [Orders 2010], [Orders 2010])',diff,'Growth','Relative change in positive invoices','Review order demand')
add('Basket growth','DIVIDE([Basket 2011] - [Basket 2010], [Basket 2010])',diff,'Growth','Change in gross value per positive invoice','Check price or mix before inferring performance')
add('Reversal',"CALCULATE(SUM('Trade'[Pair]), 'Calendar'[Year] = 2011)/100",money,'Quality','Value of the January offsetting credit in scope','Trace the exception before changing policy')
add('Adjusted rate','DIVIDE([Credits 2011] - [Reversal], [Gross 2011] - [Reversal])',pct,'Quality','Sensitivity excluding both legs of a matched reversal','Separate a single event from the wider credit trend')
add('Rate shift','IF(NOT ISBLANK([Credit rate 2011]) && NOT ISBLANK([Credit rate 2010]), 100*([Credit rate 2011] - [Credit rate 2010]))',pp,'Quality','Change in credit rate in percentage points','Review markets with large movements')
for n,k,why in [('Q1 buyers','Buyers','Size the eligible population'),('Q2 buyers','Events','Count buyers with any April to June purchase'),('By May','Brief','Check shorter follow-up'),('By September','Long','Check longer follow-up')]:
    add(n,f"SUM('Cohort'[{k}])",num,'Cohort','Identified Q1 2011 buyers • '+why,why)
for n,k,why in [('Repeat rate','Q2 buyers','Measure return in the next quarter'),('Two months','By May','Assess a shorter contact window'),('Six months','By September','Test sensitivity to slow purchase cycles')]:
    add(n,f'DIVIDE([{k}], [Q1 buyers])',pct,'Cohort',why+' as a share of the Q1 base',why)
add('No repeat','[Q1 buyers] - [Q2 buyers]',num,'Cohort','Q1 buyers with no Q2 purchase','Size an experiment without calling this churn')
add('Predicted rate',"DIVIDE(SUM('Cohort'[Predicted]), [Q1 buyers]*1000000)",pct,'Model','Buyer-weighted average of estimated Q2 probabilities','Compare with realized repeat by band')
add('Calibration gap','IF([Q1 buyers] > 0, 100*([Repeat rate] - [Predicted rate]))',pp,'Model','Actual minus predicted in percentage points','Detect overprediction or underprediction')
add('Evidence','SWITCH(TRUE(), ISBLANK([Q1 buyers]), "No data", [Q1 buyers] < 30, "Small base", "Review gap")',None,'Model','Flags cells with under 30 buyers as a caution','Avoid decisions based on thin groups')
add('Trading cue','IF(ISBLANK([Net change]), "No comparable activity", IF([Net change] >= 0, "Net gain   +", "Net decline   -") & FORMAT(ABS([Net change]), "£#,0.00") & "    |    Order growth   " & FORMAT([Order growth], "+0.0%;-0.0%;0.0%"))',None,'Context','Net movement and order comparison for selection','Check whether volume is supporting growth')
build()

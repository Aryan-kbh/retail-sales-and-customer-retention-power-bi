"""PBIR layout, bindings and companion preview specification."""
from model import *
import hashlib
def key(s):return hashlib.sha1(s.encode()).hexdigest()[:20]
def sc(item,ver='1.0.0'):return schema('item/report/definition/'+item,ver)
D=report/'definition'
navy='#102F45';teal='#006862';blue='#37608F';rust='#984419';grey='#526677';bg='#EDF2F3';white='#FFFFFF'
theme=dict(name='Loom',baseTheme='CY23SU04',dataColors=[teal,blue,rust,'#675381','#387A9A','#715F42'],background=white,foreground=navy,tableAccent=teal,good=teal,bad=rust,neutral=grey,textClasses={k:dict(fontFace='Segoe UI',fontSize=v,color=navy) for k,v in [('title',14),('label',11),('callout',27),('header',12)]})
write(root/'Loom.json',theme)
write(report/'StaticResources/RegisteredResources/Loom.json',theme)
def pack(name,typ,path):return dict(name=typ,type=typ,items=[dict(name=name,path=path,type='BaseTheme' if typ=='SharedResources' else 'CustomTheme')])
write(D/'version.json',dict(**sc('versionMetadata'),version='2.0.0'))
write(D/'report.json',dict(**sc('report','2.1.0'),themeCollection=dict(baseTheme=dict(name='CY23SU04',type='SharedResources',reportVersionAtImport='5.55'),customTheme=dict(name='Loom.json',type='RegisteredResources',reportVersionAtImport='5.55')),resourcePackages=[pack('CY23SU04','SharedResources','BaseThemes/CY23SU04.json'),pack('Loom.json','RegisteredResources','Loom.json')]))
pages=[
['Trading','What drove net sales?','JAN–NOV 2011   /   SAME MONTHS IN 2010   /   GBP',
['Net 2011','Net growth','Orders 2011','Basket 2011'],
['lineChart','Monthly net sales','Month',['Net 2011','Net 2010']],
['clusteredBarChart','Contribution to net change','Market',['Net change']],
['Customer ID coverage','Identity',['Net 2011','Net 2010','Net change','Net growth','Orders 2011']],
'Check the source of growth','Unlinked sales grew by £250,355. Identified sales fell by £66,105. Check how IDs were recorded before crediting acquisition.'],
['Credits','Did credit activity worsen?','JAN–NOV 2011   /   CREDITS AS A SHARE OF GROSS SALES',
['Credits 2011','Credit rate 2011','Credit rate 2010','Adjusted rate'],
['lineChart','Reported vs adjusted credit rate','Month',['Credit rate 2011','Adjusted rate']],
['clusteredBarChart','Credit rate shift in percentage points','Market',['Rate shift']],
['Reversal sensitivity','Identity',['Gross 2011','Credits 2011','Reversal','Credit rate 2011','Adjusted rate']],
'Trace the January reversal','A £77,183.60 sale was reversed within 16 minutes. Excluding both entries lowers the rate to 2.38% and leaves net sales unchanged.'],
['Repeat buying','Who came back in Q2?','Q1 2011 BUYERS   /   IDENTIFIED PURCHASES ONLY',
['Q1 buyers','Q2 buyers','Repeat rate','No repeat'],
['clusteredColumnChart','Repeat by Q1 purchase days and follow-up window','Depth',['Two months','Repeat rate','Six months']],
['clusteredBarChart','Buyers without a Q2 purchase','Market',['No repeat']],
['Repeat purchase windows from 1 April','Depth',['Q1 buyers','Q2 buyers','Two months','Repeat rate','Six months']],
'Test a second purchase offer','Of 1,181 buyers active on one day, 629 did not buy in Q2. Compare a reminder with a random holdout and track margin after incentives.'],
['Model review','Can we forecast repeat buying?','2011 HOLDOUT   /   PROBABILITY OF A Q2 PURCHASE',
['Q1 buyers','Predicted rate','Repeat rate','Calibration gap'],
['clusteredColumnChart','Predicted vs observed repeat by score band','Band',['Predicted rate','Repeat rate']],
['clusteredBarChart','Buyers in each score band','Band',['Q1 buyers']],
['Calibration by predicted probability','Band',['Q1 buyers','Q2 buyers','Predicted rate','Repeat rate','Calibration gap']],
'Keep a simple benchmark','The model ranked buyers better than a frequency rule (AUC 0.721 vs 0.672). Only 20 buyers scored below 30%. Avoid a hard cutoff.']]
write(Path('docs/pages.json'),pages)
def lit(v):
    s=str(v).lower() if type(v)==bool else str(v)+'D' if type(v) in (int,float) else "'"+v.replace("'","''")+"'"
    return {'expr':{'Literal':{'Value':s}}}
def props(**kw):
    return [{'properties':{k:({'solid':{'color':lit(v)}} if isinstance(v,str) and v.startswith('#') else lit(v)) for k,v in kw.items()}}]
def project(k):
    t=('Calendar' if k=='Month' else k) if k in ['Market','Identity','Month','Depth','Band'] else 'Metrics'
    a='Measure' if t=='Metrics' else 'Column'
    return dict(field={a:dict(Expression={'SourceRef':{'Entity':t}},Property=k)},queryRef=t+'.'+k,nativeQueryRef=k)
def query(roles,sort=None,desc=False):
    q={'queryState':{k:{'projections':[project(f) for f in v]} for k,v in roles.items()}}
    if sort:q['sortDefinition']=dict(sort=[dict(field=project(sort)['field'],direction='Descending' if desc else 'Ascending')])
    return q
inventory=[];order=[key(x[0]) for x in pages]
write(D/'pages/pages.json',dict(**sc('pagesMetadata'),pageOrder=order,activePageName=order[0]))
for i,(pn,title,scope,cards,left,right,grid,focus,note) in enumerate(pages):
    page=order[i];pd=D/'pages'/page;ids=[];links=[];data=[];sources=[]
    filters=['Market','Month' if i<2 else 'Depth']
    def visual(typ,box,label,objects=None,q=None,heading=False,back=white,sync=None,reason='',colour=navy):
        name=key(page+str(len(ids)));z=len(ids);ids.append(name)
        x,y,w,h=box
        vco=dict(background=props(show=True,color=back,transparency=0),general=props(altText=label))
        if heading:vco['title']=props(show=True,text=label,fontColor=colour,fontSize=13,fontFamily='Segoe UI Semibold',alignment='left')
        v=dict(visualType=typ,visualContainerObjects=vco)
        if objects:v['objects']=objects
        if q:
            v['query']=q
            if typ!='slicer':data.append(name)
            if typ in ['slicer','lineChart','clusteredColumnChart','clusteredBarChart','tableEx']:sources.append(name)
        if sync:v['syncGroup']=dict(groupName=sync,fieldChanges=True,filterChanges=True)
        write(pd/'visuals'/name/'visual.json',dict(**sc('visualContainer','2.1.0'),name=name,position=dict(x=x,y=y,width=w,height=h,z=z,tabOrder=z),visual=v))
        roles={k:', '.join(f['nativeQueryRef'] for f in val['projections']) for k,val in q['queryState'].items()} if q else {}
        sort=q.get('sortDefinition',{}).get('sort') if q else None
        inventory.append(dict(page=pn,id=name,title=label,x=x,y=y,width=w,height=h,type=typ,question=title,axisCategory=roles.get('Category'),values=roles.get('Y',roles.get('Values')),series=roles.get('Y'),hover='Native category and values' if 'Chart' in typ else 'Native',sort=(next(iter(sort[0]['field'].values()))['Property']+' '+sort[0]['direction']) if sort else 'Default',filters=' / '.join(filters) if q else 'Fixed',labels='Exact in table or hover' if 'Chart' in typ else 'Direct',format='Model formats, automatic axis scale',colour=back+' / '+colour,interaction='DataFilter' if name in sources else 'Receiver' if q else 'Navigation' if typ=='pageNavigator' else 'Static',purpose=reason or label))
    def txt(box,lines,back):
        pars=[{'textRuns':[{'value':t,'textStyle':dict(fontFamily='Segoe UI Semibold' if bold else 'Segoe UI',fontSize=str(sz)+'pt',color=col)}]} for t,sz,col,bold in lines]
        visual('textbox',box,lines[0][0],{'general':[{'properties':{'paragraphs':pars}}]},back=back,colour=lines[0][2])
    txt([32,20,576,54],[('  LOOM     /     COMMERCIAL ANALYTICS     +     0'+str(i+1),16,white,True)],navy)
    navobj=dict(layout=props(orientation=2,cellPadding=4),outline=props(show=False))
    for k in ['fill','text']:
        navobj[k]=[]
        for state,bgcol,fgcol in [('default',white,navy),('selected',teal,white),('hover','#D8E9E9',navy)]:
            v=props(show=True,fillColor=bgcol,transparency=0) if k=='fill' else props(show=True,fontColor=fgcol,fontSize=12,bold=True)
            v[0]['selector']={'id':state};navobj[k]+=v
    visual('pageNavigator',[620,20,948,54],'Report pages',navobj,reason='Move between the four management questions')
    txt([32,86,940,84],[(title,24,navy,True),(scope,11,grey,True)],bg)
    for j,k in enumerate(filters):
        visual('slicer',[988+j*296,88,284,78],k,dict(data=props(mode='Dropdown'),header=props(show=True,text=k,fontColor=navy,textSize=11),items=props(textSize=12,fontColor=navy),selection=props(singleSelect=False)),query({'Values':[k]}),sync='AllMarkets' if k=='Market' else k,reason='Limit analysis to selected '+k.lower())
    for j,k in enumerate(cards):
        c=white if j==0 else navy
        visual('card',[32+j*388,184,372,110],k,dict(categoryLabels=props(show=False),labels=props(fontSize=26,labelDisplayUnits=1,color=c,fontFamily='Segoe UI Semibold')),query({'Values':[k]}),True,teal if j==0 else white,colour=c,reason=next(a for m,a in ms if m['name']==k))
    for j,(typ,t,k,ys) in enumerate([left,right]):
        obj=dict(legend=props(show=len(ys)>1,position='Top',fontSize=11,labelColor=navy),categoryAxis=props(show=True,showAxisTitle=False,fontSize=11,labelColor=grey),valueAxis=props(show=True,showAxisTitle=False,fontSize=10,labelColor=grey))
        if typ=='lineChart':obj['lineStyles']=props(strokeWidth=3,showMarker=True,markerSize=6)
        if typ=='clusteredBarChart':obj['labels']=props(show=True,fontSize=10)
        ranking=k=='Market'
        visual(typ,[[32,310,900,302],[948,310,620,302]][j],t,obj,query({'Category':[k],'Y':ys},ys[0] if ranking else k,ranking),True,reason=['Compare monthly movement or group rates on one scale','Rank contributions or expose thin samples'][j])
    t,k,ys=grid
    visual('tableEx',[32,628,1010,246],t,dict(columnHeaders=props(fontSize=11,bold=True,fontColor=navy,backColor='#E4EEF0'),values=props(fontSize=11,fontColorPrimary=navy),grid=props(rowPadding=5,gridVertical=False),total=props(totals=True)),query({'Values':[k,*ys]},k),True,reason='Read exact values and reconcile weighted totals')
    txt([1058,628,510,246],[('FULL SAMPLE    /    DECISION NOTE',11,'#A9DDDA',True),(focus,18,white,True),(note,14,white,False)],navy)
    links=[dict(source=s,target=t,type='DataFilter') for s in sources for t in data if t!=s]
    write(pd/'page.json',dict(**sc('page','2.0.0'),name=page,displayName=pn,displayOption='FitToPage',height=900,width=1600,objects={'background':props(color=bg,transparency=0)},visualInteractions=links))
with open('docs/visuals.csv','w',newline='') as fp:
    w=csv.DictWriter(fp,fieldnames=inventory[0],lineterminator='\n');w.writeheader();w.writerows(inventory)

from pathlib import Path
import json,csv
import pandas as pd,numpy as np
from matplotlib import colors
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle
def write(name,s):Path('docs/'+name+'.md').write_text(s,encoding='utf-8')
def table(h,rows):
    return '| '+' | '.join(h)+' |\n'+'| '+' | '.join(['---']*len(h))+' |\n'+'\n'.join('| '+' | '.join(map(str,r))+' |' for r in rows)+'\n'
inv=pd.read_csv('docs/visuals.csv')
ms=json.load(open('docs/measure_metadata.json'))
cases=pd.read_csv('tests/expected.csv')
a=cases[(cases['case']=='All')].set_index('yr')
m={}
for yr,row in a.iterrows():
    for k,j in [('Net','net'),('Credits','credits'),('Gross','gross'),('Orders','orders'),('Credit rate','rate'),('Basket','basket')]:m[k+' '+str(yr)]=row[j]/(100 if j in ['net','credits','gross'] else 1)
m.update({'Net change':a.delta[2011],'Net growth':a.growth[2011],'Order growth':a.orders[2011]/a.orders[2010]-1,'Basket growth':a.basket[2011]/a.basket[2010]-1,'Reversal':77183.6,'Adjusted rate':(a.credits[2011]-7718360)/(a.gross[2011]-7718360),'Rate shift':100*(a.rate[2011]-a.rate[2010])})
c=pd.read_csv('data/Cohort.csv').sum(numeric_only=True)
m.update({'Q1 buyers':c.Buyers,'Q2 buyers':c.Events,'By May':c.Brief,'By September':c.Long,'Repeat rate':c.Events/c.Buyers,'Two months':c.Brief/c.Buyers,'Six months':c.Long/c.Buyers,'No repeat':c.Buyers-c.Events,'Predicted rate':c.Predicted/1e6/c.Buyers,'Calibration gap':100*(c.Events-c.Predicted/1e6)/c.Buyers,'Evidence':'Review gap','Trading cue':f"Net gain   +£184,249.78    |    Order growth   {m['Order growth']:+.1%}"})
s="""# Metric register

All measures live in Metrics. The code names the inputs and dependent measures. Read money as GBP, rates as fractions before formatting and differences labelled pp as percentage points. Values below are calculated independently of Desktop. No DAX runtime results are available. See [filtered cases](../tests/expected.csv) for the comparison data, with sales in pence, basket in pounds and delta in pounds. The CSV inventory maps each reference below to a visual ID. Ratios divide totals in current context.

"""
rows=[]
for item,action in ms:
    k=item['name'];group=item['displayFolder']
    used=inv[inv['values'].fillna('').str.split(', ').apply(lambda r:k in r)]
    place=', '.join(dict.fromkeys(r.page+' / '+r.type for r in used.itertuples())) or 'Model helper or optional diagnostic'
    lv='1 • Executive' if k in ['Net 2011','Net growth','Orders 2011','Basket 2011'] else '2 • Diagnostic' if 'card' in place else '3 • Analytical' if group in ['Model','Growth','Cohort'] else '4 • Operational'
    context='Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.' if group not in ['Cohort','Model'] else 'Fixed Q1 2011 cohort. Market is the first observed Q1 market. Depth and score band narrow the denominator. Month and identity do not filter this fact. Empty bases yield blank rates. Treat groups under 30 with caution.'
    direction='Higher generally supports growth. Check margin and mix.' if k.startswith(('Net','Orders','Order','Basket','Gross')) else 'Higher signals more observed returns to purchase.' if k in ['Repeat rate','Two months','Six months','Q2 buyers'] else 'Closer to zero signals better aggregate calibration.' if k=='Calibration gap' else 'Lower usually merits a positive reading after mix and volume checks.' if k.startswith(('Credit','Adjusted','No repeat','Rate shift')) else 'Context only. Review sample size and composition.'
    value=m[k];val=f'{value:,.8f}'.rstrip('0').rstrip('.') if isinstance(value,(int,float,np.number)) else value
    s+=f"""## {k}

{lv} · {group} · {place}

{item['description']}. {action}. {direction}

```dax
{k} = {item['expression']}
```

{context}

Format `{item.get('formatString','text')}` · Expected unfiltered value **{val}** · Desktop execution pending.

"""
    rows.append([k,value,'Pending'])
write('KPIs',s.rstrip()+'\n')
pd.DataFrame(rows,columns=['measure','expected unfiltered','Desktop']).to_csv('tests/measures.csv',index=False)
raw=[['Invoice','text','Invoice reference','C…','Count orders or credits','Repeats across lines'],['StockCode','text','Stock identifier','23166','Scope merchandise','Special codes, one padded value'],['Description','text','Product label','WHITE HANGING HEART T-LIGHT HOLDER','QA only','Missing and padded values'],['Quantity','integer','Signed units','-74215','Extend line value','Large reversals'],['InvoiceDate','timestamp','Invoice posting time','2011-01-18 10:17','Date and recency','Multiple times per invoice possible'],['Price','decimal','GBP per unit','1.04','Value','Negative and zero prices outside scope'],['Customer ID','text','Buyer identifier','missing','Link purchases','Incomplete, values withheld'],['Country','text','Buyer country','United Kingdom','Market','Includes unspecified labels']]
s='# Data dictionary\n\n## Raw workbook\n\nBoth sheets contain invoice lines. A composite of sheet and row position identifies a source row.\n\n'
head=['Column','Type','Definition','Example','Purpose','Concern']
s+=table(head,raw)
defs={'Market':('Market group','Geography','Other pools smaller markets'),'Identity':('ID present or absent','Coverage','Unlinked sales stay in totals'),'DateKey':('YYYYMMDD','Join calendar','Posting date only'),'Gross':('Positive value in pence','Gross sales','Includes reversals'),'Credits':('Negative value magnitude in pence','Credit intensity','Includes cancellations'),'Lines':('Eligible invoice lines','Audit scope','Repeated lines retained'),'Orders':('Positive invoices','Volume','Excludes credit invoices'),'Pair':('Magnitude of flagged credit in pence','Sensitivity','One matched event'),'Date':('Calendar day','Chronology','December outside scope'),'Year':('Gregorian year','Comparison','Fixed years'),'Month':('Short month','Selection','Sort numerically'),'MonthNo':('Month number','Sort month','1 to 12'),'Quarter':('Calendar quarter','Hierarchy','Q4 partial'),'Position':('Ordinal','Sorting','Fixed categories'),'Depth':('Distinct Q1 purchase days, banded','Frequency','Three or more combined'),'Band':('Predicted repeat probability interval','Calibration','Small cells'),'Buyers':('Eligible Q1 buyers','Denominator','Identified only'),'Events':('Buyers purchasing in Q2','Numerator','Any positive purchase'),'Predicted':('Sum of probabilities scaled by one million','Weighted mean','Rounded per buyer'),'Brief':('Repeaters by May end','Short horizon','Starts April'),'Long':('Repeaters by September end','Extended horizon','Starts April')}
for f in sorted(Path('data').glob('*.csv')):
    d=pd.read_csv(f);r=[]
    for k,v in d.items():
        description,purpose,warn=defs[k];r.append([k,'date' if k=='Date' else 'text' if v.dtype=='object' else 'integer',description,v.iloc[0],purpose,warn])
    s+=f'\n## {f.stem} · {len(d):,} rows\n\n'+table(head,r)
write('Dictionary',s+'\nMetrics has a single hidden integer marker of 1, used only to host measures.\n')
# Contrast stress test using severity-100 linear RGB approximations (Machado et al.).
mats={'Standard':np.eye(3),'Protanopia':[[.152286,1.052583,-.204868],[.114503,.786281,.099216],[-.003882,-.048116,1.051998]],'Deuteranopia':[[.367322,.860646,-.227968],[.280085,.672501,.047413],[-.01182,.04294,.968881]],'Tritanopia':[[1.255528,-.076749,-.178779],[-.078411,.930809,.147602],[.004733,.691367,.3039]]}
def lum(x,M):
    a=np.array(colors.to_rgb(x));b=np.where(a<.04045,a/12.92,((a+.055)/1.055)**2.4)
    return np.dot(np.clip(np.dot(M,b),0,1),[.2126,.7152,.0722])
rows=[]
for x,y in [('#102F45','#FFFFFF'),('#526677','#EDF2F3'),('#FFFFFF','#006862'),('#37608F','#FFFFFF'),('#984419','#FFFFFF'),('#A9DDDA','#102F45'),('#102F45','#D8E9E9')]:
    ratios=[]
    for label,M in mats.items():
        a,b=sorted([lum(x,M),lum(y,M)])
        ratios.append(round((b+.05)/(a+.05),2))
    rows.append([x,y,*ratios])
write('Contrast','# Contrast stress test\n\n'+table(['Foreground','Background',*mats],rows)+'\nLinear RGB simulation under three full-severity matrices, clipped to display range. This is a palette check. It cannot certify actual screen-reader behaviour or native text sizes. Ratios target 4.5 for ordinary text. [WCAG](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum) · [Machado simulation matrices](https://www.inf.ufrgs.br/~oliveira/pubs_files/CVD_Simulation/CVD_Simulation.html).\n')

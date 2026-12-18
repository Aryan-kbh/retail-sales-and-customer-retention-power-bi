"""Reconcile UCI invoice lines, then train a repeat-purchase benchmark."""
from pathlib import Path
import pandas as pd,numpy as np,sqlite3
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score,average_precision_score,brier_score_loss
import matplotlib.pyplot as plt
def save(d,f):
    d.to_csv(f+'.csv',index=False)
    return d
def audit(d,name):
    return pd.DataFrame([dict(table=name,rows=len(d),duplicates=d.duplicated().sum() if i==0 else '',field=c,dtype=str(v.dtype),distinct=v.nunique(),missing=v.isna().sum(),leadingCount=v.value_counts().max(),spaces=(v!=v.str.strip()).sum()-v.isna().sum() if v.dtype=='object' else '',**(v.describe(percentiles=[.01,.25,.5,.75,.99]).to_dict() if v.dtype!='object' else {})) for i,(c,v) in enumerate(d.items())])
x,y=[pd.read_pickle('raw/sheet%d.pkl'%i) for i in [0,1]]
aud=[audit(x,'Year 2009-2010'),audit(y,'Year 2010-2011')]
h=lambda a:pd.util.hash_pandas_object(a,index=False).value_counts()
assert h(x[x.InvoiceDate>='2010-12-01']).equals(h(y[y.InvoiceDate<'2010-12-10']).reindex(h(x[x.InvoiceDate>='2010-12-01']).index)) and len(y[y.InvoiceDate<'2010-12-10'])==22523
d=pd.concat([x[x.InvoiceDate<'2010-12-01'],y],ignore_index=True)
d.columns=['invoice','sku','item','qty','timestamp','price','buyer','country']
d['yr']=d.timestamp.dt.year
d['mon']=d.timestamp.dt.month
d['day']=d.timestamp.dt.normalize()
d['reason']=np.select([d.mon.eq(12),~d.sku.str.match(r'^\d{5}'),d.price.le(0),d.qty.eq(0)],['December','Non-core code','Nonpositive price','Zero units'],'Included')
d['value']=d.qty*d.price
save(d.groupby(['yr','reason']).value.agg(['size','sum']).reset_index(),'analysis/scope')
save(d.groupby(['yr','country']).size().reset_index(name='lines'),'analysis/geography')
d=d[d.reason=='Included'].copy()
assert np.allclose(d.value*100,np.rint(d.value*100),rtol=0) and (d.invoice.str.startswith('C')==(d.qty<0)).all()
d['pennies']=(d.value*100).round().astype('int64')
d['market']=d.country.replace({'United Kingdom':'UK','EIRE':'Ireland'}).where(d.country.isin(['United Kingdom','EIRE','Germany','France','Netherlands','Australia']),'Other')
d['segment']=np.where(d.buyer.isna(),'Unlinked','Identified')
assert d.groupby('invoice')[['day','country','segment','buyer']].nunique().max().max()==1
# One invoice per day, geography and linkage status makes order counts additive.
d['gross']=d.pennies.clip(lower=0)
d['credits']=(-d.pennies).clip(lower=0)
d['pair']=d.credits.where(d.qty.eq(-74215),0)
assert d.pair.sum()==7718360 and d.loc[d.qty.abs()==74215,'pennies'].sum()==0
d['sale']=d.invoice.where(d.qty>0)
d['DateKey']=d.day.dt.strftime('%Y%m%d').astype(int)
g=d.groupby(['DateKey','market','segment']).agg(Gross=('gross','sum'),Credits=('credits','sum'),Orders=('sale','nunique'),Lines=('sku','size'),Pair=('pair','sum')).reset_index()
g.columns=['DateKey','Market','Identity','Gross','Credits','Orders','Lines','Pair']
save(g,'data/Trade')
cal=pd.DataFrame({'Date':pd.date_range('2010-01-01','2011-12-31')})
cal['DateKey']=cal.Date.dt.strftime('%Y%m%d').astype(int)
cal['Year']=cal.Date.dt.year
cal['MonthNo']=cal.Date.dt.month
cal['Month']=cal.Date.dt.strftime('%b')
cal['Quarter']='Q'+cal.Date.dt.quarter.astype(str)
save(cal,'data/Calendar')
con=sqlite3.connect(':memory:')
d[['yr','mon','market','segment','pennies','invoice']].to_sql('ledger',con,index=False)
s=save(pd.read_sql(Path('analysis/check.sql').read_text(),con),'tests/sql_cells')
a=g.merge(cal).groupby(['Year','Market','MonthNo','Identity'])[['Gross','Credits','Orders']].sum().reset_index()
assert (a.values==s.drop(columns='net').values).all()
def summarize(f):
    r=f.groupby('yr')[['gross','credits','net','orders']].sum()
    r['rate']=r.credits/r.gross
    r['basket']=r.gross/r.orders/100
    return r
cases=[]
for k,v in {'All':s,'UK':s[s.market=='UK'],'Jan':s[s.mon==1],'Nov UK':s[(s.mon==11)&(s.market=='UK')],'Identified':s[s.segment=='Identified'],'Unlinked':s[s.segment=='Unlinked']}.items():
    z=summarize(v)
    z['case']=k
    z['delta']=z.net.diff()/100
    z['growth']=z.net.pct_change()
    cases.append(z.reset_index())
save(pd.concat(cases),'tests/expected')
for key in ['market','mon','segment']:
    z=s.groupby([key,'yr']).net.sum().unstack()/100
    z['change']=z[2011]-z[2010]
    save(z.reset_index(),'analysis/'+key)
dup=d.duplicated(['invoice','sku','item','qty','timestamp','price','buyer','country'])
tests=[]
for label,keep in [('Base',~d.yr.isna()),('Exact rows once',~dup),('Without offsetting pair',d.qty.abs()!=74215),('Drop absolute lines above GBP 10000',d.value.abs()<=10000)]:
 for yr,p in d[keep].groupby('yr'):
    tests.append([label,yr,len(p),p.gross.sum()/100,p.credits.sum()/100,p.pennies.sum()/100,p.credits.sum()/p.gross.sum()])
save(pd.DataFrame(tests,columns=['rule','year','lines','gross','credits','net','rate']),'analysis/sensitivity')
# Paired-period net bridge. Include credit-only IDs as a separate group.
p=d[d.buyer.notna()].groupby(['buyer','yr'])[['gross','pennies']].sum().unstack(fill_value=0)
p['state']=np.select([(p.gross[2010]>0)&(p.gross[2011]>0),p.gross[2010]>0,p.gross[2011]>0],['Both','2010 only','2011 only'],'Credit only')
b=p.pennies.groupby(p.state).agg({2010:'sum',2011:'sum'})/100
b['count']=p.state.value_counts()
b['delta']=b[2011]-b[2010]
save(b.reset_index(),'analysis/bridge')
# First-quarter features. No identifier or future activity enters X.
buy=d[d.buyer.notna()&(d.qty>0)].sort_values(['timestamp','invoice'])
def cohort(yr):
    w=buy[buy.yr==yr]
    q=w[w.mon<=3].groupby('buyer').agg(days=('day','nunique'),last=('day','max'),first=('day','min'),spend=('gross','sum'),skus=('sku','nunique'),market=('market','first'),orders=('invoice','nunique'))
    q['recency']=(pd.Timestamp(yr,3,31)-q['last']).dt.days
    q['span']=(q['last']-q['first']).dt.days
    q['logvalue']=np.log1p(q.spend/100)
    q['logsku']=np.log1p(q.skus)
    q['domestic']=(q.market=='UK').astype(int)
    q['repeat']=q.index.isin(w[w.mon.between(4,6)].buyer).astype(int)
    q['early']=q.index.isin(w[w.mon.between(4,5)].buyer).astype(int)
    q['extended']=q.index.isin(w[w.mon.between(4,9)].buyer).astype(int)
    q['Depth']=np.select([q.days==1,q.days==2],['1 day','2 days'],'3+ days')
    return q
train,test=map(cohort,[2010,2011])
features=['days','recency','span','logvalue','logsku','domestic']
t,v=train_test_split(train,test_size=.25,stratify=train.repeat,random_state=42)
def metrics(tag,p,y):
    return dict(sample=tag,n=len(y),actual=np.mean(y),predicted=np.mean(p),auc=roc_auc_score(y,p),ap=average_precision_score(y,p),brier=brier_score_loss(y,p))
def fit(z,c): return make_pipeline(StandardScaler(),LogisticRegression(C=c,max_iter=2000)).fit(z[features],z.repeat)
results=[]
for c in [.01,.1,1,10]:
    results.append(metrics('Validation C='+str(c),fit(t,c).predict_proba(v[features])[:,1],v.repeat))
best=min(range(4),key=lambda i:results[i]['brier'])
model=fit(train,[.01,.1,1,10][best])
test['score']=model.predict_proba(test[features])[:,1]
base=train.groupby('Depth').repeat.mean()
results+=[metrics('Prevalence',np.repeat(train.repeat.mean(),len(test)),test.repeat),metrics('Depth only',test.Depth.map(base),test.repeat),metrics('Frozen logistic',test.score,test.repeat)]
for seen in [True,False]:
    r=test[test.index.isin(train.index)==seen]
    results.append(metrics('In previous Q1 '+str(seen),r.score,r.repeat))
save(pd.DataFrame(results),'analysis/model')
save(pd.DataFrame({'feature':features,'coefficient':model[-1].coef_[0],'mean':model[0].mean_,'scale':model[0].scale_,'intercept':model[-1].intercept_[0]}),'analysis/coefficients')
test['Band']=pd.cut(test.score,[0,.3,.5,.7,1],labels=['Under 30%','30 to <50%','50 to <70%','70% or more'],right=False)
test['Predicted']=np.rint(test.score*1000000).astype(int)
test['Buyers']=1
test['Events']=test.repeat
test['Q1Pence']=test.spend
test['Brief']=test.early
test['Long']=test.extended
c=test.groupby(['market','Depth','Band'],observed=True)[['Buyers','Events','Predicted','Brief','Long']].sum().reset_index().rename(columns={'market':'Market'})
assert c.Buyers.sum()==len(test) and c.Events.sum()==test.repeat.sum()
save(c,'data/Cohort')
d[['buyer','mon','DateKey','yr','qty']].to_sql('purchases',con,index=False)
qc=save(pd.read_sql(Path('analysis/cohort.sql').read_text(),con),'tests/cohort_check')
assert (qc[['buyers','events']].values==c.groupby('Depth')[['Buyers','Events']].sum().values).all()
save(test.groupby('Depth').agg(Buyers=('repeat','size'),Q2=('repeat','mean'),May=('early','mean'),September=('extended','mean'),gross=('spend','sum')).reset_index(),'analysis/depth')
save(test.groupby('Band',observed=True).agg(Buyers=('repeat','size'),Predicted=('score','mean'),Actual=('repeat','mean'),gross=('spend','sum')).reset_index(),'analysis/calibration')
for col,vals in [('Market',sorted(g.Market.unique())),('Identity',['Identified','Unlinked']),('Depth',['1 day','2 days','3+ days']),('Band',list(test.Band.cat.categories))]:
    save(pd.DataFrame({col:vals,'Position':range(1,len(vals)+1)}),'data/'+col)
for f in sorted(Path('data').glob('*.csv')):aud.append(audit(pd.read_csv(f),f.stem))
save(pd.concat(aud),'analysis/audit')
# Check uncertainty in the test Brier improvement by paired buyer bootstrap.
rng=np.random.default_rng(42)
loss=((test.repeat-test.Depth.map(base))**2-(test.repeat-test.score)**2).values
boot=[rng.choice(loss,len(loss)).mean() for i in range(2000)]
Path('analysis/bootstrap.txt').write_text('Brier reduction vs depth, 95% paired percentile interval '+str(np.quantile(boot,[.025,.975])))
fig,ax=plt.subplots(1,3,figsize=(13,4),layout='constrained')
s.groupby(['mon','yr']).net.sum().unstack().div(100000000).plot(ax=ax[0],color=['#947026','#006B67'],marker='o',title='Net sales (£m)',xlabel='Month')
s.groupby(['market','yr']).net.sum().unstack().diff(axis=1)[2011].sort_values().div(100000).plot.barh(ax=ax[1],color='#195682',title='Change by market (£k)',ylabel='')
ax[2].plot([0,1],[0,1],ls=':',color='#526777')
calib=pd.read_csv('analysis/calibration.csv')
ax[2].scatter(calib.Predicted,calib.Actual,s=calib.Buyers/4,color='#006B67')
ax[2].set(title='Q2 repeat by score band',xlabel='Predicted',ylabel='Observed')
fig.savefig('analysis/exploration.png',dpi=150)

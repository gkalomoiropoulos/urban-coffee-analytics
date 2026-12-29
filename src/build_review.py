"""Generate reproducible management reporting, database model, and dashboard."""
from pathlib import Path
import sqlite3, json
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from matplotlib.patches import FancyBboxPatch
from matplotlib import rcParams

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'outputs'
OUT.mkdir(exist_ok=True)
d=pd.read_csv(ROOT/'data/store_quarter_financials.csv')
assert len(d)==240 and d.store_id.nunique()==30 and d.quarter.nunique()==8
assert not d.isna().any().any() and not d.duplicated(['store_id','quarter']).any()
assert (d.groupby('store_id')[['city','area']].nunique()==1).all().all()
assert (d.groupby('store_id').quarter.nunique()==8).all()
assert (d.revenue-d.cogs-d.gross_profit).abs().max()<.01
assert (d.gross_profit-d.operating_expenses-d.operating_profit).abs().max()<.01
d['year']=d.quarter.str[:4].astype(int)
metrics=['revenue','cogs','operating_expenses','operating_profit','gross_profit','rent','payroll','waste','orders']
y=d.groupby('year')[metrics].sum()
y['margin_pct']=100*y.operating_profit/y.revenue
delta=y.loc[2025]-y.loc[2024]
y.to_csv(OUT/'yearly_performance.csv',float_format='%.4f')
s=d.groupby(['store_id','city','area']).agg(revenue=('revenue','sum'),operating_profit=('operating_profit','sum'),loss_quarters=('operating_profit',lambda x:(x<0).sum())).reset_index()
s['margin_pct']=100*s.operating_profit/s.revenue
s=s.sort_values('margin_pct')
s.to_csv(OUT/'store_performance.csv',index=False,float_format='%.4f')
q=d.groupby('quarter')[['revenue','operating_profit']].sum()
q['margin_pct']=100*q.operating_profit/q.revenue
q.to_csv(OUT/'quarter_performance.csv',float_format='%.4f')
bridge={'revenue_change':float(delta.revenue),'cogs_effect':float(-delta.cogs),'operating_costs_effect':float(-delta.operating_expenses),'profit_change':float(delta.operating_profit)}
assert abs(sum(list(bridge.values())[:3])-bridge['profit_change'])<.01
r={'yearly':{str(k):{a:round(float(b),2) for a,b in v.items()} for k,v in y.to_dict('index').items()},'bridge':{k:round(v,2) for k,v in bridge.items()},'revenue_yoy_pct':round(100*delta.revenue/y.loc[2024,'revenue'],2),'profit_yoy_pct':round(100*delta.operating_profit/y.loc[2024,'operating_profit'],2),'margin_change_pp':round(delta.margin_pct,2),'payroll_increase':round(delta.payroll,2),'loss_stores':int((s.loss_quarters>0).sum()),'loss_quarters':int(s.loss_quarters.sum()),'lowest_margin_stores':s.head(5).round(2).to_dict('records')}
(OUT/'management_review.json').write_text(json.dumps(r,indent=2),encoding='utf-8')
# Normalize the original table without inventing transaction-level rows.
stores=d[['store_id','city','area']].drop_duplicates().sort_values('store_id')
periods=d[['quarter','year']].drop_duplicates().sort_values('quarter')
fact=d.drop(columns=['index','city','area','year'])
db=OUT/'urban_coffee.sqlite'
if db.exists(): db.unlink()
with sqlite3.connect(db) as con:
    con.execute('PRAGMA foreign_keys=ON')
    con.executescript((ROOT/'sql/schema.sql').read_text())
    stores.to_sql('dim_store',con,if_exists='append',index=False)
    periods.to_sql('dim_period',con,if_exists='append',index=False)
    fact.to_sql('fact_store_quarter',con,if_exists='append',index=False)
    assert con.execute('PRAGMA foreign_key_check').fetchall()==[]
    assert con.execute('SELECT COUNT(*) FROM fact_store_quarter').fetchone()[0]==240
    for sql in (ROOT/'sql/management_review.sql').read_text().split(';'):
        if 'SELECT' in sql.upper(): con.execute(sql).fetchall()
# Dashboard based on original data; no use of speculative savings in actual YoY chart.
rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'xtick.color':'#637581','ytick.color':'#637581','text.color':'#1f3338'})
fig=plt.figure(figsize=(14,9),facecolor='#f4f4ef')
fig.text(.055,.945,'URBAN COFFEE',size=12,weight='bold',color='#148477')
fig.text(.055,.895,'2025 revenue rose, but profit fell',size=27,weight='bold')
fig.text(.055,.855,'Management performance review | 30 stores | Synthetic case study | 2024–2025',size=11,color='#637581')
def kpi(x,title,value,sub):
    fig.patches.append(FancyBboxPatch((x,.697),.208,.115,boxstyle='round,pad=0.005,rounding_size=0.012',transform=fig.transFigure,facecolor='white',edgecolor='#dfe6e2',zorder=-1))
    fig.text(x+.014,.778,title,size=10,color='#637581')
    fig.text(x+.014,.735,value,size=23,weight='bold')
    fig.text(x+.014,.71,sub,size=9,color='#148477' if sub.startswith('+') else '#a74f39')
kpi(.055,'2025 REVENUE','€10.35M',f'{r["revenue_yoy_pct"]:+.2f}% YoY')
kpi(.285,'2025 OPERATING PROFIT','€1.37M',f'{r["profit_yoy_pct"]:+.2f}% YoY')
kpi(.515,'2025 OPERATING MARGIN',f'{y.loc[2025,"margin_pct"]:.2f}%',f'{r["margin_change_pp"]:+.2f} pp YoY')
kpi(.745,'PAYROLL INCREASE','€131K','2025 vs. 2024')
ax=fig.add_axes([.065,.375,.42,.248]); ax.set_facecolor('#f4f4ef')
ax.plot(range(8),q.margin_pct,marker='o',color='#148477',lw=2.6)
ax.set_xticks(range(8),[i.replace('20','',1) for i in q.index]); ax.set_ylim(0,20);ax.set_yticks([0,5,10,15,20]);ax.yaxis.set_major_formatter(FuncFormatter(lambda x,p:f'{x:.0f}%'));ax.grid(axis='y',alpha=.2);ax.set_title('Operating margin by quarter',loc='left',weight='bold',pad=12)
ax=fig.add_axes([.62,.375,.315,.248]);ax.set_facecolor('#f4f4ef')
labels=['Revenue','COGS','Operating expenses']; vals=[delta.revenue,-delta.cogs,-delta.operating_expenses];bars=ax.barh(labels,vals,color=['#148477','#c47760','#a74f39']);ax.axvline(0,color='#899895',lw=.8);ax.invert_yaxis();ax.set_xlim(-220000,195000)
ax.xaxis.set_major_formatter(FuncFormatter(lambda x,p:f'€{x/1000:.0f}k'));ax.set_title('Drivers of annual profit change',loc='left',weight='bold',pad=12)
for bar,val in zip(bars,vals): ax.text(val+(7000 if val>=0 else -7000),bar.get_y()+bar.get_height()/2,f'{val/1000:+.0f}k',ha='left' if val>=0 else 'right',va='center',size=9)
ax=fig.add_axes([.065,.105,.42,.19]);ax.set_facecolor('#f4f4ef')
low=s.head(5);labs=[f'{row.city} / {row.area}' for row in low.itertuples()];bars=ax.barh(labs,low.margin_pct,color='#c47760');ax.invert_yaxis();ax.set_xlim(0,7);ax.xaxis.set_major_formatter(FuncFormatter(lambda x,p:f'{x:.0f}%'));ax.set_title('Lowest 2-year operating margins',loc='left',weight='bold',pad=10)
ax.tick_params(axis='y',labelsize=9);ax.set_position([.22,.105,.265,.19])
for bar,val in zip(bars,low.margin_pct):ax.text(val+.12,bar.get_y()+bar.get_height()/2,f'{val:.1f}%',va='center',size=9)
fig.text(.59,.3,'Management priorities',weight='bold',size=13)
fig.text(.59,.254,'01  Review payroll productivity and staffing mix.',size=11)
fig.text(.59,.216,'02  Investigate 7 stores with loss-making quarters.',size=11)
fig.text(.59,.178,'03  Test cost actions before assuming savings.',size=11)
fig.text(.59,.131,'Profit change: −€62.1k  |  17 loss-making store-quarters',size=10,weight='bold',color='#a74f39')
fig.text(.055,.045,'Source: Urban Coffee V3 synthetic quarterly financials. No actual company performance is represented.',size=9,color='#637581')
fig.savefig(ROOT/'assets/management_dashboard.png',dpi=150)
plt.close(fig)
print(json.dumps(r,indent=2))

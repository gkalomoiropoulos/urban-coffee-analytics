"""Reproduce the Urban Coffee historical and illustrative scenario KPIs."""
import csv
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
NUMERIC = ('revenue','cogs','operating_expenses','rent','payroll','waste','orders','gross_profit','operating_profit')
def read_data(path=ROOT/'data/store_quarter_financials.csv'):
    with path.open(newline='',encoding='utf-8') as f:
        rows=list(csv.DictReader(f))
    for row in rows:
        for key in NUMERIC: row[key]=float(row[key])
    return rows

def analyze(rows):
    if not rows: raise ValueError('No rows')
    keys={(r['store_id'],r['quarter']) for r in rows}
    if len(keys)!=len(rows): raise ValueError('Duplicate store-quarter key')
    grouped=defaultdict(list)
    for r in rows:
        if min(r[k] for k in ('revenue','rent','payroll','cogs','orders'))<=0:
            raise ValueError('Invalid denominator')
        if abs(r['revenue']-r['cogs']-r['gross_profit'])>0.01 or abs(r['gross_profit']-r['operating_expenses']-r['operating_profit'])>0.01:
            raise ValueError('Financial reconciliation failed')
        grouped[r['quarter']].append(r)
    savings=defaultdict(float)
    quarterly=[]
    for quarter,group in sorted(grouped.items()):
        rent_b=mean(r['gross_profit']/r['rent'] for r in group)
        payroll_b=mean(r['gross_profit']/r['payroll'] for r in group)
        waste_b=mean(r['waste']/r['cogs'] for r in group)
        if min(rent_b,payroll_b)<=0: raise ValueError('Invalid benchmark')
        for r in group:
            savings['rent']+=max(0,r['rent']-r['gross_profit']/rent_b)
            savings['payroll']+=max(0,r['payroll']-r['gross_profit']/payroll_b)
            savings['waste']+=max(0,r['waste']-r['cogs']*waste_b)
        revenue=sum(r['revenue'] for r in group)
        profit=sum(r['operating_profit'] for r in group)
        quarterly.append(dict(quarter=quarter,revenue=round(revenue,2),operating_profit=round(profit,2),operating_margin_pct=round(100*profit/revenue,2)))
    revenue=sum(r['revenue'] for r in rows)
    profit=sum(r['operating_profit'] for r in rows)
    saving=sum(savings.values())
    return dict(rows=len(rows),stores=len({r['store_id'] for r in rows}),quarters=len(grouped),
        revenue=round(revenue,2),operating_profit=round(profit,2),operating_margin_pct=round(100*profit/revenue,2),
        loss_making_store_quarters=sum(r['operating_profit']<0 for r in rows),
        loss_making_stores=len({r['store_id'] for r in rows if r['operating_profit']<0}),
        theoretical_savings={k:round(v,2) for k,v in savings.items()},theoretical_savings_total=round(saving,2),
        scenario_operating_profit=round(profit+saving,2),scenario_operating_margin_pct=round(100*(profit+saving)/revenue,2),
        quarterly=quarterly)

if __name__=='__main__':
    result=analyze(read_data())
    output=ROOT/'outputs/summary.json'
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2))

#!/usr/bin/env python3
"""Reconcile this pilot's native SIMULATION ledger, not a general accounting engine."""
import hashlib,json,sys
from decimal import Decimal as D
from pathlib import Path
path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('ledger-v2.json')
raw=path.read_bytes(); m=json.loads(raw,parse_float=D,parse_int=D)
checks=[]
def eq(label,observed,expected):
    checks.append({'check':label,'computed':str(observed),'declared':str(expected),'pass':observed==expected})
p=m['periods'];setup=m['setup'];c=m['closing'];cl=m['claims'];e=m['inventory_experiment'];t=m['trial_resale']
eq('savings split',m['owner_capital']+m['personal_reserve_initial'],m['initial_savings'])
eq('setup cash',m['owner_capital']-setup['equipment']-setup['nonrecoverable_setup']-setup['refundable_rent_deposit'],setup['cash_after_setup'])
previous=setup['cash_after_setup']
for row in p:
    eq(row['id']+' opening continuity',row['cash_open'],previous)
    close=row['cash_open']+row['service_revenue']+row['goods_sales']-sum(row[k] for k in ['operating_cash_cost','goods_purchase','goods_material','equipment_purchase','owner_draw'])
    eq(row['id']+' ending cash',close,row['cash_close']);previous=row['cash_close']
sums={k:sum(row[k] for row in p) for k in ['service_revenue','goods_sales','operating_cash_cost','goods_purchase','goods_material','equipment_purchase','owner_draw']}
eq('service total',sums['service_revenue'],cl['service_revenue_total'])
eq('goods total',sums['goods_sales'],cl['goods_revenue_total'])
eq('operating cost',sums['operating_cash_cost'],cl['operating_cash_cost_total'])
eq('three trial units sold/no remainder',t['items']-t['items_sold'],t['inventory_close'])
eq('trial net',t['sales']-t['purchase']-t['materials'],t['cash_surplus_before_owner_labor_and_common_cost'])
eq('P2 trial receipts',p[1]['goods_sales'],t['sales'])
eq('P2 trial purchase',p[1]['goods_purchase'],t['purchase'])
eq('P2 trial material',p[1]['goods_material'],t['materials'])
eq('forty unit reconciliation',e['items_sold_P3']+e['items_sold_P4'],e['items'])
eq('forty lot receipts',p[2]['goods_sales']+p[3]['goods_sales'],e['sales_total'])
eq('forty lot cash loss',e['purchase']+e['materials']-e['sales_total'],e['cash_loss_before_owner_labor'])
eq('all owned goods receipts',t['sales']+e['sales_total'],sums['goods_sales'])
eq('all owned goods outlay',t['purchase']+t['materials']+e['purchase']+e['materials'],sums['goods_purchase']+sums['goods_material'])
eq('P3 inventory at purchase cost',(e['items']-e['items_sold_P3'])*(e['purchase']/e['items']),p[2]['inventory_at_cost_close'])
eq('P4 inventory exhausted',e['items']-e['items_sold_P3']-e['items_sold_P4'],p[3]['inventory_at_cost_close'])
surplus=sums['service_revenue']+sums['goods_sales']-sums['operating_cash_cost']-sums['goods_purchase']-sums['goods_material']
eq('cash operating surplus before setup/equipment/owner labor',surplus,cl['cash_operating_surplus_before_setup_equipment_owner_labor'])
eq('whole journey closing cash',setup['cash_after_setup']+surplus-sums['equipment_purchase']-sums['owner_draw'],c['business_cash'])
eq('last period closing cash',previous,c['business_cash'])
eq('cash increase since setup',c['business_cash']-setup['cash_after_setup'],cl['cash_after_setup_to_end_increase'])
eq('equipment historical cost',setup['equipment']+sums['equipment_purchase'],c['equipment_historical_cost'])
eq('owner withdrawals',sums['owner_draw'],c['owner_draws_total'])
eq('personal reserve whole period',m['personal_reserve_initial']+c['owner_draws_total']-c['personal_living_spend'],c['personal_reserve'])
passed=all(x['pass'] for x in checks)
print(json.dumps({'input':path.name,'sha256':hashlib.sha256(raw).hexdigest(),'simulation':m['simulation'],'result':'PASS' if passed else 'FAIL','checks':checks,'limits':['Native arithmetic only; author implementation, independent auditor checked predecessor by hand','No monthly personal reserve or daily business liquidity established','No real prices, economic profit, depreciation, source truth, legal compliance or human outcome verified']},ensure_ascii=False,indent=2))
sys.exit(0 if passed else 1)

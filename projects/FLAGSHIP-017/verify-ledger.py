"""Native simulation arithmetic; no market, tax or audience validation."""
from pathlib import Path
import json,hashlib
from decimal import Decimal as D
p=Path(__file__).parent
l=json.loads((p/'ledger.json').read_text(),parse_float=D,parse_int=D)
checks=[]
def check(name,a,b):
    checks.append({'check':name,'observed':str(a),'expected':str(b),'pass':a==b})
i=l['initial'];s=l['summary'];check('capital allocation',i['personal_savings'],i['business_capital']+i['personal_reserve'])
check('opening business uses',i['business_capital'],sum(i[k] for k in ['lease_deposit','equipment_cost','fitout_cost','utensils_cost','preopening_spend','initial_inventory','initial_operating_cash']))
prev_cash=i['initial_operating_cash'];prev_inv=i['initial_inventory'];prev_adv=D(0)
for m in l['months']:
    q=m['month'];check(q+' opening cash',m['opening_operating_cash'],prev_cash);check(q+' opening inventory',m['opening_inventory'],prev_inv);check(q+' opening advances',m['opening_customer_advances'],prev_adv)
    check(q+' product mix',m['whole_cake_sales']+m['retail_pastry_sales'],m['earned_revenue']);check(q+' cake price times units',m['whole_cake_sales'],m['whole_cakes_delivered']*m['weighted_whole_cake_price'])
    check(q+' inventory',m['opening_inventory']+m['purchases']-m['ingredients_packaging_consumed'],m['closing_inventory'])
    check(q+' receipts vs revenue',m['cash_receipts'],m['earned_revenue']+m['closing_customer_advances']-m['opening_customer_advances'])
    check(q+' cash roll',m['opening_operating_cash']+m['cash_receipts']-sum(m[k] for k in ['purchases','rent','payroll_and_employment_budget','other_operating_payments','fiscal_reserve_transfer','owner_draw','capex']),m['closing_operating_cash'])
    check(q+' waste subset',0<=m['waste_cost_in_consumption']<=m['ingredients_packaging_consumed'],True)
    prev_cash=m['closing_operating_cash'];prev_inv=m['closing_inventory'];prev_adv=m['closing_customer_advances']
for target,fields in [('earned_revenue',['earned_revenue']),('purchases',['purchases']),('consumed',['ingredients_packaging_consumed']),('operating_payments',['rent','payroll_and_employment_budget','other_operating_payments']),('fiscal_reserve',['fiscal_reserve_transfer']),('owner_draws',['owner_draw']),('whole_cakes_delivered',['whole_cakes_delivered'])]:
    check('annual '+target,sum(sum(m[k] for k in fields) for m in l['months']),s[target])
check('year end cash',prev_cash,s['closing_operating_cash']);check('exclude unearned advances',prev_cash-prev_adv,s['cash_net_of_unfulfilled_advances_before_any_fiscal_shortfall'])
check('year end bridge',i['initial_operating_cash']+s['earned_revenue']+prev_adv-s['purchases']-s['operating_payments']-s['fiscal_reserve']-s['owner_draws'],prev_cash)
check('personal reserve',i['personal_reserve']-D(12)*D(2),s['personal_reserve_end'])
check('cash generation',s['earned_revenue']-s['purchases']-s['operating_payments']-s['fiscal_reserve'],s['cash_generation_after_fiscal_reservation_before_draws'])
c=l['capacity_scenario'];check('April finishing minutes',c['custom_cakes']*c['custom_finish_minutes_each']+c['standard_cakes']*c['standard_finish_minutes_each'],c['total_finish_minutes'])
result={'ledger_sha256':hashlib.sha256((p/'ledger.json').read_bytes()).hexdigest(),'checks':checks,'count':len(checks),'result':'PASS' if all(x['pass'] for x in checks) else 'FAIL','scope':'Simulated stocks/flows and one capacity arithmetic scenario. Monthly nonnegative cash does not establish daily liquidity. Fiscal reserve is not tax clearance. No accounting profit, market prices or resale value verified.'}
(p/'ledger-verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['count','result','scope']}));raise SystemExit(0 if result['result']=='PASS' else 1)

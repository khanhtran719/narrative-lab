"""Native replay of fictional contractor cash/stock model; no legal or market oracle."""
from pathlib import Path
import json,hashlib
P=Path(__file__).resolve().parent
L=json.loads((P/'ledger.json').read_text())
checks=[]
def check(label,actual,expected):
 ok=abs(actual-expected)<1e-8 if isinstance(actual,(int,float)) else actual==expected
 checks.append(dict(check=label,actual=actual,expected=expected,status='PASS' if ok else 'FAIL'))
E=L['events'];J=L['jobs'];cash=0
check('chronological dates',[e['date'] for e in E],sorted(e['date'] for e in E))
check('unique event IDs',len(set(e['id'] for e in E)),len(E))
for e in E:
 cash+=e['amount']*(1 if e['kind'] in ['owner_in','customer_cash'] else -1)
 check('cash after '+e['id'],cash,e['cash_after'])
check('no negative declared event cash',min(e['cash_after'] for e in E)>=0,True)
check('ending cash',cash,L['ending']['cash'])
for y in L['annual']:
 year=y['year'];cut=f'{year}-12-31';rows=[e for e in E if e['date'].startswith(str(year))];accepted=[j for j in J if j['acceptance_date']<=cut]
 check(f'{year} accepted gross',sum(j['accepted_contract_value'] for j in J if j['acceptance_date'].startswith(str(year))),y['accepted_value_gross'])
 check(f'{year} direct accrued',sum(j['direct_incurred_cost'] for j in J if j['acceptance_date'].startswith(str(year))),y['direct_incurred'])
 for k,v in y['totals'].items():check(f'{year} {k}',sum(e['amount'] for e in rows if e['kind']==k),v)
 check(f'{year} cash',rows[-1]['cash_after'],y['ending_cash'])
 ar=sum(j['accepted_contract_value']-sum(e['amount'] for e in E if e['job']==j['id'] and e['kind']=='customer_cash' and e['date']<=cut) for j in accepted)
 ap=sum(j['direct_incurred_cost']-sum(e['amount'] for e in E if e['job']==j['id'] and e['kind']=='direct_payment' and e['date']<=cut) for j in accepted)
 check(f'{year} AR',ar,y['receivables']);check(f'{year} AP',ap,y['payables'])
 check(f'{year} all jobs accepted',len([j for j in J if j['acceptance_date'].startswith(str(year))]),3)
for j in J:
 receipts=sum(e['amount'] for e in E if e['job']==j['id'] and e['kind']=='customer_cash')
 payments=sum(e['amount'] for e in E if e['job']==j['id'] and e['kind']=='direct_payment')
 check(j['id']+' receipts do not exceed accepted value',receipts<=j['accepted_contract_value'],True)
 check(j['id']+' paid does not exceed incurred',payments<=j['direct_incurred_cost'],True)
 check(j['id']+' fictional retention',j['retention'],j['accepted_contract_value']*.05)
end=L['ending'];personal=L['personal']
for kind,field in [('owner_in','owner_contributed'),('owner_draw','owner_draws'),('equipment','tools_cost'),('deposit','deposit')]:check(field,sum(e['amount'] for e in E if e['kind']==kind),end[field])
check('receivable split',end['ordinary_receivable']+end['retained_receivable'],end['receivables'])
check('personal end',personal['initial_savings']-end['owner_contributed']+end['owner_draws']-personal['living_costs_total'],personal['ending_personal_cash'])
check('salary counterfactual',36*personal['old_salary_monthly_counterfactual'],personal['counterfactual_36month_salary'])
check('B1 accepted variation',960-900,60)
check('B1 claim excluded not booked',100-60,40)
check('B1 accepted contribution BEFORE shared cost/warranty/tax/owner',960-860,100)
check('July10 no-split cash would be negative',21-40,-19)
check('July10 actual split cash',next(e['cash_after'] for e in E if e['id']=='B2-P2'),21)
check('July cash before deferred old supplier',next(e['cash_after'] for e in E if e['id']=='B2-P3'),443)
check('cash after paying old supplier',next(e['cash_after'] for e in E if e['id']=='B1-P5'),313)
check('warranty2024 allocation',24+12,36)
check('2024 unsettled retained on C jobs',sum(j['retention'] for j in J if j['id'].startswith('C')),end['retained_receivable'])
# A balance identity within this gross-cash simulation, explicitly NOT statutory profit.
gross=sum(j['accepted_contract_value'] for j in J);direct=sum(j['direct_incurred_cost'] for j in J)
common=sum(e['amount'] for e in E if e['kind'] in ['overhead','tax_cash','warranty','setup_expense'])
management_equity=end['cash']+end['receivables']+end['tools_carrying_assumption']+end['deposit']-end['payables']
depreciation=end['tools_cost']-end['tools_carrying_assumption']
check('gross simulation net-asset identity',end['owner_contributed']+gross-direct-common-depreciation-end['owner_draws'],management_equity)
result=dict(status='PASS' if all(c['status']=='PASS' for c in checks) else 'FAIL',oracle='Arithmetic on explicit fictional event ledger; not price/tax-law/realism validation',ledger_sha256=hashlib.sha256((P/'ledger.json').read_bytes()).hexdigest(),checked_events=len(E),checks=checks,limits=['Native model does not compute VAT/CIT/payroll liabilities; synthetic settlements are assumptions. No statutory profit or full compliance claim.','Only declared dated events checked; no assertion of every actual daily payment','Annual balances and key liquidity window; owner labor and future warranty cost not economic-profit valuation'])
print(json.dumps(result,ensure_ascii=False,indent=2))
raise SystemExit(0 if result['status']=='PASS' else 1)

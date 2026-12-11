from pathlib import Path
import json,hashlib,datetime
p=Path(__file__).resolve().parents[1];m=json.loads((p/'economic-model-v2.json').read_text())
checks=[]
def check(id,actual,expected,scope):checks.append({'id':id,'status':'PASS' if actual==expected else 'FAIL','actual':actual,'expected':expected,'scope':scope})
cash=m['opening']['cash'];adv=dep=supp=rev=0;trace=[];prior=None
for i,e in enumerate(m['cash_events']):
 dt=datetime.datetime.fromisoformat(e['time']);check(f'event-order-{i}',prior is None or dt>=prior,True,'Chronological declared event order');prior=dt
 cash+=e['cash_delta'];adv+=e['customer_advance_delta'];dep+=e['customer_deposit_delta'];supp+=e['supplier_deposit_asset_delta'];rev+=e['earned_revenue_delta']
 check(f'nonnegative-{i}',min(cash,adv,dep,supp)>=0,True,'No intermediate negative declared balances')
 trace.append({'time':e['time'],'event':e['event'],'cash':cash,'customer_advances':adv,'customer_deposits':dep,'supplier_deposit_asset':supp,'earned_revenue':rev})
check('closing-cash',cash,m['summary_expected']['closing_cash'],'Declared cash events only')
check('earned-revenue',rev,12600000,'A7.8m+B4.8m')
check('closing-obligations',[adv,dep,supp],[0,0,0],'All deposits returned and services earned')
costkeys=['subrental','subrental_transport','customer_transport_A','customer_transport_B','paid_labour','consumables','repairs']
check('cash-costs',sum(m['costs'][k] for k in costkeys),6920000,'Seven in-window cash cost categories')
check('cash-paid-costs',-sum(e['cash_delta'] for e in m['cash_events'] if e['cash_delta']<0 and not e['customer_deposit_delta'] and not e['supplier_deposit_asset_delta']),6920000,'Cash cost schedule reconciles category totals')
check('contribution',rev-6920000,5680000,'Before owner time/overheads/capital')
check('after-owner',rev-6920000-m['labour']['owner_hours']*m['labour']['owner_opportunity_rate'],4210000,'Before overheads/capital; not net profit')
inc=m['incremental_A_addition'];ik=['subrental','subrental_transport','additional_customer_transport','paid_labour','materials']
check('incremental-cash-costs',sum(inc[k] for k in ik),2180000,'Subset, not additional subtraction from whole-window costs')
check('incremental-after-owner',inc['revenue']-sum(inc[k] for k in ik)-inc['owner_opportunity_cost'],100000,'Before overheads/capital')
check('subrental',80*12000+8*40000,1280000,'SIMULATION quotes')
check('buy-alternative',80*180000+8*650000,19600000,'SIMULATION asset outlay, not operating cost')
for name,expected in [('Tuấn',24),('Nga',10),('Minh',24.5)]:
 total=sum(day.get(name,0) for day in m['labour']['daily_hours'].values());check('hours-'+name,total,expected,'Declared paid/on-duty hours')
 spanminutes=0
 for day in m['labour']['work_spans'].values():
  for span in day.get(name,[]):
   a,b=span.split('-');mins=lambda s:int(s[:2])*60+int(s[3:]);spanminutes+=mins(b)-mins(a)
 check('spans-'+name,spanminutes,expected*60,'Explicit work spans and rest gaps')
check('wages',(24+10)*60000,2040000,'Cash wage, excludes contractor teams')
check('owner-time',m['labour']['owner_hours']*m['labour']['owner_opportunity_rate'],1470000,'Non-cash opportunity cost')
for w in m['capacity_windows']:
 calc=(w['chair_count']*w['minutes_per_chair']+w['table_count']*w['minutes_per_table']+w.get('other_person_minutes',0)) if 'chair_count' in w else w['required_person_minutes']
 check(w['id']+'-required',calc,w['required_person_minutes'],'Declared processing/loading tasks')
 check(w['id']+'-available',w['workers']*w['minutes_each'],w['available_person_minutes'],'Person-minutes, not elapsed duration')
 check(w['id']+'-buffer',w['available_person_minutes']-calc,w['buffer_person_minutes'],'No assumed hidden labour')
 check(w['id']+'-fit',calc<=w['available_person_minutes'],True,'Conditional on simulated rates')
check('minimal-subrental-shortfall',160*2+16*5-3*90,130,'Rejected 20/2 plan lacks person-minutes')
for st in m['inventory_states']:
 for typ,total,idx in [('chairs',240,0),('tables',24,1)]:
  check(st['id']+'-owned-'+typ,sum(st['owned_'+typ].values()),total,'Conservation across ready/out/pending/repair')
  check(st['id']+'-borrowed-'+typ,sum(st['borrowed_'+typ].values()),st['borrowed_received_cumulative'][idx]-st['borrowed_returned_cumulative'][idx],'Separate supplier ownership')
check('calendar',[datetime.date(2024,9,n).strftime('%A') for n in range(12,18)],['Thursday','Friday','Saturday','Sunday','Monday','Tuesday'],'Story calendar')
check('supplier-before-deadline',datetime.datetime.fromisoformat(m['subrental']['supplier_receipt'])<datetime.datetime.fromisoformat(m['subrental']['contract_return_deadline']),True,'12:30 < 14:00; borrowed goods not routed to B')
check('B-on-time',datetime.datetime.fromisoformat(m['orders']['B']['delivery']).strftime('%H:%M'),'10:30','B before 11:00 gathering')
outside=[]
for e in m['cash_events']:
 if e['cash_delta']>=0:continue
 day,tm=e['time'].split();inside=any(a<=tm<=b for a,b in [s.split('-') for s in m['labour']['work_spans'].get(day,{}).get('Minh',[])])
 if not inside:outside.append({'time':e['time'],'event':e['event'],'owner_work_spans':m['labour']['work_spans'].get(day,{}).get('Minh',[])})

old=json.loads((p/'economic-model.json').read_text())
for key in old:
 if key not in {'version','labour','costs','summary_expected','incremental_A_addition','operating_assumptions','limitations'}:
  check('unchanged-'+key,m[key],old[key],'Unchanged baseline data, including every cash event and ownership/capacity state')
mins=lambda s:int(s[:2])*60+int(s[3:])
for day,people in m['labour']['work_spans'].items():
 for person,spans in people.items():
  intervals=sorted((mins(a),mins(b)) for a,b in (x.split('-') for x in spans))
  check('nonoverlap-'+day+'-'+person,all(a<b for a,b in intervals) and all(x[1]<=y[0] for x,y in zip(intervals,intervals[1:])),True,'Positive nonoverlapping spans')
  check('daily-'+day+'-'+person,round(sum(b-a for a,b in intervals)/60,4),m['labour']['daily_hours'][day][person],'Recompute hours from clock spans')
  if person!='Minh':check('staff-unchanged-'+day+'-'+person,spans,old['labour']['work_spans'][day][person],'No hidden employee overtime')
manual=m['labour']['manual_payment_work']
check('admin-block-count',len(manual),5,'Five unresolved payment timestamps')
check('new-admin-minutes',sum(x['minutes'] for x in manual),30,'Added explicit fictional admin effort')
for i,b in enumerate(manual):
 a,z=b['manual_work_span'].split('-');e=next(e for e in m['cash_events'] if e['event']==b['event'])
 check('manual-end-'+str(i),b['date']+' '+z,e['time'],'No moved payment timestamp')
 check('manual-duration-'+str(i),mins(z)-mins(a),b['minutes'],'Six minutes is an explicit design assumption')
 check('manual-added-'+str(i),b['manual_work_span'] not in old['labour']['work_spans'][b['date']]['Minh'] and b['manual_work_span'] in m['labour']['work_spans'][b['date']]['Minh'],True,'New rather than double-counted admin')
check('no-out-of-span-payments',outside,[],'All outgoing cash timestamps now covered; coverage is not proof of observed labour')
owner_minutes=sum(mins(b)-mins(a) for day in m['labour']['work_spans'].values() for a,b in (span.split('-') for span in day['Minh']))
check('owner-minutes',owner_minutes,1470,'Twenty four and a half hours')
check('owner-cost-three-places',[owner_minutes/60*m['labour']['owner_opportunity_rate'],m['labour']['owner_opportunity_total'],m['costs']['owner_opportunity_cost_non_cash']],[1470000]*3,'Clock arithmetic vs declared cost')
check('summary-owner-result',rev-m['costs']['cash_total']-owner_minutes/60*m['labour']['owner_opportunity_rate'],m['summary_expected']['contribution_after_owner_opportunity_before_overheads_and_capital'],'Recomputed from events and clock spans')
c=inc['owner_time_comparison']
check('incremental-time',c['selected_A_B_with_addition_hours']-c['base_A_B_without_addition_hours'],inc['owner_extra_hours'],'Explicit common-admin counterfactual, not observed causality')
check('counterfactual-admin-bridge',[c['base_A_B_without_addition_hours']-22,c['selected_A_B_with_addition_hours']-24],[.5,.5],'Same half-hour in both scenarios')
check('sensitivity-all-admin-incremental',inc['cash_contribution']-(inc['owner_extra_hours']+.5)*m['labour']['owner_opportunity_rate'],70000,'Alternative allocation, before overhead/capital')
for worker in ['Minh','Tuấn']:
 check('Tuesday-on-duty-ends-'+worker,old['labour']['work_spans']['2024-09-17'][worker][-1].split('-')[-1],'15:00','Tuấn pay-sheet handover is before end of existing block')
check('Tuesday-owner-only-admin',manual[-1]['manual_work_span'],'17:54-18:00','Final payment after staff departure')
result={'classification':'VERIFIED-arithmetic within SIMULATION only','review_type':'SELF_REVIEW','actor':'author','oracle':'Native-model clock/date/integer recomputation. Reuses D1 checker logic with changed owner-time inputs plus D2 delta checks; no independent reviewer claim.','ledger_sha256':hashlib.sha256((p/'economic-model-v2.json').read_bytes()).hexdigest(),'baseline_ledger_sha256':hashlib.sha256((p/'economic-model.json').read_bytes()).hexdigest(),'checks':checks,'cash_trace':trace,'minimum_cash_including_opening':min([m['opening']['cash']]+[x['cash'] for x in trace]),'payment_times_outside_owner_work_spans':outside,'limits':'New admin duration and incremental attribution are author assumptions. No empirical labour, pricing, market, legal, safety, audio or audience validation.'}
out=p/'evidence/d2-arithmetic-v1.json'
if out.exists():raise RuntimeError('Refuse to overwrite audit; inspect first')
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
failures=[c for c in checks if c['status']=='FAIL']
print(json.dumps({'checks':len(checks),'failures':failures,'cash':cash,'owner_hours':owner_minutes/60,'payment_times_outside_owner_work_spans':outside},ensure_ascii=False,indent=2))
if failures:raise SystemExit(1)

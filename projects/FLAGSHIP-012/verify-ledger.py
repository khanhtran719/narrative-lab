"""Replay this story's native SIMULATION ledger; no market/legal validation."""
import hashlib
import json
from decimal import Decimal as D
from pathlib import Path

ROOT = Path(__file__).resolve().parent
j = json.loads((ROOT / 'ledger.json').read_text(), parse_float=D)
d = json.loads((ROOT / 'ledger-detail.json').read_text(), parse_float=D)
checks = []


def ck(label, actual, expected):
    checks.append({'check': label, 'actual': str(actual), 'expected': str(expected),
                   'pass': D(str(actual)) == D(str(expected))})


i = j['initial']
ck('initial allocation', i['personal_savings'], i['business_capital'] + i['personal_reserve'])
ck('opening business cash', i['opening_business_cash'], i['business_capital'] - i['equipment_cost'] - i['setup_expense'] - i['rental_deposit'])
cash, ar = i['opening_business_cash'], 0
for q in j['periods']:
    k = q['id']
    expense = sum(q[x] for x in ['purchases', 'packing', 'freight', 'paid_labor', 'overhead', 'tax_fee_cash'])
    for name, a, e in [
        ('opening cash', q['cash_start'], cash), ('opening AR', q['ar_start'], ar),
        ('physical mass', q['bought_kg'], q['sold_kg'] + q['discard_or_weight_loss_kg'] + q['inventory_kg_end']),
        ('expense', q['operating_outflow'], expense),
        ('surplus', q['operating_surplus_before_owner_labor_depreciation'], q['revenue'] - expense),
        ('receipts', q['receipts'], q['revenue'] + ar - q['ar_end']),
        ('cash', q['cash_end'], cash + q['receipts'] - expense - q['draw'] - q['capex'])]:
        ck(k + ' ' + name, a, e)
    cash, ar = q['cash_end'], q['ar_end']
l = j['lot']
ck('lot physical mass', l['purchased_kg'], sum(g['kg'] for g in l['grades']))
ck('lot buy cost', l['buy_cost'], D(l['purchased_kg']) * l['buy_price_vnd_per_kg'] / 1000000)
for g in l['grades']:
    ck('lot revenue ' + g['name'], g['revenue'], D(g['kg']) * g['price_vnd_per_kg'] / 1000000)
ck('lot revenue', l['revenue'], sum(g['revenue'] for g in l['grades']))
ck('lot contribution', l['contribution_before_shared_costs_tax'], l['revenue'] - l['buy_cost'] - l['lot_handling_freight_labor'])
w = j['liquidity_window']; cash = w['initial_cash']; trace = []
for e in w['events']:
    cash += e['amount']; trace.append({'date': e['date'], 'event': e['kind'], 'cash': str(cash)})
ck('window ending', cash, w['end_cash'])
ck('Tuesday gap', w['cash_gap_without_sale'], w['committed_payment'] - D(trace[5]['cash']))
ck('Wednesday cash', D(trace[7]['cash']), 14)
for a, b in zip(d['P4_segments'], d['P4_segments'][1:]):
    ck('segment cash continuity ' + b['name'], a['closing_cash'], b['opening_cash'])
    ck('segment AR continuity ' + b['name'], a['closing_ar'], b['opening_ar'])
for t in d['P4_segments']:
    ck(t['name'] + ' cash', t['closing_cash'], t['opening_cash'] + t['receipts'] - t['expense_payments'] - t['owner_draws'])
    ck(t['name'] + ' AR', t['closing_ar'], t['opening_ar'] + t['revenue'] - t['receipts'])
for key, base in [('revenue', 'revenue'), ('receipts', 'receipts'), ('expense_payments', 'operating_outflow'), ('owner_draws', 'draw')]:
    ck('P4 segment sum ' + key, sum(t[key] for t in d['P4_segments']), j['periods'][3][base])
ck('window revenue', d['P4_segments'][1]['revenue'], 15 + 20)
ck('window receipts', d['P4_segments'][1]['receipts'], sum(e['amount'] for e in w['events'] if e['amount'] > 0))
ck('window expense', d['P4_segments'][1]['expense_payments'], -sum(e['amount'] for e in w['events'] if e['amount'] < 0))
t = d['P4_segments'][2]
ck('recovery receipt composition', t['receipts'], t['opening_ar_collected'] + t['new_revenue_collected'])
z = d['P5_collections']
ck('P5 receipts composition', z['receipts'], z['opening_ar_collected'] + z['new_revenue_collected'])
ck('P5 old debt', z['old_ar_remaining'], z['opening_ar'] - z['opening_ar_collected'])
ck('P5 new debt', z['new_ar_remaining'], z['revenue'] - z['new_revenue_collected'])
ck('P5 ending debt', z['closing_ar'], z['old_ar_remaining'] + z['new_ar_remaining'])
ck('P5 original receipts', z['receipts'], j['periods'][4]['receipts'])
ck('P5 original AR', z['closing_ar'], j['periods'][4]['ar_end'])
a = d['delayed_invoice_90']
ck('aged invoice', a['outstanding2024-12-31'], a['amount'] - a['collected_by2024-10-31'] - a['collected_nov_dec'])
e = d['L03_expected_not_actual']
ck('forecast kg', e['purchased_kg'], e['expected_A_kg'] + e['expected_B_kg'] + e['expected_rejected_kg'])
ck('forecast revenue', e['expected_revenue'], D(e['expected_A_kg']) * 25000 / 1000000 + D(e['expected_B_kg']) * 14000 / 1000000)
ck('forecast contribution', e['expected_contribution'], e['expected_revenue'] - e['expected_cost_buy'] - e['expected_direct_cost'])
c = j['closing']
ck('closing cash', c['business_cash'], j['periods'][-1]['cash_end'])
ck('closing AR', c['receivables'], j['periods'][-1]['ar_end'])
ck('draws', c['owner_draws'], sum(q['draw'] for q in j['periods']))
ck('asset cost', c['equipment_historical_cost'], i['equipment_cost'] + sum(q['capex'] for q in j['periods']))
ck('asset carrying value', c['equipment_carrying_value'], c['equipment_historical_cost'] - c['depreciation_simulated'])
ck('personal reserve', c['personal_reserve_end'], i['personal_reserve'] + c['owner_draws'] - c['owner_living_costs'])
ck('equity bridge', c['business_cash'] + c['receivables'] + c['equipment_carrying_value'] + c['rental_deposit'], i['business_capital'] - i['setup_expense'] + sum(q['operating_surplus_before_owner_labor_depreciation'] for q in j['periods']) - c['depreciation_simulated'] - c['owner_draws'])
hashes = {x: hashlib.sha256((ROOT / x).read_bytes()).hexdigest() for x in ['ledger.json', 'ledger-detail.json', 'final-script.md', 'verify-ledger.py']}
assert hashes['ledger.json'] == d['base_ledger_sha256']
result = {'actor': 'author', 'scope': 'Native fictional arithmetic, coordinator self-audit', 'hashes': hashes, 'checks': checks, 'daily_trace': trace, 'total_revenue': str(sum(q['revenue'] for q in j['periods'])), 'result': 'PASS' if all(x['pass'] for x in checks) else 'FAIL', 'limits': ['No statutory tax or profit computation', 'Not market/practitioner/human validation', 'Selected dates only; no daily inventory model outside L03']}
print(json.dumps(result, ensure_ascii=False, indent=2))
raise SystemExit(0 if result['result'] == 'PASS' else 1)

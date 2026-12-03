"""Replay only the declared fictional financial model; not a market/tax oracle."""
import json
from decimal import Decimal, ROUND_CEILING
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
path = root / (sys.argv[1] if len(sys.argv) > 1 else 'ledger.json')
d = json.loads(path.read_text())
checks = []

def check(name, actual, expected):
    assert actual == expected, (name, actual, expected)
    checks.append(name)

i = d['initial']
check('savings allocation', i['personal_savings'], i['capital_contributed'] + i['personal_reserve'])
check('business allocation', i['capital_contributed'], sum(i[k] for k in ['lease_deposit', 'equipment_cost', 'fitout_cost', 'preopening_expensed_cost', 'inventory_cost', 'operating_cash']))
cash, stock = i['operating_cash'], i['inventory_cost']
for n, m in enumerate(d['rows'], 1):
    tag = m['month']
    check(tag + ' chronology', tag, f'2024-{n:02}')
    check(tag + ' cash continuity', m['cash_open'], cash)
    check(tag + ' stock continuity', m['inventory_open'], stock)
    check(tag + ' sales', m['revenue'], int(Decimal(str(m['average_price_thousand_vnd'])) * 1000 * m['cups']))
    check(tag + ' recipe use', m['recipe_consumption'], int(Decimal(str(m['recipe_cost_thousand_vnd'])) * 1000 * m['cups']))
    check(tag + ' waste separate', m['consumed'], m['recipe_consumption'] + m['waste'])
    check(tag + ' stock equation', m['inventory_close'], m['inventory_open'] + m['purchases'] - m['consumed'])
    check(tag + ' fixed breakdown', m['paid_operating'], sum(m['fixed_breakdown'].values()))
    cash += m['revenue'] - m['purchases'] - m['paid_operating'] - m['reserve'] - m['draw'] - m['capex']
    check(tag + ' cash equation', m['cash_close'], cash)
    check(tag + ' month end nonnegative (not daily solvency)', cash >= 0, True)
    stock = m['inventory_close']
check('twelve periods', len(d['rows']), 12)
for field, expected in d['year_totals'].items():
    check('annual ' + field, sum(m[field] for m in d['rows']), expected)
c = d['closing']
check('closing cash', cash, c['operating_cash'])
check('closing stock', stock, c['inventory_cost'])
check('escrow transfers', sum(m['reserve'] for m in d['rows']), c['restricted_fiscal_reserve'])
check('owner living equation', i['personal_reserve'] + d['year_totals']['draw'] - 96000000, c['personal_reserve'])
check('equipment cost basis (not valuation)', i['equipment_cost'] + d['year_totals']['capex'], c['equipment_historical_cost'])
check('annual revenue independent expected total', d['year_totals']['revenue'], 944150000)
check('cash independent expected total', cash, 85650000)
check('annual units independent expected total', d['year_totals']['cups'], 26250)
check('annual operating cash remainder before draw/capex/stock', d['year_totals']['revenue']-d['year_totals']['consumed']-d['year_totals']['paid_operating']-d['year_totals']['reserve'], 75650000)
sc = d['scene_checks']
check('bulk invoice', sc['June_bulk_order_kg']*sc['June_bulk_price_vnd_per_kg'], sc['June_bulk_invoice'])
check('bulk is contained in total purchases', sc['June_bulk_invoice'] <= d['rows'][5]['purchases'], True)
check('June cash decrease', d['rows'][5]['cash_open']-d['rows'][5]['cash_close'], 16900000)
check('grinder outlay', d['rows'][3]['capex'], sc['April_second_grinder_cost'])
be = sc['March_illustrative_break_even']
check('illustrative break-even ceiling excludes owner', int((Decimal(be['fixed_plus_fiscal_reserve']+be['waste']) / Decimal(be['average_contribution_before_waste'])).to_integral_value(rounding=ROUND_CEILING)), be['cups_ceiling'])
check('example cup contribution', 35000-11000, sc['Q3_sample_cup_contribution']['remaining_before_waste_fixed_owner'])
supp = root / 'ledger-supplement.json'
if supp.exists():
    z = json.loads(supp.read_text())
    p, june, july = z['purchase'], z['June'], z['July']
    check('lot composition', p['blend_kg'] + p['filter_kg'], p['kg'])
    check('lot purchase', p['kg']*p['allocated_price_per_kg'], p['cost'])
    check('June blend stock', p['blend_kg']-june['blend_used_kg'], june['blend_end_kg'])
    check('June filter stock', p['filter_kg']-june['filter_used_kg'], june['filter_end_kg'])
    check('June lot value', (june['blend_end_kg']+june['filter_end_kg'])*p['allocated_price_per_kg'], june['lot_end_value'])
    check('July filter disposal', june['filter_end_kg']-july['filter_used_kg']-july['filter_discarded_kg'], 0)
    check('July blend used', june['blend_end_kg'], july['blend_used_kg'])
    check('July discard value', july['filter_discarded_kg']*p['allocated_price_per_kg'], july['filter_discard_value'])
    check('July waste reconciliation', july['filter_discard_value']+z['bounds']['July_other_waste'], d['rows'][6]['waste'])
    check('June lot below aggregate stock', june['lot_end_value'] <= d['rows'][5]['inventory_close'], True)
    check('June lot use', (june['blend_used_kg']+june['filter_used_kg'])*p['allocated_price_per_kg'], z['bounds']['June_lot_recipe_use'])
    check('July lot use', (july['blend_used_kg']+july['filter_used_kg'])*p['allocated_price_per_kg'], z['bounds']['July_lot_recipe_use'])
    check('lot lifetime value', z['bounds']['June_lot_recipe_use']+z['bounds']['July_lot_recipe_use']+july['filter_discard_value'], p['cost'])
    for n, label in [(5,'June'),(6,'July')]:
        check(label+' lot used is subset, not extra cost', z['bounds'][label+'_lot_recipe_use']<=d['rows'][n]['recipe_consumption'], True)
    flow = d['year_totals']['revenue']-d['year_totals']['purchases']-d['year_totals']['paid_operating']-d['year_totals']['reserve']
    check('cash bridge after inventory change', flow, z['cash_bridge']['operating_cash_after_purchases_expenses_fiscal_reserve_before_draw_capex'])
    check('cash bridge closing', i['operating_cash']+flow-d['year_totals']['draw']-d['year_totals']['capex'], c['operating_cash'])
    check('June opening covers declared purchases and paid operation (no tax assumption)', d['rows'][5]['cash_open']>=d['rows'][5]['purchases']+d['rows'][5]['paid_operating'], True)
print(json.dumps({'status':'PASS in declared simulation', 'checks':len(checks), 'ledger_file':path.name, 'annual_sales':d['year_totals']['revenue'], 'closing_operating_balance_not_tax_clearance':cash, 'restricted_reserve':c['restricted_fiscal_reserve'], 'owner_draws':d['year_totals']['draw'], 'not_verified':['market inputs','actual tax','accounting/economic profit','asset resale','intraday liquidity','measured audience/narration']}, ensure_ascii=False, indent=2))

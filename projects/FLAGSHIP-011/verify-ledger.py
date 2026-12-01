"""Project-local replay for N011-native-v1; no framework/runtime changes.

Run from any directory: python3 /absolute/path/to/verify-ledger.py
Prints JSON only; does not update foundation, files, sources or editorial gates.
"""
from pathlib import Path
from decimal import Decimal as D
import hashlib
import json
import sys

P = Path(__file__).resolve().parent
R = P.parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check():
    data = json.loads((P / 'ledger.json').read_text(), parse_float=D, parse_int=D)
    assert data['simulation'] is True and data['schema'] == 'N011-native-v1'
    rows = data['months']
    expected_months = ['2024-09', '2024-10', '2024-11', '2024-12', '2025-01',
                       '2025-02', '2025-03', '2025-04', '2025-05', '2025-06']
    assert [r['month'] for r in rows] == expected_months
    setup = data['setup']
    cash = data['capital'] - setup['expensed'] - setup['equipment'] - setup['refundable_office_deposit']
    assert cash == setup['cash_after_setup'] == D(240)
    ar = ap = D(0)
    trace = []
    for row in rows:
        assert row['opening_operating_cash'] == cash
        costs = sum(row[k] for k in ['broker_split_paid', 'fixed_cost_paid',
                                    'marketing_paid', 'founder_compensation_cost_paid'])
        conservative_low = cash - costs
        assert conservative_low >= 0
        cash += row['fee_collected'] - costs
        ar += row['fee_earned'] - row['fee_collected']
        ap += row['broker_split_incurred'] - row['broker_split_paid']
        assert cash == row['closing_operating_cash']
        assert ar == row['receivable_closing'] and ap == row['commission_payable_closing']
        assert row['fixed_cost_paid'] == sum(data['fixed_cost_composition'].values())
        assert row['fee_earned'] == row['sales'] * D(30)
        assert row['broker_split_incurred'] == row['fee_earned'] * D('0.4')
        trace.append(dict(month=row['month'],closing_cash=cash,receivable=ar,payable=ap,
                          conservative_costs_before_collections_low=conservative_low))
    fields = ['sales', 'fee_earned', 'fee_collected', 'broker_split_incurred',
              'broker_split_paid', 'fixed_cost_paid', 'marketing_paid',
              'founder_compensation_cost_paid', 'founder_net_income']
    totals = {k: sum(r[k] for r in rows) for k in fields}
    assert list(totals.values()) == list(map(D,[22,660,630,264,252,240,108,36,30]))
    c = data['closing']
    assert cash == c['operating_cash'] == D(234)
    assert ar == c['receivables'] == D(30) and ap == c['commission_payable'] == D(12)
    available = cash - ap - c['additional_provision']
    assert available == c['spendable_after_payable_and_provision'] == D(216)
    assert c['equipment_carrying_value'] == setup['equipment'] - c['depreciation_assumption'] == D(16)
    assert c['refundable_office_deposit'] == setup['refundable_office_deposit'] == D(14)
    assert c['owner_capital_returned'] == c['dividends'] == 0
    assert totals['founder_compensation_cost_paid'] == c['founder_compensation_cost']
    assert totals['founder_net_income'] == c['founder_net_income']
    assert data['personal_reserve_initial'] + c['founder_net_income'] - c['personal_living_cost'] == c['personal_reserve_remaining'] == D(60)
    operating = totals['fee_earned'] - totals['broker_split_incurred'] - totals['fixed_cost_paid'] - totals['marketing_paid'] - totals['founder_compensation_cost_paid']
    result = operating - setup['expensed'] - c['depreciation_assumption']
    assert result == D(-18)
    net_model = cash + ar + c['equipment_carrying_value'] + c['refundable_office_deposit'] - ap - c['additional_provision']
    assert net_model == data['capital'] + result - c['additional_provision'] == D(276)
    sizes = {}
    for name in ['draft-v1.md', 'candidate-script-v2.md']:
        lines = (P / name).read_text().splitlines()
        narration = '\n'.join(l for l in lines if l.strip() and not l.startswith('#') and not l.startswith('*'))
        units = len(narration.split())
        sizes[name] = dict(whitespace_units=units,estimated_minutes=[round(units/250,2),round(units/220,2)],
                           measured_duration=False,chapters=sum(l.startswith('## ') for l in lines))
    base = json.loads((P / 'baseline-verification-input.json').read_text())
    changes = [n for n,h in base['protected'].items() if not (R/n).is_file() or digest(R/n) != h]
    assert not changes, changes
    return dict(status='PASS_IN_DECLARED_SCOPE',unit='million VND',simulation=True,
                input_sha256={n:digest(P/n) for n in ['ledger.json','draft-v1.md','candidate-script-v2.md','verify-ledger.py']},
                trace=trace,totals=totals,closing_cash=cash,cash_after_payable_and_provision=available,
                operating_simulation_surplus=operating,result_after_setup_and_depreciation=result,
                net_model_assets_after_provision=net_model,personal_reserve_remaining=c['personal_reserve_remaining'],
                minimum_costs_before_collections=min(x['conservative_costs_before_collections_low'] for x in trace),
                narration=sizes,baseline=dict(commit=base['baseline'],protected_files=len(base['protected']),changed=changes),
                limitations=['Verifies only declared simulation arithmetic; prices, fees and transaction volume remain fictional.',
                             'Conservative timing test covers declared operating flows only, VAT assumed segregated.',
                             'Not statutory accounts, tax audit, market validation, literary review or G4 approval.',
                             'Narrative reconciliation and official legal scope require the separate author audit.'])


if __name__ == '__main__':
    try:
        print(json.dumps(check(),ensure_ascii=False,indent=2,default=str))
    except (AssertionError,ValueError,KeyError,OSError) as exc:
        print(json.dumps(dict(status='FAIL_OR_BLOCKED',error=str(exc)),ensure_ascii=False))
        sys.exit(1)

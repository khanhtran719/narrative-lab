#!/usr/bin/env python3
"""Declared simulation ledger arithmetic. Never a factual/accounting sign-off."""
import argparse
from datetime import date
from decimal import (Context, Decimal, DivisionByZero, Inexact, InvalidOperation,
                     Overflow, ROUND_HALF_EVEN, Rounded, localcontext)
import json
from pathlib import Path
import re
import sys


class AuditError(ValueError):
    pass


BALANCES = ('cash', 'receivables', 'payables', 'advances', 'debt', 'assets', 'owner_capital')
KINDS = {'capital', 'invoice', 'collect', 'cost', 'pay', 'advance',
         'earn_advance', 'draw', 'loan', 'repay', 'equipment'}


def text(value, label):
    if not isinstance(value, str) or not value.strip():
        raise AuditError(label + ' must be nonempty text')


def shape(value, required, optional=()):
    if not isinstance(value, dict) or not set(required) <= value.keys() or value.keys() - set(required) - set(optional):
        raise AuditError('missing/unknown object fields: expected ' + ', '.join(required))


def amount(value):
    # Finite plain decimals only; fixed bounds make exact addition possible.
    if not isinstance(value, str) or not re.fullmatch(r'(0|[1-9][0-9]{0,17})(\.[0-9]{1,6})?', value):
        raise AuditError('amount must be a nonnegative decimal string (18 integer, 6 fractional digits max)')
    return Decimal(value)


def number(value):
    result = format(value, 'f')
    return result.rstrip('0').rstrip('.') if '.' in result else result


def audit(data):
    shape(data, ('simulation', 'unit', 'opening', 'events'), ('owner_labor_cost',))
    if data['simulation'] is not True:
        raise AuditError('only explicitly simulated ledgers are supported')
    text(data['unit'], 'unit')
    shape(data['opening'], BALANCES)
    balances = {key: amount(data['opening'][key]) for key in BALANCES}
    labor = data.get('owner_labor_cost')
    labor = None if labor is None else amount(labor)
    if not isinstance(data['events'], list) or len(data['events']) > 10000:
        raise AuditError('events must be a list of at most 10000 ordered records')
    events, ids, previous = [], set(), None
    for event in data['events']:
        shape(event, ('id', 'date', 'kind', 'amount', 'basis'))
        text(event['id'], 'id'); text(event['basis'], 'basis')
        if event['id'] in ids:
            raise AuditError('duplicate event id: ' + event['id'])
        ids.add(event['id'])
        if not isinstance(event['date'], str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', event['date']):
            raise AuditError('date must be YYYY-MM-DD')
        try:
            current = date.fromisoformat(event['date'])
        except ValueError as exc:
            raise AuditError('invalid calendar date') from exc
        if previous and current < previous:
            raise AuditError('reverse chronology; input is never sorted silently')
        previous = current
        if not isinstance(event['kind'], str) or event['kind'] not in KINDS:
            raise AuditError('unknown event kind')
        events.append((event, amount(event['amount'])))
    findings, trace = [], []
    revenue = costs = draws = Decimal(0)
    # Do not inherit caller exponent limits, rounding or disabled error traps.
    exact = Context(prec=40, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                    capitals=1, clamp=0, flags=[],
                    traps=[InvalidOperation, DivisionByZero, Overflow, Inexact, Rounded])
    with localcontext(exact):
        for event, value in events:
            kind = event['kind']
            settlement = {'collect': 'receivables', 'pay': 'payables',
                          'earn_advance': 'advances', 'repay': 'debt'}.get(kind)
            if settlement and value > balances[settlement]:
                findings.append({'event': event['id'], 'code': 'OVER_SETTLEMENT',
                                 'balance': settlement, 'available': number(balances[settlement]),
                                 'attempted': number(value)})
            if kind == 'capital':
                balances['cash'] += value; balances['owner_capital'] += value
            elif kind == 'invoice':
                balances['receivables'] += value; revenue += value
            elif kind == 'collect':
                balances['receivables'] -= value; balances['cash'] += value
            elif kind == 'cost':
                balances['payables'] += value; costs += value
            elif kind == 'pay':
                balances['payables'] -= value; balances['cash'] -= value
            elif kind == 'advance':
                balances['advances'] += value; balances['cash'] += value
            elif kind == 'earn_advance':
                balances['advances'] -= value; revenue += value
            elif kind == 'draw':
                balances['cash'] -= value; draws += value
            elif kind == 'loan':
                balances['cash'] += value; balances['debt'] += value
            elif kind == 'repay':
                balances['cash'] -= value; balances['debt'] -= value
            elif kind == 'equipment':
                balances['cash'] -= value; balances['assets'] += value
            if balances['cash'] < 0:
                findings.append({'event': event['id'], 'code': 'NEGATIVE_CASH',
                                 'cash': number(balances['cash'])})
            trace.append({'event': event['id'], 'date': event['date'],
                          'balances': {k: number(v) for k, v in balances.items()}})
        surplus = revenue - costs
        return {'status': 'FAIL' if findings else 'PASS', 'simulation': True, 'unit': data['unit'],
                'scope': 'Declared arithmetic and event order only; not narrative, factual, legal or accounting approval',
                'balances': {k: number(v) for k, v in balances.items()},
                'earned_revenue': number(revenue), 'incurred_costs': number(costs),
                'owner_draws': number(draws), 'operating_surplus': number(surplus),
                'economic_surplus': None if labor is None else number(surplus - labor),
                'findings': findings, 'trace': trace}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise AuditError('duplicate JSON key: ' + key)
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ledger', type=Path)
    args = parser.parse_args()
    try:
        result = audit(json.loads(args.ledger.read_text(encoding='utf-8'), object_pairs_hook=unique_object))
    except (OSError, UnicodeError, ValueError, RecursionError) as exc:
        print(json.dumps({'status': 'BLOCKED', 'error': str(exc)}))
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result['status'] == 'PASS' else 1


if __name__ == '__main__':
    sys.exit(main())

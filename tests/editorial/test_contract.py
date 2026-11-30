"""Exact arithmetic/property and CLI boundary oracles, independent integer cents."""
import copy
import json
from pathlib import Path
import random
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'studio'))
import integrity as i
from test_integrity import model, event

ROOT = Path(__file__).resolve().parents[2]


class LedgerContractTests(unittest.TestCase):
    def test_decimal_arithmetic_matches_integer_cents(self):
        rng = random.Random(32)
        for _ in range(60):
            initial, sale, expense = (rng.randrange(100000) for _ in range(3))
            money = lambda cents: f'{cents // 100}.{cents % 100:02d}'
            data = model([event('s','2026-01-01','invoice',money(sale)),
                          event('c','2026-01-01','collect',money(sale)),
                          event('e','2026-01-01','cost',money(expense)),
                          event('p','2026-01-01','pay',money(expense))])
            data['opening']['cash'] = money(initial)
            result = i.audit(data)
            from decimal import Decimal
            self.assertEqual(initial + sale - expense, Decimal(result['balances']['cash']) * 100)
            self.assertEqual(sale - expense, Decimal(result['operating_surplus']) * 100)
            self.assertEqual('FAIL' if initial + sale < expense else 'PASS', result['status'])

    def test_strict_shapes_precision_and_unknown_inputs(self):
        invalid = [None, [], {}, dict(model([]), simulation=1), dict(model([]), unit=''),
                   dict(model([]), events={}), dict(model([]), hidden='transaction')]
        for value in ['Infinity', '1e3', '1.0000001', '1000000000000000000', '', ' 1', 1, 1.0, False]:
            invalid.append(model([event('x','2026-01-01','capital',value)]))
        for data in invalid:
            before = copy.deepcopy(data)
            with self.subTest(data=data), self.assertRaises(i.AuditError): i.audit(data)
            self.assertEqual(before, data)
        data = model([]); del data['opening']['cash']
        with self.assertRaises(i.AuditError): i.audit(data)
        data = model([event('x','2026-02-29','cost','0')])
        with self.assertRaises(i.AuditError): i.audit(data)

    def test_caller_decimal_context_cannot_change_result(self):
        from decimal import localcontext, Overflow, Underflow, Inexact
        data = model([event('c','2026-01-01','capital','1')])
        with localcontext() as caller:
            caller.prec=2; caller.Emax=0; caller.Emin=0
            caller.traps[Overflow]=False
            caller.traps[Underflow]=False
            caller.traps[Inexact]=False
            result=i.audit(data)
            self.assertEqual('21',result['balances']['cash'])
            self.assertEqual('PASS',result['status'])
            self.assertEqual(2,caller.prec)
            self.assertEqual(0,caller.Emax)

    def test_deep_json_returns_blocked_without_traceback(self):
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/'nested.json'
            content='['*1500+'0'+']'*1500
            path.write_text(content)
            run=subprocess.run([sys.executable,str(ROOT/'studio/integrity.py'),str(path)],capture_output=True,text=True)
            self.assertEqual(2,run.returncode)
            self.assertEqual('BLOCKED',json.loads(run.stdout)['status'])
            self.assertNotIn('Traceback',run.stderr)
            self.assertEqual(content,path.read_text())

    def test_zero_and_upper_precision_no_rounding(self):
        data = model([event('x','2024-02-29','capital','999999999999999999.999999'),
                      event('z','2024-02-29','draw','0')])
        self.assertEqual('1000000000000000019.999999', i.audit(data)['balances']['cash'])

    def test_cli_exit_status_and_never_rewrites_input(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td)/'ledger.json'
            cases = [(json.dumps(model([])), 0, 'PASS'),
                     ((ROOT/'tests/editorial/fixtures/timing-ledger.json').read_text(), 1, 'FAIL'),
                     ('{"simulation":true,"simulation":false}', 2, 'BLOCKED'),
                     ('not json', 2, 'BLOCKED')]
            for content, exit_code, status in cases:
                path.write_text(content)
                run = subprocess.run([sys.executable,str(ROOT/'studio/integrity.py'),str(path)],capture_output=True,text=True)
                self.assertEqual(exit_code, run.returncode, run.stderr)
                self.assertEqual(status, json.loads(run.stdout)['status'])
                self.assertEqual(content, path.read_text())

if __name__ == '__main__': unittest.main()

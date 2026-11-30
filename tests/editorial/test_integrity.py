import copy
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'studio'))
import integrity as i


def model(events):
    return {'simulation':True,'unit':'million VND','opening':{'cash':'20','receivables':'0','payables':'0','advances':'0','debt':'0','assets':'0','owner_capital':'20'},'owner_labor_cost':None,'events':events}


def event(id,day,kind,amount):return {'id':id,'date':day,'kind':kind,'amount':amount,'basis':'simulation assumption '+id}


class IntegrityTests(unittest.TestCase):
    def test_profit_is_not_cash_and_owner_labor_unknown(self):
        data=model([event('sale','2026-01-01','invoice','100'),event('cost','2026-01-02','cost','60'),event('pay','2026-01-03','pay','60')])
        before=copy.deepcopy(data);r=i.audit(data)
        self.assertEqual('-40',r['balances']['cash']);self.assertEqual('40',r['operating_surplus'])
        self.assertIsNone(r['economic_surplus']);self.assertEqual('FAIL',r['status']);self.assertEqual(data,before)

    def test_advance_is_obligation_not_earned_revenue(self):
        r=i.audit(model([event('a','2026-01-01','advance','30')]))
        self.assertEqual('50',r['balances']['cash']);self.assertEqual('30',r['balances']['advances']);self.assertEqual('0',r['earned_revenue'])

    def test_same_totals_different_timing(self):
        a=event('invoice','2026-01-01','invoice','100');b=event('cost','2026-01-01','cost','60')
        early=model([a,b,event('collect','2026-01-02','collect','100'),event('pay','2026-01-03','pay','60')])
        late=model([a,b,event('pay','2026-01-02','pay','60'),event('collect','2026-01-03','collect','100')])
        self.assertEqual(i.audit(early)['balances'],i.audit(late)['balances'])
        self.assertEqual('PASS',i.audit(early)['status']);self.assertEqual('FAIL',i.audit(late)['status'])

    def test_owner_draw_and_equipment_are_not_operating_expense(self):
        r=i.audit(model([event('asset','2026-01-01','equipment','5'),event('draw','2026-01-02','draw','3')]))
        self.assertEqual('12',r['balances']['cash']);self.assertEqual('5',r['balances']['assets']);self.assertEqual('0',r['incurred_costs']);self.assertEqual('3',r['owner_draws'])

    def test_invalid_inputs_rejected_and_untouched(self):
        for e in [event('x','2026-13-01','cost','1'),event('x','2026-01-01','cost',True),event('x','2026-01-01','cost','NaN'),event('x','2026-01-01','unknown','1'),event('x','2026-01-01','cost','-1')]:
            data=model([e]);old=copy.deepcopy(data)
            with self.assertRaises(i.AuditError):i.audit(data)
            self.assertEqual(data,old)

    def test_duplicate_or_reverse_chronology_rejected(self):
        for events in [[event('x','2026-01-01','cost','1')]*2,[event('a','2026-01-02','cost','1'),event('b','2026-01-01','cost','1')]]:
            with self.assertRaises(i.AuditError):i.audit(model(events))

    def test_cannot_collect_or_earn_more_than_obligation(self):
        for kind in ['collect','pay','earn_advance','repay']:
            r=i.audit(model([event('x','2026-01-01',kind,'1')]))
            self.assertEqual('FAIL',r['status']);self.assertTrue(r['findings'])

    def test_valid_full_flows_and_labor_scoped(self):
        data=model([event('c','2026-01-01','capital','10'),event('l','2026-01-01','loan','5'),event('r','2026-01-02','repay','5'),event('a','2026-01-02','advance','12'),event('e','2026-01-03','earn_advance','12'),event('i','2026-01-03','invoice','8'),event('collect','2026-01-04','collect','8'),event('cost','2026-01-04','cost','4'),event('pay','2026-01-05','pay','4')]);data['owner_labor_cost']='6'
        r=i.audit(data);self.assertEqual('PASS',r['status']);self.assertEqual('46',r['balances']['cash']);self.assertEqual('10',r['economic_surplus'])

if __name__=='__main__':unittest.main()

"""Real persisted foundation transitions; judgments synthetic, not actor authentication."""
import copy
import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'tests/foundation'))
sys.path.insert(0, str(ROOT/'studio'))
import test_state as baseline
import foundation as f


class EditorialIntegrationTests(unittest.TestCase):
    setUp = baseline.FoundationTests.setUp
    artifact = baseline.FoundationTests.artifact
    ready = baseline.FoundationTests.ready
    assess = baseline.FoundationTests.assess

    def save(self):
        f.atomic_write(self.root/'project-state.json', self.s)

    def apply(self, op, **kwargs):
        self.s = f.apply(self.root, dict(op=op, **kwargs), self.s['revision'])

    def test_review_handoff_resolution_current_final_and_human_pending(self):
        self.ready('G2')
        self.artifact('draft', 'E2:P3/v1 SYNTHETIC: With 20 cash, no financing or other receipts, pay 60 today.', kind='script', status='FROZEN', dependencies={'architecture':['all']})
        self.assess('G3',['brief','architecture','draft'],details={'full_read':True,'strengths':['explicit resource constraint'],'findings':[], 'disposition':'contract fixture only','execution_receipt':'report-G3'},actor_id='fixture-critic',execution_id='fixture-context')
        self.artifact('final', 'SYNTHETIC final v1 retains E2:P3: pay 60 using only 20.', kind='script',status='FROZEN',dependencies={'draft':['all']})
        self.assess('G4',['final'],details={'rechecks':'synthetic transport fixture','claims':'payment claim','limits':'not substantive approval'})
        self.save()
        for stage in ['research','architecture','drafting','review']:
            self.apply('transition',stage=stage,reason='synthetic prerequisite progression')
        report = copy.deepcopy(next(r for r in self.s['evidence'] if r['gate'] == 'G3'))
        item = dict(id='E2-CASH', severity='Critical', confirmed=True, material_hold=False,
                    affected=['draft','final'], summary='20 cannot fund a payment of 60', locator='E2:P3/v1')
        report['details']['findings'] = [item]
        self.apply('evidence', record=report)
        self.assertNotEqual('PASS', f.gates(self.s,self.root)['G3'])
        canonical = dict(item, disposition='acknowledged', resolution=None,
                         origins=[f.snapshots(self.s,[report['report']])])
        self.apply('finding', record=canonical)
        self.assertEqual('PASS', f.gates(self.s,self.root)['G3'])
        self.assertEqual('HOLD', f.gates(self.s,self.root)['G4'])
        self.apply('transition',stage='revision',reason='completed review, open finding')
        self.apply('transition',stage='final_integrity',reason='final requires correction')
        before = (self.root/'project-state.json').read_bytes()
        with self.assertRaises(f.ContractError):
            self.apply('transition', stage='human_acceptance', reason='cannot skip held integrity')
        self.assertEqual(before,(self.root/'project-state.json').read_bytes())
        self.artifact('final', 'SYNTHETIC final v2: With only 20 cash and no financing, decline the order requiring 60 today. No payment or delivery occurs.', kind='script',status='FROZEN',impact='financial',reason='remove impossible payment and dependent delivery')
        self.assess('G4',['final'],details={'rechecks':'v2 refusal and no delivery inspected; original draft preserved','claims':'no impossible payment remains','limits':'synthetic local claim only'})
        self.artifact('resolution', 'SYNTHETIC: final v2 refuses unaffordable order and removes delivery; draft remains historical.', kind='evidence')
        self.save()
        canonical.update(disposition='resolved',resolution={
            'changed_or_removed_claim':'SYNTHETIC disposition: remove impossible payment from final, retain draft history',
            'evidence':f.snapshots(self.s,['resolution']), 'rechecked':f.snapshots(self.s,['draft','final'])})
        self.apply('finding',record=canonical)
        self.assertEqual('PASS', f.gates(self.s,self.root)['G4'])
        self.assertEqual('PENDING', f.gates(self.s,self.root)['G5'])
        self.apply('transition',stage='human_acceptance',reason='scoped contract checks, no human receipt')
        path=self.root/'final-next.md';path.write_text('SYNTHETIC revised final: other payment timing requires new audit.')
        self.apply('register',key='final',path=path.name,kind='script',owner='author',status='FROZEN',impact='financial',reason='changed payment timing')
        self.assertNotEqual('PASS', f.gates(self.s,self.root)['G4'])
        self.assertEqual('PENDING', f.gates(self.s,self.root)['G5'])
        self.assertFalse(f.validate(f.load(self.root),self.root))

    def test_current_primary_G2_requires_primary_fields_even_when_fresh(self):
        self.ready('G2');self.save()
        original=copy.deepcopy(self.s['evidence'][-1])
        report=copy.deepcopy(original)
        for key in ['ambition','vision','experience_gap']: del report['details'][key]
        self.assertTrue(f.targets_current(self.s,self.root,report['targets']))
        self.apply('evidence',record=report)
        self.assertEqual('PASS',f.gates(self.s,self.root)['G1'])
        self.assertEqual('HOLD',f.gates(self.s,self.root)['G2'])
        self.apply('evidence',record=original)
        self.assertEqual('PASS',f.gates(self.s,self.root)['G2'])

    def test_missing_whole_read_and_author_identity_cannot_grant_review(self):
        self.ready('G3');self.save()
        original=copy.deepcopy(self.s['evidence'][-1])
        for change in ['partial','author']:
            report=copy.deepcopy(original)
            if change=='partial': report['details']['full_read']=False
            else: report['actor_id']='author'
            self.apply('evidence',record=report)
            self.assertNotEqual('PASS',f.gates(self.s,self.root)['G3'])
            self.assertFalse(f.validate(self.s,self.root))

if __name__ == '__main__': unittest.main()

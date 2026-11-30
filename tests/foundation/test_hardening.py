"""F77–F82 requirement-derived counterexamples; real temp files, synthetic judgments.
HIGH: no false COMPLETE, no stranded write owner, exact evidence, no dropped blockers.
Oracle: user hardening task §§4–9, not implementation details. Originals retained in Git.
"""
import copy
import json
import unittest
import test_state as baseline
import foundation as f


class HardeningTests(unittest.TestCase):
    setUp = baseline.FoundationTests.setUp
    artifact = baseline.FoundationTests.artifact
    ready = baseline.FoundationTests.ready
    assess = baseline.FoundationTests.assess
    task = baseline.FoundationTests.task
    finding = baseline.FoundationTests.finding

    def ref(self, key):
        return f.snapshots(self.s,[key]) if self.s['schema_version'] == 2 else key

    def partial(self, tid):
        f.finish(self.s,self.root,tid,{'status':'PARTIAL','scope':'synthetic partial',
            'gaps':['missing mechanism'],'unresolved':[],'next_action':'answer gap','evidence':[]})

    def change_brief(self):
        b=copy.deepcopy(self.s['brief']);b['constraints'].append('narrower synthetic scope')
        (self.root/'brief-v2.json').write_text(json.dumps(b))
        f.register(self.s,self.root,'brief','brief-v2.json','brief','author',impact='all',reason='scope changed')

    def test_F77_existing_output_and_old_acceptance_are_not_current_work(self):
        self.artifact('research');self.artifact('acceptance',kind='evidence')
        tid=self.task();f.start(self.s,self.root,tid)
        output={'status':'COMPLETE','scope':'expand research','gaps':[],'unresolved':[],
                'next_action':'G1','evidence':['research'],
                'acceptance':{'checked_by':'author','method':'read','evidence':'acceptance'}}
        try:f.finish(self.s,self.root,tid,output)
        except f.ContractError:pass
        self.assertNotEqual('COMPLETE',self.s['tasks'][tid]['status'])

    def test_F78_exhausted_partial_not_offered_as_startable(self):
        tid=self.task()
        for _ in range(2):f.start(self.s,self.root,tid);self.partial(tid)
        with self.assertRaises(f.ContractError):f.start(self.s,self.root,tid)
        self.assertNotEqual('CONTINUE_PARTIAL',f.resume(self.s,self.root)['action'])

    def test_F78_stale_pending_not_offered_as_startable(self):
        tid=self.task();self.change_brief()
        with self.assertRaises(f.ContractError):f.start(self.s,self.root,tid)
        self.assertNotEqual('CONTINUE_PARTIAL',f.resume(self.s,self.root)['action'])

    def test_F78_positive_but_insufficient_budget_detected_before_dispatch(self):
        self.s['budget']['limit_seconds']=50;tid=self.task()
        with self.assertRaises(f.ContractError):f.start(self.s,self.root,tid)
        self.assertNotEqual('CONTINUE_PARTIAL',f.resume(self.s,self.root)['action'])

    def test_F79_execution_receipt_supersession_requires_new_assessment(self):
        self.ready('G3');self.artifact('execution',kind='evidence')
        r=copy.deepcopy(self.s['evidence'][-1]);r['details']['execution_receipt']=self.ref('execution')
        f.add_evidence(self.s,self.root,r)
        self.assertEqual('PASS',f.gates(self.s,self.root)['G3'])
        self.artifact('execution','different execution record',kind='evidence')
        self.assertNotEqual('PASS',f.gates(self.s,self.root)['G3'])

    def test_F80_bad_execution_receipt_rejected_before_commit(self):
        self.ready('G3');f.atomic_write(self.root/'project-state.json',self.s)
        before=(self.root/'project-state.json').read_bytes()
        r=copy.deepcopy(self.s['evidence'][-1]);r['details']['execution_receipt']=['not a receipt']
        with self.assertRaises(f.ContractError):f.apply(self.root,{'op':'evidence','record':r},0)
        self.assertEqual(before,(self.root/'project-state.json').read_bytes())
        self.assertEqual('PASS',f.gates(f.load(self.root),self.root)['G3'])

    def test_F81_all_noncentral_is_not_research_readiness(self):
        self.ready('G1');self.s['evidence'][0]['details']['coverage'][0]['central']=False
        self.assertNotEqual('PASS',f.gates(self.s,self.root)['G1'])

    def test_F82_review_critical_cannot_disappear_in_handoff(self):
        self.ready()
        review=next(r for r in self.s['evidence'] if r['gate']=='G3')
        review['details']['findings']=[{'id':'CRITICAL-1','severity':'Critical','confirmed':True,
            'material_hold':False,'affected':['draft'],'summary':'Synthetic chronology failure','locator':'paragraph 1'}]
        self.assertNotEqual('PASS',f.gates(self.s,self.root)['G4'])


if __name__=='__main__':unittest.main()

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

    def completion(self, tid, mode='REVALIDATED', **overrides):
        t=self.s['tasks'][tid]
        data=dict(task_id=tid,attempt=len(t['attempts']),inputs=t['inputs'],
                  outputs=f.snapshots(self.s,t['outputs']),mode=mode,checked_by='fixture-owner',method='controlled semantic inspection')
        data.update(overrides)
        self.artifact('acceptance',json.dumps(data),kind='evidence')
        return {'status':'COMPLETE','scope':'controlled work','gaps':[],'unresolved':[],
                'next_action':'readiness','evidence':t['outputs'],
                'acceptance':{'evidence':f.snapshots(self.s,['acceptance'])}}

    def reject_atomic(self, action):
        f.atomic_write(self.root/'project-state.json',self.s)
        before=(self.root/'project-state.json').read_bytes()
        with self.assertRaises(f.ContractError): f.apply(self.root,action,self.s['revision'])
        self.assertEqual(before,(self.root/'project-state.json').read_bytes())
        self.assertFalse(f.validate(f.load(self.root),self.root))
        f.gates(f.load(self.root),self.root);f.resume(f.load(self.root),self.root)

    def test_F77_produced_and_reused_with_current_acceptance(self):
        for mode in ['PRODUCED','UPDATED','REUSED','REVALIDATED']:
            with self.subTest(mode=mode):
                self.setUp();self.artifact('research');tid=self.task();f.start(self.s,self.root,tid)
                if mode in {'PRODUCED','UPDATED'}: self.artifact('research','new synthesis')
                f.finish(self.s,self.root,tid,self.completion(tid,mode))
                self.assertEqual('COMPLETE',self.s['tasks'][tid]['status'])
                self.assertFalse(f.validate(self.s,self.root))

    def test_F77_wrong_task_old_attempt_and_unchanged_production(self):
        for overrides in [{'task_id':'different-task'},{'attempt':1},{'mode':'PRODUCED'}]:
            with self.subTest(overrides=overrides):
                self.setUp();self.artifact('research');tid=self.task();f.start(self.s,self.root,tid)
                self.partial(tid);f.start(self.s,self.root,tid)
                f.finish(self.s,self.root,tid,self.completion(tid,**overrides))
                self.assertEqual('PARTIAL',self.s['tasks'][tid]['status'])

    def test_F77_snapshot_changes_invalidate_acceptance(self):
        for target in ['brief','research','acceptance']:
            with self.subTest(target=target):
                self.setUp();self.artifact('research');tid=self.task();f.start(self.s,self.root,tid)
                out=self.completion(tid)
                if target=='brief': self.change_brief()
                elif target=='research': self.artifact('research','new uncaptured content')
                else: self.artifact('acceptance','{}',kind='evidence')
                f.finish(self.s,self.root,tid,out)
                self.assertEqual('PARTIAL',self.s['tasks'][tid]['status'])

    def test_F79_completed_receipt_supersession_preserves_history_but_reports_stale(self):
        self.artifact('research');tid=self.task();f.start(self.s,self.root,tid)
        f.finish(self.s,self.root,tid,self.completion(tid))
        old=copy.deepcopy(self.s['tasks'][tid])
        self.artifact('unrelated','unrelated',kind='evidence')
        self.assertEqual([],f.resume(self.s,self.root)['stale_tasks'])
        self.artifact('acceptance','{}',kind='evidence')
        self.assertEqual([tid],f.resume(self.s,self.root)['stale_tasks'])
        self.assertEqual(old,self.s['tasks'][tid])
        self.assertFalse(f.validate(self.s,self.root))

    def replacement(self, tid, new_id):
        t=copy.deepcopy(self.s['tasks'][tid]);t.update(id=new_id,replaces=tid,replacement_reason='current scope, same work',inputs=f.snapshots(self.s,['brief']))
        f.add_task(self.s,self.root,t);return new_id

    def test_F78_retirement_replacement_keeps_attempts_outputs_budget(self):
        tid=self.task();f.start(self.s,self.root,tid);self.artifact('research',status='PARTIAL');self.partial(tid)
        history=copy.deepcopy(self.s['tasks'][tid]['attempts']);self.change_brief()
        self.assertEqual('RETIRE_OR_REPLAN_TASK',f.resume(self.s,self.root)['action'])
        f.retire(self.s,self.root,tid,'scope stale; retain old work')
        new=self.replacement(tid,'T2');self.assertEqual(100,self.s['budget']['reserved_seconds'])
        f.start(self.s,self.root,new);self.partial(new)
        self.assertEqual(200,self.s['budget']['reserved_seconds'])
        self.assertEqual(history,self.s['tasks'][tid]['attempts'])
        with self.assertRaises(f.ContractError):f.start(self.s,self.root,new)
        f.retire(self.s,self.root,new,'lineage exhausted')
        with self.assertRaises(f.ContractError):self.replacement(new,'T3')
        with self.assertRaises(f.ContractError):self.task('RESET')
        self.assertEqual(200,self.s['budget']['reserved_seconds'])

    def test_F78_running_retirement_rejected_and_pending_replacement_allowed(self):
        tid=self.task();f.start(self.s,self.root,tid)
        self.reject_atomic({'op':'retire','task_id':tid,'reason':'unknown side effects'})
        self.assertEqual('RECONCILE_RUNNING_TASK',f.resume(self.s,self.root)['action'])
        self.partial(tid);f.retire(self.s,self.root,tid,'reconciled partial')
        with self.assertRaises(f.ContractError):f.retire(self.s,self.root,tid,'again')
        new=self.replacement(tid,'T2')
        self.assertEqual('CONTINUE_PARTIAL',f.resume(self.s,self.root)['action'])
        with self.assertRaises(f.ContractError):self.replacement(tid,'T3')
        self.assertEqual('PENDING',self.s['tasks'][new]['status'])

    def test_F80_malformed_gate_details_never_commit(self):
        self.ready()
        cases=[('G1','source_origins',[{}]),('G1','coverage',[{'central':True}]),
               ('G1','legal',{'applicable':'yes'}),('G1','legal',{'applicable':True,'scope_checked':[]}),
               ('G2','genre',{}),('G3','findings','Critical'),('G3','findings',[{}]),
               ('G3','strengths',{}),('G3','full_read','yes'),('G3','execution_receipt',{'report-G3':{'version':True,'sha256':'x'}}),
               ('G4','rechecks',[])]
        for gate,key,bad in cases:
            with self.subTest(gate=gate,key=key):
                r=copy.deepcopy(next(r for r in self.s['evidence'] if r['gate']==gate));r['details'][key]=bad
                self.reject_atomic({'op':'evidence','record':r})
        r=copy.deepcopy(self.s['evidence'][-1]);r.update(gate='G5',kind='human_acceptance',actor_id='user',details={'external_reference':{},'decision':['accepted']})
        self.reject_atomic({'op':'evidence','record':r})

    def test_F80_malformed_completion_and_resolution_never_commit(self):
        self.artifact('research');tid=self.task();f.start(self.s,self.root,tid)
        out=self.completion(tid)
        for bad in [[],{'evidence':'acceptance'},{'evidence':{'acceptance':{'version':1,'sha256':'x'}}}]:
            with self.subTest(bad=bad):
                o=copy.deepcopy(out);o['acceptance']=bad;self.reject_atomic({'op':'finish','task_id':tid,'output':o})
        finding=self.finding();finding['affected']=['research'];finding['disposition']='resolved'
        for evidence,rechecked in [('acceptance',f.snapshots(self.s,['research'])),(f.snapshots(self.s,['acceptance']),[])]:
            finding['resolution']={'changed_or_removed_claim':'fixture correction','evidence':evidence,'rechecked':rechecked}
            self.reject_atomic({'op':'finding','record':finding})

    def test_F80_valid_legal_human_and_schema1_fails_closed(self):
        self.ready();d=self.s['evidence'][0]['details']
        d['legal']={'applicable':True,'geography':'fixture locale','period':'fixture period','model':'fixture model','official_locator':'fixture only','scope_checked':True}
        self.assess('G5',['final'],kind='human_acceptance',actor_id='user',details={'decision':'accepted','external_reference':'synthetic human fixture only'})
        self.assertEqual('PASS',f.gates(self.s,self.root)['G5'])
        self.s['schema_version']=1
        f.atomic_write(self.root/'project-state.json',self.s);before=(self.root/'project-state.json').read_bytes()
        self.assertEqual('BLOCKED',f.resume(self.s,self.root)['status'])
        with self.assertRaises(f.ContractError):f.apply(self.root,{'op':'transition','stage':'research','reason':'begin'},0)
        self.assertEqual(before,(self.root/'project-state.json').read_bytes())

    def test_F81_central_partial_and_scoped_peripheral_gap(self):
        self.ready('G1');d=self.s['evidence'][0]['details']
        for status in ['PARTIAL','UNSUPPORTED','NOT_APPLICABLE']:
            d['coverage'][0]['status']=status;self.assertEqual('HOLD',f.gates(self.s,self.root)['G1'])
        d['coverage'][0]['status']='COVERED'
        c=copy.deepcopy(d['coverage'][0]);c.update(central=False,status='UNSUPPORTED',gap='No verified peripheral evidence',implication='Exclude peripheral claim')
        d['coverage'].append(c);self.assertEqual('PASS',f.gates(self.s,self.root)['G1'])

    def review_finding(self, **kw):
        r=next(r for r in self.s['evidence'] if r['gate']=='G3')
        finding={'id':'REVIEW-1','severity':'Critical','confirmed':True,'material_hold':False,'affected':['draft','final'],
                 'summary':'fixture chronology contradiction','locator':'paragraph 1'}
        finding.update(kw);r['details']['findings']=[finding]
        return finding,r

    def canonical(self,finding,review):
        c=copy.deepcopy(finding);c.update(disposition='acknowledged',resolution=None,origins=[{review['report']:review['report_input']}])
        f.record_finding(self.s,self.root,c);return c

    def test_F82_critical_or_material_hold_transfer_and_current_resolution(self):
        for fields in [{},{'severity':'Major','confirmed':False,'material_hold':True}]:
            with self.subTest(fields=fields):
                self.setUp();self.ready();finding,r=self.review_finding(**fields)
                self.assertNotEqual('PASS',f.gates(self.s,self.root)['G3'])
                c=self.canonical(finding,r)
                self.assertEqual('PASS',f.gates(self.s,self.root)['G3'])
                self.assertEqual('HOLD',f.gates(self.s,self.root)['G4'])
                self.artifact('resolution',kind='evidence')
                c.update(disposition='resolved',resolution={'changed_or_removed_claim':'fixture corrected scope','evidence':f.snapshots(self.s,['resolution']),
                        'rechecked':f.snapshots(self.s,['draft','final'])})
                f.record_finding(self.s,self.root,c)
                self.assertEqual('PASS',f.gates(self.s,self.root)['G4'])
                self.artifact('unrelated',kind='evidence');self.assertEqual('PASS',f.gates(self.s,self.root)['G4'])
                self.artifact('resolution','changed verification',kind='evidence')
                self.assertEqual('HOLD',f.gates(self.s,self.root)['G4'])
                self.assertEqual('acknowledged',self.s['findings'][0]['history'][0]['disposition'])

    def test_F82_new_review_cannot_erase_old_unresolved_finding(self):
        self.ready();finding,r=self.review_finding();self.canonical(finding,r)
        self.artifact('new-review',kind='evidence');latest=copy.deepcopy(r);latest.update(report='new-review');latest['details']['findings']=[]
        f.add_evidence(self.s,self.root,latest)
        self.assertEqual('PASS',f.gates(self.s,self.root)['G3'])
        self.assertEqual('HOLD',f.gates(self.s,self.root)['G4'])
        self.s['findings']=[]
        self.assertNotEqual('PASS',f.gates(self.s,self.root)['G4'])

    def test_F82_minor_not_global_blocker_duplicates_conflicts_rejected(self):
        self.ready();finding,r=self.review_finding(severity='Minor',confirmed=False)
        self.assertEqual('PASS',f.gates(self.s,self.root)['G4'])
        duplicate=copy.deepcopy(r);duplicate['details']['findings'].append(finding)
        self.reject_atomic({'op':'evidence','record':duplicate})
        c=self.canonical(finding,r)
        self.reject_atomic({'op':'finding','record':c})
        changed=copy.deepcopy(c);changed['severity']='Major'
        self.reject_atomic({'op':'finding','record':changed})
        lost=copy.deepcopy(c);lost['origins']=[]
        self.reject_atomic({'op':'finding','record':lost})
        changed=copy.deepcopy(r);changed['details']['findings'][0]['severity']='Major'
        self.reject_atomic({'op':'evidence','record':changed})


    def test_HR1_historical_G2_survives_genre_change_then_requires_recheck(self):
        b=copy.deepcopy(self.s['brief']);b['genre']='workplace-drama'
        (self.root/'drama-brief.json').write_text(json.dumps(b))
        f.register(self.s,self.root,'brief','drama-brief.json','brief','author',reason='drama brief')
        self.ready('G2')
        r=self.s['evidence'][-1]
        for k in ['ambition','vision','experience_gap']:del r['details'][k]
        self.assertEqual('PASS',f.gates(self.s,self.root)['G2'])
        old=copy.deepcopy(self.s['evidence']);b=copy.deepcopy(b);b['genre']='primary'
        (self.root/'primary-brief.json').write_text(json.dumps(b))
        f.atomic_write(self.root/'project-state.json',self.s)
        updated=f.apply(self.root,dict(op='register',key='brief',path='primary-brief.json',kind='brief',owner='author',reason='new brief'),0)
        self.assertEqual(old,updated['evidence'])
        self.assertFalse(f.validate(updated,self.root))
        self.assertNotEqual('PASS',f.gates(updated,self.root)['G2'])

    def test_HR2_malformed_acceptance_never_persists_on_partial_paths(self):
        for status,gaps in [('PARTIAL',[]),('BLOCKED',[]),('FAILED',[]),('COMPLETE',['remaining gap'])]:
            with self.subTest(status=status,gaps=gaps):
                self.setUp();self.artifact('research');tid=self.task();f.start(self.s,self.root,tid)
                out=self.completion(tid);self.artifact('acceptance','not JSON',kind='evidence')
                out.update(status=status,gaps=gaps,acceptance={'evidence':f.snapshots(self.s,['acceptance'])})
                self.reject_atomic({'op':'finish','task_id':tid,'output':out})


if __name__=='__main__':unittest.main()

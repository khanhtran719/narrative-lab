"""Requirement-derived oracles; all narrative/assessment data are synthetic."""
import copy
import json
import multiprocessing
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'studio'))
import foundation as f


class FoundationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.s = f.initialize(self.root, 'SYNTH-TEST', 'Kinh tế xưởng may', mode='synthetic')

    def artifact(self, name, text=None, **kw):
        old = self.s['artifacts'].get(name)
        version = old['version'] + 1 if old else 1
        path = name + '-v' + str(version) + '.md'
        (self.root / path).write_text(text or ('SYNTHETIC ' + name), encoding='utf-8')
        f.register(self.s, self.root, name, path, kw.pop('kind', 'other'),
                   kw.pop('owner', 'author'), kw.pop('status', 'READY'), **kw)

    def ready(self, through='G4'):
        self.artifact('research', kind='research')
        self.assess('G1', ['brief', 'research'], details={
            'source_origins': ['synthetic-origin-' + str(i) for i in range(8)],
            'coverage': [{'domain':'occupation','question':'How?', 'status':'COVERED',
                          'central':True, 'implication':'Changes decision', 'gap':'none', 'locator':'fixture paragraph 1'}],
            'legal': {'applicable':False, 'reason':'No legal assertions in fixture'}})
        if through == 'G1': return
        self.artifact('architecture', kind='architecture', dependencies={'research':['all']})
        self.assess('G2', ['brief','research','architecture'], details={
            k:'synthetic assessed' for k in ['promise','ambition','vision','experience_gap','scope','genre','causality','industry','world','ending']})
        if through == 'G2': return
        self.artifact('draft',kind='script',status='FROZEN', dependencies={'architecture':['all']})
        self.assess('G3',['brief','architecture','draft'], details={
            'full_read':True,'strengths':['fixture strength'],'findings':[], 'disposition':'No fixture changes',
            'execution_receipt':'report-G3'}, actor_id='fixture-critic', execution_id='fixture-context')
        if through == 'G3': return
        self.artifact('final',kind='script',status='FROZEN', dependencies={'draft':['all']})
        self.assess('G4',['final'],details={'rechecks':'All fixture dependencies inspected','claims':'scoped','limits':'synthetic only'})

    def assess(self, gate, targets, details=None, **kw):
        report='report-'+gate
        self.artifact(report, kind='evidence')
        r=dict(gate=gate,kind='fixture',actor_id='author',execution_id='fixture-context',
               report=report,targets=f.snapshots(self.s,targets),scope='synthetic full scope',
               limitations='fixture only, no actual independent/human verdict',result='PASS',details=details or {})
        if gate == 'G3' and isinstance(r['details'].get('execution_receipt'), str):
            r['details']['execution_receipt'] = f.snapshots(self.s, [r['details']['execution_receipt']])
        r.update(kw)
        f.add_evidence(self.s,self.root,r)

    def task(self, task_id='T1', actor='author', outputs=None, role='A1'):
        outputs=outputs or ['research']
        task={'id':task_id,'project_id':self.s['project_id'],'purpose':'Synthesize fixture research',
              'role':role,'actor':actor,'inputs':f.snapshots(self.s,['brief']),
              'context':f.context_for(role), 'permissions':'project-owned', 'writes':outputs,'outputs':outputs,
              'acceptance_criteria':['actual synthesis with gaps'], 'limit_seconds':100,
              'stop_conditions':['deadline'], 'failure_behavior':'preserve partial', 'escalation':'missing central evidence'}
        f.add_task(self.s,self.root,task)
        return task_id

    def test_FND004_initial_valid(self):
        self.assertEqual([], f.validate(self.s,self.root))
        self.assertEqual('intake',self.s['stage'])

    def test_FND005_cannot_jump_to_accepted(self):
        with self.assertRaises(f.ContractError): f.transition(self.s,self.root,'accepted','skip')
        self.assertEqual('intake',self.s['stage'])

    def test_FND006_stale_draft_hash(self):
        self.ready('G3')
        p=self.root/self.s['artifacts']['draft']['path']; p.write_text('changed')
        self.assertNotEqual('PASS',f.gates(self.s,self.root)['G3'])
        self.assertTrue(any('hash' in x for x in f.validate(self.s,self.root)))

    def test_FND007_missing_file(self):
        self.artifact('draft',kind='script'); (self.root/self.s['artifacts']['draft']['path']).unlink()
        self.assertTrue(any('missing' in x for x in f.validate(self.s,self.root)))
        self.assertEqual('BLOCKED',f.resume(self.s,self.root)['status'])

    def test_FND008_financial_selective(self):
        self.artifact('research'); self.artifact('assumptions')
        self.artifact('ledger',dependencies={'assumptions':['financial']})
        self.artifact('audit',dependencies={'ledger':['all']})
        research=copy.deepcopy(self.s['artifacts']['research'])
        self.artifact('assumptions', 'changed cash date',impact='financial',reason='payment date changed')
        self.assertEqual('STALE',self.s['artifacts']['ledger']['status'])
        self.assertEqual('STALE',self.s['artifacts']['audit']['status'])
        self.assertEqual(research,self.s['artifacts']['research'])

    def test_FND009_typo_preserves_research_but_review_not_reused(self):
        self.ready('G3'); research=copy.deepcopy(self.s['artifacts']['research'])
        self.artifact('draft','fixed spelling',kind='script',status='FROZEN',impact='editorial',reason='spelling only')
        self.assertEqual('PASS',f.gates(self.s,self.root)['G1'])
        self.assertNotEqual('PASS',f.gates(self.s,self.root)['G3'])
        self.assertEqual(research,self.s['artifacts']['research'])

    def finding(self, critical=False):
        return {'id':'F','severity':'Critical' if critical else 'Major','confirmed':critical,
                'material_hold':not critical,'disposition':'disclosed','affected':['final'],'resolution':None}

    def test_FND010_critical_blocks(self):
        self.ready(); self.s['findings']=[self.finding(True)]
        self.assertEqual('HOLD',f.gates(self.s,self.root)['G4'])

    def test_FND011_disclosed_hold_blocks(self):
        self.ready(); self.s['findings']=[self.finding()]
        self.assertEqual('HOLD',f.gates(self.s,self.root)['G4'])

    def test_FND012_resolution_requires_current_recheck(self):
        self.ready(); r=self.finding();r['disposition']='resolved'
        self.s['findings']=[r]
        self.assertEqual('HOLD',f.gates(self.s,self.root)['G4'])
        r['resolution']={'changed_or_removed_claim':'deleted fixture claim','evidence':f.snapshots(self.s,['report-G4']),
                         'rechecked':f.snapshots(self.s,['final'])}
        self.assertEqual('PASS',f.gates(self.s,self.root)['G4'])
        self.artifact('final','new claim',kind='script',status='FROZEN',impact='all',reason='claim changed')
        self.assertNotEqual('PASS',f.gates(self.s,self.root)['G4'])

    def test_FND013_no_human_acceptance(self):
        self.ready();self.assertEqual('PENDING',f.gates(self.s,self.root)['G5'])
        self.assess('G5',['final'],actor_id='author',kind='human_acceptance',details={'external_reference':'AI says yes','decision':'accepted'})
        self.assertNotEqual('PASS',f.gates(self.s,self.root)['G5'])

    def test_FND014_self_review_rejected(self):
        self.ready('G3'); self.s['evidence'][-1]['kind']='independent_review'
        self.s['evidence'][-1]['actor_id']='author'
        self.assertNotEqual('PASS',f.gates(self.s,self.root)['G3'])

    def test_FND015_research_context_excludes_corpus(self):
        c=f.context_for('A1'); self.assertFalse(any('projects/FLAGSHIP' in x['path'] for x in c))
        self.assertTrue(any('research-standard' in x['path'] for x in c))

    def test_FND016_critic_needs_actual_full_script(self):
        self.artifact('summary'); t=self.task(role='A1')
        task=copy.deepcopy(self.s['tasks'][t]);task['role']='A2'; task['permissions']='read-only'
        with self.assertRaises(f.ContractError): f.validate_task(self.s,self.root,task)
        self.artifact('draft',kind='script',status='FROZEN')
        task['inputs']=f.snapshots(self.s,['brief','draft'])
        task['context']=f.context_for('A2', self.s['artifacts']['draft']['path'])
        f.validate_task(self.s,self.root,task)

    def test_FND018_ownership_conflict(self):
        self.artifact('research',owner='researcher'); self.task(actor='researcher')
        with self.assertRaises(f.ContractError): self.task('T2',actor='other')

    def test_FND019_partial_recovery_and_budget_preserved(self):
        self.artifact('research','five synthetic sources',status='PARTIAL')
        tid=self.task();f.start(self.s,self.root,tid)
        f.finish(self.s,self.root,tid,{'status':'PARTIAL','scope':'five sources','gaps':['remaining sources'],
                                     'unresolved':[],'next_action':'answer missing questions','evidence':['research']})
        result=f.resume(self.s,self.root)
        self.assertEqual('CONTINUE_PARTIAL',result['action']); self.assertEqual(1100,result['remaining_seconds'])
        self.assertTrue((self.root/self.s['artifacts']['research']['path']).exists())

    def test_FND020_acknowledgement_not_complete(self):
        tid=self.task();f.start(self.s,self.root,tid)
        f.finish(self.s,self.root,tid,{'status':'COMPLETE','scope':'read inputs','gaps':[],
                                     'unresolved':[],'next_action':'none','evidence':[]})
        self.assertEqual('PARTIAL',self.s['tasks'][tid]['status'])

    def test_FND021_reservation_not_reset_by_retry(self):
        self.s['budget']['limit_seconds']=100; tid=self.task(); f.start(self.s,self.root,tid)
        self.s['tasks'][tid]['status']='FAILED'
        with self.assertRaises(f.ContractError): f.start(self.s,self.root,tid)
        self.assertEqual(100,self.s['budget']['reserved_seconds'])
        self.assertEqual('BUDGET_EXHAUSTED',f.resume(self.s,self.root)['action'])

    def test_FND022_unavailable_reviewer_not_self_fallback(self):
        self.ready('G2');self.s['stage']='review'
        self.assertEqual('PENDING',f.gates(self.s,self.root)['G3'])
        self.assertEqual('OBTAIN_INDEPENDENT_REVIEW',f.resume(self.s,self.root)['action'])

    def test_FND023_interrupted_active_reconciles(self):
        tid=self.task();f.start(self.s,self.root,tid)
        self.assertEqual('RECONCILE_RUNNING_TASK',f.resume(self.s,self.root)['action'])
        self.assertEqual('RUNNING',self.s['tasks'][tid]['status'])

    def test_FND024_corrupt_json_not_overwritten(self):
        p=self.root/'project-state.json';p.write_text('{broken')
        with self.assertRaises(f.ContractError): f.load(self.root)
        self.assertEqual('{broken',p.read_text())

    def test_atomic_failure_preserves_state(self):
        before=(self.root/'project-state.json').read_bytes()
        with mock.patch.object(f.os,'replace',side_effect=OSError('injected before replace')):
            with self.assertRaises(OSError): f.apply(self.root,{'op':'transition','stage':'research','reason':'begin'},0)
        self.assertEqual(before,(self.root/'project-state.json').read_bytes())
        self.assertFalse((self.root/'.foundation.lock').exists())

    def test_stale_writer_and_existing_lock(self):
        f.apply(self.root,{'op':'transition','stage':'research','reason':'begin'},0)
        with self.assertRaises(f.ContractError): f.apply(self.root,{'op':'transition','stage':'research','reason':'old'},0)
        (self.root/'.foundation.lock').write_text('synthetic lock')
        with self.assertRaises(f.ContractError): f.apply(self.root,{'op':'transition','stage':'research','reason':'other'},1)
        self.assertEqual('synthetic lock',(self.root/'.foundation.lock').read_text())

    def test_path_and_schema_fail_closed(self):
        with self.assertRaises(f.ContractError): f.safe_path(self.root,'../outside')
        with self.assertRaises(f.ContractError): f.safe_path(self.root,'.git/config')
        self.s['schema_version']=99;self.assertTrue(f.validate(self.s,self.root))
        (self.root/'escape').symlink_to('/private/tmp')
        with self.assertRaises(f.ContractError): f.safe_path(self.root,'escape/x')

    def test_lite_does_not_bypass_eight_or_coverage(self):
        self.ready('G1');self.s['profile']='lite'
        r=self.s['evidence'][0];r['details']['source_origins']=['same']*10
        self.assertEqual('HOLD',f.gates(self.s,self.root)['G1'])
        r['details']['source_origins']=[str(i) for i in range(8)]
        r['details']['coverage'][0]['status']='UNSUPPORTED'
        self.assertEqual('HOLD',f.gates(self.s,self.root)['G1'])

    def test_fixture_verdict_rejected_in_live_project(self):
        self.ready();self.s['mode']='live'
        self.assertNotEqual('PASS',f.gates(self.s,self.root)['G1'])

    def test_complete_requires_nonempty_scope_and_acceptance(self):
        self.artifact('research'); self.artifact('acceptance',kind='evidence')
        t=self.task();f.start(self.s,self.root,t)
        with self.assertRaises(f.ContractError):
            f.finish(self.s,self.root,t,{'status':'COMPLETE','scope':'','gaps':[],
                'unresolved':[],'next_action':'none','evidence':['research'],
                'acceptance':{'checked_by':'author','method':'content read','evidence':f.snapshots(self.s,['acceptance'])}})

    def test_invalid_evidence_shape_fail_closed(self):
        self.ready('G1');self.s['evidence'][0]['targets']='not a mapping'
        self.assertTrue(f.validate(self.s,self.root))
        self.assertEqual('HOLD',f.gates(self.s,self.root)['G1'])

    def test_resume_uses_ready_gate_not_stale_checkpoint_label(self):
        self.ready('G1');self.s['stage']='research'
        self.assertEqual('DESIGN_ARCHITECTURE',f.resume(self.s,self.root)['action'])

    def test_declared_duration_is_not_default(self):
        with tempfile.TemporaryDirectory() as root:
            s=f.initialize(root,'DURATION','drama',duration=5,genre='workplace-drama')
            self.assertEqual('user',s['brief']['duration_minutes']['origin'])

    def test_two_concurrent_writers_cannot_both_commit(self):
        import subprocess
        payload=self.root/'action.json';payload.write_text(json.dumps({'op':'transition','stage':'research','reason':'test'}))
        cmd=[sys.executable,str(Path(f.__file__)), 'apply', str(self.root), str(payload),'--revision','0']
        procs=[subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE) for _ in range(2)]
        results=[p.communicate(timeout=10) for p in procs]
        self.assertEqual([0,2], sorted(p.returncode for p in procs))
        self.assertEqual(1,f.load(self.root)['revision'])

    def test_review_R1_stale_latest_hold_never_revives_old_pass(self):
        self.ready()
        self.artifact('hold-report',kind='evidence')
        r=copy.deepcopy(self.s['evidence'][-1]);r.update(report='hold-report',result='HOLD')
        f.add_evidence(self.s,self.root,r)
        self.assertEqual('HOLD',f.gates(self.s,self.root)['G4'])
        self.artifact('hold-report','new unassessed report version',kind='evidence',impact='editorial',reason='report revised')
        self.assertNotEqual('PASS',f.gates(self.s,self.root)['G4'])

    def test_review_R2_actual_draft_owner_cannot_self_review(self):
        self.ready('G3')
        self.s['artifacts']['draft']['owner']='writer-x'
        r=self.s['evidence'][-1];r['actor_id']='writer-x';r['execution_id']='writer-x'
        self.assertNotEqual('PASS',f.gates(self.s,self.root)['G3'])

    def test_review_R3_gate_artifact_kind_enforced(self):
        self.ready();self.s['artifacts']['final']['kind']='research'
        self.assertNotEqual('PASS',f.gates(self.s,self.root)['G4'])
        self.s['artifacts']['final']['kind']='script';self.s['artifacts']['draft']['kind']='other'
        self.assertNotEqual('PASS',f.gates(self.s,self.root)['G3'])

    def test_review_R3_kind_identity_cannot_silently_change(self):
        self.artifact('draft',kind='script')
        with self.assertRaises(f.ContractError): self.artifact('draft',kind='research')

    def test_review_R4_malformed_resolution_is_rejected_without_write(self):
        self.ready();r=self.finding(True);r['disposition']='resolved';r['resolution']=['not an object']
        f.atomic_write(self.root/'project-state.json',self.s)
        before=(self.root/'project-state.json').read_bytes()
        with self.assertRaises(f.ContractError):f.apply(self.root,{'op':'finding','record':r},0)
        self.assertEqual(before,(self.root/'project-state.json').read_bytes())
        self.s['findings']=[r]
        self.assertTrue(f.validate(self.s,self.root))
        self.assertEqual('BLOCKED',f.resume(self.s,self.root)['status'])

    def test_init_does_not_overwrite(self):
        before=(self.root/'brief.json').read_bytes()
        with self.assertRaises(f.ContractError): f.initialize(self.root,'OTHER','overwrite')
        self.assertEqual(before,(self.root/'brief.json').read_bytes())

    def test_g4_stale_unrelated_work_does_not_block_current_final(self):
        self.ready()
        self.artifact('discarded-option', status='STALE')
        self.assertEqual('PASS', f.gates(self.s, self.root)['G4'])
        self.s['artifacts']['final']['dependencies']['discarded-option'] = ['financial']
        self.assertEqual('HOLD', f.gates(self.s, self.root)['G4'])

    def test_resume_reports_superseded_completed_task_without_rewriting_history(self):
        self.artifact('research'); self.artifact('acceptance', kind='evidence')
        tid = self.task(); f.start(self.s, self.root, tid)
        self.artifact('acceptance', json.dumps({'task_id':tid,'attempt':1,'inputs':self.s['tasks'][tid]['inputs'],
            'outputs':f.snapshots(self.s,['research']),'mode':'REVALIDATED','checked_by':'author','method':'fixture content read'}),kind='evidence')
        f.finish(self.s, self.root, tid, {'status':'COMPLETE', 'scope':'synthetic synthesis',
            'gaps':[], 'unresolved':[], 'next_action':'readiness', 'evidence':['research'],
            'acceptance':{'checked_by':'author', 'method':'content read', 'evidence':f.snapshots(self.s,['acceptance'])}})
        old_output = copy.deepcopy(self.s['tasks'][tid]['output'])
        self.artifact('research', 'additional controlled finding', impact='research', reason='new evidence')
        self.assertEqual([tid], f.resume(self.s, self.root)['stale_tasks'])
        self.assertEqual('COMPLETE', self.s['tasks'][tid]['status'])
        self.assertEqual(old_output, self.s['tasks'][tid]['output'])
        self.assertEqual(100, self.s['budget']['reserved_seconds'])

    def test_resume_reopens_failed_prerequisite_before_human_acceptance(self):
        self.ready()
        self.s['stage'] = 'human_acceptance'
        self.artifact('final', 'revised ending', kind='script', status='FROZEN',
                      impact='editorial', reason='new final requires current integrity receipt')
        result = f.resume(self.s, self.root)
        self.assertEqual('RECHECK_FINAL_INTEGRITY', result['action'])
        self.assertEqual('BLOCKED', result['status'])
        self.assertEqual('human_acceptance', self.s['stage'])

if __name__=='__main__': unittest.main()

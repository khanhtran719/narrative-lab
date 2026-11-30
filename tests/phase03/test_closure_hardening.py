"""Contract-derived regressions for independent full-foundation review findings."""
import copy
from pathlib import Path
import sys
import tempfile
import threading
import unittest
from unittest import mock
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'foundation'))
import test_state as helpers
f=helpers.f

class ClosureTests(unittest.TestCase):
    setUp=helpers.FoundationTests.setUp
    artifact=helpers.FoundationTests.artifact
    task=helpers.FoundationTests.task
    ready=helpers.FoundationTests.ready
    assess=helpers.FoundationTests.assess

    def test_init_excludes_other_init_until_commit(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory); reached=threading.Event(); release=threading.Event(); errors=[]
            original=f.need
            def pause(condition,message):
                original(condition,message)
                if message=='refusing to overwrite project' and threading.current_thread().name=='init-A':
                    reached.set()
                    if not release.wait(5): raise RuntimeError('test synchronization timeout')
            def first():
                try:f.initialize(root,'A','first')
                except Exception as e:errors.append(e)
            with mock.patch.object(f,'need',side_effect=pause):
                thread=threading.Thread(target=first,name='init-A');thread.start()
                try:
                    self.assertTrue(reached.wait(5))
                    # A has passed the empty-root check, before any brief/state write.
                    with self.assertRaises(f.ContractError):f.initialize(root,'B','second')
                finally:release.set();thread.join(5)
            self.assertFalse(errors);self.assertFalse(thread.is_alive());self.assertEqual('A',f.load(root)['project_id'])

    def test_init_respects_existing_apply_lock(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);(root/'.foundation.lock').write_text('another live coordinator')
            with self.assertRaises(f.ContractError):f.initialize(root,'B','second')
            self.assertFalse((root/'brief.json').exists());self.assertFalse((root/'project-state.json').exists())
            self.assertEqual('another live coordinator',(root/'.foundation.lock').read_text())

    def test_numeric_task_identity_rejected_before_roundtrip(self):
        with self.assertRaises(f.ContractError):self.task(task_id=1)
        self.assertEqual({},self.s['tasks'])

    def test_validation_rejects_nonstring_task_identity(self):
        self.task();t=self.s['tasks'].pop('T1');t['id']=1;self.s['tasks'][1]=t
        self.assertTrue(f.validate(self.s,self.root))

    def test_new_reviewer_output_cannot_later_become_script(self):
        self.artifact('draft',kind='script',status='FROZEN')
        self.task();t=copy.deepcopy(self.s['tasks'].pop('T1'))
        t.update(role='A2',actor='critic',permissions='read-only',writes=['review-output'],outputs=['review-output'],
                 inputs=f.snapshots(self.s,['brief','draft']),context=f.context_for('A2',self.s['artifacts']['draft']['path']))
        f.add_task(self.s,self.root,t);f.start(self.s,self.root,'T1')
        with self.assertRaises(f.ContractError):self.artifact('review-output',kind='script',status='FROZEN',owner='critic')
        self.assertNotIn('review-output',self.s['artifacts'])
        self.artifact('review-output',kind='evidence',owner='critic')
        self.assertEqual([],f.validate(self.s,self.root))
        self.s['artifacts']['review-output']['kind']='script'
        self.assertTrue(f.validate(self.s,self.root))

    def test_gate_report_requires_evidence_kind(self):
        self.ready('G1');r=copy.deepcopy(self.s['evidence'][-1]);r['report']='brief'
        with self.assertRaises(f.ContractError):f.add_evidence(self.s,self.root,r)
        r['report_input']=f.snapshots(self.s,['brief'])['brief'];self.s['evidence'].append(r)
        self.assertTrue(f.validate(self.s,self.root));self.assertNotEqual('PASS',f.gates(self.s,self.root)['G1'])

    def test_resolved_git_alias_is_not_an_artifact(self):
        (self.root/'.git').mkdir();(self.root/'.git'/'config').write_text('not a secret fixture')
        (self.root/'metadata').symlink_to(self.root/'.git',target_is_directory=True)
        with self.assertRaises(f.ContractError):f.register(self.s,self.root,'alias','metadata/config','other','author')
        self.assertNotIn('alias',self.s['artifacts'])

    def test_git_directory_itself_symlinked_is_excluded(self):
        (self.root/'git-data').mkdir();(self.root/'git-data'/'config').write_text('metadata fixture')
        (self.root/'.git').symlink_to(self.root/'git-data',target_is_directory=True)
        (self.root/'metadata').symlink_to(self.root/'.git',target_is_directory=True)
        with self.assertRaises(f.ContractError):f.register(self.s,self.root,'alias','metadata/config','other','author')
        self.assertNotIn('alias',self.s['artifacts'])

if __name__=='__main__':unittest.main()

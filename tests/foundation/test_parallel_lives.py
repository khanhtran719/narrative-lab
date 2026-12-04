"""Registration requirements; fixture texts are not editorial evidence."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'studio'))
import foundation as f

CLI = Path(f.__file__).resolve()


class ParallelLivesRegistrationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def apply(self, action):
        state = f.load(self.root)
        return f.apply(self.root, action, state['revision'])

    def test_cli_registers_true_genre_without_founder_or_perspective_defaults(self):
        result = subprocess.run([sys.executable, str(CLI), 'init', str(self.root),
                                 '--project', 'SYNTH-PL', '--topic', 'Fixture review',
                                 '--genre', 'parallel-lives', '--mode', 'synthetic',
                                 '--profile', 'deep'], capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stderr + result.stdout)
        state = f.load(self.root)
        self.assertEqual('parallel-lives', state['brief']['genre'])
        self.assertEqual([], state['brief']['identity_requirements'])
        self.assertEqual('brief-defined', state['brief']['perspective']['value'])
        self.assertIn('Parallel Lives', state['brief']['objective']['value'])
        self.assertEqual([], f.validate(state, self.root))
        self.assertEqual('intake', state['stage'])
        self.assertEqual(0, state['budget']['reserved_seconds'])
        self.assertTrue(all(value == 'PENDING' for value in f.gates(state, self.root).values()))

    def test_real_apply_review_reserves_before_dispatch_and_rejects_duplicate_start(self):
        f.initialize(self.root, 'SYNTH-PL', 'Fixture review', mode='synthetic',
                     genre='parallel-lives', profile='deep')
        for name in ['sample-a', 'sample-b']:
            (self.root / (name + '.md')).write_text('SYNTHETIC complete sample ' + name)
            self.apply({'op': 'register', 'key': name, 'path': name + '.md',
                        'kind': 'script', 'owner': 'author', 'status': 'FROZEN'})
        state = f.load(self.root)
        task = {'id': 'review', 'project_id': state['project_id'],
                'purpose': 'Read both complete fixture samples', 'role': 'A2',
                'actor': 'separate-reviewer', 'inputs': f.snapshots(state, ['sample-a', 'sample-b']),
                'context': [{'path': name + '.md', 'section': 'FULL', 'required': True,
                             'reason': 'Whole sample required'} for name in ['sample-a', 'sample-b']],
                'permissions': 'read-only', 'writes': ['report'], 'outputs': ['report'],
                'acceptance_criteria': ['Version-bound independent report'], 'limit_seconds': 450,
                'stop_conditions': ['450s deadline'], 'failure_behavior': 'Preserve partial',
                'escalation': 'Missing whole sample'}
        bad = copy.deepcopy(task); bad['permissions'] = 'project-owned'
        with self.assertRaises(f.ContractError): self.apply({'op': 'add_task', 'task': bad})
        self.apply({'op': 'add_task', 'task': task})
        state = self.apply({'op': 'start', 'task_id': 'review'})
        self.assertEqual('RUNNING', state['tasks']['review']['status'])
        self.assertEqual(450, state['budget']['reserved_seconds'])
        before = (self.root / 'project-state.json').read_bytes()
        with self.assertRaises(f.ContractError): self.apply({'op': 'start', 'task_id': 'review'})
        self.assertEqual(before, (self.root / 'project-state.json').read_bytes())
        state = self.apply({'op': 'finish', 'task_id': 'review', 'output': {
            'status': 'PARTIAL', 'scope': 'Fixture interrupted before report', 'evidence': [],
            'gaps': ['No completed report'], 'unresolved': [], 'next_action': 'Reconcile fixture'}})
        self.assertEqual(450, state['budget']['reserved_seconds'])
        self.assertEqual('PENDING', f.gates(state, self.root)['G3'])
        self.assertEqual([], f.validate(state, self.root))
        (self.root / 'sample-a.md').write_text('SYNTHETIC changed after freeze')
        with self.assertRaises(f.ContractError): self.apply({'op': 'start', 'task_id': 'review'})
        self.assertEqual(450, f.load(self.root)['budget']['reserved_seconds'])

    def test_other_genres_and_unknown_genre_keep_existing_contract(self):
        for genre, objective in [('primary', 'Immersive Business, Career & Life Journey Storytelling'),
                                 ('workplace-drama', 'Workplace drama')]:
            with self.subTest(genre=genre):
                path = self.root / genre
                state = f.initialize(path, 'OLD-' + genre, 'Fixture', genre=genre, mode='synthetic')
                self.assertEqual(objective, state['brief']['objective']['value'])
                self.assertEqual('second-person', state['brief']['perspective']['value'])
                self.assertEqual(['ambition', 'vision', 'experience_gap'] if genre == 'primary' else [],
                                 state['brief']['identity_requirements'])
                self.assertEqual([], f.validate(f.load(path), path))
        path = self.root / 'unknown'
        with self.assertRaises(f.ContractError):
            f.initialize(path, 'UNKNOWN', 'Fixture', genre='anything')
        self.assertFalse((path / 'project-state.json').exists())
        result = subprocess.run([sys.executable, str(CLI), 'init', str(path),
                                 '--project', 'UNKNOWN', '--topic', 'Fixture',
                                 '--genre', 'anything'], capture_output=True, text=True)
        self.assertNotEqual(0, result.returncode)
        self.assertFalse((path / 'brief.json').exists())


if __name__ == '__main__':
    unittest.main()

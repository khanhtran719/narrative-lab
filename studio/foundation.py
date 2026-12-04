#!/usr/bin/env python3
"""Local contract checks, not an autonomous writer or an authenticity authority."""
import argparse
import copy
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import tempfile

STAGES = ['intake', 'research', 'architecture', 'drafting', 'review', 'revision',
          'final_integrity', 'human_acceptance', 'accepted']
IMPACTS = {'all', 'brief', 'research', 'financial', 'narrative', 'editorial'}
STATUS = {'PARTIAL', 'READY', 'FROZEN', 'STALE'}
TASK_STATUS = {'PENDING', 'RUNNING', 'COMPLETE', 'PARTIAL', 'BLOCKED', 'FAILED', 'CANCELLED'}
PROFILES = {'lite': (600, 180), 'standard': (1200, 300), 'deep': (1800, 450)}
GENRE_OBJECTIVES = {
    'primary': 'Immersive Business, Career & Life Journey Storytelling',
    'workplace-drama': 'Workplace drama',
    'parallel-lives': 'Parallel Lives — experimental research',
}


class ContractError(ValueError):
    pass


def need(condition, message):
    if not condition:
        raise ContractError(message)


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def safe_path(root, name):
    need(isinstance(name, str) and name.strip(), 'empty artifact path')
    p = Path(name)
    need(not p.is_absolute() and '..' not in p.parts and '.git' not in p.parts,
         'unsafe path: ' + name)
    base = Path(root).resolve()
    result = (base / p).resolve()
    need(result != base and base in result.parents, 'path escapes project: ' + name)
    need('.git' not in result.relative_to(base).parts, 'resolved artifact inside .git')
    git_root = (base / '.git').resolve()
    need(result != git_root and git_root not in result.parents, 'artifact aliases git metadata')
    return result


def snapshots(state, ids):
    return {i: {'version': state['artifacts'][i]['version'],
                'sha256': state['artifacts'][i]['sha256']} for i in ids}


def fresh(state, root, key):
    a = state['artifacts'].get(key)
    if not a or a['status'] not in {'READY', 'FROZEN'}:
        return False
    try:
        p = safe_path(root, a['path'])
        return p.is_file() and digest(p) == a['sha256']
    except (OSError, ContractError):
        return False


def targets_current(state, root, targets):
    return isinstance(targets, dict) and bool(targets) and all(fresh(state, root, i) and
                                snapshots(state, [i])[i] == v for i, v in targets.items())


def text_value(value):
    return isinstance(value, str) and bool(value.strip())


def validate_refs(s, refs, allow_empty=False):
    need(isinstance(refs, dict) and (bool(refs) or allow_empty), 'snapshot mapping required')
    for key, snap in refs.items():
        need(text_value(key) and key in s['artifacts'] and isinstance(snap, dict), 'unknown snapshot artifact')
        need(type(snap.get('version')) is int and snap['version'] > 0 and
             isinstance(snap.get('sha256'), str) and len(snap['sha256']) == 64 and
             all(c in '0123456789abcdef' for c in snap['sha256']), 'invalid snapshot shape')
        a = s['artifacts'][key]
        need(any(x['version'] == snap['version'] and x['sha256'] == snap['sha256']
                 for x in [a] + a['history']), 'unknown historical snapshot')


def receipt_content(s, root, refs):
    validate_refs(s, refs)
    need(len(refs) == 1, 'one receipt snapshot required')
    key, snap = next(iter(refs.items())); a = s['artifacts'][key]
    need(a['kind'] == 'evidence', 'receipt must be evidence')
    record = next(x for x in [a] + a['history'] if x['version'] == snap['version'] and x['sha256'] == snap['sha256'])
    try:
        data = json.loads(safe_path(root, record['path']).read_text())
    except (OSError, ValueError) as exc:
        raise ContractError('acceptance receipt must contain JSON binding') from exc
    need(digest(safe_path(root, record['path'])) == snap['sha256'], 'acceptance receipt hash mismatch')
    need(isinstance(data, dict), 'acceptance receipt object required')
    return data


def validate_acceptance(s, root, acceptance):
    need(isinstance(acceptance, dict), 'acceptance object required')
    data = receipt_content(s, root, acceptance.get('evidence'))
    for key in ['task_id','mode','checked_by','method']:
        need(text_value(data.get(key)), 'acceptance field: ' + key)
    need(type(data.get('attempt')) is int and data['attempt'] > 0, 'acceptance attempt')
    validate_refs(s, data.get('inputs')); validate_refs(s, data.get('outputs'))
    need(data['mode'] in {'PRODUCED','UPDATED','REUSED','REVALIDATED'}, 'acceptance mode')
    return data


def acceptance_valid(s, root, t, output, current=True):
    if 'acceptance' not in output: return False
    data = validate_acceptance(s, root, output['acceptance'])
    refs = output['acceptance']['evidence']
    attempt = t['attempts'][-1]
    same = (data['task_id'] == t['id'] and data['attempt'] == attempt['attempt'] and
            data['inputs'] == t['inputs'] and data['outputs'] == output['actual_outputs'])
    new_receipt = all(attempt['artifacts_at_start'].get(k) != v for k,v in refs.items())
    produced = (data['mode'] in {'REUSED','REVALIDATED'} or
                any(attempt['artifacts_at_start'].get(k) != v for k,v in data['outputs'].items()))
    now = (not current or (targets_current(s, root, refs) and targets_current(s, root, data['inputs']) and
                           targets_current(s, root, data['outputs'])))
    return same and new_receipt and produced and now


def context_for(role, whole_script=None):
    selected = {
        'A0': [('standards/narrative-writing-standard-v1.0.md', 'N1–N3')],
        'A1': [('standards/research-standard-v1.0.md', 'R1–R5')],
        'A2': [('standards/editorial-standard-v1.0.md', 'EDR1–EDR4')],
        'A3': [('standards/narrative-writing-standard-v1.0.md', 'N5'),
               ('standards/research-standard-v1.0.md', 'R3–R4')],
    }
    need(role in selected, 'unknown role')
    items = [('studio/core-identity.md', 'FULL')] + selected[role]
    if whole_script:
        items.append((whole_script, 'FULL'))
    return [{'path': p, 'section': s, 'reason': 'required for ' + role,
             'required': True} for p, s in items]


def initialize(root, project_id, topic, mode='live', genre='primary', duration=None,
               profile='standard', geography=None, period=None):
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)
    with state_lock(root):
        return _initialize_locked(root, project_id, topic, mode, genre, duration,
                                  profile, geography, period)


def _initialize_locked(root, project_id, topic, mode, genre, duration,
                       profile, geography, period):
    duration_supplied = duration is not None
    duration = 30 if duration is None else duration
    need(profile in PROFILES and mode in {'live', 'synthetic'}, 'invalid profile/mode')
    need(genre in GENRE_OBJECTIVES, 'unsupported genre label')
    need(isinstance(duration, (int, float)) and 0 < duration <= 180, 'invalid duration')
    need(isinstance(topic, str) and topic.strip() and project_id.strip(), 'topic/project required')
    need(not (root / 'project-state.json').exists() and not (root / 'brief.json').exists(),
         'refusing to overwrite project')
    root.mkdir(parents=True, exist_ok=True)
    brief = {'topic': {'value': topic, 'origin': 'user'},
             'audience': {'value': 'Người nghe phổ thông', 'origin': 'default'},
             'objective': {'value': GENRE_OBJECTIVES[genre],
                           'origin': 'default' if genre == 'primary' else 'user'},
             'duration_minutes': {'value': duration, 'origin': 'user' if duration_supplied else 'default'},
             'geography': {'value': geography, 'origin': 'user' if geography else 'decision-needed'},
             'period': {'value': period, 'origin': 'user' if period else 'decision-needed'},
             'perspective': {'value': 'brief-defined' if genre == 'parallel-lives' else 'second-person',
                             'origin': 'default'},
             'genre': genre, 'references': [], 'constraints': [],
             'identity_requirements': ['ambition', 'vision', 'experience_gap'] if genre == 'primary' else [],
             'questions': ['Chốt địa phương/thời kỳ trước factual legal claims'] if not geography or not period else [],
             'assumptions': ['Defaults có thể đổi; chưa research hoặc viết script'],
             'minimum_source_origins': 8 if 25 <= duration <= 35 else 1}
    (root / 'brief.json').write_text(json.dumps(brief, ensure_ascii=False, indent=2) + '\n')
    s = {'schema_version': 2, 'project_id': project_id, 'mode': mode, 'revision': 0,
         'profile': profile, 'stage': 'intake', 'author_id': 'author',
         'designated_humans': ['user'], 'brief': brief, 'artifacts': {}, 'tasks': {},
         'evidence': [], 'findings': [], 'assumptions': brief['assumptions'][:],
         'budget': {'limit_seconds': PROFILES[profile][0], 'reserved_seconds': 0},
         'checkpoint': {'stage': 'intake', 'reason': 'initialized; no writing capability claimed'},
         'changes': []}
    register(s, root, 'brief', 'brief.json', 'brief', 'author', 'READY')
    atomic_write(root / 'project-state.json', s)
    return s


def register(s, root, key, path, kind, owner, status='READY', dependencies=None,
             impact='all', reason='initial registration'):
    need(key and owner and status in STATUS and impact in IMPACTS and reason.strip(), 'invalid artifact metadata')
    need(kind in {'brief', 'research', 'architecture', 'script', 'ledger', 'evidence', 'other'}, 'invalid kind')
    p = safe_path(root, path)
    need(p.is_file() and p.stat().st_size > 0, 'missing/empty artifact: ' + path)
    need(p.name not in {'project-state.json', '.foundation.lock'}, 'reserved state path')
    need(not (kind == 'script' and any(t['role'] == 'A2' and key in t['outputs']
             for t in s['tasks'].values())), 'critic cannot produce canon')
    old = s['artifacts'].get(key)
    for name, a in s['artifacts'].items():
        for record in [a] + a.get('history', []):
            need(record['path'] != path, 'artifact path already registered; write a new version')
            need(safe_path(root, record['path']) != p, 'artifact path alias')
    if old:
        need(old['owner'] == owner, 'owner change requires explicit handoff outside helper')
        need(old['kind'] == kind, 'artifact kind is stable; use a new identity')
    deps = copy.deepcopy(dependencies if dependencies is not None else (old or {}).get('dependencies', {}))
    for dep, labels in deps.items():
        need(dep in s['artifacts'] and dep != key and labels and set(labels) <= IMPACTS, 'invalid dependency')
        need(fresh(s, root, dep), 'dependency not ready: ' + dep)
    # A new edge may not point to any descendant of this artifact.
    def reaches(node, target, seen):
        if node == target: return True
        if node in seen: return False
        seen.add(node)
        return any(reaches(d, target, seen) for d in s['artifacts'][node]['dependencies'])
    need(not any(reaches(dep, key, set()) for dep in deps), 'dependency cycle')
    history = (copy.deepcopy(old.get('history', [])) +
               [{k: v for k, v in old.items() if k != 'history'}]) if old else []
    s['artifacts'][key] = {'path': path, 'kind': kind, 'owner': owner,
                           'version': old['version'] + 1 if old else 1,
                           'sha256': digest(p), 'status': status, 'dependencies': deps,
                           'dependency_inputs': snapshots(s, deps), 'history': history}
    if key == 'brief':
        # Brief JSON is the canonical content; the inline copy supports small intake packets.
        need(kind == 'brief', 'brief kind required')
        s['brief'] = json.loads(p.read_text())
    invalidated = []
    if old:
        queue = [key]
        while queue:
            changed = queue.pop(0)
            for name, a in s['artifacts'].items():
                labels = a['dependencies'].get(changed, [])
                if labels and (impact == 'all' or 'all' in labels or impact in labels):
                    if name not in invalidated:
                        a['status'] = 'STALE'; invalidated.append(name); queue.append(name)
        s['changes'].append({'artifact': key, 'version': s['artifacts'][key]['version'],
                             'impact': impact, 'reason': reason, 'invalidated': invalidated})
    return invalidated


def validate_task(s, root, task):
    for k in ['id', 'project_id', 'purpose', 'role', 'actor', 'inputs', 'context', 'permissions',
              'writes', 'outputs', 'acceptance_criteria', 'limit_seconds', 'stop_conditions',
              'failure_behavior', 'escalation']:
        need(k in task, 'missing task field: ' + k)
    need(text_value(task['id']), 'task id must be nonempty string')
    need(task['project_id'] == s['project_id'] and task['role'] in {'A0', 'A1', 'A2', 'A3'}, 'task identity/role')
    need(all(task[k] for k in ['id','actor','purpose','acceptance_criteria','stop_conditions','failure_behavior','escalation']), 'empty task contract')
    need(targets_current(s, root, task['inputs']), 'task inputs stale/missing')
    need(isinstance(task['limit_seconds'], int) and 0 < task['limit_seconds'] <= PROFILES[s['profile']][1], 'task resource limit')
    need(task['permissions'] in {'read-only', 'project-owned'}, 'invalid permission mode')
    need(task['outputs'] and set(task['writes']) == set(task['outputs']), 'explicit output ownership required')
    for item in task['context']:
        need(all(item.get(k) for k in ['path', 'section', 'reason']) and 'required' in item, 'invalid context entry')
    for a in task['writes']:
        if a in s['artifacts']:
            need(s['artifacts'][a]['owner'] == task['actor'], 'conflicting artifact owner')
        for tid, other in s['tasks'].items():
            if tid != task['id'] and other['status'] in {'PENDING', 'RUNNING', 'PARTIAL', 'BLOCKED', 'FAILED'}:
                need(a not in other['writes'], 'conflicting task write reservation')
    if task['role'] == 'A2':
        need(task['permissions'] == 'read-only', 'critic must be read-only at execution')
        scripts = [s['artifacts'][i] for i in task['inputs'] if s['artifacts'][i]['kind'] == 'script']
        need(scripts and all(a['status'] == 'FROZEN' for a in scripts), 'full frozen actual script required')
        need(all(any(c['path'] == a['path'] and c['section'] == 'FULL' and c['required']
                     for c in task['context']) for a in scripts), 'FULL script context required')
        need(not any(s['artifacts'].get(i, {}).get('kind') == 'script' for i in task['writes']), 'critic cannot edit canon')


def lineage_attempts(s, t):
    count = len(t['attempts']); seen = {t['id']}
    while t.get('replaces'):
        parent = t['replaces']
        need(parent in s['tasks'] and parent not in seen, 'invalid replacement lineage')
        seen.add(parent); t = s['tasks'][parent]; count += len(t['attempts'])
    return count


def add_task(s, root, task):
    need(task['id'] not in s['tasks'], 'duplicate task identity')
    validate_task(s, root, task)
    prior = task.get('replaces')
    if prior:
        need(prior in s['tasks'] and s['tasks'][prior]['status'] == 'CANCELLED', 'retire before replacement')
        need(text_value(task.get('replacement_reason')), 'replacement reason required')
        need(set(task['outputs']) == set(s['tasks'][prior]['outputs']), 'replacement must preserve work lineage')
        need(not any(t.get('replaces') == prior for t in s['tasks'].values()), 'replacement already exists')
    for key in task['writes']:
        previous = next((t for t in reversed(list(s['tasks'].values())) if key in t['writes']), None)
        if previous and previous['status'] == 'CANCELLED':
            need(prior == previous['id'], 'replacement lineage required; no retry reset')
    candidate = dict(copy.deepcopy(task), status='PENDING', attempts=[], output=None)
    need(lineage_attempts(s, candidate) < 2, 'retry lineage exhausted; replacement cannot reset attempts')
    s['tasks'][task['id']] = candidate


def check_startable(s, root, t):
    need(t['status'] in {'PENDING','PARTIAL','BLOCKED','FAILED'}, 'task not startable')
    validate_task(s, root, t)
    need(lineage_attempts(s, t) < 2, 'retry limit reached')
    need(s['budget']['reserved_seconds'] + t['limit_seconds'] <= s['budget']['limit_seconds'], 'budget exhausted')


def start(s, root, task_id):
    t = s['tasks'][task_id]; check_startable(s, root, t)
    amount = t['limit_seconds']; s['budget']['reserved_seconds'] += amount
    t['attempts'].append({'attempt':len(t['attempts']) + 1, 'reserved_seconds':amount,
                          'artifacts_at_start':snapshots(s, s['artifacts'])})
    t['status'] = 'RUNNING'


def retire(s, root, task_id, reason):
    t = s['tasks'][task_id]
    need(t['status'] in {'PENDING','PARTIAL','BLOCKED','FAILED'}, 'reconcile running task before retirement')
    need(text_value(reason), 'retirement reason required')
    t['status'] = 'CANCELLED'; t['retirement'] = {'reason':reason}


def finish(s, root, task_id, output):
    t = s['tasks'][task_id]
    need(t['status'] == 'RUNNING', 'no running attempt')
    need(isinstance(output,dict) and output.get('status') in {'COMPLETE','PARTIAL','BLOCKED','FAILED'}, 'invalid output status')
    need(all(text_value(output.get(k)) for k in ['scope','next_action']), 'output scope/action required')
    need(all(isinstance(output.get(k),list) and all(text_value(x) for x in output[k])
             for k in ['gaps','unresolved','evidence']), 'output list types')
    output = copy.deepcopy(output)
    # General attachments are captured now; verdict-bearing acceptance is explicitly supplied as a snapshot.
    need(all(k in s['artifacts'] for k in output['evidence']), 'unknown output evidence')
    output['evidence_inputs'] = snapshots(s, output['evidence'])
    output['actual_outputs'] = snapshots(s, [i for i in t['outputs'] if i in s['artifacts']])
    if 'acceptance' in output:
        validate_acceptance(s, root, output['acceptance'])
    if output['status'] == 'COMPLETE':
        ok = (all(fresh(s, root, i) and s['artifacts'][i]['owner'] == t['actor'] for i in t['outputs'])
              and targets_current(s, root, t['inputs']) and not output['gaps'] and not output['unresolved']
              and targets_current(s, root, output['evidence_inputs'])
              and acceptance_valid(s, root, t, output))
        if not ok:
            output['status'] = 'PARTIAL'
            output['gaps'].append('Current task/attempt/output/acceptance incomplete; terminal success ignored')
    t['status'] = output['status']; t['output'] = output
    t['attempts'][-1]['output'] = copy.deepcopy(output)



def string_list(value, nonempty=False):
    return isinstance(value, list) and (bool(value) or not nonempty) and all(text_value(x) for x in value)


def validate_review_finding(s, f):
    need(isinstance(f, dict) and text_value(f.get('id')), 'finding identity')
    need(f.get('severity') in {'Critical','Major','Minor'}, 'finding severity')
    need(type(f.get('confirmed')) is bool and type(f.get('material_hold')) is bool, 'finding flags')
    need(string_list(f.get('affected'), True) and all(k in s['artifacts'] for k in f['affected']), 'finding affected')
    need(text_value(f.get('summary')) and text_value(f.get('locator')), 'review finding locator/summary')


def material(f):
    return (f['severity'] == 'Critical' and f['confirmed']) or f['material_hold']


def same_finding(a, b):
    return all(a[k] == b[k] for k in ['id','severity','confirmed','material_hold','affected'])


def reviews_reconciled(s):
    canonical = {f['id']:f for f in s['findings']}
    for r in s['evidence']:
        if r['gate'] != 'G3': continue
        for f in r['details']['findings']:
            if not material(f): continue
            c = canonical.get(f['id'])
            origin = {r['report']:r['report_input']}
            if not c or not same_finding(c, f) or origin not in c.get('origins', []):
                return False
    return True


def validate_finding(s, f):
    need(isinstance(f, dict) and text_value(f.get('id')), 'finding identity')
    need(f.get('severity') in {'Critical','Major','Minor'}, 'finding severity')
    need(type(f.get('confirmed')) is bool and type(f.get('material_hold')) is bool, 'finding flags')
    need(string_list(f.get('affected'), True) and all(k in s['artifacts'] for k in f['affected']), 'finding affected')
    need(f.get('disposition') in {'open','acknowledged','disclosed','resolved','deferred','rejected'}, 'finding disposition')
    origins = f.get('origins', [])
    need(isinstance(origins, list), 'finding origins')
    for origin in origins:
        validate_refs(s, origin)
        need(len(origin) == 1 and any(r['gate'] == 'G3' and origin == {r['report']:r['report_input']} and
             any(same_finding(f, x) for x in r['details']['findings']) for r in s['evidence']), 'finding origin mismatch')
    resolution = f.get('resolution')
    need(resolution is None or isinstance(resolution, dict), 'invalid resolution shape')
    if resolution is not None:
        need(text_value(resolution.get('changed_or_removed_claim')), 'resolution claim')
        validate_refs(s, resolution.get('evidence')); validate_refs(s, resolution.get('rechecked'))
        need(all(s['artifacts'][k]['kind'] == 'evidence' for k in resolution['evidence']), 'resolution evidence kind')


def record_finding(s, root, record):
    validate_finding(s, record)
    old = next((f for f in s['findings'] if f['id'] == record['id']), None)
    candidate = copy.deepcopy(record)
    if old:
        need(same_finding(old, record), 'conflicting finding identity/materiality')
        need(all(o in record.get('origins', []) for o in old.get('origins', [])), 'finding provenance cannot be removed')
        need({k:v for k,v in old.items() if k != 'history'} != {k:v for k,v in record.items() if k != 'history'}, 'duplicate finding update')
        candidate['history'] = copy.deepcopy(old.get('history', [])) + [{k:v for k,v in old.items() if k != 'history'}]
    else:
        need('history' not in record, 'history is coordinator-managed')
        candidate['history'] = []
    s['findings'] = [candidate if f['id'] == record['id'] else f for f in s['findings']]
    if old is None: s['findings'].append(candidate)


def validate_details(s, r):
    d = r['details']; need(isinstance(d, dict), 'gate details object')
    gate = r['gate']
    if gate == 'G1':
        need(string_list(d.get('source_origins')), 'invalid source origins')
        need(isinstance(d.get('coverage'), list), 'invalid coverage')
        for c in d['coverage']:
            need(isinstance(c, dict) and all(text_value(c.get(k)) for k in ['domain','question','implication','gap','locator']), 'coverage fields')
            need(type(c.get('central')) is bool and c.get('status') in {'COVERED','PARTIAL','UNSUPPORTED','NOT_APPLICABLE'}, 'coverage status/central')
        legal = d.get('legal'); need(isinstance(legal, dict) and type(legal.get('applicable')) is bool, 'legal applicability')
        if legal['applicable']:
            need(all(text_value(legal.get(k)) for k in ['geography','period','model','official_locator']) and type(legal.get('scope_checked')) is bool, 'legal scope')
        else: need(text_value(legal.get('reason')), 'legal reason')
    elif gate == 'G2':
        keys = ['promise','scope','genre','causality','industry','world','ending']
        # Historical shape cannot depend on the current brief's genre.
        # Readiness below enforces primary requirements against current targets.
        keys += [k for k in ['ambition','vision','experience_gap'] if k in d]
        need(all(text_value(d.get(k)) for k in keys), 'architecture assessment fields')
    elif gate == 'G3':
        need(type(d.get('full_read')) is bool and string_list(d.get('strengths')) and text_value(d.get('disposition')), 'review fields')
        validate_refs(s, d.get('execution_receipt'))
        need(len(d['execution_receipt']) == 1 and all(s['artifacts'][k]['kind'] == 'evidence' for k in d['execution_receipt']), 'execution receipt kind')
        need(isinstance(d.get('findings'), list), 'review findings collection')
        ids = set()
        for f in d['findings']:
            validate_review_finding(s, f)
            need(f['id'] not in ids, 'duplicate review finding'); ids.add(f['id'])
    elif gate == 'G4':
        need(all(text_value(d.get(k)) for k in ['rechecks','claims','limits']), 'integrity fields')
    elif gate == 'G5':
        need(text_value(d.get('external_reference')) and d.get('decision') in {'accepted','rejected','pending'}, 'human decision fields')


def add_evidence(s, root, record):
    for k in ['gate','kind','actor_id','execution_id','report','targets','scope','limitations','result','details']:
        need(k in record, 'missing evidence field: ' + k)
    need(record['gate'] in {'G1','G2','G3','G4','G5'}, 'invalid gate')
    need(record['kind'] in {'fixture','assessment','independent_review','human_acceptance'}, 'evidence kind')
    need(record['result'] in {'PASS','HOLD','FAIL'}, 'evidence result')
    need(all(record[k] for k in ['actor_id','execution_id','scope','limitations']), 'empty evidence scope')
    need(fresh(s, root, record['report']), 'evidence report missing/stale')
    need(s['artifacts'][record['report']]['kind'] == 'evidence', 'gate report must be evidence')
    need(targets_current(s, root, record['targets']), 'evidence target stale')
    r = copy.deepcopy(record)
    r['report_input'] = snapshots(s, [r['report']])[r['report']]
    validate_details(s, r)
    s['evidence'].append(r)


def valid_evidence(s, root, gate, required):
    for r in reversed(s['evidence']):
        if r['gate'] != gate: continue
        # The newest decision supersedes older decisions even when its evidence goes stale.
        if r['kind'] == 'fixture' and s['mode'] != 'synthetic': return None
        if not set(required) <= set(r['targets']): return None
        if not targets_current(s, root, r['targets']): return None
        if not targets_current(s, root, {r['report']: r['report_input']}): return None
        return r
    return None


def unresolved_finding(s, root, finding):
    if not (finding.get('severity') == 'Critical' and finding.get('confirmed') or finding.get('material_hold')):
        return False
    resolution = finding.get('resolution') or {}
    return not (finding.get('disposition') == 'resolved' and resolution.get('changed_or_removed_claim')
                and targets_current(s, root, resolution.get('evidence', {}))
                and set(finding['affected']) <= set(resolution.get('rechecked', {}))
                and targets_current(s, root, resolution.get('rechecked', {})))


def dependency_closure(s, roots):
    pending = list(roots); seen = set()
    while pending:
        key = pending.pop()
        if key not in seen:
            seen.add(key)
            pending.extend(s['artifacts'][key]['dependencies'])
    return seen


def gates(s, root):
    result = {g: 'PENDING' for g in ['G1','G2','G3','G4','G5']}
    if validate(s, root):
        return {g: 'HOLD' for g in result}
    required = {'G1':['brief','research'], 'G2':['brief','research','architecture'],
                'G3':['brief','architecture','draft'], 'G4':['final'], 'G5':['final']}
    for gate in result:
        if gate != 'G1' and result['G' + str(int(gate[1]) - 1)] != 'PASS':
            continue
        r = valid_evidence(s, root, gate, required[gate])
        if not r: continue
        if r['result'] != 'PASS': result[gate] = r['result']; continue
        d = r['details']; ok = True
        if gate == 'G1':
            duration = s['brief']['duration_minutes']['value']
            minimum = max(s['brief']['minimum_source_origins'], 8 if 25 <= duration <= 35 else 1)
            coverage = d.get('coverage', [])
            legal = d.get('legal', {})
            ok = (len(set(d.get('source_origins', []))) >= minimum and bool(coverage) and any(c['central'] for c in coverage)
                  and all(all(k in c for k in ['domain','question','status','central','implication','gap','locator'])
                          and c['status'] in {'COVERED','PARTIAL','UNSUPPORTED','NOT_APPLICABLE'}
                          and (not c['central'] or c['status'] == 'COVERED') for c in coverage)
                  and isinstance(legal.get('applicable'), bool)
                  and (all(legal.get(k) for k in ['geography','period','model','official_locator','scope_checked'])
                       if legal.get('applicable') else bool(legal.get('reason'))))
        elif gate == 'G2':
            keys = ['promise','scope','genre','causality','industry','world','ending']
            if s['brief']['genre'] == 'primary': keys += ['ambition','vision','experience_gap']
            ok = all(d.get(k) for k in keys)
        elif gate == 'G3':
            # Execution receipt may be the normalized report itself, never just a boolean.
            producer_ids = {s['author_id'], s['artifacts']['draft']['owner']}
            ok = (r['actor_id'] not in producer_ids and r['execution_id'] not in producer_ids
                  and r['kind'] in {'independent_review','fixture'} and d.get('full_read') is True
                  and s['artifacts']['draft']['status'] == 'FROZEN'
                  and s['artifacts']['draft']['kind'] == 'script' and bool(d.get('strengths'))
                  and isinstance(d.get('findings'), list) and bool(d.get('disposition'))
                  and targets_current(s, root, d.get('execution_receipt', {}))
                  and reviews_reconciled(s))
        elif gate == 'G4':
            ok = (s['artifacts']['final']['kind'] == 'script' and s['artifacts']['final']['status'] == 'FROZEN'
                  and bool(d.get('rechecks')) and bool(d.get('claims')) and bool(d.get('limits'))
                  and reviews_reconciled(s) and all(not unresolved_finding(s, root, f) for f in s['findings'])
                  and all(fresh(s, root, key) for key in dependency_closure(s, r['targets'])))
        elif gate == 'G5':
            ok = (r['kind'] == 'human_acceptance' and r['actor_id'] in s['designated_humans']
                  and r['actor_id'] != s['author_id'] and bool(d.get('external_reference'))
                  and d.get('decision') == 'accepted')
        result[gate] = 'PASS' if ok else 'HOLD'
    return result


def validate(s, root):
    """Structural/file integrity only. PENDING gates are valid at unfinished stages."""
    try:
        need(isinstance(s, dict) and s['schema_version'] == 2, 'unsupported schema; schema 1 requires explicit revalidation, not automatic migration')
        need(isinstance(s['revision'], int) and s['revision'] >= 0, 'invalid revision')
        need(s['stage'] in STAGES and s['profile'] in PROFILES and s['mode'] in {'live','synthetic'}, 'invalid state identity')
        need(s['project_id'] and s['author_id'] and isinstance(s['designated_humans'], list), 'missing identities')
        b = s['brief']
        need(b['genre'] in GENRE_OBJECTIVES and b['duration_minutes']['value'] > 0, 'invalid brief')
        need(b['minimum_source_origins'] >= 1, 'invalid source minimum')
        if b['genre'] == 'primary':
            need(set(['ambition','vision','experience_gap']) <= set(b['identity_requirements']), 'lost narrative identity')
        need(all(isinstance(s[k], list) for k in ['evidence','findings','assumptions','changes']), 'invalid record lists')
        need(s['checkpoint']['stage'] in STAGES and s['checkpoint']['reason'], 'invalid checkpoint')
        used = 0; paths = set()
        for key, a in s['artifacts'].items():
            need(a['owner'] and a['status'] in STATUS and isinstance(a['version'], int) and a['version'] > 0, 'invalid artifact ' + key)
            for snap in [a] + a['history']:
                p = safe_path(root, snap['path'])
                need(str(p) not in paths, 'duplicate artifact path')
                paths.add(str(p))
                need(p.is_file(), 'missing artifact: ' + snap['path'])
                need(digest(p) == snap['sha256'], 'hash mismatch: ' + snap['path'])
            need(all(d in s['artifacts'] and d != key and labels and set(labels) <= IMPACTS
                     for d, labels in a['dependencies'].items()), 'invalid dependencies')
        need('brief' in s['artifacts'], 'missing brief artifact')
        need(json.loads(safe_path(root, s['artifacts']['brief']['path']).read_text()) == b, 'brief/state content mismatch')
        def visit(key, stack):
            need(key not in stack, 'dependency cycle')
            for dep in s['artifacts'][key]['dependencies']: visit(dep, stack + [key])
        for key in s['artifacts']: visit(key, [])
        owners = {}
        for tid, t in s['tasks'].items():
            need(text_value(tid) and text_value(t['id']), 'task id must be nonempty string')
            need(not (t['role'] == 'A2' and any(s['artifacts'].get(k, {}).get('kind') == 'script'
                     for k in t['outputs'])), 'critic cannot produce canon')
            need(t['id'] == tid and t['project_id'] == s['project_id'] and t['status'] in TASK_STATUS, 'invalid task state')
            validate_refs(s, t['inputs'])
            need(lineage_attempts(s, t) <= 2, 'too many retries in lineage')
            if t['status'] == 'CANCELLED': need(text_value(t.get('retirement', {}).get('reason')), 'retirement reason')
            for index, attempt in enumerate(t['attempts'], 1):
                need(attempt['attempt'] == index, 'attempt sequence')
                validate_refs(s, attempt['artifacts_at_start'])
                if attempt.get('output') is not None:
                    need(isinstance(attempt['output'], dict), 'attempt output object')
                    if 'acceptance' in attempt['output']:
                        validate_acceptance(s, root, attempt['output']['acceptance'])
                n = attempt['reserved_seconds']; need(isinstance(n, int) and n > 0, 'invalid reservation'); used += n
            if t['status'] in {'PENDING','RUNNING','PARTIAL','BLOCKED','FAILED'}:
                for key in t['writes']:
                    need(key not in owners, 'conflicting write ownership'); owners[key] = t['actor']
                    need(key not in s['artifacts'] or s['artifacts'][key]['owner'] == t['actor'], 'owner mismatch')
            if t['status'] == 'COMPLETE':
                need(t['output'] and t['output']['status'] == 'COMPLETE', 'false task completion')
                need(t['output'].get('acceptance') and t['output'].get('actual_outputs'), 'missing task acceptance')
                need(acceptance_valid(s, root, t, t['output'], current=False), 'invalid historical acceptance')
                # Completed historical task stays complete for its old snapshot; current readiness is separate.
                for key, snap in t['output']['actual_outputs'].items():
                    need(any(x['version'] == snap['version'] and x['sha256'] == snap['sha256']
                             for x in [s['artifacts'][key]] + s['artifacts'][key]['history']), 'unknown completed output snapshot')
        need(used == s['budget']['reserved_seconds'] and 0 <= used <= s['budget']['limit_seconds'], 'budget accounting mismatch')
        for r in s['evidence']:
            need(all(k in r for k in ['gate','kind','actor_id','execution_id','report','report_input','targets','scope','limitations','result','details']), 'incomplete gate evidence')
            need(r['gate'] in {'G1','G2','G3','G4','G5'} and isinstance(r['details'], dict), 'invalid evidence')
            need(r['kind'] in {'fixture','assessment','independent_review','human_acceptance'} and r['result'] in {'PASS','HOLD','FAIL'}, 'invalid evidence enum')
            need(isinstance(r['targets'], dict) and bool(r['targets']) and isinstance(r['report_input'], dict), 'invalid evidence targets')
            need(all(isinstance(v, dict) and isinstance(v.get('version'), int) and isinstance(v.get('sha256'), str)
                     for v in list(r['targets'].values()) + [r['report_input']]), 'invalid target snapshots')
            need(all(isinstance(r[k], str) and r[k].strip() for k in ['actor_id','execution_id','scope','limitations','report']), 'invalid evidence scope')
            validate_refs(s, r['targets']); validate_refs(s, {r['report']:r['report_input']})
            need(s['artifacts'][r['report']]['kind'] == 'evidence', 'gate report must be evidence')
            validate_details(s, r)
        review_ids = {}
        for r in s['evidence']:
            if r['gate'] != 'G3': continue
            for f in r['details']['findings']:
                need(f['id'] not in review_ids or same_finding(review_ids[f['id']], f), 'conflicting review finding identity')
                review_ids[f['id']] = f
        ids = set()
        for finding in s['findings']:
            validate_finding(s, finding)
            need(finding['id'] not in ids, 'duplicate canonical finding'); ids.add(finding['id'])
            need(finding['id'] not in review_ids or same_finding(finding, review_ids[finding['id']]), 'canonical finding conflicts with review')
            for old in finding.get('history', []):
                validate_finding(s, old)
                need(same_finding(old, finding) and all(o in finding.get('origins', []) for o in old.get('origins', [])), 'finding history conflict')
        return []
    except (KeyError, TypeError, ValueError, OSError, RecursionError, AttributeError) as exc:
        return [str(exc) or type(exc).__name__]


def transition(s, root, stage, reason):
    need(stage in STAGES and reason.strip(), 'stage/reason required')
    current = STAGES.index(s['stage']); target = STAGES.index(stage)
    need(target <= current + 1, 'invalid stage jump')
    checks = gates(s, root)
    needed = {'architecture':'G1','drafting':'G2','revision':'G3','human_acceptance':'G4','accepted':'G5'}
    if target > current:
        if stage in needed: need(checks[needed[stage]] == 'PASS', 'gate not ready: ' + needed[stage])
        if stage == 'review': need(fresh(s, root, 'draft') and s['artifacts']['draft']['status'] == 'FROZEN', 'freeze actual draft')
        if stage == 'final_integrity': need(fresh(s, root, 'final'), 'missing final')
    s['stage'] = stage; s['checkpoint'] = {'stage': stage, 'reason': reason}


def resume(s, root):
    errors = validate(s, root)
    if errors:
        return {'status':'BLOCKED','action':'REPAIR_STATE_OR_ARTIFACT','errors':errors,
                'note':'Preserve bytes; reconcile before retry. No automatic repair.'}
    remaining = s['budget']['limit_seconds'] - s['budget']['reserved_seconds']
    result = {'status':'PENDING','remaining_seconds':remaining,'gates':gates(s, root),
              'checkpoint':s['checkpoint'],'partial_artifacts':[i for i,a in s['artifacts'].items() if a['status']=='PARTIAL'],
              # COMPLETE remains a historical outcome; superseded snapshots need scope assessment, not automatic rerun.
              'stale_tasks':[i for i,t in s['tasks'].items() if t['status']=='COMPLETE' and
                             (not acceptance_valid(s, root, t, t['output']) or
                              not targets_current(s, root, t['output']['evidence_inputs']))]}
    running = [i for i,t in s['tasks'].items() if t['status']=='RUNNING']
    if running: result.update(action='RECONCILE_RUNNING_TASK', tasks=running); return result
    incomplete = [i for i,t in s['tasks'].items() if t['status'] in {'PARTIAL','FAILED','BLOCKED','PENDING'}]
    blocked = {}; startable = []
    for i in incomplete:
        try: check_startable(s, root, s['tasks'][i]); startable.append(i)
        except ContractError as exc: blocked[i] = str(exc)
    if blocked:
        result.update(status='BLOCKED', action='BUDGET_EXHAUSTED' if remaining <= 0 else 'RETIRE_OR_REPLAN_TASK',
                      tasks=list(blocked), reasons=blocked, startable_tasks=startable,
                      recovery='Retire with reason; preserve attempts/reservations. Replacement requires current inputs and remaining lineage attempts.')
        return result
    stale = [i for i,a in s['artifacts'].items() if a['status']=='STALE']
    if stale: result.update(action='RECHECK_DEPENDENCIES', artifacts=stale); return result
    if startable: result.update(action='CONTINUE_PARTIAL', tasks=startable); return result
    prerequisites = [('G1','architecture','COMPLETE_RESEARCH_READINESS'),
                     ('G2','drafting','ASSESS_ARCHITECTURE'),
                     ('G3','revision','OBTAIN_INDEPENDENT_REVIEW'),
                     ('G4','human_acceptance','RECHECK_FINAL_INTEGRITY'),
                     ('G5','accepted','RECHECK_ACCEPTANCE')]
    for gate, stage, action in prerequisites:
        if STAGES.index(s['stage']) >= STAGES.index(stage) and result['gates'][gate] != 'PASS':
            result.update(status='BLOCKED', action=action)
            return result
    defaults = {'intake':'CONFIRM_SCOPE_OR_PLAN_RESEARCH','research':'COMPLETE_RESEARCH_READINESS',
                'architecture':'ASSESS_ARCHITECTURE','drafting':'WRITE_AND_FREEZE_DRAFT',
                'review':'OBTAIN_INDEPENDENT_REVIEW','revision':'REVISE_TARGETED',
                'final_integrity':'RECHECK_FINAL_INTEGRITY','human_acceptance':'AWAIT_DESIGNATED_HUMAN',
                'accepted':'STOP_ACCEPTED_SCOPE'}
    result['action']=defaults[s['stage']]
    next_actions={'G1':('research','DESIGN_ARCHITECTURE'), 'G2':('architecture','WRITE_AND_FREEZE_DRAFT'),
                  'G3':('review','REVISE_TARGETED'), 'G4':('final_integrity','AWAIT_DESIGNATED_HUMAN')}
    for gate,(stage,action) in next_actions.items():
        if s['stage']==stage and result['gates'][gate]=='PASS': result['action']=action
    return result


def load(root):
    try:
        return json.loads((Path(root)/'project-state.json').read_text())
    except (OSError, ValueError) as exc:
        raise ContractError('Cannot load state; preserve/recover actual file: ' + str(exc)) from exc


def atomic_write(path, state):
    fd, tmp = tempfile.mkstemp(prefix='.state-',suffix='.json',dir=str(path.parent))
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as handle:
            json.dump(state,handle,ensure_ascii=False,indent=2);handle.write('\n');handle.flush();os.fsync(handle.fileno())
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)


@contextmanager
def state_lock(root):
    lock = Path(root)/'.foundation.lock'
    try:
        fd=os.open(str(lock),os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
    except FileExistsError as exc:
        raise ContractError('State locked: inspect process/outcome; no automatic lock deletion') from exc
    try:
        with os.fdopen(fd,'w') as h: h.write(str(os.getpid()))
        yield
    finally:
        lock.unlink()


def apply(root, action, expected_revision):
    root = Path(root)
    with state_lock(root):
        return _apply_locked(root, action, expected_revision)


def _apply_locked(root, action, expected_revision):
    try:
        s=load(root);need(not validate(s,root), 'invalid existing state: '+str(validate(s,root)))
        need(s['revision']==expected_revision,'stale writer revision')
        op=action['op'];a={k:v for k,v in action.items() if k!='op'}
        if op=='register': register(s,root,**a)
        elif op=='retire': retire(s,root,a['task_id'],a['reason'])
        elif op=='add_task': add_task(s,root,a['task'])
        elif op=='start': start(s,root,a['task_id'])
        elif op=='finish': finish(s,root,a['task_id'],a['output'])
        elif op=='evidence': add_evidence(s,root,a['record'])
        elif op=='finding':
            record_finding(s,root,a['record'])
        elif op=='transition': transition(s,root,a['stage'],a['reason'])
        else: raise ContractError('unknown operation')
        s['revision']+=1
        errors=validate(s,root);need(not errors,'invalid proposed state: '+str(errors))
        atomic_write(root/'project-state.json',s)
        return s
    except (KeyError, TypeError, AttributeError) as exc:
        raise ContractError('invalid action shape: ' + str(exc)) from exc


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices=['init','check','resume','apply']);p.add_argument('root',type=Path)
    p.add_argument('action',nargs='?');p.add_argument('--revision',type=int)
    p.add_argument('--project');p.add_argument('--topic');p.add_argument('--mode',default='live',choices=['live','synthetic'])
    p.add_argument('--genre',default='primary',choices=GENRE_OBJECTIVES)
    p.add_argument('--duration',type=int);p.add_argument('--profile',default='standard',choices=PROFILES)
    args=p.parse_args()
    try:
        if args.command=='init':
            need(args.project and args.topic,'--project and --topic required')
            s=initialize(args.root,args.project,args.topic,args.mode,args.genre,args.duration,args.profile)
            out={'status':'INTAKE_ONLY','project_id':s['project_id'],'next':resume(s,args.root)}
        elif args.command=='apply':
            need(args.action and args.revision is not None,'action file and --revision required')
            s=apply(args.root,json.loads(Path(args.action).read_text()),args.revision)
            out={'revision':s['revision'],'next':resume(s,args.root)}
        else:
            s=load(args.root);errors=validate(s,args.root)
            out=resume(s,args.root) if args.command=='resume' else {'errors':errors,'gates':gates(s,args.root),'stage':s.get('stage')}
            if errors:
                print(json.dumps(out,ensure_ascii=False,indent=2));return 2
        print(json.dumps(out,ensure_ascii=False,indent=2));return 0
    except (ValueError,OSError,KeyError,TypeError,AttributeError) as exc:
        print(json.dumps({'status':'BLOCKED','error':str(exc)},ensure_ascii=False));return 2


if __name__=='__main__':
    raise SystemExit(main())

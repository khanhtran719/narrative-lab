#!/usr/bin/env python3
"""Local contract checks, not an autonomous writer or an authenticity authority."""
import argparse
import copy
import hashlib
import json
import os
from pathlib import Path
import tempfile

STAGES = ['intake', 'research', 'architecture', 'drafting', 'review', 'revision',
          'final_integrity', 'human_acceptance', 'accepted']
IMPACTS = {'all', 'brief', 'research', 'financial', 'narrative', 'editorial'}
STATUS = {'PARTIAL', 'READY', 'FROZEN', 'STALE'}
TASK_STATUS = {'PENDING', 'RUNNING', 'COMPLETE', 'PARTIAL', 'BLOCKED', 'FAILED'}
PROFILES = {'lite': (600, 180), 'standard': (1200, 300), 'deep': (1800, 450)}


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
    duration_supplied = duration is not None
    duration = 30 if duration is None else duration
    need(profile in PROFILES and mode in {'live', 'synthetic'}, 'invalid profile/mode')
    need(genre in {'primary', 'workplace-drama'}, 'unsupported genre label; use explicit brief extension')
    need(isinstance(duration, (int, float)) and 0 < duration <= 180, 'invalid duration')
    need(isinstance(topic, str) and topic.strip() and project_id.strip(), 'topic/project required')
    need(not (root / 'project-state.json').exists() and not (root / 'brief.json').exists(),
         'refusing to overwrite project')
    root.mkdir(parents=True, exist_ok=True)
    brief = {'topic': {'value': topic, 'origin': 'user'},
             'audience': {'value': 'Người nghe phổ thông', 'origin': 'default'},
             'objective': {'value': 'Immersive Business, Career & Life Journey Storytelling'
                           if genre == 'primary' else 'Workplace drama',
                           'origin': 'default' if genre == 'primary' else 'user'},
             'duration_minutes': {'value': duration, 'origin': 'user' if duration_supplied else 'default'},
             'geography': {'value': geography, 'origin': 'user' if geography else 'decision-needed'},
             'period': {'value': period, 'origin': 'user' if period else 'decision-needed'},
             'perspective': {'value': 'second-person', 'origin': 'default'},
             'genre': genre, 'references': [], 'constraints': [],
             'identity_requirements': ['ambition', 'vision', 'experience_gap'] if genre == 'primary' else [],
             'questions': ['Chốt địa phương/thời kỳ trước factual legal claims'] if not geography or not period else [],
             'assumptions': ['Defaults có thể đổi; chưa research hoặc viết script'],
             'minimum_source_origins': 8 if 25 <= duration <= 35 else 1}
    (root / 'brief.json').write_text(json.dumps(brief, ensure_ascii=False, indent=2) + '\n')
    s = {'schema_version': 1, 'project_id': project_id, 'mode': mode, 'revision': 0,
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
            if tid != task['id'] and other['status'] in {'PENDING', 'RUNNING', 'PARTIAL', 'BLOCKED'}:
                need(a not in other['writes'], 'conflicting task write reservation')
    if task['role'] == 'A2':
        need(task['permissions'] == 'read-only', 'critic must be read-only at execution')
        scripts = [s['artifacts'][i] for i in task['inputs'] if s['artifacts'][i]['kind'] == 'script']
        need(scripts and all(a['status'] == 'FROZEN' for a in scripts), 'full frozen actual script required')
        need(all(any(c['path'] == a['path'] and c['section'] == 'FULL' and c['required']
                     for c in task['context']) for a in scripts), 'FULL script context required')
        need(not any(s['artifacts'].get(i, {}).get('kind') == 'script' for i in task['writes']), 'critic cannot edit canon')


def add_task(s, root, task):
    need(task['id'] not in s['tasks'], 'duplicate task identity')
    validate_task(s, root, task)
    s['tasks'][task['id']] = dict(copy.deepcopy(task), status='PENDING', attempts=[], output=None)


def start(s, root, task_id):
    t = s['tasks'][task_id]
    need(t['status'] in {'PENDING','PARTIAL','BLOCKED','FAILED'}, 'task not startable')
    validate_task(s, root, t)
    need(len(t['attempts']) < 2, 'retry limit reached')
    amount = t['limit_seconds']
    need(s['budget']['reserved_seconds'] + amount <= s['budget']['limit_seconds'], 'budget exhausted')
    s['budget']['reserved_seconds'] += amount
    t['attempts'].append({'attempt': len(t['attempts']) + 1, 'reserved_seconds': amount})
    t['status'] = 'RUNNING'


def finish(s, root, task_id, output):
    t = s['tasks'][task_id]
    need(t['status'] == 'RUNNING', 'no running attempt')
    need(output.get('status') in {'COMPLETE','PARTIAL','BLOCKED','FAILED'}, 'invalid output status')
    for k in ['scope','gaps','unresolved','next_action','evidence']:
        need(k in output, 'missing output field: ' + k)
    need(isinstance(output['scope'], str) and output['scope'].strip() and output['next_action'], 'output scope/action required')
    need(all(isinstance(output[k], list) for k in ['gaps','unresolved','evidence']), 'output list types')
    output = copy.deepcopy(output)
    if output['status'] == 'COMPLETE':
        acceptance = output.get('acceptance', {})
        ok = (all(fresh(s, root, i) and s['artifacts'][i]['owner'] == t['actor'] for i in t['outputs'])
              and targets_current(s, root, t['inputs']) and not output['gaps'] and not output['unresolved']
              and all(acceptance.get(k) for k in ['checked_by','method','evidence'])
              and fresh(s, root, acceptance.get('evidence', ''))
              and output['evidence'] and all(fresh(s, root, i) for i in output['evidence']))
        if not ok:
            output['status'] = 'PARTIAL'
            output['gaps'].append('Output/acceptance/input freshness incomplete; terminal success ignored')
    output['actual_outputs'] = snapshots(s, [i for i in t['outputs'] if i in s['artifacts']])
    t['status'] = output['status']; t['output'] = output


def add_evidence(s, root, record):
    for k in ['gate','kind','actor_id','execution_id','report','targets','scope','limitations','result','details']:
        need(k in record, 'missing evidence field: ' + k)
    need(record['gate'] in {'G1','G2','G3','G4','G5'}, 'invalid gate')
    need(record['kind'] in {'fixture','assessment','independent_review','human_acceptance'}, 'evidence kind')
    need(record['result'] in {'PASS','HOLD','FAIL'}, 'evidence result')
    need(all(record[k] for k in ['actor_id','execution_id','scope','limitations']), 'empty evidence scope')
    need(fresh(s, root, record['report']), 'evidence report missing/stale')
    need(targets_current(s, root, record['targets']), 'evidence target stale')
    r = copy.deepcopy(record)
    r['report_input'] = snapshots(s, [r['report']])[r['report']]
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
                and fresh(s, root, resolution.get('evidence', ''))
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
            ok = (len(set(d.get('source_origins', []))) >= minimum and bool(coverage)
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
                  and fresh(s, root, d.get('execution_receipt', '')))
        elif gate == 'G4':
            ok = (s['artifacts']['final']['kind'] == 'script' and s['artifacts']['final']['status'] == 'FROZEN'
                  and bool(d.get('rechecks')) and bool(d.get('claims')) and bool(d.get('limits'))
                  and all(not unresolved_finding(s, root, f) for f in s['findings'])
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
        need(isinstance(s, dict) and s['schema_version'] == 1, 'unsupported schema')
        need(isinstance(s['revision'], int) and s['revision'] >= 0, 'invalid revision')
        need(s['stage'] in STAGES and s['profile'] in PROFILES and s['mode'] in {'live','synthetic'}, 'invalid state identity')
        need(s['project_id'] and s['author_id'] and isinstance(s['designated_humans'], list), 'missing identities')
        b = s['brief']
        need(b['genre'] in {'primary','workplace-drama'} and b['duration_minutes']['value'] > 0, 'invalid brief')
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
            need(t['id'] == tid and t['project_id'] == s['project_id'] and t['status'] in TASK_STATUS, 'invalid task state')
            need(len(t['attempts']) <= 2, 'too many retries')
            for attempt in t['attempts']:
                n = attempt['reserved_seconds']; need(isinstance(n, int) and n > 0, 'invalid reservation'); used += n
            if t['status'] in {'PENDING','RUNNING','PARTIAL','BLOCKED'}:
                for key in t['writes']:
                    need(key not in owners, 'conflicting write ownership'); owners[key] = t['actor']
                    need(key not in s['artifacts'] or s['artifacts'][key]['owner'] == t['actor'], 'owner mismatch')
            if t['status'] == 'COMPLETE':
                need(t['output'] and t['output']['status'] == 'COMPLETE', 'false task completion')
                need(t['output'].get('acceptance') and t['output'].get('actual_outputs'), 'missing task acceptance')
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
            if r['gate'] == 'G1':
                d=r['details']
                need(isinstance(d.get('source_origins'), list) and all(isinstance(x,str) and x for x in d['source_origins']), 'invalid source origins')
                need(isinstance(d.get('coverage'),list) and all(isinstance(x,dict) for x in d['coverage']) and isinstance(d.get('legal'),dict), 'invalid coverage/legal shape')
        for finding in s['findings']:
            need(all(k in finding for k in ['id','severity','confirmed','material_hold','disposition','affected','resolution']), 'incomplete finding')
            need(finding['severity'] in {'Critical','Major','Minor'} and isinstance(finding['affected'], list)
                 and finding['affected'] and all(isinstance(x,str) and x in s['artifacts'] for x in finding['affected']), 'finding severity/scope')
            need(isinstance(finding['confirmed'],bool) and isinstance(finding['material_hold'],bool), 'finding boolean flags')
            resolution=finding['resolution']
            need(resolution is None or isinstance(resolution,dict), 'invalid resolution shape')
            if resolution is not None:
                need(isinstance(resolution.get('changed_or_removed_claim'),str) and bool(resolution['changed_or_removed_claim'])
                     and isinstance(resolution.get('evidence'),str) and bool(resolution['evidence']), 'resolution claim/evidence')
                targets=resolution.get('rechecked')
                need(isinstance(targets,dict) and bool(targets) and all(isinstance(v,dict) and isinstance(v.get('version'),int)
                     and isinstance(v.get('sha256'),str) for v in targets.values()), 'resolution recheck snapshots')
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
                             (not targets_current(s, root, t['inputs']) or
                              not targets_current(s, root, t['output']['actual_outputs']))]}
    running = [i for i,t in s['tasks'].items() if t['status']=='RUNNING']
    if running: result.update(action='RECONCILE_RUNNING_TASK', tasks=running); return result
    stale = [i for i,a in s['artifacts'].items() if a['status']=='STALE']
    if stale: result.update(action='RECHECK_DEPENDENCIES', artifacts=stale); return result
    incomplete = [i for i,t in s['tasks'].items() if t['status'] in {'PARTIAL','FAILED','BLOCKED','PENDING'}]
    if remaining <= 0 and incomplete: result.update(action='BUDGET_EXHAUSTED',tasks=incomplete); return result
    if incomplete: result.update(action='CONTINUE_PARTIAL',tasks=incomplete); return result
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


def apply(root, action, expected_revision):
    root = Path(root);lock = root/'.foundation.lock'
    try:
        fd=os.open(str(lock),os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
    except FileExistsError as exc:
        raise ContractError('State locked: inspect process/outcome; no automatic lock deletion') from exc
    try:
        with os.fdopen(fd,'w') as h: h.write(str(os.getpid()))
        s=load(root);need(not validate(s,root), 'invalid existing state: '+str(validate(s,root)))
        need(s['revision']==expected_revision,'stale writer revision')
        op=action['op'];a={k:v for k,v in action.items() if k!='op'}
        if op=='register': register(s,root,**a)
        elif op=='add_task': add_task(s,root,a['task'])
        elif op=='start': start(s,root,a['task_id'])
        elif op=='finish': finish(s,root,a['task_id'],a['output'])
        elif op=='evidence': add_evidence(s,root,a['record'])
        elif op=='finding':
            s['findings']=[x for x in s['findings'] if x['id']!=a['record']['id']]+[a['record']]
        elif op=='transition': transition(s,root,a['stage'],a['reason'])
        else: raise ContractError('unknown operation')
        s['revision']+=1
        errors=validate(s,root);need(not errors,'invalid proposed state: '+str(errors))
        atomic_write(root/'project-state.json',s)
        return s
    finally:
        lock.unlink()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices=['init','check','resume','apply']);p.add_argument('root',type=Path)
    p.add_argument('action',nargs='?');p.add_argument('--revision',type=int)
    p.add_argument('--project');p.add_argument('--topic');p.add_argument('--mode',default='live',choices=['live','synthetic'])
    p.add_argument('--genre',default='primary',choices=['primary','workplace-drama'])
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

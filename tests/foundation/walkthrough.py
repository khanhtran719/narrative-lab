#!/usr/bin/env python3
"""Synthetic integration; controlled source/review data, NOT a live writing pilot."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'studio'))
import foundation as f


def run(root):
    root=Path(root)
    f.initialize(root,'SYNTH-WALKTHROUGH','Kinh tế một xưởng may nhỏ',mode='synthetic',duration=30)
    trace=[]
    def state():return f.load(root)
    def action(op, **args):
        s=state();return f.apply(root,dict(op=op,**args),s['revision'])
    def record(label):
        trace.append({'step':label,'revision':state()['revision'],'resume':f.resume(state(),root)})
    def artifact(key,text,kind='other',status='READY',owner='author',dependencies=None,impact='all',reason='synthetic creation'):
        old=state()['artifacts'].get(key);v=old['version']+1 if old else 1
        path=key+'-v'+str(v)+'.md';(root/path).write_text(text+'\n',encoding='utf-8')
        return action('register',key=key,path=path,kind=kind,status=status,owner=owner,
                      dependencies=dependencies,impact=impact,reason=reason)
    def task(tid,role,outputs,inputs,actor='author',whole_script=None,replaces=None):
        t={'id':tid,'project_id':state()['project_id'],'purpose':'Synthetic contract walkthrough '+tid,
           'role':role,'actor':actor,'inputs':f.snapshots(state(),inputs),'context':f.context_for(role,whole_script),
           'permissions':'read-only' if role=='A2' else 'project-owned','writes':outputs,'outputs':outputs,
           'acceptance_criteria':['Controlled fixture content exists and matches required scope'],
           'limit_seconds':100,'stop_conditions':['deadline','missing inputs'],
           'failure_behavior':'Preserve partial; no false completion','escalation':'Material uncertainty'}
        if replaces: t.update(replaces=replaces,replacement_reason='New brief snapshot; preserve work and retry lineage')
        action('add_task',task=t)
    def complete(tid,outputs):
        t=state()['tasks'][tid]
        receipt={'task_id':tid,'attempt':len(t['attempts']),'inputs':t['inputs'],
                 'outputs':f.snapshots(state(),outputs),'mode':'PRODUCED',
                 'checked_by':'fixture-controller','method':'SYNTHETIC content inspection only'}
        artifact('acceptance-'+tid,json.dumps(receipt),kind='evidence')
        action('finish',task_id=tid,output={'status':'COMPLETE','scope':'controlled fixture output only',
              'gaps':[],'unresolved':[],'next_action':'next contract stage','evidence':outputs,
              'acceptance':{'checked_by':'fixture-controller','method':'inspect controlled fixture', 'evidence':f.snapshots(state(),['acceptance-'+tid])}})
    def assess(gate,targets,details,actor='author'):
        artifact('review-'+gate,'SYNTHETIC assessment '+gate+'. No actual researcher, independent critic or human acceptance.',
                 kind='evidence',owner=actor)
        action('evidence',record={'gate':gate,'kind':'fixture','actor_id':actor,'execution_id':'fixture-'+gate,
               'report':'review-'+gate,'targets':f.snapshots(state(),targets),'scope':'controlled contract fixture',
               'limitations':'No substantive narrative or source validation','result':'PASS','details':details})
    record('intake_and_profile')
    action('transition',stage='research',reason='Begin synthetic research contract')
    task('research','A1',['research'],['brief']);action('start',task_id='research')
    artifact('research','SYNTHETIC partial: five source-origin receipts, no real-world claims. Missing payment timing.',kind='research',status='PARTIAL')
    record('interrupted_running_task_requires_reconcile')
    action('finish',task_id='research',output={'status':'PARTIAL','scope':'five controlled origins','gaps':['payment timing'],
           'unresolved':[],'next_action':'answer remaining question','evidence':['research']})
    record('partial_recovery_preserves_work')
    assert trace[-1]['resume']['action']=='CONTINUE_PARTIAL'
    brief=state()['brief'];brief['constraints'].append('Bound fixture to payment timing')
    artifact('brief',json.dumps(brief),kind='brief',reason='New bounded scope')
    record('stale_partial_requires_retirement')
    assert trace[-1]['resume']['action']=='RETIRE_OR_REPLAN_TASK'
    old=state()['tasks']['research']['attempts']
    action('retire',task_id='research',reason='Scope changed; preserve partial and reserved time')
    task('research-current','A1',['research'],['brief'],replaces='research')
    assert state()['budget']['reserved_seconds']==100
    action('start',task_id='research-current')
    assert state()['budget']['reserved_seconds']==200
    assert state()['tasks']['research']['attempts']==old
    artifact('research','SYNTHETIC complete coverage: eight distinct fixture origins. Payment timing changes working capital. Not actual industry evidence.',kind='research')
    complete('research-current',['research'])
    record('replacement_current_acceptance_preserves_budget')
    assert state()['tasks']['research-current']['status']=='COMPLETE'
    assess('G1',['brief','research'],{'source_origins':['synthetic-'+str(i) for i in range(8)],
           'coverage':[{'domain':'payment','question':'When is cash collected?','status':'COVERED','central':True,
                        'implication':'Resource constraint','gap':'none in fixture','locator':'research-v2 paragraph 1'}],
           'legal':{'applicable':False,'reason':'No legal claims in controlled text'}})
    assert f.gates(state(),root)['G1']=='PASS'
    action('transition',stage='architecture',reason='G1 fixture readiness only')
    task('architecture','A0',['architecture'],['brief','research']);action('start',task_id='architecture')
    artifact('architecture','SYNTHETIC outline: a skilled worker discovers that delivery and payment occur at different times; chooses a bounded order.',
             kind='architecture',dependencies={'brief':['all'],'research':['all']})
    complete('architecture',['architecture'])
    assess('G2',['brief','research','architecture'],{k:'controlled design rationale' for k in
           ['promise','ambition','vision','experience_gap','scope','genre','causality','industry','world','ending']})
    action('transition',stage='drafting',reason='G2 fixture ready')
    artifact('draft','SYNTHETIC short draft, not FLAGSHIP-005.\nBạn đặt đơn hàng cạnh lịch trả công. Tiền chưa về; bạn chọn giữ một phần công suất cho việc nhỏ.\nNo actual economic/legal claims.',
             kind='script',status='FROZEN',dependencies={'architecture':['all']})
    action('transition',stage='review',reason='Actual short synthetic draft frozen')
    task('critique','A2',['review-G3'],['brief','architecture','draft'],actor='fixture-critic',whole_script=state()['artifacts']['draft']['path'])
    action('start',task_id='critique')
    artifact('review-G3','SYNTHETIC review fixture. Strength: the action has a concrete cash constraint. Finding: unspecified order size; disposition: keep deliberately limited fixture.',kind='evidence',owner='fixture-critic')
    complete('critique',['review-G3'])
    artifact('execution-G3','SYNTHETIC context receipt v1',kind='evidence')
    action('evidence',record={'gate':'G3','kind':'fixture','actor_id':'fixture-critic','execution_id':'fixture-context',
           'report':'review-G3','targets':f.snapshots(state(),['brief','architecture','draft']),
           'scope':'FULL short synthetic draft','limitations':'Fixture; not an independent execution', 'result':'PASS',
           'details':{'full_read':True,'strengths':['concrete choice'],'findings':[{'id':'SYNTH-MINOR','severity':'Minor','confirmed':False,'material_hold':False,'affected':['draft'],'summary':'unspecified size','locator':'paragraph 1'}],
                      'disposition':'bounded fictional fixture','execution_receipt':f.snapshots(state(),['execution-G3'])}})
    assert f.gates(state(),root)['G3']=='PASS'
    artifact('execution-G3','SYNTHETIC context receipt v2; current recheck needed',kind='evidence')
    record('execution_receipt_supersession_invalidates_G3')
    assert f.gates(state(),root)['G3']!='PASS'
    r=state()['evidence'][-1];r['details']['execution_receipt']=f.snapshots(state(),['execution-G3'])
    action('evidence',record=r)
    assert f.gates(state(),root)['G3']=='PASS'
    action('transition',stage='revision',reason='Synthetic review delivered')
    artifact('final','SYNTHETIC final v1. Bạn nhận một đơn nhỏ. Unchecked fixture claim retained for failure-path test.',
             kind='script',status='FROZEN',dependencies={'draft':['all']})
    action('transition',stage='final_integrity',reason='Final exists, assessment not acceptance')
    finding={'id':'SYNTH-HOLD','severity':'Major','confirmed':False,'material_hold':True,
             'disposition':'disclosed','affected':['final'],'resolution':None}
    action('finding',record=finding)
    assess('G4',['final'],{'rechecks':'fixture dependencies checked','claims':'one material gap','limits':'synthetic'})
    record('disclosure_does_not_release_hold')
    assert f.gates(state(),root)['G4']=='HOLD'
    artifact('final','SYNTHETIC final v2. Bạn nhận một đơn nhỏ. Removed unchecked fixture claim; no new factual assertion.',
             kind='script',status='FROZEN',impact='narrative',reason='Remove held claim, scoped recheck required')
    record('old_integrity_receipt_stale_after_version_change')
    assert f.gates(state(),root)['G4']!='PASS'
    assess('G4',['final'],{'rechecks':'current final plus affected dependencies inspected','claims':'held claim removed','limits':'synthetic'})
    finding.update(disposition='resolved',resolution={'changed_or_removed_claim':'removed unchecked fixture claim',
                   'evidence':f.snapshots(state(),['review-G4']),'rechecked':f.snapshots(state(),['final'])})
    action('finding',record=finding)
    assert f.gates(state(),root)['G4']=='PASS'
    action('transition',stage='human_acceptance',reason='Fixture internal readiness only; no human receipt')
    record('stop_with_G5_pending')
    assert f.gates(state(),root)['G5']=='PENDING'
    assert not f.validate(state(),root)
    return {'mode':'synthetic','result':'PASS_CONTRACT_WALKTHROUGH','not_claimed':'No actual source/editorial/human validation',
            'trace':trace,'final_state_sha256':f.digest(root/'project-state.json'),
            'artifact_hashes':{a['path']:a['sha256'] for a in state()['artifacts'].values()},
            'stage':state()['stage'],'gates':f.gates(state(),root),'reserved_seconds':state()['budget']['reserved_seconds']}

if __name__=='__main__':
    result=run(sys.argv[1]);print(json.dumps(result,ensure_ascii=False,indent=2))

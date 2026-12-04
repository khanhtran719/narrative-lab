"""One-off dossier audit: bytes, links, counts and Foundation state; no prose-quality test."""
from pathlib import Path
import hashlib, json, re, subprocess, sys, datetime
ROOT=Path(__file__).resolve().parents[3]
PHASE=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
checks=[]
def check(name,ok,details):
 checks.append({'check':name,'status':'PASS' if ok else 'FAIL','scope':'mechanical','details':details})
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
m=json.loads((PHASE/'baseline-manifest.json').read_text())
bad=[p for p,h in m['tracked'].items() if not (ROOT/p).is_file() or sha(ROOT/p)!=h]
check('baseline_preservation',not bad,{'tracked_files':len(m['tracked']),'changed':bad})
bad=[p for p,h in m['global'].items() if sha(Path(p).expanduser())!=h]
check('global_fingerprints',not bad,{'changed':bad})
failed=[];n=0
for p in PHASE.rglob('*.json'):
 if p.name=='verification.json':continue
 try:json.loads(p.read_text());n+=1
 except Exception as e:failed.append({'path':str(p.relative_to(ROOT)),'error':str(e)})
check('json_parse',not failed,{'parsed':n,'failed':failed})
e=PHASE/'experiments';prot=json.loads((e/'protocol-freeze.json').read_text())
bad=[k for k,h in prot['files'].items() if sha(e/k)!=h]
check('protocol_frozen_bytes',not bad,{'changed':bad})
r=subprocess.run(['git','cat-file','-e','e3aae86:'+str(e.relative_to(ROOT))+'/samples'],cwd=ROOT,capture_output=True)
check('protocol_precedes_samples',r.returncode!=0 and subprocess.run(['git','merge-base','--is-ancestor','e3aae86','e238844'],cwd=ROOT).returncode==0,{'protocol_commit':'e3aae86','samples_commit':'e238844','samples_absent_in_protocol_commit':r.returncode!=0})
freeze=json.loads((e/'freeze.json').read_text());sample_bad=[];counts={}
for sid,v in freeze['samples'].items():
 p=e/v['path'];t=p.read_text();body=re.sub(r'^## P\d+\s*$','',t.split('## P01\n',1)[1],flags=re.M);count=len(body.split());counts[sid]=count
 if sha(p)!=v['sha256'] or count!=v['whitespace_units_body'] or not 400<=count<=900:sample_bad.append(sid)
check('eight_originals',len(counts)==8 and not sample_bad,{'counts_body':counts,'changed_or_invalid':sample_bad,'not_claimed':'No duration, quality or human reading measurement'})
live=PHASE/'review/live';packet=live/'packet';packet_bad=[]
for group in 'AB':
 fm=json.loads((packet/f'freeze-{group}.json').read_text());prompt=(packet/f'prompt-{group}.txt').read_text()
 for sid,v in fm['samples'].items():
  raw=(e/'samples'/f'{sid}.md').read_text()
  if prompt.count(raw)!=1 or sha(packet/v['path'])!=v['sha256'] or v['sha256']!=freeze['samples'][sid]['sha256']:packet_bad.append(sid)
 for private in ['protocol.md','coordinator-mapping.json']:
  if (e/private).read_text() in prompt:packet_bad.append('author context in '+group)
check('exact_complete_pair_delivery',not packet_bad,{'errors':packet_bad,'not_claimed':'Packet delivery is not proof of reading; reported read scope and locators inspected separately'})
provenance=json.loads((live/'packet-provenance.json').read_text());snapshots={live/k:(live/v).resolve() for k,v in provenance['sources'].items()}
check('canonical_snapshot_bytes',all(sha(k)==sha(v) for k,v in snapshots.items()),{'count':len(snapshots),'embedded_links_resolved_at':'original canonical location per packet-provenance'})
missing=[];links=0
for p in list(PHASE.rglob('*.md'))+[ROOT/'docs/parallel-lives-phase-02.1-report.md']:
 if not p.exists():missing.append(str(p.relative_to(ROOT)));continue
 base=snapshots.get(p,p).parent
 for dest in re.findall(r'\[[^\]]*\]\(([^)]+)\)',p.read_text()):
  dest=dest.strip('<>').split('#')[0]
  if not dest or re.match(r'^[a-z]+:',dest):continue
  links+=1
  if dest.startswith('/') or not (base/dest).exists():missing.append(str(p.relative_to(ROOT))+' -> '+dest)
check('relative_local_links',not missing,{'checked':links,'missing_or_absolute':missing})
ledger=json.loads((PHASE/'retrieval-ledger.json').read_text());entries=ledger['entries'];search=[x for x in entries if x['kind']=='search'];bundles=len(entries)-len(search);queries=sum(len(x.get('queries',[])) for x in search)
check('research_resource_bounds',len(search)<=12 and all(len(x['queries'])<=4 for x in search) and bundles<=30 and queries==ledger['totals']['submitted_queries'] and bundles==ledger['totals']['retrieval_bundles'],{'search_batches':len(search),'queries':queries,'retrieval_bundles':bundles,'includes_failures':True})
check('cash_arithmetic',(6+6-8,6+2-8,4+6,0+12-2,10-6)==(4,0,10,10,4),{'oracle':'Frozen common-facts E2–E9','unit':'million VND per fictional contract','excluded':'labor electricity rent tax depreciation; no net-profit claim'})
sys.path.insert(0,str(ROOT/'studio'));import foundation as f
s=f.load(live);errors=f.validate(s,live);tasks={k:v['status'] for k,v in s['tasks'].items()}
check('foundation_consistency',not errors,{'errors':errors,'tasks':tasks,'budget':s['budget'],'gates':f.gates(s,live),'no_whole_script_gates_claimed':True})
check('review_task_scope_completed',len(tasks)==2 and set(tasks.values())=={'COMPLETE'},{'tasks':tasks,'not_claimed':'Does not mean all prose accepted or G5'})
allowed_prefix='research/parallel-lives/phase-02.1/';allowed_doc='docs/parallel-lives-phase-02.1-report.md'
changed=set(git('diff','--name-only',m['baseline']).splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());outside=sorted(p for p in changed if not p.startswith(allowed_prefix) and p!=allowed_doc)
check('authorized_diff_scope',not outside,{'changed_paths':len(changed),'outside_scope':outside})
r=subprocess.run(['git','diff','--check'],cwd=ROOT,capture_output=True,text=True);check('git_whitespace',r.returncode==0,{'output':r.stdout+r.stderr})
result={'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'baseline':m['baseline'],'checked_head':git('rev-parse','HEAD'),'checks':checks,'result':'PASS_MECHANICAL_SCOPE' if all(x['status']=='PASS' for x in checks) else 'FAIL','semantic_evidence':['experiments/control-audit.md','review/independent-literary-review.md','review/disposition.md'],'not_run':['Human listening or audience/retention study','Full novel reading','Long-form pilot','Engineering regression rerun: no runtime/active-skill behavior changes'],'human_acceptance':'PENDING','phase_02_2':'NOT_AUTHORIZED'}
(PHASE/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False,indent=2))
sys.exit(0 if result['result']=='PASS_MECHANICAL_SCOPE' else 1)

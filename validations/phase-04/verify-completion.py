#!/usr/bin/env python3
"""Read-only Phase04 artifact/ledger verification; optional --out writes one new receipt.
This is not a prose-quality test, market/legal validation, or a model launcher.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from studio import foundation

PROJECTS = [ROOT / 'projects' / ('FLAGSHIP-' + n) for n in ('008', '009', '010')]
BASELINE = '4693cd0'
ALLOWED_BASELINE_EDITS = {
    'AGENTS.md', 'skills/narrative-industry-research/SKILL.md',
    'skills/narrative-journey-writing/SKILL.md', 'skills/narrative-editorial-review/SKILL.md',
    'studio/intake-and-context.md', 'studio/README.md',
}

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def money(p):
    d = json.loads((p / 'ledger.json').read_text())
    checks = []
    def eq(name, actual, expected):
        checks.append({'claim': name, 'actual': actual, 'expected': expected,
                       'status': 'PASS' if actual == expected else 'FAIL'})
    if p.name == 'FLAGSHIP-008':
        for row in d['periods']:
            eq(row['period'] + ' cash', row['opening_cash'] + row['customer_cash_received']
               - row['operating_cash_paid_including_Vy_pay'] - row['capex'] - row['owner_distributions'], row['closing_cash'])
        eq('cash continuity', d['periods'][0]['closing_cash'], d['periods'][1]['opening_cash'])
        eq('Vy wage months', 18 * 24, d['Vy']['wages_24months'])
        eq('Vy distributions', sum(r['owner_distributions'] for r in d['periods']) * 20 // 100, d['Vy']['owner_distributions_received'])
        eq('alternative wage illustration only', 22 * 24, d['Vy']['foregone_job_illustration_24months'])
        eq('no new capital', d['Vy']['new_capital_contributed'], 0)
        eq('no capital return', d['Vy']['capital_return'], 0)
    elif p.name == 'FLAGSHIP-009':
        for row in d['company_cash_windows']:
            eq(str(row['year']) + ' cash', row['opening_cash'] + row['collections']
               - row['operating_payments_including_manager'] - row['capex'], row['closing_cash'])
        for a,b in zip(d['company_cash_windows'], d['company_cash_windows'][1:]):
            eq('cash continuity ' + str(b['year']), a['closing_cash'], b['opening_cash'])
        eq('Minh wages and paid bonuses', sum(r['cash_salary'] + r['paid_bonus'] for r in d['personal_income']), d['personal_total_cash_income'])
        eq('employee equity', d['ending']['personal_equity'], 0)
        eq('employee invested capital', d['personal_capital_in_company'], 0)
    else:
        for row in d['periods']:
            eq(str(row['year']) + ' cash', row['opening_cash'] + row['collections'] + row['new_capital']
               - row['operating_and_inventory_payments'] - row['capex_and_deposits'] - row['distributions'], row['closing_cash'])
        for a,b in zip(d['periods'], d['periods'][1:]):
            eq('cash continuity '+str(b['year']),a['closing_cash'],b['opening_cash'])
        eq('An capital contribution', sum(r['new_capital'] for r in d['periods']) * 60 // 100, d['An']['new_capital_paid'])
        eq('An distribution', sum(r['distributions'] for r in d['periods']) * 60 // 100, d['An']['distributions_received'])
        eq('An wage illustration', 24 * 36, d['An']['salary_cash_36months'])
        eq('no capital return', d['An']['capital_return'], 0)
        r=d['illustration_new_store_month']
        eq('first month cluster illustration',r['sales_D']-r['direct_goods_cost']-r['direct_store_cash_cost']-r['lost_gross_contribution_A_estimate']-r['added_shared_cost'],r['cluster_increment_before_tax_depreciation'])
        for r in json.loads((p/'economic-recheck.json').read_text())['months']:
            base=r['store_sales']-r['goods_cost']-r['direct_store_cost']-r['additional_shared_cost']
            eq(r['period']+' cluster range',[base-r['lost_old_store_contribution_range'][1],base-r['lost_old_store_contribution_range'][0]],r['cluster_range'])
    return {'project':p.name,'ledger_sha256':sha(p/'ledger.json'),'status':'PASS' if all(c['status']=='PASS' for c in checks) else 'FAIL','checks':checks,
            'limits':'Declared simulated arithmetic only. No daily liquidity, full accounting, taxes, market feasibility, investment return or source truth established.'}

def verify(pending_receipt=None):
    errors=[];states=[];packets=[];outputs=[];counts=[]
    for p in PROJECTS+[ROOT/'validations/phase-04', ROOT/'audits/portfolio-04.1/execution']:
        s=foundation.load(p);e=foundation.validate(s,p)
        errors.extend([str(p.relative_to(ROOT))+': '+x for x in e])
        active=[k for k,t in s['tasks'].items() if t['status']=='RUNNING']
        if active: errors.append(str(p.relative_to(ROOT))+': running '+str(active))
        states.append({'path':str(p.relative_to(ROOT)),'revision':s['revision'],'stage':s['stage'],'gates':foundation.gates(s,p),'budget':s['budget'],'running_tasks':active,'validation_errors':e})
    money_results=[money(p) for p in PROJECTS]
    for r in money_results:
        if r['status']!='PASS':errors.append('money '+r['project'])
    for p in PROJECTS:
        draft=(p/'draft-v1.md').read_text();final=(p/'final-script.md').read_text();n=len(final.split())
        counts.append({'project':p.name,'draft_sha256':sha(p/'draft-v1.md'),'final_sha256':sha(p/'final-script.md'),'draft_units':len(draft.split()),'final_units':n,'whole_file_estimate_minutes':[round(n/250,2),round(n/210,2)],'chapters':len(re.findall(r'^## \d+\.',final,re.M))})
        if counts[-1]['chapters']!=8:errors.append('chapter structure '+p.name)
        checks=json.loads((p/'revision-metrics.json').read_text())
        if checks['final_units']!=n or checks['draft_units']!=len(draft.split()):errors.append('metrics mismatch '+p.name)
    roots=PROJECTS+[ROOT/'validations/phase-04']
    json_count=0
    for p in roots:
        for q in p.rglob('*.json'):
            json.loads(q.read_text());json_count+=1
        for q in p.glob('*-packet.json'):
            d=json.loads(q.read_text());n=0
            for src in d.get('sources',[]):
                path=Path(src.get('resolved_path',src['path']))
                candidates=[path] if path.is_absolute() else [ROOT/path,p/path]
                actual=next((x for x in candidates if x.is_file()),None)
                if actual is None or sha(actual)!=src['sha256']:errors.append('packet source hash: '+str(q)+' '+src['path'])
                n+=1
            packets.append({'path':str(q.relative_to(ROOT)),'source_entries_checked':n})
        for q in sorted(p.glob('*execution.json'))+sorted(p.glob('forward-run.json')):
            r=json.loads(q.read_text());tid=r.get('task_id');out=None
            if tid and tid.startswith('research-') and r.get('outcome')=='COMPLETED':out=p/'research-raw-output.md'
            elif tid and tid.startswith('write-') and r.get('outcome')=='COMPLETED':out=p/'draft-v1.md'
            elif tid and tid.startswith('critic-'):out=p/'editorial-review.json'
            elif tid and tid.startswith('revise-'):out=p/'final-script.md'
            elif tid=='forward':out=p/'forward-output.md'
            elif tid=='concept-compare':out=p/'concept-review.md'
            if out and (not out.is_file() or sha(out)!=r.get('output_sha256')):errors.append('returned output hash '+str(q))
            outputs.append({'receipt':str(q.relative_to(ROOT)),'outcome':r.get('outcome'),'hash_binding_checked':bool(out),'output':str(out.relative_to(ROOT)) if out else None})
    raw=subprocess.check_output(['git','ls-tree','-r','-z',BASELINE],cwd=ROOT).split(b'\0');unchanged=0;allowed=[];modified=[]
    for row in raw:
        if not row:continue
        meta,path=row.split(b'\t',1);mode,kind,oid=meta.decode().split();name=path.decode();p=ROOT/name
        if kind!='blob':continue
        content=p.read_bytes() if p.is_file() else b''
        actual=hashlib.sha1(b'blob '+str(len(content)).encode()+b'\0'+content).hexdigest() if p.is_file() else 'MISSING'
        if actual==oid:unchanged+=1
        elif name in ALLOWED_BASELINE_EDITS:allowed.append(name)
        else:modified.append(name)
    if modified:errors.append('protected baseline changed: '+str(modified))
    docs=[x for p in roots for x in p.rglob('*.md')]
    report=ROOT/'docs/phase-04-final-report.md'
    if report.exists():docs.append(report)
    links=0
    for q in docs:
        for target in re.findall(r'\]\(([^)\n]+)\)',q.read_text()):
            target=target.split('#',1)[0].strip('<>')
            if not target or re.match(r'[a-zA-Z][a-zA-Z0-9+.-]*:',target):continue
            # Local links only; URLs/anchors are not re-certified by this check.
            dest=(q.parent/target).resolve();links+=1
            if not dest.exists() and dest != pending_receipt:
                errors.append('broken local link '+str(q.relative_to(ROOT))+': '+target)
    return {'date':'2026-12-01','tool':'verify-completion.py','tool_sha256':sha(Path(__file__)),'head_observed':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),'status':'PASS' if not errors else 'FAIL','errors':errors,'states':states,'counts':counts,'financial_checks':money_results,'packet_checks':packets,'execution_output_checks':outputs,'json_files_parsed':json_count,'local_links_checked':links,'protected_baseline':{'ref':BASELINE,'unchanged_files':unchanged,'authorized_existing_edits':allowed,'unexpected_changes':modified},'limitations':['No prose-quality or listening test; no human acceptance','No new legal/practitioner verification','Source URL reachability not rechecked; source-read scopes remain in registers','Packet manifest hash correspondence is not proof of full reading or backend model identity','No runtime changes; earlier foundation tests not rerun','Raw process logs and launcher remain temporary; normalized receipts are durable']}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path);args=parser.parse_args()
    if args.out and args.out.exists():
        raise SystemExit('Refusing to overwrite receipt; choose a new version path')
    result=verify(args.out.resolve() if args.out else None)
    if args.out:
        # Create this run's receipt, then check again with no missing-file exception.
        # A report may link to its own verification receipt before publication.
        args.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
        result=verify()
        args.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'status':result['status'],'errors':result['errors'],'projects':result['counts'],'protected_baseline':result['protected_baseline']},ensure_ascii=False,indent=2))
    return 0 if result['status']=='PASS' else 1
if __name__=='__main__':raise SystemExit(main())

#!/usr/bin/env python3
"""Scoped handover checks: baseline bytes, local doc links and live pilot state."""
import hashlib,json,re,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'studio'))
import foundation as f
BASE='d6d6ca636342ec71f3997b2fa7202ae25d2ed7a0'
ALLOWED={'AGENTS.md':'current authorization append','studio/README.md':'S1-S4 navigation and handover','studio/skill-contracts.md':'current implementation navigation','studio/foundation.py':'independently found contract defects; 8 closure regressions'}
OUTPUT=ROOT/'tests/phase03/results/handover-verification.json'
def run():
    unchanged=[];changed={};errors=[]
    tree=subprocess.check_output(['git','ls-tree','-rz','--full-tree',BASE],cwd=ROOT)
    for row in tree.split(b'\0'):
        if not row:continue
        meta,name=row.split(b'\t',1);name=name.decode()
        old=subprocess.check_output(['git','cat-file','blob',meta.split()[2]],cwd=ROOT)
        p=ROOT/name
        if p.is_file() and p.read_bytes()==old:unchanged.append(name)
        elif name in ALLOWED and p.is_file():changed[name]=ALLOWED[name]
        else:errors.append('unexpected baseline change '+name)
    names=set(subprocess.check_output(['git','diff','--name-only',BASE],cwd=ROOT,text=True).splitlines())
    names.update(subprocess.check_output(['git','ls-files','--others','--exclude-standard'],cwd=ROOT,text=True).splitlines())
    docs=[ROOT/n for n in sorted(names) if n.endswith('.md')]
    links=0;skills=0
    for p in docs:
        text=p.read_text()
        if '\ufffd' in text:errors.append('replacement char '+str(p.relative_to(ROOT)))
        for target in re.findall(r'(?<!!)\[[^\]]*\]\(([^)]+)\)',text):
            if re.match(r'^[A-Za-z][A-Za-z+.-]*:',target):continue
            file,_,anchor=target.partition('#')
            locator=re.search(r':(\d+)$',file)
            line_number=int(locator.group(1)) if locator else None
            if locator:file=file[:locator.start()]
            dest=(p.parent/file).resolve() if file else p
            links+=1
            if dest==OUTPUT:continue # Receipt emitted by this run; existence checked after write.
            if not dest.exists():errors.append('missing link '+str(p.relative_to(ROOT))+' -> '+target);continue
            if line_number and dest.is_file() and line_number>len(dest.read_text().splitlines()):errors.append('line locator past EOF '+target)
            if anchor and dest.is_file() and dest.suffix=='.md':
                slugs=[re.sub(r'[^\w\- ]','',x.lower()).replace(' ','-') for x in re.findall(r'^#{1,6}\s+(.+)$',dest.read_text(),re.M)]
                if anchor not in slugs:errors.append('missing anchor '+target)
        if p.name=='SKILL.md':
            skills+=1;parts=text.split('---\n',2)
            if len(parts)!=3 or parts[0]:errors.append('frontmatter '+str(p));continue
            fields={}
            for line in parts[1].splitlines():
                key,sep,value=line.partition(': ')
                if not sep or key in fields:errors.append('scalar frontmatter '+str(p))
                fields[key]=value
            if set(fields)!={'name','description'}:errors.append('fields '+str(p))
            if fields.get('name')!=p.parent.name or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',fields.get('name','')):errors.append('name '+str(p))
            desc=fields.get('description','')
            if not desc or len(desc)>1024 or any(x in desc for x in ['<','>',': ']):errors.append('description '+str(p))
    pilot=ROOT/'projects/PILOT-003-01';s=f.load(pilot);state_errors=f.validate(s,pilot);errors+=state_errors
    gates=f.gates(s,pilot);resume=f.resume(s,pilot)
    if gates!={'G1':'PASS','G2':'PASS','G3':'PASS','G4':'PASS','G5':'PENDING'}:errors.append('unexpected final gate readiness')
    if resume['action']!='AWAIT_DESIGNATED_HUMAN':errors.append('unexpected next owner')
    content=(pilot/'final-script.md').read_text()
    if len(re.findall(r'^## [1-8]\. ',content,re.M))!=8:errors.append('chapter count')
    if any(t['status']=='RUNNING' for t in s['tasks'].values()):errors.append('unreconciled task')
    for n in names:
        if n.endswith('.json') and (ROOT/n).is_file():
            try:json.loads((ROOT/n).read_text())
            except ValueError:errors.append('invalid JSON '+n)
    result={'status':'PASS' if not errors else 'FAIL','baseline':BASE,'baseline_files':len(unchanged)+len(changed),'unchanged_count':len(unchanged),'allowed_changes':changed,'documents_checked':len(docs),'links_checked':links,'skills_scalar_frontmatter_checked':skills,'errors':errors,'pilot':{'stage':s['stage'],'gates':gates,'next_action':resume['action'],'state_revision':s['revision'],'final_sha256':hashlib.sha256(content.encode()).hexdigest(),'whitespace_units':len(content.split()),'estimated_minutes':[len(content.split())/240,len(content.split())/200],'state_sha256':hashlib.sha256((pilot/'project-state.json').read_bytes()).hexdigest()},'runtime_unchanged_since_test_commit':subprocess.check_output(['git','diff','8d651be','--','studio/foundation.py','studio/integrity.py'],cwd=ROOT,text=True)=='','limits':['Static links/frontmatter is scoped substitute, not bundled YAML validator','87 behavioral methods verified in existing receipts; no repeat invocation here','This check does not evaluate literary quality, source truth or human acceptance','State resource balance excludes initial external processes: use dispatch reconciliation']}
    OUTPUT.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    assert OUTPUT.is_file()
    return result
if __name__=='__main__':
    result=run();print(json.dumps(result,ensure_ascii=False,indent=2));sys.exit(result['status']!='PASS')

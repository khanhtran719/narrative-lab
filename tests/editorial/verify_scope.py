#!/usr/bin/env python3
"""Baseline byte protection and scoped documentation checks, not prose evaluation."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
BASELINE = '026da1b1d7df1d8535fa00192732b2760ad024fb'
EXCEPTIONS = {'AGENTS.md':'append current user authorization',
              'studio/README.md':'link implemented experimental S3/S4',
              'studio/skill-contracts.md':'mark current S3/S4 scope, preserve prior contract'}

def verify():
    rows = subprocess.check_output(['git','ls-tree','-rz','--full-tree',BASELINE],cwd=ROOT)
    unchanged, changed, unexpected = [], {}, []
    for row in rows.split(b'\0'):
        if not row: continue
        metadata, name = row.split(b'\t',1);name = name.decode()
        old = subprocess.check_output(['git','cat-file','blob',metadata.split()[2]],cwd=ROOT)
        path = ROOT/name
        if path.is_file() and path.read_bytes()==old: unchanged.append(name)
        elif name in EXCEPTIONS and path.is_file(): changed[name]=EXCEPTIONS[name]
        else: unexpected.append(name)
    docs = [ROOT/name for name in EXCEPTIONS]
    docs += list((ROOT/'skills/narrative-editorial-review').glob('*.md'))
    docs += list((ROOT/'skills/narrative-integrity-audit').glob('*.md'))
    docs += [ROOT/'studio/integrity-contract.md',ROOT/'docs/phase-03.2-plan.md',ROOT/'docs/phase-03.2-final-report.md']
    docs += list((ROOT/'tests/editorial').rglob('*.md'))
    errors, links = [], 0
    for path in docs:
        if not path.is_file(): errors.append('missing '+str(path.relative_to(ROOT)));continue
        content=path.read_text()
        if '\ufffd' in content: errors.append('invalid UTF-8 replacement '+str(path.relative_to(ROOT)))
        for target in re.findall(r'(?<!!)\[[^\]]*\]\(([^)]+)\)',content):
            if re.match(r'^[a-zA-Z][a-zA-Z+.-]*:',target) or target.startswith('#'): continue
            dest, _, anchor = target.partition('#')
            dest=re.sub(r':\d+$','',dest)
            file=(path.parent/dest).resolve();links+=1
            if not file.is_file(): errors.append('broken link '+str(path.relative_to(ROOT))+' -> '+target)
            elif anchor and file.suffix=='.md':
                headings=re.findall(r'^#{1,6}\s+(.+)$',file.read_text(),re.M)
                slugs=[re.sub(r'[^\w\- ]','',h.lower()).replace(' ','-') for h in headings]
                if anchor not in slugs: errors.append('unresolved anchor '+target)
        if path.name=='SKILL.md':
            # Only this project's two simple scalar frontmatters; not a generic YAML parser.
            parts=content.split('---\n',2)
            if len(parts)!=3 or parts[0]!='': errors.append('frontmatter boundary');continue
            fields={}
            for line in parts[1].splitlines():
                key,sep,value=line.partition(': ')
                if not sep or key in fields: errors.append('invalid scalar field')
                fields[key]=value
            if set(fields)!={'name','description'}: errors.append('unexpected/missing fields')
            name=fields.get('name','');desc=fields.get('description','')
            if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',name) or len(name)>64 or name!=path.parent.name: errors.append('skill name')
            if not desc or len(desc)>1024 or any(c in desc for c in '<>') or ': ' in desc: errors.append('description plain-scalar scope')
            if '[TODO:' in content: errors.append('unfinished scaffold')
    return {'status':'PASS' if not unexpected and not errors else 'FAIL','baseline':BASELINE,
            'baseline_files':len(unchanged)+len(changed)+len(unexpected),'unchanged_count':len(unchanged),
            'exceptions':changed,'unexpected_changes':unexpected,'links_checked':links,'errors':errors,
            'skill_check_scope':'local scalar frontmatter/names/links only; bundled PyYAML validator unavailable; behavioral evidence separate'}

if __name__=='__main__':
    result=verify();print(json.dumps(result,ensure_ascii=False,indent=2));sys.exit(result['status']!='PASS')

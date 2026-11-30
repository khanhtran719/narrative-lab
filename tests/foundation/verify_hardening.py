#!/usr/bin/env python3
"""Patch protection oracle: compare all baseline bytes, explicit exceptions, scoped globals."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[2]
BASELINE='2cf366afa5410bf6af10fb8198e5dbdd203ed89b'
EXCEPTIONS={
    'studio/foundation.py':'F77–F82 implementation',
    'studio/contracts.md':'Schema 2 lifecycle/evidence/findings contract',
    'studio/README.md':'Current entrypoint compatibility and patch report',
    'studio/skill-contracts.md':'Structured S3 output transport only; no S3 implementation',
    'tests/foundation/test_state.py':'Upgrade positive fixtures; preserve original assertions/R1–R4',
    'tests/foundation/walkthrough.py':'Schema 2 fixtures and recovery/evidence recheck paths',
}


def verify(global_snapshot):
    names=subprocess.check_output(['git','ls-tree','-rz','--full-tree',BASELINE],cwd=ROOT)
    unchanged=[];exceptions={};unexpected=[]
    for row in names.split(b'\0'):
        if not row:continue
        metadata,name=row.split(b'\t',1);name=name.decode();oid=metadata.split()[2].decode()
        old=subprocess.check_output(['git','cat-file','blob',oid],cwd=ROOT)
        p=ROOT/name;new=p.read_bytes() if p.is_file() else None
        if old==new: unchanged.append(name)
        elif name in EXCEPTIONS and new is not None: exceptions[name]=EXCEPTIONS[name]
        else: unexpected.append(name)
    manifest=json.loads(Path(global_snapshot).read_text());changed=[]
    for path,sha in manifest.items():
        p=Path(path)
        if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=sha:changed.append(str(p).replace(str(Path.home()),'~'))
    docs=[ROOT/p for p in ['studio/README.md','studio/contracts.md','studio/skill-contracts.md','docs/phase-03.1-hardening-report.md']]
    errors=[];links=0
    for p in docs:
        if not p.is_file():errors.append('missing '+str(p.relative_to(ROOT)));continue
        text=p.read_text()
        if '\ufffd' in text:errors.append('invalid text '+str(p.relative_to(ROOT)))
        for target in re.findall(r'(?<!!)\[[^\]]*\]\(([^)]+)\)',text):
            if re.match(r'^[a-zA-Z][a-zA-Z+.-]*:',target) or target.startswith('#'):continue
            links+=1
            if not (p.parent/target.split('#',1)[0]).is_file():errors.append('broken link '+str(p.relative_to(ROOT))+' -> '+target)
    return {'status':'PASS' if not unexpected and not changed and not errors else 'FAIL',
            'baseline':BASELINE,'baseline_files':len(unchanged)+len(exceptions)+len(unexpected),
            'unchanged_count':len(unchanged),'exceptions':exceptions,'unexpected_changes':unexpected,
            'global_files_compared':len(manifest),'global_changes':changed,
            'global_limit':'Only enumerated 83 config/instruction/skill files; not all runtime state',
            'document_errors':errors,'links_checked':links}

if __name__=='__main__':
    result=verify(sys.argv[1]);print(json.dumps(result,ensure_ascii=False,indent=2));sys.exit(0 if result['status']=='PASS' else 1)

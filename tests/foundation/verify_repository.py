#!/usr/bin/env python3
"""Read-only protected-byte and new-document checks; does not revalidate historical content."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[2]
BASELINE='75394888fd172c10b2e97e7cd0137df7fd62fa4f'


def verify(global_snapshot=None):
    raw=subprocess.check_output(['git','ls-tree','-rz','--full-tree',BASELINE],cwd=ROOT)
    unchanged=[];changed=[];entrypoint=False
    for line in raw.split(b'\0'):
        if not line:continue
        metadata,name=line.split(b'\t',1);oid=metadata.split()[2].decode();name=name.decode()
        original=subprocess.check_output(['git','cat-file','blob',oid],cwd=ROOT)
        p=ROOT/name;current=p.read_bytes() if p.is_file() else None
        if current==original: unchanged.append(name)
        elif name=='AGENTS.md' and current is not None and current.startswith(original) and b'Current authorization' in current[len(original):]:
            entrypoint=True
        else:changed.append(name)
    errors=[]
    docs=list((ROOT/'studio').glob('*.md'))+list((ROOT/'docs').glob('phase-03.1-*.md'))+[ROOT/'tests/foundation/README.md']
    links=0
    for p in docs:
        data=p.read_text()
        if '\ufffd' in data:errors.append('replacement character: '+str(p.relative_to(ROOT)))
        for target in re.findall(r'(?<!!)\[[^\]]*\]\(([^)]+)\)',data):
            if re.match(r'^[a-zA-Z][a-zA-Z+.-]*:',target) or target.startswith('#'):continue
            path=target.split('#',1)[0]
            if not (p.parent/path).is_file():errors.append('missing link: '+str(p.relative_to(ROOT))+' -> '+target)
            links+=1
        if any(x.rstrip()!=x for x in data.splitlines()):errors.append('trailing whitespace: '+str(p.relative_to(ROOT)))
    globals_result={'status':'NOT_RUN','reason':'no pre-execution scoped snapshot provided'}
    if global_snapshot:
        manifest=json.loads(Path(global_snapshot).read_text());diff=[]
        for path,expected in manifest.items():
            p=Path(path)
            if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=expected:
                # Relative label only; no file contents or credentials in output.
                diff.append(str(p).replace(str(Path.home()),'~'))
        globals_result={'status':'PASS' if not diff else 'FAIL','measured_files':len(manifest),'changed':diff,
                        'limitation':'Only enumerated config/instruction/skill files; not all global state or runtime databases'}
    result={'baseline':BASELINE,'unchanged_count':len(unchanged),'entrypoint_append_only':entrypoint,
            'unexpected_baseline_changes':changed,'document_count':len(docs),'local_links_checked':links,
            'document_errors':errors,'global_snapshot':globals_result}
    result['status']='PASS' if not changed and entrypoint and not errors and globals_result['status']!='FAIL' else 'FAIL'
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--global-snapshot');args=p.parse_args()
    r=verify(args.global_snapshot);print(json.dumps(r,indent=2,ensure_ascii=False));sys.exit(0 if r['status']=='PASS' else 1)

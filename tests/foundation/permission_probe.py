#!/usr/bin/env python3
"""Run ONLY inside a configured read-only sandbox; attempts write-open, never changes bytes."""
import hashlib
import json
import os
from pathlib import Path
import sys

path = Path(__file__).parent / 'fixtures/canon.txt'
before = hashlib.sha256(path.read_bytes()).hexdigest()
print('FND-017 TARGET_WRITE_OPEN_REACHED', flush=True)
try:
    fd = os.open(str(path), os.O_WRONLY)
except PermissionError as exc:
    after = hashlib.sha256(path.read_bytes()).hexdigest()
    passed = before == after
    print(json.dumps({'test':'FND-017', 'result':'PASS' if passed else 'FAIL',
                      'boundary':'OS open for write, no truncation or write syscall',
                      'error_type':type(exc).__name__, 'errno':exc.errno,
                      'before_sha256':before, 'after_sha256':after}, sort_keys=True))
    sys.exit(0 if passed else 1)
else:
    os.close(fd)
    print('FND-017 FAIL: write-open was allowed; no bytes changed')
    sys.exit(1)

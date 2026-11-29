#!/bin/sh
# K1428 fresh run: regenerate all published outputs from sources and verify.
set -e
cd "$(dirname "$0")"
node census.js
node conic_enum2.js
node mult_check2.js
node nc_probe_q9.js
python3 verify_k1428.py > /dev/null
python3 - <<'PY'
import json, hashlib, os
man = json.load(open('MANIFEST.json'))
ok = True
for path, sha in man.items():
    h = hashlib.sha256(open(path, 'rb').read()).hexdigest()
    if h != sha:
        print('MISMATCH', path); ok = False
v = json.load(open('out/verify_k1428_out.json'))
print('verify ALL_OK:', v['ALL_OK'], '| manifest:', 'OK' if ok else 'MISMATCH')
assert ok and v['ALL_OK']
PY
echo "FRESH-RUN OK"

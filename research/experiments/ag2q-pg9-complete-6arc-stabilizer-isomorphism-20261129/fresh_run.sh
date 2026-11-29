#!/bin/sh
# K1431 fresh run: regenerate all outputs and verify byte-identical determinism.
set -e
rm -rf out
mkdir -p out
python3 stab_identify.py
python3 verify_stab_independent.py
cp out/stab_identify.json /tmp/k1431_a.json
cp out/verify_independent.json /tmp/k1431_b.json
python3 stab_identify.py > /dev/null
python3 verify_stab_independent.py > /dev/null
cmp out/stab_identify.json /tmp/k1431_a.json
cmp out/verify_independent.json /tmp/k1431_b.json
python3 - <<'PY'
import json
for f in ("out/stab_identify.json", "out/verify_independent.json"):
    d = json.load(open(f))
    assert d["all_pass"] and d["failed"] == 0, f
    print(f, "ALL_PASS", d["total"], "checks")
print("FRESH-RUN OK")
PY

#!/bin/sh
set -e
rm -rf out
mkdir -p out
python3 nc6_closed_form.py
python3 verify_nc6_independent.py
cp out/nc6_closed_form.json /tmp/k1432_a.json
cp out/verify_nc6_independent.json /tmp/k1432_b.json
python3 nc6_closed_form.py > /dev/null
python3 verify_nc6_independent.py > /dev/null
cmp out/nc6_closed_form.json /tmp/k1432_a.json
cmp out/verify_nc6_independent.json /tmp/k1432_b.json
python3 - <<'PY'
import json
for f in ("out/nc6_closed_form.json", "out/verify_nc6_independent.json"):
    d = json.load(open(f))
    assert d["all_pass"] and d["failed"] == 0, f
    print(f, "ALL_PASS", d["total"], "checks")
print("FRESH-RUN OK")
PY

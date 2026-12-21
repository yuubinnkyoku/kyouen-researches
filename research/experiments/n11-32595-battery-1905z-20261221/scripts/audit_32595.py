#!/usr/bin/env python3
"""audit_32595.py -- raw-side invariant audit for the 32595 battery.

For every done-<kid>.txt marker in output/raw:
- >= 4 gate rows at the resolving cap (pp1..pp4 at 15M, or b1..b4 at 30M),
  all node-identical (fresh-cold node-exact), result uniform;
- >= 2 third rows (A and B) at the resolving cap, pair-identical on all
  fields except tag (field 3) and wallS (field 12);
- legal-<kid>.txt derived == keys expected;
- gate result == third result (verdict consistency);
- WIN rows only allowed when a stop-first-win marker exists.
Exit code 1 on any FAIL; prints per-key PASS/FAIL lines.
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "output", "raw")

keys = {}
with open(os.path.join(ROOT, "input", "keys-32595.txt")) as f:
    for line in f:
        p = line.split()
        if len(p) == 3:
            keys[p[0]] = (p[1], p[2])

stopwin = os.path.exists(os.path.join(RAW, "stop-first-win.txt"))
done = sorted(glob.glob(os.path.join(RAW, "done-*.txt")))
fails = 0
for d in done:
    kid = re.match(r"done-(\d+)\.txt", os.path.basename(d)).group(1)
    dm = open(d).read()
    cap = re.search(r"capres=(\d+)", dm).group(1)
    prefix = "b" if cap == "30000000" else "pp"
    gate_rows = []
    with open(os.path.join(RAW, f"gate-{kid}.txt")) as f:
        for line in f:
            p = line.rstrip("\n").split(",")
            if len(p) > 10 and p[3] == "replay" and p[2].startswith(prefix) and p[1] == cap:
                gate_rows.append(p)
    tags = sorted({r[2] for r in gate_rows})
    nodes = {r[10] for r in gate_rows}
    results = {r[9] for r in gate_rows}
    third_rows = {}
    with open(os.path.join(RAW, f"third-{kid}.txt")) as f:
        for line in f:
            p = line.rstrip("\n").split(",")
            if len(p) > 14 and p[3] == "third" and p[1] == cap and p[2] in ("A", "B"):
                third_rows[p[2]] = p
    ok = True
    why = []
    if len(gate_rows) < 4: ok, why = False, why + [f"gate rows {len(gate_rows)} < 4"]
    if len(nodes) != 1: ok, why = False, why + [f"gate nodes not uniform: {nodes}"]
    if len(results) != 1: ok, why = False, why + [f"gate results not uniform: {results}"]
    if "A" not in third_rows or "B" not in third_rows: ok, why = False, why + ["third A/B missing"]
    else:
        a, b = third_rows["A"], third_rows["B"]
        if a[:2] + a[3:11] + a[12:] != b[:2] + b[3:11] + b[12:]:
            ok, why = False, why + ["third pair mismatch (non-wallS)"]
    legal = open(os.path.join(RAW, f"legal-{kid}.txt")).readline().split(",")[4]
    exp = keys[kid][1]
    if legal != exp: ok, why = False, why + [f"legal {legal} != expected {exp}"]
    gres = list(results)[0] if results else "?"
    tres = third_rows["A"][8] if "A" in third_rows else "?"
    if gres != tres: ok, why = False, why + [f"gate {gres} != third {tres}"]
    if gres == "1" and not stopwin: ok, why = False, why + ["WIN without stop marker"]
    status = "PASS" if ok else "FAIL"
    if not ok: fails += 1
    print(f"{status} {kid} cap={cap} gates={len(gate_rows)} tags={','.join(tags)} res={gres} nodes={list(nodes)[:1]} thirdres={tres} {' '.join(why)}")
print(f"audited {len(done)} done keys, {fails} FAIL")
sys.exit(1 if fails else 0)

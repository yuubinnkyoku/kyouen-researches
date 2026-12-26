#!/usr/bin/env python3
"""Independent witness validator + positive/negative controls for round24.

- Scans results/*.json; if any solution_free_lines is present, verifies it
  independently from tracked geometry: 100 distinct local free lines, every
  one of the 400 points load exactly 2, disjoint from Y0 (trivial: local free
  ids are by construction not in Y0), and reports the original-line mask hex.
- Controls: Y0 itself and every tracked known 10080 mask are valid 2-covers
  on original lines (loads all 2); none of them lies in free300.  Also checks
  a deliberately corrupted mask is rejected.
"""
import sys, json, hashlib
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from geom import Geom, NP, NL, NFREE, NY0

g = Geom()

def check_local(sel, label):
    sel = list(sel)
    if len(sel) != 100 or len(set(sel)) != 100:
        return False, f"{label}: need 100 distinct, got {len(sel)}/{len(set(sel))}"
    if any(not (0 <= l < NFREE) for l in sel):
        return False, f"{label}: line id outside free300"
    loads = [0] * NP
    for l in sel:
        for p in g.lines[l]:
            loads[p] += 1
    E = sum((x - 2) ** 2 for x in loads)
    if E != 0:
        return False, f"{label}: E={E}, load histogram={ {k: loads.count(k) for k in sorted(set(loads))} }"
    return True, f"{label}: VALID E=0, 100 free lines, all 400 loads exactly 2; orig mask_hex={g.mask_hex(sel)}"

found = []
for p in sorted((HERE / "results").glob("*.json")):
    d = json.loads(p.read_text())
    if d.get("found"):
        ok, msg = check_local(d["solution_free_lines"], p.stem)
        print(msg)
        found.append((p.stem, ok, msg))
    elif d.get("solution_free_lines") is not None:
        print("INCONSISTENT", p.stem); sys.exit(1)

print(f"solver result files scanned: {len(list((HERE / 'results').glob('*.json')))}; found flags with witness: {len(found)}")
if found:
    assert all(ok for _, ok, _ in found), "invalid witness"
    print("HUGE: VALID E0 WITNESS FOUND")
else:
    print("No E0 witness in round24 results (bounded search only; no proof).")

# Positive controls.
loadsY = [0] * NP
for li in g.y0:
    for p in g.orig_lines[li]:
        loadsY[p] += 1
assert len(g.y0) == 100 and all(x == 2 for x in loadsY)
print("control Y0: valid original-line 2-cover, loads all 2, |Y0|=100 (not a free-only solution)")
known = json.loads((ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json").read_text())["mask_hex"]
nok = 0; free_hits = 0
for h in known:
    v = int(h, 16)
    chosen = [i for i in range(NL) if (v >> i) & 1]
    if len(chosen) != 100: continue
    ld = [0] * NP
    for li in chosen:
        for p in g.orig_lines[li]: ld[p] += 1
    if all(x == 2 for x in ld):
        nok += 1
        if not (set(chosen) & set(g.y0)): free_hits += 1
print(f"control known10080: {nok} valid 2-covers; {free_hits} disjoint from Y0")
assert nok == 10080 and free_hits == 0
# Negative controls: one free line alone has insufficient coverage; duplicate line invalid.
ok1, msg1 = check_local([0] * 100, "negative duplicate"); assert not ok1
ok2, msg2 = check_local(list(range(100)), "negative arbitrary first100 (may or may not be cover)"); print(msg2)
print("controls done")

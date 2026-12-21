#!/usr/bin/env python3
"""Union coverage census for the n11 probe-worklist measurement campaign.

Sources (read-only, no verdicts consumed):
  1. lane dirs:      _n11-*-lane/output/rNNN.done        -> (res, nodes, cap)
  2. 100M batteries: 188th/189th/211th output/rNNN.done  -> (res, nodes, cap)
  3. 100M kits:      170th results.md, 180th published results.md (regex rows)
  4. ledger:         _n11-verdict-ledger2-work/kit/measured-rows.csv
                    (coverage-only source for rows whose raw .done lives in
                     pre-lane caches, e.g. r544end.cache; verdict column of
                     the ledger is NOT consumed or re-published here)

Output: aggregates + gap analysis over the contiguous campaign window.
The probe worklist itself is the pinned copy in the 22637 lane input.
"""
import csv, glob, os, re, sys
from collections import defaultdict

ROOT = '/home/user/knowledge/kyouen-research'
sys.stdout.reconfigure(line_buffering=True)

keys = {}
with open(f'{ROOT}/_n11-210th-class22637-lane/input/probe-worklist.csv') as f:
    rd = csv.reader(f); next(rd)
    for row in rd:
        n = int(row[0]); keys[n] = (row[2] + ':' + row[3], int(row[4]), row[5])
total_rows = len(keys)
print(f"worklist rows: {total_rows}")

measured = {}   # row -> list of (res, nodes, cap, source) ; res None = coverage-only

def add(row, res, nodes, cap, src):
    if row not in keys:
        print(f"WARN: row {row} not in worklist ({src})")
        return
    measured.setdefault(row, []).append((res, nodes, str(cap), src))

# 1) lane dirs
pat = re.compile(r'^r(\d+)\.done$')
lanes = sorted(glob.glob(f'{ROOT}/_n11-*-lane'))
for lane in lanes:
    for p in glob.glob(os.path.join(lane, 'output', 'r*.done')):
        b = os.path.basename(p)
        if 'third' in b: continue
        m = pat.match(b)
        if not m: continue
        parts = open(p).read().split()
        add(int(m.group(1)), int(parts[0]), int(parts[1]), parts[2],
            os.path.basename(lane))

# 2) 100M batteries
for lane in ['_n11-211th-r1690-indef100m-battery', '_n11-188th-r1254-indef100m-battery',
             '_n11-189th-r818r847-indef100m-battery']:
    for p in glob.glob(f'{ROOT}/{lane}/output/r*.done'):
        b = os.path.basename(p)
        if 'third' in b: continue
        m = pat.match(b)
        if not m: continue
        parts = open(p).read().split()
        add(int(m.group(1)), int(parts[0]), int(parts[1]), parts[2], lane)

# 3) 100M kits (published results.md formats)
# 170th kit: gate bullet lines like:  - r735: `95,0,100000000,1,32945919`
#   (fields: legal, indef, cap, verdict, nodes; verdict 1=WIN 2=LOSS)
with open(f'{ROOT}/_n11-170th-indef100m-kit/output/results.md') as f:
    for line in f:
        m = re.match(r'^-\s*r(\d+):\s*`(\d+),(\d+),(\d+),([12]),(\d+)`', line.strip())
        if m:
            add(int(m.group(1)), int(m.group(5)), int(m.group(6)), m.group(4),
                '_n11-170th-indef100m-kit')
try:
    with open(f'{ROOT}/_n11-180th-indef100m5690-shv/published/output/results.md') as f:
        for line in f:
            m = re.match(r'^\|\s*r(\d+)\s*\|\s*(\d+),0,100000000,([12]),(\d+)\s*\|', line.strip())
            if m:
                add(int(m.group(1)), int(m.group(3)), int(m.group(4)), '100000000',
                    '_n11-180th-indef100m5690-shv')
except FileNotFoundError:
    print("WARN: 180th published results.md not found (mount state?)")

# 4) ledger (coverage-only; no res/nodes)
with open(f'{ROOT}/_n11-verdict-ledger2-work/kit/measured-rows.csv') as f:
    rd = csv.DictReader(f)
    for row in rd:
        add(int(row['probe_order']), None, None, 'ledger', 'ledger:' + row['sources'])

# supersession: highest cap with a real result wins; ledger is coverage-only
final = {}
for row, recs in measured.items():
    real = [r for r in recs if r[0] is not None]
    best = max(real, key=lambda r: int(r[2])) if real else None
    final[row] = best  # None => ledger-only coverage

n = len(final)
withres = sum(1 for v in final.values() if v)
win = sum(1 for v in final.values() if v and v[0] == 1)
loss = sum(1 for v in final.values() if v and v[0] == 2)
indef = sorted(r for r, v in final.items() if v and v[0] == 0)
print(f"measured rows total (union): {n}  with gate result: {withres}  "
      f"WIN={win} LOSS={loss} INDET={len(indef)}")
print("INDET rows (unresolved at best cap):", indef)

# true-conflict detection (same cap, different result/nodes; or verdict disagreement)
conflicts = []
for row, recs in measured.items():
    real = [r for r in recs if r[0] is not None]
    for i in range(len(real)):
        for j in range(i + 1, len(real)):
            a, b = real[i], real[j]
            if a[0] != 0 and b[0] != 0 and a[0] != b[0]:
                conflicts.append((row, 'VERDICT', a, b))
            elif int(a[2]) == int(b[2]) and (a[0], a[1]) != (b[0], b[1]):
                conflicts.append((row, 'SAME-CAP', a, b))
print(f"true conflicts: {len(conflicts)}")
for c in conflicts[:12]: print("  CONFLICT", c)

# dup-key node-exact consistency (gate results only)
groups = defaultdict(list)
for row, (k, legal, cls) in keys.items():
    groups[k].append(row)
checked = passed = fail = 0
fails = []
for k, rows in groups.items():
    mm = [r for r in rows if final.get(r) and final[r][0] is not None]
    if len(mm) >= 2:
        checked += 1
        vals = {(final[r][0], final[r][1]) for r in mm}
        if len(vals) == 1: passed += 1
        else:
            fail += 1; fails.append((k, [(r, final[r][:3]) for r in mm]))
print(f"dup groups >=2 measured: {checked}  PASS(node-exact): {passed}  FAIL: {fail}")
for f_ in fails[:10]: print("  FAIL", f_)

uniq = {keys[r][0] for r in final}
print(f"unique keys with >=1 measurement: {len(uniq)} of "
      f"{len({k for k,_,_ in keys.values()})} "
      f"({100*len(uniq)/len({k for k,_,_ in keys.values()}):.2f}%)")

# contiguous prefix + gaps inside the campaign window 1..MAXWIN
MAXWIN = 2165
win_rows = sorted(r for r in final if r <= MAXWIN)
prefix = 0
for r in win_rows:
    if r == prefix + 1: prefix = r
    else: break
print(f"contiguous measured prefix: rows 1..{prefix}")
gaps = []
prev = 0
for r in win_rows:
    if r > prev + 1: gaps.append((prev + 1, r - 1))
    prev = r
if prev < MAXWIN: gaps.append((prev + 1, MAXWIN))
print(f"gaps in 1..{MAXWIN} ({len(gaps)}):")
for g in gaps: print(f"  rows {g[0]}..{g[1]}  ({g[1]-g[0]+1} rows)")

# ledger-only rows (measured but no lane .done anywhere)
ledger_only = sorted(r for r, v in final.items() if v is None)
print(f"ledger-only coverage rows (no raw .done in scanned dirs): {len(ledger_only)}")
print("  sample:", ledger_only[:20])

# ---- extension: dump measured rows + per-class secured-coverage stats ----
with open('measured-rows-union.csv', 'w') as f:
    f.write("row,key,legal,serving_class,res,nodes,cap,source\n")
    for row in sorted(final):
        k, legal, cls = keys[row]
        v = final[row]
        if v:
            f.write(f"{row},{k},{legal},{cls},{v[0]},{v[1]},{v[2]},{v[3]}\n")
        else:
            f.write(f"{row},{k},{legal},{cls},,,," + "ledger\n")
print("dumped measured-rows-union.csv")

from collections import Counter
cls_rows = defaultdict(list)
for row, (k, legal, cls) in keys.items():
    cls_rows[cls].append(row)
full = partial = untouched = 0
full_list = []
for cls, rows in cls_rows.items():
    m = sum(1 for r in rows if r in final)
    if m == len(rows): full += 1; full_list.append(cls)
    elif m > 0: partial += 1
    else: untouched += 1
print(f"classes total: {len(cls_rows)}  fully-measured: {full}  "
      f"partial: {partial}  untouched: {untouched}")
print("fully-measured classes:", sorted(full_list, key=lambda x: int(x))[:80])
# rows-of-worklist covered by fully measured classes:
cov = sum(len(cls_rows[c]) for c in full_list)
print(f"worklist rows inside fully-measured classes: {cov}")

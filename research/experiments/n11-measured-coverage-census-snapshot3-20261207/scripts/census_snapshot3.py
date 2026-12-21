import csv, glob, os, re
from collections import defaultdict
ROOT = '/home/user/knowledge/kyouen-research'
keys = {}
with open(f'{ROOT}/_n11-210th-class22637-lane/input/probe-worklist.csv') as f:
    rd = csv.reader(f); next(rd)
    for row in rd:
        n = int(row[0]); keys[n] = (row[2] + ':' + row[3], int(row[4]), row[5])
measured = {}   # row -> list of (res, nodes, cap, source)

def add(row, res, nodes, cap, src):
    measured.setdefault(row, []).append((res, nodes, cap, src))

# 1) lane .done markers
lanes = sorted(glob.glob(f'{ROOT}/_n11-*-lane')) + [f'{ROOT}/_n11-211th-r1690-indef100m-battery',
    f'{ROOT}/_n11-188th-r1254-indef100m-battery', f'{ROOT}/_n11-189th-r818r847-indef100m-battery']
pat = re.compile(r'^r(\d+)\.done$')
for lane in lanes:
    for p in glob.glob(os.path.join(lane, 'output', 'r*.done')):
        b = os.path.basename(p)
        if 'third' in b: continue
        m = pat.match(b)
        if not m: continue
        row = int(m.group(1))
        parts = open(p).read().split()
        add(row, int(parts[0]), int(parts[1]), parts[2], os.path.basename(lane))

# 2) 170th indef100m kit (rows 735/750/985): raw gate transcripts
#    output/gate/rNNN.100000000.pp{1-4}.out, replay line fields 4-8:
#    legal,is_or,budget,result,nodes  (require 4/4 node-exact)
gpat = re.compile(r'^r(\d+)\.100000000\.pp[1-4]\.out$')
gdir = f'{ROOT}/_n11-170th-indef100m-kit/output/gate'
byrow = defaultdict(list)
for p in glob.glob(os.path.join(gdir, 'r*.out')):
    m = gpat.match(os.path.basename(p))
    if not m: continue
    with open(p, errors="replace") as f:
        for line in f:
            if line.startswith("replay,"):
                parts = line.strip().split(",")
                byrow[int(m.group(1))].append(parts[3:8])
for row, passes in byrow.items():
    if len(passes) == 4 and len({tuple(x) for x in passes}) == 1:
        legal, isor, cap, res, nodes = passes[0]
        add(row, int(res), int(nodes), cap, '_n11-170th-indef100m-kit')

# 3) 180th indef100m5690 SHV published results (rows 1079/1112/1119):
#    "| rNNN | legal,0,100000000,result,nodes |"
with open(f'{ROOT}/_n11-180th-indef100m5690-shv/published/output/results.md') as f:
    for line in f:
        m = re.match(r'^\|\s*r(\d+)\s*\|\s*(\d+),0,100000000,([12]),(\d+)\s*\|', line.strip())
        if m:
            add(int(m.group(1)), int(m.group(3)), int(m.group(4)), '100000000', '_n11-180th-indef100m5690-shv')

# supersession + conflict detection
final = {}
conflicts = []
for row, recs in measured.items():
    best = max(recs, key=lambda r: int(r[2]))          # highest cap wins
    final[row] = best
    for r in recs:
        if r is best: continue
        # benign: lower-cap INDEF superseded by higher-cap resolution (budget escalation)
        if r[0] == 0 and int(r[2]) < int(best[2]):
            continue
        # benign: identical record duplicated in another lane dir
        if (r[0], r[1], r[2]) == (best[0], best[1], best[2]):
            continue
        # true conflict: same cap different (res,nodes), or two nonzero verdicts disagree
        if r[0] != 0 and best[0] != 0 and r[0] != best[0]:
            conflicts.append((row, 'VERDICT', r, best))
        elif int(r[2]) == int(best[2]):
            conflicts.append((row, 'SAME-CAP', r, best))
n = len(final)
win = sum(1 for v in final.values() if v[0] == 1)
loss = sum(1 for v in final.values() if v[0] == 2)
indef = sorted(r for r, v in final.items() if v[0] == 0)
print(f"measured rows total: {n}  WIN={win} LOSS={loss} INDET={len(indef)}")
print("INDET rows (still unresolved at their best cap):", indef)
print(f"true conflicts: {len(conflicts)}")
for c in conflicts[:10]: print("  CONFLICT", c)
groups = defaultdict(list)
for row, (k, legal, cls) in keys.items():
    groups[k].append(row)
checked = passed = fail = 0
fails = []
for k, rows in groups.items():
    mm = [r for r in rows if r in final]
    if len(mm) >= 2:
        checked += 1
        vals = {(final[r][0], final[r][1]) for r in mm}
        if len(vals) == 1: passed += 1
        else:
            fail += 1; fails.append((k, [(r, final[r][:3]) for r in mm]))
print(f"dup groups >=2 measured: {checked}  PASS(node-exact): {passed}  FAIL: {fail}")
for f_ in fails[:10]: print("  FAIL", f_)
uniq = {keys[r][0] for r in final}
print(f"unique keys with >=1 measurement: {len(uniq)} of 59962 ({100*len(uniq)/59962:.2f}%)")
# the ten census INDET@cap rows: confirm all resolved at 100M
ten = [735, 750, 818, 847, 985, 1079, 1112, 1119, 1254, 1690]
print("census INDET@cap rows now:", {r: (final[r][0], final[r][1], final[r][3]) for r in ten if r in final})

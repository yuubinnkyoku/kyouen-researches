#!/usr/bin/env python3
"""X5-style independent re-derivation, post-batch-33 point-in-time (0132z xcheck session).

Third-party cross-check of the batch-34 claims (original d9f110ea, reclaim
536b151b) from primary sources only:
  - pinned probe worklist (sha256 202992f5..., 63,759 lines, exact string keys)
  - whole-mount marker walk at the post-b33 point in time, taken from
    walk_index.txt (find over all _n11* dirs, excluding the three in-flight
    claim banks {b34, b35, 30M-side}, the b36 crosscap bank (0250z session,
    postdates the b34 claim) and this xcheck session's own staging dir), so
    the walk reproduces the open obligation set as it stood when the b34
    claim was published (2026-12-16T01:25:06Z, before the b35 claim
    01:47:20Z and the 30M claim 01:38:44Z)
  - partner gate/third raws re-read from lane dirs (no kit code, no table
    input) with the lane-certified third rule (a third pair counts only in
    a dir that also holds the partner's r<N>.third.done marker; a gate
    counts only in a dir with r<N>.done)

Checks:
  A. walk file counts: 3,277 r*.done marker files (3,274 standard r<N>.done
     + 3 r6687 variant files), 3,129 r<N>.third.done, 13 esc
  B. worklist rows == 63,758, dup groups == 3,597
  C. open groups == 26 / open far rows == 30 (post-b33)
  D. qualifying groups == 16 / far rows == 17 (15M: 9g/9r, 30M: 7g/8r),
     exclusions == 10 (8 cross-cap {740,1020,1033,1632,1749,1768,2037,2055},
     r634 gate-only, r2026 indef-third)
  E. top-6 cheapest 15M rows == b34 claim selection (rows, partner gate node
     counts, keys, legal), all six far classes UNSTAGED (no class lane dir)
  F. every 30M qualifying row more expensive than every 15M row
  G. the 17 qualifying far rows partition exactly into the three published
     claims: b34 6 rows + b35 3 rows (r11371/r37658/r17382) + 30M 8 rows
     (r41097/r57155/r48689/r57244/r31481/r37333/r44392/r59388), pairwise
     disjoint, union == qualifying set

Verdicts are NOT consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. Standard 11x11 empty board remains UNKNOWN.
"""
import os, re, sys, hashlib
from collections import defaultdict

X = os.path.dirname(os.path.abspath(__file__))
K = '/home/user/knowledge/kyouen-research'
WLF = f'{K}/_n11-154th-class23482-lane/input/probe-worklist.csv'
INDEX = f'{X}/walk_index.txt'
B34_ROWS = ['44301', '15854', '48688', '61005', '9147', '11142']
B35_ROWS = ['11371', '37658', '17382']
M30_ROWS = ['41097', '57155', '48689', '57244', '31481', '37333', '44392', '59388']
B34_NODES = [11138285, 11337927, 11526355, 11566423, 11579026, 11598999]
CROSS_CAP = {'740', '1020', '1033', '1632', '1749', '1768', '2037', '2055'}

checks = 0
bads = []
def chk(name, exp, got):
    global checks
    checks += 1
    if exp != got:
        bads.append(f'BAD {name} exp={exp!r} got={got!r}')
    else:
        print(f'OK {name}')

# --- worklist ---
with open(WLF) as f:
    lines = f.read().splitlines()
rows = {}
for ln in lines[1:]:
    p = ln.split(',')
    rows[p[0]] = {'s5': p[1], 'lo': p[2], 'hi': p[3], 'legal': p[4], 'cls': p[5]}
chk('B-worklist-rows', 63758, len(rows))
chk('B-worklist-sha256', '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa',
    hashlib.sha256(open(WLF, 'rb').read()).hexdigest())

groups = defaultdict(list)
for rid, r in rows.items():
    groups[(r['lo'], r['hi'])].append(rid)
dup = {k: v for k, v in groups.items() if len(v) >= 2}
chk('B-dup-groups', 3597, len(dup))

# --- walk index (post-b33 point-in-time) ---
pat_std = re.compile(r'^r(\d+)\.done$')
pat_third = re.compile(r'^r(\d+)\.third\.done$')
pat_esc = re.compile(r'^r(\d+)\.esc\.done$')
pat_pp1 = re.compile(r'^r(\d+)\.(\d+)\.pp1\.out$')
pat_thirda = re.compile(r'^r(\d+)\.third\.A\.(\d+)$')
pat_thirdb = re.compile(r'^r(\d+)\.third\.B\.(\d+)$')

std_done = set(); third_done = set(); esc_done = set()
done_files = 0; third_files = 0; esc_files = 0; variant_files = []
dir_done = defaultdict(set)      # dir -> ids with r<N>.done
dir_gate = defaultdict(set)      # (dir, id) -> caps
dir_thirdA = defaultdict(set); dir_thirdB = defaultdict(set)
third_done_dirs = {}              # (dir, id) -> path
pp1_paths = {}                    # (id, cap) -> path

with open(INDEX) as f:
    for raw in f:
        path = raw.rstrip('\n')
        if not path:
            continue
        dp, fn = os.path.split(path)
        m = pat_std.match(fn)
        if m:
            std_done.add(m.group(1)); done_files += 1
            dir_done[dp].add(m.group(1)); continue
        m = pat_third.match(fn)
        if m:
            third_done.add(m.group(1)); third_files += 1
            third_done_dirs[(dp, m.group(1))] = path; continue
        m = pat_esc.match(fn)
        if m:
            esc_done.add(m.group(1)); esc_files += 1; continue
        if fn.endswith('.done') and fn.startswith('r'):
            variant_files.append(path); continue
        m = pat_pp1.match(fn)
        if m:
            dir_gate[(dp, m.group(1))].add(int(m.group(2)))
            pp1_paths.setdefault((m.group(1), int(m.group(2))), path)
            continue
        m = pat_thirda.match(fn)
        if m:
            dir_thirdA[(dp, m.group(1))].add(int(m.group(2))); continue
        m = pat_thirdb.match(fn)
        if m:
            dir_thirdB[(dp, m.group(1))].add(int(m.group(2))); continue

chk('A-std-done-files', 3274, done_files)
chk('A-variant-files', 3, len(variant_files))
chk('A-done-files-total', 3277, done_files + len(variant_files))
chk('A-third-files', 3129, third_files)
chk('A-esc-files', 13, esc_files)

# --- open groups / far rows (post-b33, FORWARD side) ---
# forward-side criterion: the far row's probe_order is strictly greater than
# the done partner's (the obligation points forward: a later, not-yet-staged
# row pinned by an earlier completed row). Backward groups (far row earlier
# than the partner) are out of scope for the forward-side series.
open_groups = []
far_rows = []
for key, members in dup.items():
    done_m = [m for m in members if m in std_done]
    if not done_m:
        continue
    open_m = [m for m in members if m not in std_done and int(m) > min(int(d) for d in done_m)]
    if open_m:
        open_groups.append((key, done_m, open_m))
        far_rows.extend(open_m)
chk('C-open-groups', 26, len(open_groups))
chk('C-far-rows', 30, len(far_rows))

# --- partner certified caps ---
gate_caps = defaultdict(set)
for (dp, rid), caps in dir_gate.items():
    if rid in dir_done[dp]:
        gate_caps[rid].update(caps)
# third certification is carried by the r<N>.third.done marker content:
#   "<result> <nodes> <cap> pair-identical"  -> certified pair at <cap>
#   "0 <nodes> <cap> indef"                  -> INDEF third at <cap>
# for pair-identical cases the A/B raws at <cap> must exist in the same dir.
third_caps = defaultdict(set)
third_status = {}
for (dp, rid), path in third_done_dirs.items():
    with open(path) as g:
        content = g.read().split()
    if len(content) < 4:
        continue
    res, nodes_s, cap_s, status = content[0], content[1], content[2], content[3]
    cap = int(cap_s)
    if status == 'indef':
        third_status[rid] = (cap, 'indef', ' '.join(content))
        third_caps[rid].add(cap)  # an indef third still fixes the third cap
        continue
    a = dir_thirdA.get((dp, rid), set())
    b = dir_thirdB.get((dp, rid), set())
    if cap in a and cap in b:
        third_caps[rid].add(cap)
        third_status[rid] = (cap, status, ' '.join(content))

# --- classify: same-cap qualifying vs exclusions ---
qual_15 = []; qual_30 = []
excl = []
for key, done_m, open_m in open_groups:
    partner = done_m[0]
    g = gate_caps.get(partner, set())
    t = third_caps.get(partner, set())
    if not t:
        excl.append((partner, 'gate-only', open_m)); continue
    common = g & t
    if not common:
        excl.append((partner, 'cross-cap', open_m)); continue
    cap = max(common)
    stat = third_status.get(partner)
    if stat and ('indef' in stat[1].lower() or 'indef' in stat[2].lower()):
        excl.append((partner, 'indef-third', open_m)); continue
    tgt = qual_30 if cap == 30000000 else qual_15
    for om in open_m:
        tgt.append((om, partner, cap))

chk('D-exclusions', 10, len(excl))
excl_partners = sorted(p for p, _, _ in excl)
chk('D-exclusion-partners', sorted(list(CROSS_CAP) + ['634', '2026']), excl_partners)
excl_classes = sorted(c for _, c, _ in excl)
chk('D-exclusion-classes', sorted(['cross-cap'] * 8 + ['gate-only', 'indef-third']), excl_classes)
chk('D-qual-15-groups', 9, len(set(p for _, p, _ in qual_15)))
chk('D-qual-15-rows', 9, len(qual_15))
chk('D-qual-30-groups', 7, len(set(p for _, p, _ in qual_30)))
chk('D-qual-30-rows', 8, len(qual_30))

# --- partner gate node counts (cost) at the qualifying cap ---
def gate_nodes(partner, cap):
    path = pp1_paths.get((partner, cap))
    if path is None:
        return None
    with open(path) as f:
        for ln in f:
            if ln.startswith('replay,'):
                return int(ln.split(',')[7])
    return None

for lst in (qual_15, qual_30):
    for i, (om, partner, cap) in enumerate(lst):
        lst[i] = (om, partner, cap, gate_nodes(partner, cap))

# E: top-6 cheapest 15M rows == b34 claim selection
ranked = sorted(qual_15, key=lambda x: x[3])
top6 = [x[0] for x in ranked[:6]]
chk('E-top6-rows', B34_ROWS, top6)
chk('E-top6-nodes', B34_NODES, [x[3] for x in ranked[:6]])
EXP_KEYS = {'44301': '1152921505143717888:1082368', '15854': '1152921504607928320:67584',
            '48688': '1155454779397243136:16777216', '61005': '1152921509455462400:32768',
            '9147': '1153202979583557889:16777216', '11142': '1152921779484819456:4100'}
EXP_LEGAL = {'44301': '82', '15854': '82', '48688': '88',
             '61005': '85', '9147': '88', '11142': '90'}
for (om, partner, cap, nodes) in ranked[:6]:
    chk(f'E-key-{om}', EXP_KEYS[om], f"{rows[om]['lo']}:{rows[om]['hi']}")
    chk(f'E-legal-{om}', EXP_LEGAL[om], rows[om]['legal'])

# UNSTAGED: no class lane dir for the six far classes
lane_dirs = [d for d in os.listdir(K) if re.match(r'_n11-\d+th-class(\d+)-lane$', d)]
staged_classes = {re.match(r'_n11-\d+th-class(\d+)-lane$', d).group(1) for d in lane_dirs}
for om in B34_ROWS:
    cls = rows[om]['cls']
    chk(f'E-unstaged-{om}-cls{cls}', False, cls in staged_classes)

# F: every 30M row more expensive than every 15M row
max15 = max(x[3] for x in qual_15)
min30 = min(x[3] for x in qual_30)
chk('F-30m-costlier', True, min30 > max15)

# G: three claims partition the 17 qualifying rows
qall = sorted([x[0] for x in qual_15] + [x[0] for x in qual_30])
union = sorted(B34_ROWS + B35_ROWS + M30_ROWS)
chk('G-qual-rows-count', 17, len(qall))
chk('G-claims-partition-qualifying', union, qall)
chk('G-claims-pairwise-disjoint', 17, len(set(union)))
chk('G-b35-in-qual15', sorted(B35_ROWS), sorted(x[0] for x in qual_15 if x[0] in B35_ROWS))
chk('G-30m-in-qual30', sorted(M30_ROWS), sorted(x[0] for x in qual_30))

# ranked tables for the record
print()
print('post-b33 qualifying 15M rows ranked by partner gate nodes:')
for (om, partner, cap, nodes) in ranked:
    print(f'  {om} == {partner} cap={cap} partner_gate_nodes={nodes}')
print('post-b33 qualifying 30M rows ranked by partner gate nodes:')
for (om, partner, cap, nodes) in sorted(qual_30, key=lambda x: x[3]):
    print(f'  {om} == {partner} cap={cap} partner_gate_nodes={nodes}')
print('exclusions:')
for (p, c, om) in excl:
    print(f'  partner {p} cls={c} far={om}')

print()
if bads:
    print('\n'.join(bads))
    print(f'X5POSTB33_BAD checks={checks} BAD={len(bads)}')
    sys.exit(1)
print(f'X5POSTB33_OK checks={checks} BAD=0')

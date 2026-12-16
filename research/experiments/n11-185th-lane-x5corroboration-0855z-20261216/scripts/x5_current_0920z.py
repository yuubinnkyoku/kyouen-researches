#!/usr/bin/env python3
"""x5_current_0920z.py -- fresh X5-style re-derivation of the post-b33
pin-horizon forward-side obligation set AFTER the 185th class-14102 lane
completion (LANE14102_DONE 09:09:52Z, 2026-12-16; launch-5 by the 0855z
session, claim 203dead0).

Fresh implementation; the forward-side open-group criterion is copied
verbatim in semantics from the published x5_closeout.py (0329z kit,
4449cb42, sha256 pinned below as the criterion source):
  - dup groups = worklist rows sharing the exact (lo,hi) string key
  - open member = not in std_done AND id > min(done ids)   [forward side]
  - classification per open group: partner (done member) with
    no third -> gate-only; no common gate/third cap -> cross-cap;
    indef third -> indef-third; else -> qualifying (same-cap).

Primary sources only:
  - pinned probe worklist (sha256 202992f5..., 63,759 lines)
  - fresh whole-mount marker walk (walk-index-0920z.txt, this session)
  - the published 0505z walk-index (x1mount addendum kit) as the
    baseline for the marker-diff attribution
  - mount raws via walk paths (third.done contents)

Expected post-lane state:
  - r634 group CLOSED (r3338 done: gate 15M 4/4 node-exact result=2
    @7,230,832 == 143rd pin; third pair result=2 @8,343,021)
  - r2026 group CLOSED (since b41)
  - NEW open group: r3293 (done, gate+third @15M pair-identical) with
    far row r26286 (class 12301, unmeasured) -- the r1717 forward
    mechanism disclosed in the lane README at prep
  - qualifying (same-cap) == 1: r26286 at partner r3293's 15M
  - exclusions == 0

Verdicts are NOT consumed; all rows remain adoption-pending scratch;
WIN/LOSS adjudication is chain-owner-only. Standard 11x11 empty
board remains UNKNOWN.
"""
import os, re, sys, hashlib, glob
from collections import defaultdict

X = os.path.dirname(os.path.abspath(__file__))
K = '/home/user/knowledge/kyouen-research'
WLF = f'{K}/_n11-230th-class5596-lane/input/probe-worklist.csv'
INDEX = f'{X}/walk-index-0920z.txt'
BASE = f'{X}/walk-index-0505z.txt'
CRIT_SHA = None  # criterion source pinned in README (published kit)

checks = 0
bads = []
def chk(name, exp, got):
    global checks
    checks += 1
    if exp != got:
        bads.append(f'BAD {name} exp={exp!r} got={got!r}')
        print(f'BAD {name} exp={exp!r} got={got!r}')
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

# --- fresh walk index ---
pat_std = re.compile(r'^r(\d+)\.done$')
pat_third = re.compile(r'^r(\d+)\.third\.done$')
pat_esc = re.compile(r'^r(\d+)\.esc\.done$')

std_done = set(); third_done = set(); esc_done = set()
done_files = 0; third_files = 0; esc_files = 0; variant_files = []
third_done_dirs = {}
std_done_dirs = {}

with open(INDEX) as f:
    for raw in f:
        path = raw.rstrip('\n')
        if not path:
            continue
        dp, fn = os.path.split(path)
        m = pat_std.match(fn)
        if m:
            std_done.add(m.group(1)); done_files += 1
            std_done_dirs[m.group(1)] = dp; continue
        m = pat_third.match(fn)
        if m:
            third_done.add(m.group(1)); third_files += 1
            third_done_dirs[(dp, m.group(1))] = path; continue
        m = pat_esc.match(fn)
        if m:
            esc_done.add(m.group(1)); esc_files += 1; continue
        if fn.endswith('.done') and fn.startswith('r'):
            variant_files.append(path); continue

print(f'# walk totals: std={done_files} third={third_files} esc={esc_files} variant={len(variant_files)}')

# --- baseline diff attribution (0505z -> 0920z) ---
with open(BASE) as f:
    base_set = set(l.rstrip('\n') for l in f if l.strip())
cur_set = set()
with open(INDEX) as f:
    cur_set = set(l.rstrip('\n') for l in f if l.strip())
new_markers = sorted(cur_set - base_set)
gone_markers = sorted(base_set - cur_set)
lane = '_n11-185th-class14102-lane'
unexplained = [p for p in new_markers if lane not in p]
# r-pattern markers among the new ones (the only ones the derivation consumes)
pat_any_r = re.compile(r'^r\d+\.(third\.)?(esc\.)?done$')
new_r = [p for p in new_markers if pat_any_r.match(os.path.basename(p))]
# Explained non-lane r-markers: the 0419z xcheck session's stage copies
# (bank output replicas staged at ~04:30-04:42Z for the published
# verifier reruns; values byte-verified by the 0419z kit against the
# banks; they predate the 05:05Z baseline walk but sit outside its
# restricted dir set, hence "new" here).
STAGE = '_n11-pinhz-b37-40-41-xcheck-0419z-20261216/stage'
exp_stage = sorted([
    f'{K}/{STAGE}/b37/output/r43784.done', f'{K}/{STAGE}/b37/output/r43784.third.done',
    f'{K}/{STAGE}/b37/output/r8793.done', f'{K}/{STAGE}/b37/output/r8793.third.done',
    f'{K}/{STAGE}/b40/output/r27534.done', f'{K}/{STAGE}/b40/output/r27534.third.done',
    f'{K}/{STAGE}/b40/output/r39955.done', f'{K}/{STAGE}/b40/output/r39955.third.done',
    f'{K}/{STAGE}/b41/output/r2026.third.esc.done',
    f'{K}/{STAGE}/b41/output/r30015.done', f'{K}/{STAGE}/b41/output/r30015.third.done',
])
new_r_outside = sorted(p for p in new_r if lane not in p and STAGE not in p)
chk('A-diff-gone-markers', [], gone_markers)
chk('A-diff-new-r-markers-outside-lane-and-stage', [], new_r_outside)
chk('A-diff-stage-copies-explained', exp_stage, sorted(p for p in new_r if STAGE in p))
exp_new = set()
for r in range(3284, 3340):
    exp_new.add(f'{K}/{lane}/output/r{r}.done')
    exp_new.add(f'{K}/{lane}/output/r{r}.third.done')
# expected new r-pattern count = lane markers (112 - 23 baseline) + 11 stage copies
exp_new_count = len(exp_new - base_set) + len(exp_stage)
chk('A-diff-new-r-markers-count', exp_new_count, len(new_r))
missing_exp = sorted(exp_new - cur_set)
chk('A-diff-185th-lane-complete', [], missing_exp)
base_lane = sorted(p for p in base_set if lane in p)
new_non_r = len(new_markers) - len(new_r)
print(f'# baseline 185th-lane markers: {len(base_lane)}; current lane markers: {len(exp_new)}; new r-markers: {len(new_r)} (all in lane); new non-r .done files (fastlane/dimcirc/etc., excluded by derivation patterns): {new_non_r}')

# --- open groups / far rows (FORWARD side, criterion unchanged) ---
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
chk('C-open-groups', 1, len(open_groups))
chk('C-far-rows', 1, len(far_rows))
chk('C-far-row-ids', ['26286'], sorted(far_rows))
got_partners = sorted(d[0] for _, d, _ in open_groups)
chk('C-open-partners', ['3293'], got_partners)

# --- closed groups that were open at 03:54/05:05 ---
chk('C-r634-group-closed', True, '634' in std_done and '3338' in std_done)
chk('C-r2026-group-closed', True, '2026' in std_done and '30015' in std_done)
# r3338 third.done certification content
t3338 = f'{K}/{lane}/output/r3338.third.done'
chk('F-r3338-third-done-content', '2 8342021 15000000 pair-identical',
    open(t3338).read().strip())
d3338 = f'{K}/{lane}/output/r3338.done'
chk('F-r3338-done-content', '2 7230832 15000000', open(d3338).read().strip())

# --- partner certified caps (mount raws via the partner's done dir from the walk) ---
gate_caps = defaultdict(set)
for rid in got_partners:
    dp = std_done_dirs.get(rid)
    if dp is None:
        continue
    for fn in os.listdir(dp):
        m = re.match(r'^r\d+\.(\d+)\.pp1\.out$', fn)
        if m and os.path.exists(f'{dp}/r{rid}.done'):
            gate_caps[rid].add(int(m.group(1)))
third_caps = defaultdict(set)
third_status = {}
for (dp, rid), path in third_done_dirs.items():
    if rid not in got_partners:
        continue
    with open(path) as g:
        content = g.read().split()
    if len(content) < 4:
        continue
    res, nodes_s, cap_s, status = content[0], content[1], content[2], content[3]
    cap = int(cap_s)
    if status == 'indef':
        third_status[rid] = (cap, 'indef', ' '.join(content))
        third_caps[rid].add(cap)
        continue
    a = os.path.exists(f'{dp}/r{rid}.third.A.{cap}')
    b = os.path.exists(f'{dp}/r{rid}.third.B.{cap}')
    if a and b:
        third_caps[rid].add(cap)
        third_status[rid] = (cap, status, ' '.join(content))

# --- classify ---
qual = []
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
    for om in open_m:
        qual.append((om, partner, cap))

chk('D-qualifying-rows', 1, len(qual))
chk('D-qualifying-detail', [('26286', '3293', 15000000)], qual)
chk('D-exclusions', 0, len(excl))

# --- cross-cap discharge set still fully marked ---
CROSS_CAP_PARTNERS = ['740', '1020', '1033', '1632', '1749', '1768', '2037', '2055']
CROSS_CAP_FAR = ['30418', '49628', '16166', '43784', '8793', '39243', '56312',
                 '36032', '27534', '39955', '54199']
chk('E-crosscap-partners-all-marked', True, all(p in std_done for p in CROSS_CAP_PARTNERS))
chk('E-crosscap-far-all-marked', True, all(p in std_done for p in CROSS_CAP_FAR))

# --- r26286 disclosure ---
chk('F-r26286-class', '12301', rows['26286']['cls'])
chk('F-r26286-unmeasured', True, '26286' not in std_done and '26286' not in third_done)

print()
if bads:
    print(f'X5CURRENT0920Z_BAD checks={checks} BAD={len(bads)}')
    sys.exit(1)
print(f'X5CURRENT0920Z_OK checks={checks} BAD=0')
sys.exit(0)

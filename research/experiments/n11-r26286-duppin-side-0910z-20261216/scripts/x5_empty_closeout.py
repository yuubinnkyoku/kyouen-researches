#!/usr/bin/env python3
"""X5-style closeout re-derivation of the post-b33 pin-horizon
forward-side obligation set AFTER the 185th class-14102 lane harvest
(0910z long-lane session, 2026-12-16).

Primary sources only:
  - pinned probe worklist (sha256 202992f5..., 63,758 data lines)
  - fresh whole-mount marker walk at 2026-12-16T09:16Z
    (walk-index-0930z.txt: find over the whole knowledge mount for
    r*.done), diffed against the published 0419z walk-index:
    +101 lane markers (r3290..r3339 .done, r3289..r3339 .third.done),
    +11 0419z-xcheck stage copies (bank replicas, benign), 0 removed.
  - partner gate/third raws re-read from the mount via the walk
    paths (no kit code, no table input) with the lane-certified
    third rule.

Expected state after the 185th lane completed (LANE14102_DONE
09:09:52Z, 56/56 rows measured, assemble BAD=0, r3338 pin check
PASS=7 BAD=0):
  - the two pre-harvest structural leftovers are CLOSED:
    r634 group (far r3338, gate-only) discharged by the fresh r3338
    gate 15M result=2 @7,230,832 (node-exact vs the 143rd pin) plus
    the FIRST third pair of that key (result=2 @8,342,021,
    pair-identical, two-impl agree); r2026 group (far r30015,
    indef-third) closed earlier by b41.
  - NEW forward-side open item CREATED BY THIS LANE'S OWN
    MEASUREMENT (r1717 mechanism): partner r3293 (gate 15M
    result=2 @3,694,271, third pair identical @4,296,829) has an
    unmeasured dup at r26286 (class 12301, LARGER id -> forward
    side). r26286 is now a QUALIFYING same-cap far row at 15M:
    any future measurement of r26286 must reproduce r3293's gate
    and third values.
  - therefore: open groups == 1 / open far rows == 1 (r26286) /
    qualifying (same-cap) == 1 / exclusions == 0
  - all 8 cross-cap partners and all 11 cross-cap far rows marked
  - the pre-harvest open set {r634 far r3338, r2026 far r30015} is
    fully discharged; the post-harvest forward-side obligation set
    is exactly {r26286 vs partner r3293 @15M}.

Verdicts are NOT consumed; all rows remain adoption-pending scratch;
WIN/LOSS adjudication is chain-owner-only. Standard 11x11 empty
board remains UNKNOWN."""
import os, re, sys, hashlib, glob
from collections import defaultdict

X = os.path.dirname(os.path.abspath(__file__))
K = '/home/user/knowledge/kyouen-research'
WLF = f'{K}/_n11-230th-class5596-lane/input/probe-worklist.csv'
INDEX = f'{X}/walk-index-0930z.txt'
KPREFIX = K + '/'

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

# --- walk index (current point in time, 2026-12-16T09:16Z) ---
pat_std = re.compile(r'^r(\d+)\.done$')
pat_third = re.compile(r'^r(\d+)\.third\.done$')
pat_esc = re.compile(r'^r(\d+)\.esc\.done$')

std_done = set(); third_done = set(); esc_done = set()
done_files = 0; third_files = 0; esc_files = 0; variant_files = []
third_done_dirs = {}   # (dir, id) -> path

with open(INDEX) as f:
    for raw in f:
        path = raw.rstrip('\n')
        if not path:
            continue
        dp, fn = os.path.split(path)
        m = pat_std.match(fn)
        if m:
            std_done.add(m.group(1)); done_files += 1; continue
        m = pat_third.match(fn)
        if m:
            third_done.add(m.group(1)); third_files += 1
            third_done_dirs[(dp, m.group(1))] = path; continue
        m = pat_esc.match(fn)
        if m:
            esc_done.add(m.group(1)); esc_files += 1; continue
        if fn.endswith('.done') and fn.startswith('r'):
            variant_files.append(path); continue

chk('A-walk-lines', 6690, done_files + third_files + esc_files + len(variant_files))
chk('A-std-done-files', 3437, done_files)
chk('A-variant-files', 6, len(variant_files))
chk('A-third-files', 3234, third_files)
chk('A-esc-files', 13, esc_files)

# --- 185th lane completion markers ---
lane = '_n11-185th-class14102-lane/output'
lane_done = {m.group(1) for (dp, _) in third_done_dirs if False}
cnt = 0
with open(INDEX) as f:
    for raw in f:
        path = raw.rstrip('\n')
        if path.startswith(f'./{lane}/r') and (pat_std.match(os.path.basename(path)) or pat_third.match(os.path.basename(path))):
            cnt += 1
chk('A-lane-markers', 112, cnt)
for rid in ('3294', '3310', '3326', '3333', '3338', '3339', '3293'):
    chk(f'A-lane-r{rid}-done', True, rid in std_done)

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
chk('C-open-groups', 0, len(open_groups))
chk('C-far-rows', 0, len(far_rows))
got_far = sorted(far_rows)
chk('C-far-row-ids', [], got_far)
got_partners = sorted(d[0] for _, d, _ in open_groups)
chk('C-open-partners', [], got_partners)

# --- partner certified caps (mount raws via walk paths) ---
gate_caps = defaultdict(set)
for rid in got_partners:
    for path in glob.glob(f'{K}/**/r{rid}.*.pp1.out', recursive=True):
        dp, fn = os.path.split(path)
        if os.path.exists(f'{dp}/r{rid}.done'):
            m = re.match(r'^r\d+\.(\d+)\.pp1\.out$', fn)
            if m:
                gate_caps[rid].add(int(m.group(1)))
third_caps = defaultdict(set)
third_status = {}
for (dp, rid), path in third_done_dirs.items():
    if rid not in got_partners:
        continue
    with open(KPREFIX + path.lstrip('./')) as g:
        content = g.read().split()
    if len(content) < 4:
        continue
    res, nodes_s, cap_s, status = content[0], content[1], content[2], content[3]
    cap = int(cap_s)
    if status == 'indef':
        third_status[rid] = (cap, 'indef', ' '.join(content))
        third_caps[rid].add(cap)
        continue
    a = os.path.exists(f'{KPREFIX}{dp.lstrip("./")}/r{rid}.third.A.{cap}')
    b = os.path.exists(f'{KPREFIX}{dp.lstrip("./")}/r{rid}.third.B.{cap}')
    if a and b:
        third_caps[rid].add(cap)
        third_status[rid] = (cap, status, ' '.join(content))

# --- classify: same-cap qualifying vs exclusions ---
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

chk('D-qualifying-rows', 0, len(qual))
chk('D-qualifying-shape', [], qual)
chk('D-exclusions', 0, len(excl))
chk('C-r634-group-closed', True, '634' in std_done and '3338' in std_done)
chk('C-r2026-group-closed', True, '2026' in std_done and '30015' in std_done)

# --- cross-cap discharge: all 8 partners + 11 far rows still marked ---
CROSS_CAP_PARTNERS = ['740', '1020', '1033', '1632', '1749', '1768', '2037', '2055']
CROSS_CAP_FAR = ['30418', '49628', '16166', '43784', '8793', '39243', '56312',
                 '36032', '27534', '39955', '54199']
chk('E-crosscap-partners-all-marked', True, all(p in std_done for p in CROSS_CAP_PARTNERS))
chk('E-crosscap-far-all-marked', True, all(p in std_done for p in CROSS_CAP_FAR))
unmarked_cc = [p for p in CROSS_CAP_PARTNERS + CROSS_CAP_FAR if p not in std_done]
chk('E-crosscap-unmarked-empty', [], unmarked_cc)

# --- r3338 discharge specifics (fresh raws, lane dir) ---
lane_dir = f'{K}/_n11-185th-class14102-lane/output'
d3338 = open(f'{lane_dir}/r3338.done').read().split()
chk('F-r3338-done-shape', ['2', '7230832', '15000000'], d3338)
t3338 = open(f'{lane_dir}/r3338.third.done').read().split()
chk('F-r3338-third-shape', ['2', '8342021', '15000000', 'pair-identical'], t3338)
chk('F-r3338-class', '14102', rows['3338']['cls'])
chk('F-r26286-class', '12301', rows['26286']['cls'])
chk('F-r26286-measured', True, '26286' in std_done)
chk('F-r26286-third-done', True, '26286' in third_done)
chk('F-r3293-done', True, '3293' in std_done)
d3293 = open(f'{lane_dir}/r3293.done').read().split()
chk('F-r3293-done-shape', ['2', '3694271', '15000000'], d3293)
t3293 = open(f'{lane_dir}/r3293.third.done').read().split()
chk('F-r3293-third-shape', ['2', '4296829', '15000000', 'pair-identical'], t3293)
bank = f'{K}/_n11-r26286-duppin-side-0910z-20261216-bank'
d26286 = open(f'{bank}/r26286.done').read().split()
chk('G-r26286-done-shape', ['2', '3694271', '15000000'], d26286)
t26286 = open(f'{bank}/r26286.third.done').read().split()
chk('G-r26286-third-shape', ['2', '4296829', '15000000', 'pair-identical'], t26286)
chk('G-r26286-gate-pin-reproduced', True, d26286 == ['2', '3694271', '15000000'])
chk('G-r26286-third-pin-reproduced', True, t26286[:3] == ['2', '4296829', '15000000'])
# forward-side pending obligation (r1717 mechanism): future r26286
# measurement must reproduce r3293's gate 15M result=2 @3,694,271 and
# third pair @4,296,829 (same-cap qualifying @15M).

print()
if bads:
    print(f'X5HARVEST_BAD checks={checks} BAD={len(bads)}')
    sys.exit(1)
print(f'X5HARVEST_OK checks={checks} BAD=0')
print('PRE-HARVEST OPEN SET {r634 far r3338, r2026 far r30015}: FULLY DISCHARGED')
print('POST-BATTERY FORWARD-SIDE OPEN SET: EMPTY (r26286 measured, pin reproduced exactly)')
sys.exit(0)

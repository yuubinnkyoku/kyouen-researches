#!/usr/bin/env python3
"""X5 current-state re-derivation for the b37/b40/b41 third-party xcheck
(0419z session, 2026-12-16). Adapted from the published x5_closeout.py
(0329z, sha256 3969d2f5...) with the post-b41 expected state and a fresh
whole-mount walk at 04:34:03Z (walk-index-0419z.txt, this kit's own
session directory excluded).

Primary sources only: pinned probe worklist, fresh walk index, mount
raws via the walk paths. Expected state after b41 (r2026 group resolved
via third-cap escalation, far r30015 fully pinned):
  - open groups == 1 / open far rows == 1 (r634 group: far r3338)
  - qualifying (same-cap) == 0
  - exclusions == 1 (r634 gate-only)
  - the r2026==r30015 group CLOSED (both members done)
  - all 8 cross-cap partners and all 11 cross-cap far rows marked
  - walk delta vs the 03:54:04Z closeout walk fully accounted:
    b41 bank +3 markers (r30015.done, r30015.third.done,
    r2026.third.esc.done) + 185th class-14102 lane in-flight markers
Verdicts are NOT consumed; the 11x11 empty board remains UNKNOWN."""
import glob
import hashlib
import os
import re
import sys
from collections import defaultdict

X = os.path.dirname(os.path.abspath(__file__))
K = '/home/user/knowledge/kyouen-research'
WLF = f'{K}/_n11-230th-class5596-lane/input/probe-worklist.csv'
INDEX = os.path.join(X, '..', 'walk-index-0419z.txt')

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

# --- fresh walk index (04:34:03Z, own session dir excluded) ---
pat_std = re.compile(r'^r(\d+)\.done$')
pat_third = re.compile(r'^r(\d+)\.third\.done$')
pat_esc = re.compile(r'^r(\d+)\.esc\.done$')

std_done = set()
third_done = set()
esc_done = set()
done_files = third_files = esc_files = 0
variant_files = []
third_done_dirs = {}
b41_markers = []
lane185_markers = []

with open(INDEX) as f:
    for raw in f:
        path = raw.rstrip('\n')
        if not path:
            continue
        dp, fn = os.path.split(path)
        if 'pinhorizon41-indefesc' in path:
            b41_markers.append(fn)
        if '185th-class14102' in path:
            lane185_markers.append(fn)
        m = pat_std.match(fn)
        if m:
            std_done.add(m.group(1))
            done_files += 1
            continue
        m = pat_third.match(fn)
        if m:
            third_done.add(m.group(1))
            third_files += 1
            third_done_dirs[(dp, m.group(1))] = path
            continue
        m = pat_esc.match(fn)
        if m:
            esc_done.add(m.group(1))
            esc_files += 1
            continue
        if fn.endswith('.done') and fn.startswith('r'):
            variant_files.append(path)
            continue

chk('A-walk-lines', 6576, done_files + third_files + esc_files + len(variant_files))
chk('A-std-done-files', 3381, done_files)
chk('A-third-files', 3177, third_files)
chk('A-esc-files', 13, esc_files)
chk('A-variant-files', 5, len(variant_files))
# delta accounting vs the 03:54:04Z closeout walk (3374/3171/13/4)
chk('A-delta-std', 7, done_files - 3374)
chk('A-delta-third', 6, third_files - 3171)
chk('A-delta-esc', 0, esc_files - 13)
chk('A-delta-variant', 1, len(variant_files) - 4)
# b41 bank contributes exactly r30015.done + r30015.third.done + r2026.third.esc.done
chk('A-b41-bank-markers', sorted(['r30015.done', 'r30015.third.done', 'r2026.third.esc.done']),
    sorted(b41_markers))
# 185th lane in-flight markers are all class-14102 segment rows (3284..3339)
seg = set(str(i) for i in range(3284, 3340))
lane185_ids = set()
for fn in lane185_markers:
    m = re.match(r'^r(\d+)\.(done|third\.done)$', fn)
    if m:
        lane185_ids.add(m.group(1))
chk('A-lane185-markers-in-segment', True, lane185_ids <= seg)
chk('A-lane185-in-flight', True, len(lane185_ids) >= 2)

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
chk('C-far-row-ids', ['3338'], sorted(far_rows))
chk('C-open-partners', ['634'], sorted(d[0] for _, d, _ in open_groups))

# --- the r2026==r30015 group is now CLOSED (b41) ---
r2026_members = sorted(dup[('1152921504875548672', '16')])
chk('C-r2026-group-members', ['2026', '30015'], r2026_members)
chk('C-r2026-group-closed', True, all(m in std_done for m in r2026_members))

# --- partner certified caps (mount raws via walk paths) ---
got_partners = sorted(d[0] for _, d, _ in open_groups)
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

# --- classify: same-cap qualifying vs exclusions ---
qual = []
excl = []
for key, done_m, open_m in open_groups:
    partner = done_m[0]
    g = gate_caps.get(partner, set())
    t = third_caps.get(partner, set())
    if not t:
        excl.append((partner, 'gate-only', open_m))
        continue
    common = g & t
    if not common:
        excl.append((partner, 'cross-cap', open_m))
        continue
    cap = max(common)
    stat = third_status.get(partner)
    if stat and ('indef' in stat[1].lower() or 'indef' in stat[2].lower()):
        excl.append((partner, 'indef-third', open_m))
        continue
    for om in open_m:
        qual.append((om, partner, cap))

chk('D-qualifying-rows', 0, len(qual))
chk('D-exclusions', 1, len(excl))
chk('D-exclusion-partners', ['634'], sorted(p for p, _, _ in excl))
chk('D-exclusion-classes', ['gate-only'], sorted(c for _, c, _ in excl))
chk('D-r634-gate-only', ('634', 'gate-only', ['3338']),
    next(((p, c, o) for p, c, o in excl if p == '634'), None))

# --- cross-cap discharge: all 8 partners + 11 far rows marked ---
CROSS_CAP_PARTNERS = ['740', '1020', '1033', '1632', '1749', '1768', '2037', '2055']
CROSS_CAP_FAR = ['30418', '49628', '16166', '43784', '8793', '39243', '56312',
                 '36032', '27534', '39955', '54199']
chk('E-crosscap-partners-all-marked', True, all(p in std_done for p in CROSS_CAP_PARTNERS))
chk('E-crosscap-far-all-marked', True, all(p in std_done for p in CROSS_CAP_FAR))
chk('E-crosscap-unmarked-empty', [], [p for p in CROSS_CAP_PARTNERS + CROSS_CAP_FAR if p not in std_done])

# --- r3338 staged-lane disclosure (r634 group), lane now in flight ---
chk('F-r3338-class', '14102', rows['3338']['cls'])
lane_14102 = f'{K}/_n11-185th-class14102-lane'
chk('F-r3338-staged-lane-exists', True, os.path.isdir(lane_14102))
q = f'{lane_14102}/queue.txt'
chk('F-r3338-in-staged-queue', True, os.path.exists(q) and '3338' in open(q).read().split())
chk('F-r3338-still-open', True, '3338' not in std_done)
# r634 partner gate pin (143rd gate lane) unchanged
r634_done_dirs = [dp for (dp, rid) in
                  [(os.path.split(p)[0], pat_std.match(os.path.split(p)[1]).group(1))
                   for p in [l.rstrip('\n') for l in open(INDEX)] if pat_std.match(os.path.split(p)[1])]
                  if rid == '634']
chk('F-r634-gate-done-exists', True, len(r634_done_dirs) >= 1)

print()
if bads:
    print(f'X5CURRENT374041_BAD checks={checks} BAD={len(bads)}')
    sys.exit(1)
print(f'X5CURRENT374041_OK checks={checks} BAD=0')
sys.exit(0)

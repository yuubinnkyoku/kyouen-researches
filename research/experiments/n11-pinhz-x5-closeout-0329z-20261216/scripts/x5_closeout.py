#!/usr/bin/env python3
"""X5-style closeout re-derivation of the post-b33 pin-horizon
forward-side obligation set (0329z session, 2026-12-16, after batches
34-40 and the 30M side).

Primary sources only:
  - pinned probe worklist (sha256 202992f5..., 63,759 lines, exact
    string keys)
  - whole-mount marker walk at 03:54:04Z (walk-index-0354z.txt: find
    over the whole knowledge mount for r*.done / r*.third.done)
  - partner gate/third raws re-read from the mount via the walk
    paths (no kit code, no table input) with the lane-certified
    third rule (a third pair counts only in a dir that also holds
    the partner's r<N>.third.done marker; a gate counts only in a
    dir with r<N>.done)

Expected state after b34 (reclaim), b35, the 30M side, b36, b37
(orphan reclaim), b38, b39 (parallel), b40:
  - open groups == 2 / open far rows == 2 (r634 group: far r3338;
    r2026 group: far r30015)
  - qualifying (same-cap) == 0 (15M and 30M both empty)
  - exclusions == 2 (r634 gate-only, r2026 indef-third)
  - all 8 cross-cap partners and all 11 cross-cap far rows marked
  - the cross-cap exclusion set is fully discharged

Verdicts are NOT consumed; all rows remain adoption-pending scratch;
WIN/LOSS adjudication is chain-owner-only. Standard 11x11 empty
board remains UNKNOWN."""
import os, re, sys, hashlib, glob
from collections import defaultdict

X = os.path.dirname(os.path.abspath(__file__))
K = '/home/user/knowledge/kyouen-research'
WLF = f'{K}/_n11-230th-class5596-lane/input/probe-worklist.csv'
INDEX = f'{X}/../walk-index-0354z.txt'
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

# --- walk index (current point in time, 03:54:04Z) ---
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

chk('A-walk-lines', 6562, done_files + third_files + esc_files + len(variant_files))
chk('A-std-done-files', 3374, done_files)
chk('A-variant-files', 4, len(variant_files))
chk('A-third-files', 3171, third_files)
chk('A-esc-files', 13, esc_files)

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
chk('C-open-groups', 2, len(open_groups))
chk('C-far-rows', 2, len(far_rows))
got_far = sorted(far_rows)
chk('C-far-row-ids', ['30015', '3338'], got_far)
got_partners = sorted(d[0] for _, d, _ in open_groups)
chk('C-open-partners', ['2026', '634'], got_partners)

# --- partner certified caps (mount raws via walk paths) ---
# gates: r<N>.<cap>.pp1.out in a dir that holds r<N>.done
gate_caps = defaultdict(set)
for rid in got_partners:
    for path in glob.glob(f'{K}/**/r{rid}.*.pp1.out', recursive=True):
        dp, fn = os.path.split(path)
        if os.path.exists(f'{dp}/r{rid}.done'):
            m = re.match(r'^r\d+\.(\d+)\.pp1\.out$', fn)
            if m:
                gate_caps[rid].add(int(m.group(1)))
# thirds: r<N>.third.done content carries the certification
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
chk('D-exclusions', 2, len(excl))
chk('D-exclusion-partners', ['2026', '634'], sorted(p for p, _, _ in excl))
chk('D-exclusion-classes', ['gate-only', 'indef-third'], sorted(c for _, c, _ in excl))
chk('D-r634-gate-only', ('634', 'gate-only', ['3338']),
    next(((p, c, o) for p, c, o in excl if p == '634'), None))
chk('D-r2026-indef-third', ('2026', 'indef-third', ['30015']),
    next(((p, c, o) for p, c, o in excl if p == '2026'), None))

# --- cross-cap discharge: all 8 partners + 11 far rows now marked ---
CROSS_CAP_PARTNERS = ['740', '1020', '1033', '1632', '1749', '1768', '2037', '2055']
CROSS_CAP_FAR = ['30418', '49628', '16166', '43784', '8793', '39243', '56312',
                 '36032', '27534', '39955', '54199']
chk('E-crosscap-partners-all-marked', True, all(p in std_done for p in CROSS_CAP_PARTNERS))
chk('E-crosscap-far-all-marked', True, all(p in std_done for p in CROSS_CAP_FAR))
unmarked_cc = [p for p in CROSS_CAP_PARTNERS + CROSS_CAP_FAR if p not in std_done]
chk('E-crosscap-unmarked-empty', [], unmarked_cc)

# --- r3338 staged-lane disclosure (r634 group) ---
chk('F-r3338-class', '14102', rows['3338']['cls'])
lane_14102 = f'{K}/_n11-185th-class14102-lane'
chk('F-r3338-staged-lane-exists', True, os.path.isdir(lane_14102))
q = f'{lane_14102}/queue.txt'
chk('F-r3338-in-staged-queue', True, os.path.exists(q) and '3338' in open(q).read().split())

print()
if bads:
    print(f'X5CLOSEOUT_BAD checks={checks} BAD={len(bads)}')
    sys.exit(1)
print(f'X5CLOSEOUT_OK checks={checks} BAD=0')
sys.exit(0)

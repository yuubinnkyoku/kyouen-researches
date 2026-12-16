#!/usr/bin/env python3
"""X5-style closeout re-derivation of the post-b33 pin-horizon
forward-side obligation set -- HARVEST version (0840z long-lane session,
2026-12-16, after the 185th class-14102 lane completed 56/56 at
09:09:52Z).

Successor of the 0329z X5 closeout kit script (x5_closeout.py,
published 4449cb42) and the 0419z X5CURRENT state (open set == r634
group only, after b41 closed the r2026 group by measuring far r30015):
same primary sources, same criterion, updated expected state.

Primary sources only:
  - pinned probe worklist (sha256 202992f5..., 63,759 lines, exact
    string keys)
  - whole-mount marker walk at 09:17-09:19Z (evidence/
    walk-index-harvest.txt: find over the whole knowledge mount for
    r*.done / r*.third.done / r*.esc.done)
  - partner gate/third raws re-read from the mount via the walk
    paths (no kit code, no table input) with the lane-certified
    third rule (a third pair counts only in a dir that also holds
    the partner's r<N>.third.done marker; a gate counts only in a
    dir with r<N>.done). All paths are resolved ABSOLUTELY against
    the mount root (CWD-independent; the 0840z first draft had a
    CWD-relative A/B existence bug, disclosed in the session log).

Expected state after the 185th class-14102 lane harvest:
  - r634 group CLOSED: far r3338 measured by the lane (gate 15M
    result=2 @7,230,832 node-exact vs the 143rd pin; third pair
    node-identical result=2 -- PIN_CHECK PASS=7 BAD=0, recorded
    independently at 09:07:27Z), discharging the last PRE-EXISTING
    forward-side obligation
  - r2026 group CLOSED since b41 (far r30015 measured; 0419z X5)
  - NEW obligation BORN with this lane: the r3293 = r26286 forward
    dup (documented at lane staging, r1717 mechanism) -- r3293
    measured first (gate+third @15M, verdict 2/2 agree), so far
    r26286 (class 12301, unmeasured) now carries a same-cap
    qualifying node-exact reproduction obligation
  - open groups == 1 / open far rows == 1 (r3293 group: far r26286)
  - qualifying (same-cap) == 1 (r26286, partner r3293, cap 15M)
  - exclusions == 0
  - all 8 cross-cap partners and all 11 cross-cap far rows marked

Walk-line totals are re-derived at run time (parallel stage copies
absorbed; 0419z lesson) and checked for internal consistency only;
the structural expectations above are pinned.

Verdicts are NOT consumed; all rows remain adoption-pending scratch;
WIN/LOSS adjudication is chain-owner-only. Standard 11x11 empty
board remains UNKNOWN."""
import os, re, sys, hashlib, glob
from collections import defaultdict

X = os.path.dirname(os.path.abspath(__file__))
K = '/home/user/knowledge/kyouen-research'
WLF = f'{K}/_n11-230th-class5596-lane/input/probe-worklist.csv'
INDEX = os.path.join(X, '..', 'evidence', 'walk-index-harvest.txt')
LANE_14102 = f'{K}/_n11-185th-class14102-lane'

def abs_mount(path):
    """Resolve a walk-index path ('./_dir/...') absolutely against the
    mount root, independent of the process CWD."""
    return os.path.join(K, path.lstrip('./')) if not os.path.isabs(path) else path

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

# --- walk index (harvest time) ---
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

total_walk = done_files + third_files + esc_files + len(variant_files)
print(f'INFO walk-lines={total_walk} std={done_files} third={third_files} esc={esc_files} variant={len(variant_files)}')
chk('A-walk-total-consistency', True, total_walk == len([l for l in open(INDEX) if l.strip()]))

# --- r634 group closure (THE harvest discharge) ---
chk('H-r3338-in-std-done', True, '3338' in std_done)
chk('H-r3338-done-file-in-lane', True, os.path.exists(f'{LANE_14102}/output/r3338.done'))
chk('H-r3338-third-done-file-in-lane', True, os.path.exists(f'{LANE_14102}/output/r3338.third.done'))
chk('H-r634-in-std-done', True, '634' in std_done)
# r2026 group closed since b41 (far r30015 measured)
chk('H-r30015-in-std-done', True, '30015' in std_done)
chk('H-r2026-in-std-done', True, '2026' in std_done)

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
got_far = sorted(far_rows)
chk('C-far-row-ids', ['26286'], got_far)
got_partners = sorted(d[0] for _, d, _ in open_groups)
chk('C-open-partners', ['3293'], got_partners)
chk('C-r634-group-closed', True, not any('634' in d for _, d, _ in open_groups))
chk('C-r2026-group-closed', True, not any('2026' in d for _, d, _ in open_groups))

# --- partner certified caps (mount raws via walk paths, ABSOLUTE) ---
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
    apath = abs_mount(path)
    with open(apath) as g:
        content = g.read().split()
    if len(content) < 4:
        continue
    res, nodes_s, cap_s, status = content[0], content[1], content[2], content[3]
    cap = int(cap_s)
    adp = os.path.dirname(apath)
    if status == 'indef':
        third_status[rid] = (cap, 'indef', ' '.join(content))
        third_caps[rid].add(cap)
        continue
    a = os.path.exists(f'{adp}/r{rid}.third.A.{cap}')
    b = os.path.exists(f'{adp}/r{rid}.third.B.{cap}')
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

chk('D-qualifying-rows', 1, len(qual))
chk('D-qualifying-shape', ('26286', '3293', 15000000), qual[0] if qual else None)
chk('D-exclusions', 0, len(excl))

# --- cross-cap discharge: all 8 partners + 11 far rows marked (unchanged) ---
CROSS_CAP_PARTNERS = ['740', '1020', '1033', '1632', '1749', '1768', '2037', '2055']
CROSS_CAP_FAR = ['30418', '49628', '16166', '43784', '8793', '39243', '56312',
                 '36032', '27534', '39955', '54199']
chk('E-crosscap-partners-all-marked', True, all(p in std_done for p in CROSS_CAP_PARTNERS))
chk('E-crosscap-far-all-marked', True, all(p in std_done for p in CROSS_CAP_FAR))
unmarked_cc = [p for p in CROSS_CAP_PARTNERS + CROSS_CAP_FAR if p not in std_done]
chk('E-crosscap-unmarked-empty', [], unmarked_cc)

# --- r3293/r26286 obligation shape (the NEW forward pin born with this lane) ---
chk('F-r3293-class', '14102', rows['3293']['cls'])
chk('F-r26286-class', '12301', rows['26286']['cls'])
chk('F-r26286-unmeasured', True, '26286' not in std_done)
d3293 = open(f'{LANE_14102}/output/r3293.done').read().split()
t3293 = open(f'{LANE_14102}/output/r3293.third.done').read().split()
chk('F-r3293-gate-shape', ['2', '3694271', '15000000'], d3293)
chk('F-r3293-third-shape', ['2', '4296829', '15000000', 'pair-identical'], t3293)
q = f'{LANE_14102}/queue.txt'
chk('F-r3293-in-lane-queue', True, os.path.exists(q) and '3293' in open(q).read().split())

print()
if bads:
    print(f'X5HARVEST_BAD checks={checks} BAD={len(bads)}')
    sys.exit(1)
print(f'X5HARVEST_OK checks={checks} BAD=0')
print('POST-B33 FORWARD-SIDE PRE-EXISTING OBLIGATIONS: ALL DISCHARGED (r634 group closed by r3338, pin PASS=7 BAD=0; r2026 group closed since b41)')
print('NEW FORWARD OBLIGATION BORN WITH THIS LANE: far r26286 (class 12301, same-cap 15M qualifying vs partner r3293, gate 2@3,694,271 / third 2@4,296,829 pair-identical) -- r1717 mechanism, documented at lane staging')
sys.exit(0)

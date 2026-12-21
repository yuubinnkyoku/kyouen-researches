#!/usr/bin/env python3
"""x5_current_1233z.py -- fresh re-derivation of the post-b33 pin-horizon
forward-side obligation set from primary sources only, at the 2026-12-16
~12:36Z whole-mount walk (1230z long-lane session).

Adapted from the published x5_empty_closeout.py (0910z session kit
n11-r26286-duppin-side-0910z-20261216) with DYNAMIC expectations: the
0930z baseline state (open set EMPTY after the r26286 battery) is
re-derived, and any NEW open items created by lane activity since
09:30Z (r1717 mechanism: fresh partner measurements with unmeasured
larger-id dups) are enumerated and classified (same-cap qualifying /
cross-cap / gate-only / indef-third) rather than hardcoded.

Primary sources:
  - pinned probe worklist (sha256 202992f5..., 63,758 data lines)
  - fresh whole-mount walk walk-index-1233z.txt (this session)
  - partner gate/third raws re-read from the mount via walk paths

Verdicts are NOT consumed; all rows remain adoption-pending scratch;
WIN/LOSS adjudication is chain-owner-only. Standard 11x11 empty
board remains UNKNOWN."""
import os, re, sys, hashlib, glob
from collections import defaultdict

X = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = '/home/user/knowledge/kyouen-research'
WLF = f'{K}/_n11-230th-class5596-lane/input/probe-worklist.csv'
INDEX = f'{X}/output/walk-index-1233z.txt'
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

# --- fresh walk ---
pat_std = re.compile(r'^r(\d+)\.done$')
pat_third = re.compile(r'^r(\d+)\.third\.done$')
pat_esc = re.compile(r'^r(\d+)\.esc\.done$')

std_done = set(); third_done = set(); esc_done = set()
done_files = 0; third_files = 0; esc_files = 0; variant_files = 0
third_done_dirs = {}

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
            variant_files += 1; continue

print(f'# walk r-markers: std={done_files} third={third_files} esc={esc_files} variant={variant_files} total={done_files+third_files+esc_files+variant_files}')
chk('A-walk-monotone-growth', True, done_files + third_files + esc_files + variant_files >= 6690)

# baseline discharge still holds
chk('C-r634-group-closed', True, '634' in std_done and '3338' in std_done)
chk('C-r2026-group-closed', True, '2026' in std_done and '30015' in std_done)
chk('C-r3293-r26286-both-measured', True, '3293' in std_done and '26286' in std_done)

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
print(f'# open groups (forward side): {len(open_groups)}; far rows: {sorted(far_rows)}')

# --- partner certified caps (mount raws via walk paths) ---
gate_caps = defaultdict(set)
for key, done_m, open_m in open_groups:
    for rid in done_m:
        for path in glob.glob(f'{K}/**/r{rid}.*.pp1.out', recursive=True):
            dp, fn = os.path.split(path)
            if os.path.exists(f'{dp}/r{rid}.done'):
                m = re.match(r'^r\d+\.(\d+)\.pp1\.out$', fn)
                if m:
                    gate_caps[rid].add(int(m.group(1)))
third_caps = defaultdict(set)
third_status = {}
for (dp, rid), path in third_done_dirs.items():
    partners = set()
    for key, done_m, open_m in open_groups:
        partners.update(done_m)
    if rid not in partners:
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

# --- classify every open item ---
qual = []
excl = []
for key, done_m, open_m in open_groups:
    partner = min(done_m, key=int)
    g = gate_caps.get(partner, set())
    t = third_caps.get(partner, set())
    if not t:
        excl.append((partner, 'gate-only', open_m)); continue
    common = g & t
    if not common:
        excl.append((partner, 'cross-cap', open_m)); continue
    cap = max(common)
    stat = third_status.get(partner)
    if stat and 'indef' in stat[1].lower():
        excl.append((partner, 'indef-third', open_m)); continue
    for om in open_m:
        qual.append((om, partner, cap))

print(f'# qualifying (same-cap, reproducible pin obligation): {sorted(qual)}')
print(f'# exclusions: {sorted(excl)}')

# --- expectations vs the 0930z published baseline ---
# baseline (0910z kit x5_empty_closeout.py, walk 09:30Z): open set EMPTY
# (r26286 battery discharged the last item). New items can only be born by
# lane rows completed after ~09:30Z. Known post-0930Z lane activity:
# 8816 (184th, launched 11:00Z), 10237 (223rd, launched 11:05Z),
# 8247 (222nd, resumed ~11:50Z), 4725 (175th), 6239 (221st) (resumed 12:0xZ).
# The 10237 lane claim 2e2cc975 disclosed 6 forward dups:
# r3064=r11063, r3065=r12981, r3067=r17433, r3073=r4772 (partners measured,
# rows r3060..r3076 complete) and r3093=r63237, r3101=r18018 (partners beyond
# the frozen frontier r3077, not yet measured -> no obligation born yet).
BORN_EXPECTED = {('11063', '3064'), ('12981', '3065'), ('17433', '3067'), ('4772', '3073')}
got_pairs = {(q[0], q[1]) for q in qual}
chk('D-new-open-set-exact', sorted(BORN_EXPECTED), sorted(got_pairs))
chk('D-exclusions-empty', [], excl)
# every born partner must be a measured 10237-lane row with a certified pin
for om, partner, cap in sorted(qual):
    chk(f'D-pin-{om}-{partner}', (15000000, 'pair-identical'),
        (cap, third_status.get(partner, ('', ''))[1] if partner in third_status else ''))
    print(f'#   far row r{om} (class {rows[om]["cls"]}) vs partner r{partner} (class {rows[partner]["cls"]}) same-cap {cap} key {rows[partner]["lo"]}:{rows[partner]["hi"]} legal {rows[partner]["legal"]}')
# the 2 disclosed-but-unborn forward dups: partners unmeasured at walk time
for unborn_partner, unborn_far in (('3093', '63237'), ('3101', '18018')):
    chk(f'D-unborn-{unborn_partner}', True, unborn_partner not in std_done and unborn_far not in std_done)

print()
if bads:
    print(f'X5CURRENT1233Z_BAD checks={checks} BAD={len(bads)}')
    sys.exit(1)
print(f'X5CURRENT1233Z_OK checks={checks} BAD=0')
print(f'FORWARD-SIDE OPEN SET at 12:36Z: {len(qual)} qualifying / {len(excl)} excluded; far rows: {sorted(r[0] for r in qual)}')
sys.exit(0)

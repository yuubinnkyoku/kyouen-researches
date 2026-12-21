#!/usr/bin/env python3
"""x5_harvest8247_closeout.py -- fresh re-derivation of the forward-side open set
at the 2026-12-16 14:25Z whole-mount walk (1420z long-lane session, 8247 harvest
closeout). Adapted from the published x5_current_1410z.py (1305z session kit
n11-x5current-1410z-20261216) with: new IDX path, KNOWN extended with
r63237<-r3093 (born 14:08:09Z), expected new births from the 8247 harvest
(r3646<-r2580, same-cap 15M) and the 10237 lane crossing r3101 (r18018<-r3101,
same-cap 15M), plus the backward mutual-pair disclosure r2499<-r2560.
DYNAMIC expectations; targeted per-dir raw lookups. Verdicts NOT consumed;
11x11 UNKNOWN.
"""
import os, re, sys, hashlib
from collections import defaultdict

K = '/home/user/knowledge/kyouen-research'
WLF = f'{K}/_n11-230th-class5596-lane/input/probe-worklist.csv'
IDX = '/home/user/work/walk-index-1425z.txt'


import time
def rd(path, tries=4):
    # transient FUSE ENOENT retry (observed 14:3xZ: open() intermittently
    # returns ENOENT for existing files on the knowledge mount; cat+stat OK)
    for i in range(tries):
        try:
            return open(path).read()
        except FileNotFoundError:
            if i == tries - 1:
                raise
            time.sleep(1.0)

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

with open(WLF) as f:
    lines = f.read().splitlines()
rows = {}
for ln in lines[1:]:
    p = ln.split(',')
    rows[p[0]] = {'s5': p[1], 'lo': p[2], 'hi': p[3], 'legal': p[4], 'cls': p[5]}
chk('B-worklist-rows', 63758, len(rows))
chk('B-worklist-sha256', '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa',
    hashlib.sha256(open(WLF,'rb').read()).hexdigest())

groups = defaultdict(list)
for rid, r in rows.items():
    groups[(r['lo'], r['hi'])].append(rid)
dup = {k: v for k, v in groups.items() if len(v) >= 2}
chk('B-dup-groups', 3597, len(dup))

pat_std = re.compile(r'^r(\d+)\.done$')
pat_third = re.compile(r'^r(\d+)\.third\.done$')
pat_esc = re.compile(r'^r(\d+)\.esc\.done$')
std_done=set(); third_done=set(); esc_done=set()
done_files=third_files=esc_files=variant_files=0
std_done_dirs={}; third_done_dirs={}
with open(IDX) as f:
    for raw in f:
        path = raw.rstrip('\n')
        if not path: continue
        dp, fn = os.path.split(path)
        m = pat_std.match(fn)
        if m: std_done.add(m.group(1)); done_files+=1; std_done_dirs[m.group(1)]=dp; continue
        m = pat_third.match(fn)
        if m: third_done.add(m.group(1)); third_files+=1; third_done_dirs[m.group(1)]=dp; continue
        m = pat_esc.match(fn)
        if m: esc_done.add(m.group(1)); esc_files+=1; continue
        if fn.endswith('.done') and fn.startswith('r'): variant_files+=1; continue
print(f'# walk r-markers: std={done_files} third={third_files} esc={esc_files} variant={variant_files} total={done_files+third_files+esc_files+variant_files}')
chk('A-walk-monotone-growth', True, done_files+third_files+esc_files+variant_files >= 6915)

chk('C-r634-group-closed', True, '634' in std_done and '3338' in std_done)
chk('C-r2026-group-closed', True, '2026' in std_done and '30015' in std_done)
chk('C-r3293-r26286-both-measured', True, '3293' in std_done and '26286' in std_done)
# 8247 lane fully measured (this harvest)
chk('C-8247-lane-complete', True, all(str(r) in std_done for r in range(2556, 2612)))
chk('C-8247-third-complete', True, all(str(r) in third_done for r in range(2556, 2612)))

open_groups=[]; far_rows=[]
for key, members in dup.items():
    done_m = [m for m in members if m in std_done]
    if not done_m: continue
    open_m = [m for m in members if m not in std_done and int(m) > min(int(d) for d in done_m)]
    if open_m:
        open_groups.append((key, done_m, open_m))
        far_rows.extend(open_m)
print(f'# open groups (forward side): {len(open_groups)}; far rows: {sorted(far_rows)}')

partners_all = set()
for key, done_m, open_m in open_groups:
    partners_all.update(done_m)
print(f'# partners: {sorted(partners_all)}')

# gate caps: look for r{rid}.*.pp1.out only in the partner's .done dir
gate_caps = defaultdict(set)
for rid in sorted(partners_all):
    dp = std_done_dirs.get(rid)
    if not dp: continue
    for fn in os.listdir(f'{K}/{dp}'):
        m = re.match(rf'^r{rid}\.(\d+)\.pp1\.out$', fn)
        if m: gate_caps[rid].add(int(m.group(1)))

# third caps: read partner third.done, check A/B files in same dir
third_caps = defaultdict(set)
third_status = {}
for rid in sorted(partners_all):
    dp = third_done_dirs.get(rid)
    if not dp: continue
    with open(f'{K}/{dp}/r{rid}.third.done') as g:
        content = g.read().split()
    if len(content) < 4: continue
    res, nodes_s, cap_s, status = content[0], content[1], content[2], content[3]
    cap = int(cap_s)
    if status == 'indef':
        third_status[rid] = (cap, 'indef', ' '.join(content))
        third_caps[rid].add(cap); continue
    a = os.path.exists(f'{K}/{dp}/r{rid}.third.A.{cap}')
    b = os.path.exists(f'{K}/{dp}/r{rid}.third.B.{cap}')
    if a and b:
        third_caps[rid].add(cap)
        third_status[rid] = (cap, status, ' '.join(content))

qual=[]; excl=[]
for key, done_m, open_m in open_groups:
    partner = min(done_m, key=int)
    g = gate_caps.get(partner, set()); t = third_caps.get(partner, set())
    if not t: excl.append((partner,'gate-only',open_m)); continue
    common = g & t
    if not common: excl.append((partner,'cross-cap',open_m)); continue
    cap = max(common)
    stat = third_status.get(partner)
    if stat and 'indef' in stat[1].lower(): excl.append((partner,'indef-third',open_m)); continue
    for om in open_m: qual.append((om, partner, cap))

print(f'# qualifying: {sorted(qual)}')
print(f'# exclusions: {sorted(excl)}')

KNOWN = {('11063','3064'),('12981','3065'),('17433','3067'),('4772','3073'),('63237','3093')}
got_pairs = {(q[0],q[1]) for q in qual}
missing = KNOWN - got_pairs
extra = got_pairs - KNOWN
chk('D-known-5-persist', sorted(KNOWN), sorted(got_pairs & KNOWN))
for om, partner in sorted(extra):
    print(f'# NEW BORN: far row r{om} (class {rows[om]["cls"]}) vs partner r{partner} (class {rows[partner]["cls"]})')
chk('D-no-known-lost', [], sorted(missing))
# expected new births this snapshot: r18018<-r3101 (10237 lane crossed r3101 at 14:23:20Z).
# r3646 is NOT a birth: it was measured 2026-12-14 by the pinhorizon25-side bank
# (_n11-pinhorizon25-side-2050z-20261214-bank), so the 8247 lane's r2580 fresh
# measurement is the pin-REPRODUCTION side (a backward discharge the lane README
# did not anticipate at 2026-12-13 prep). Checked below.
chk('D-newborn-18018-3101', True, ('18018','3101') in got_pairs)
chk('D-newborn-set-exact', {('18018','3101')}, extra)
# r2580=r3646 pin discharge (both measured now, must agree node-exactly)
chk('D-discharge-2580-3646-both-measured', True, '2580' in std_done and '3646' in std_done)
chk('D-discharge-2580-pin', ('2','5747889','15000000'),
    tuple(rd(f'{K}/_n11-222nd-class8247-lane/output/r2580.done').split()))
chk('D-discharge-3646-pin', ('2','5747889','15000000'),
    tuple(rd(f'{K}/_n11-pinhorizon25-side-2050z-20261214-bank/r3646.done').split()))
chk('D-discharge-2580-third-pin', ('2','6672304','15000000','pair-identical'),
    tuple(rd(f'{K}/_n11-222nd-class8247-lane/output/r2580.third.done').split()))
chk('D-discharge-3646-third-pin', ('2','6672304','15000000','pair-identical'),
    tuple(rd(f'{K}/_n11-pinhorizon25-side-2050z-20261214-bank/r3646.third.done').split()))
# r2558=r1415 backward pin discharge (167th lane partner)
chk('D-discharge-2558-1415-both-measured', True, '2558' in std_done and '1415' in std_done)
chk('D-discharge-2558-pin', ('1','4318696','15000000'),
    tuple(rd(f'{K}/_n11-222nd-class8247-lane/output/r2558.done').split()))
chk('D-discharge-1415-pin', ('1','4318696','15000000'),
    tuple(rd(f'{K}/_n11-167th-class5160-lane/output/r1415.done').split()))
chk('D-newborn-3101-pin', ('2','4364740','15000000'),
    tuple(rd(f'{K}/_n11-223rd-class10237-lane/output/r3101.done').split()))
chk('D-newborn-3101-third-pin', ('2','5048801','15000000','pair-identical'),
    tuple(third_status['3101'][2].split()))
# r3093=r63237 pin (born 14:08:09Z, 1410z kit) still holds
chk('D-newborn-63237-3093-pin', ('2','2889750','15000000','pair-identical'),
    tuple(third_status['3093'][2].split()))
# r2560=r2499 mutual pair: BOTH sides now measured (r2499 by the 2026-12-14
# mutual-side bank, r2560 by this lane) -- backward pin discharge, checked below.
chk('D-discharge-2560-2499-both-measured', True, '2560' in std_done and '2499' in std_done)
chk('D-backward-2560-pin', ('1','4220602','15000000'),
    tuple(rd(f'{K}/_n11-222nd-class8247-lane/output/r2560.done').split()))
chk('D-backward-2560-third-pin', ('1','4836443','15000000','pair-identical'),
    tuple(rd(f'{K}/_n11-222nd-class8247-lane/output/r2560.third.done').split()))
# 8816 dup pairs still unborn (lane at r2647 at walk time)
for p, far in (('2651','5494'),('2667','12397')):
    print(f'# 8816 dup pair r{p}=r{far}: partner measured={p in std_done}, far measured={far in std_done}')
chk('D-8816-dups-unborn', True, '2651' not in std_done and '2667' not in std_done)

print()
if bads:
    print(f'X5HARVEST8247_BAD checks={checks} BAD={len(bads)}'); sys.exit(1)
print(f'X5HARVEST8247_OK checks={checks} BAD=0')
print(f'FORWARD-SIDE OPEN SET at 14:25Z: {len(qual)} qualifying / {len(excl)} excluded; far rows: {sorted(r[0] for r in qual)}; new vs 1410z: {sorted(extra) or "none"}')
sys.exit(0)

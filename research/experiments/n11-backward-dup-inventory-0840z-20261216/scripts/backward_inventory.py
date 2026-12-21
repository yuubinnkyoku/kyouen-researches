#!/usr/bin/env python3
"""backward_inventory.py -- machine-verified inventory of the BACKWARD-side
dup groups of the pinned probe worklist (0840z long-lane session, 2026-12-16).

Context: after the 185th class-14102 lane harvest and the r26286 battery
(0910z session), the post-b33 FORWARD-side obligation set is EMPTY
(x5_empty_closeout.py X5HARVEST_OK 41/0; independently reproduced by the
0840z xcheck kit). The 0910z session observed ~18 dup groups on the
backward side (unmeasured SMALL-id members, early rows r6/r24/...). This
script derives that inventory from primary sources only and makes NO
adjudication: whether backward rows carry reproduction obligations is the
chain-owner's call. This is a factual inventory only.

Primary sources:
  - pinned probe worklist (sha256 202992f5..., 63,758 data lines)
  - whole-mount marker walk (r*.done / r*.third.done / r*.esc.done)
  - measured members' .done / .third.done raws (via walk paths)

Classification (mirror of the published forward criterion):
  forward leftover:  unmeasured member with id >  min(measured ids)
                    -> expected EMPTY (must be 0 groups)
  backward leftover: unmeasured member with id <  max(measured ids)
                    -> the inventory target
A group with no measured member is skipped (nothing to reproduce).
A group whose unmeasured members are neither > min nor < max cannot exist
(min <= max), so forward+backward partitions the unmeasured-with-measured-
sibling space; groups where all members are measured are closed.

Verdicts are NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. 11x11 empty board remains UNKNOWN.
"""
import os, re, sys, hashlib
from collections import defaultdict

X = os.path.dirname(os.path.abspath(__file__))
K = '/home/user/knowledge/kyouen-research'
WLF = f'{K}/_n11-230th-class5596-lane/input/probe-worklist.csv'
INDEX = os.path.join(X, 'walk-index.txt')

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

# --- walk index ---
pat_std = re.compile(r'^r(\d+)\.done$')
pat_third = re.compile(r'^r(\d+)\.third\.done$')
pat_esc = re.compile(r'^r(\d+)\.esc\.done$')
std_done = set(); third_done = set(); esc_done = set()
std_files = 0; third_files = 0; esc_files = 0; variant_files = []
done_paths = {}
with open(INDEX) as f:
    for raw in f:
        path = raw.rstrip('\n')
        if not path:
            continue
        dp, fn = os.path.split(path)
        m = pat_std.match(fn)
        if m:
            std_done.add(m.group(1)); std_files += 1
            done_paths[m.group(1)] = path; continue
        m = pat_third.match(fn)
        if m:
            third_done.add(m.group(1)); third_files += 1; continue
        m = pat_esc.match(fn)
        if m:
            esc_done.add(m.group(1)); esc_files += 1; continue
        if fn.endswith('.done') and fn.startswith('r'):
            variant_files.append(path); continue
chk('A-walk-marker-lines', 6690, std_files + third_files + esc_files + len(variant_files))
chk('A-std-done', 3437, std_files)
chk('A-third-done', 3234, third_files)
chk('A-esc-done', 13, esc_files)
chk('A-variant', 6, len(variant_files))

# --- classification ---
forward_groups = []
backward_groups = []
closed_groups = 0
for key, members in dup.items():
    done_m = [m for m in members if m in std_done]
    if not done_m:
        continue
    und_m = [m for m in members if m not in std_done]
    if not und_m:
        closed_groups += 1
        continue
    mn = min(int(d) for d in done_m)
    fwd = [m for m in und_m if int(m) > mn]
    bwd = [m for m in und_m if int(m) < max(int(d) for d in done_m)]
    if fwd:
        forward_groups.append((key, done_m, fwd))
    if bwd:
        backward_groups.append((key, done_m, bwd))

chk('C-forward-leftover-groups', 0, len(forward_groups))
chk('C-forward-leftover-rows', 0, sum(len(f[2]) for f in forward_groups))
chk('C-closed-groups', 309, closed_groups)
chk('C-none-measured-groups', 3270, len(dup) - closed_groups - len(forward_groups) - len(backward_groups))
chk('D-backward-groups', 18, len(backward_groups))

# --- measured-member raws (via walk paths) ---
def read_done(rid):
    p = done_paths.get(rid)
    if not p:
        return None
    with open(f'{K}/{p.lstrip("./")}') as f:
        t = f.read().split()
    return t if len(t) >= 3 else None

out_lines = []
bwd_rows_total = 0
for key, done_m, bwd in sorted(backward_groups, key=lambda x: int(x[1][0])):
    lo, hi = key
    cls = rows[done_m[0]]['cls']
    s5 = rows[done_m[0]]['s5']
    legal = rows[done_m[0]]['legal']
    early_cls = ','.join(rows[b]['cls'] for b in sorted(bwd, key=int))
    early_ids = ','.join('r' + b + '(cls ' + rows[b]['cls'] + ')' for b in sorted(bwd, key=int))
    for partner in sorted(done_m, key=int):
        d = read_done(partner)
        tres = None
        if partner in third_done:
            # third raw path: same dir, r<id>.third.done
            dp = os.path.dirname(done_paths[partner])
            tp = f'{K}/{dp.lstrip("./")}/r{partner}.third.done'
            if os.path.exists(tp):
                with open(tp) as f:
                    tt = f.read().split()
                if len(tt) >= 3:
                    tres = f'{tt[0]}@{tt[1]}@{tt[2]}' + (' pair-identical' if len(tt) > 3 and 'pair' in tt[3] else '')
        gate = f'{d[0]}@{d[1]}@{d[2]}' if d else 'RAW-MISSING'
        out_lines.append(f'{key[0]}:{key[1]}\tcls={cls}\ts5={s5}\tlegal={legal}\t'
                         f'partner=r{partner}\tgate={gate}\tthird={tres}\t'
                         f'unmeasured_early={early_ids}')
    bwd_rows_total += len(bwd)

chk('D-backward-rows-total', sum(len(b[2]) for b in backward_groups), bwd_rows_total)
chk('D-backward-shape-1partner-1early', 18, sum(1 for _, d, b in backward_groups if len(d) == 1 and len(b) == 1))
# expected early-row ids from the 0910z observation (first 9 named)
named = ['6', '24', '26', '55', '66', '73', '77', '140', '178', '299']
all_bwd_ids = sorted((int(m) for _, _, b in backward_groups for m in b))
for n in named:
    chk(f'D-early-row-r{n}-present', True, int(n) in all_bwd_ids)

with open(os.path.join(X, 'backward-inventory.tsv'), 'w') as f:
    f.write('\n'.join(out_lines) + '\n')

print()
print(f'BACKWARD GROUPS: {len(backward_groups)} / unmeasured early rows: {bwd_rows_total}')
print(f'FORWARD LEFTOVERS: 0 groups / 0 rows (post-b33 forward-side obligation set EMPTY, consistent with x5_empty_closeout)')
print(f'CLOSED GROUPS (all members measured): {closed_groups}')
if bads:
    print(f'BACKWARD_INVENTORY_BAD checks={checks} BAD={len(bads)}')
    sys.exit(1)
print(f'BACKWARD_INVENTORY_OK checks={checks} BAD=0')
sys.exit(0)

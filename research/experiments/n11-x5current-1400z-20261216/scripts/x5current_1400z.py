#!/usr/bin/env python3
"""x5current_1240z.py -- X5-style re-derivation of the post-b33 pin-horizon
forward-side obligation set at 2026-12-16T12:33Z (1400z long-lane session instance, started 13:32Z).

Fresh whole-mount walk (walk-index-1352z.txt, 6,785 marker lines) after a
period of active parallel lanes (8247 resume by 1150z, 8816 by 1100z, 10237
by 1105z, 4725/6239 resumes claimed by 1200z) and this session's own
185th-indefesc third battery bank. Derivation logic follows the published
x5_empty_closeout.py (0910z r26286 battery kit) with the forward-side
criterion unchanged: an open far row is an unmeasured dup member with a
LARGER id than the min measured id of its key group (r1717 mechanism).

This edition REPORTS the current state (no hardcoded open-set expectation);
structural invariants (worklist pin, dup group count, walk shape) are
checked exactly.

Verdicts are NOT consumed; rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. The 11x11 empty board remains UNKNOWN.
"""
import os, re, sys, hashlib
from collections import defaultdict

X = os.path.dirname(os.path.abspath(__file__))
K = '/home/user/knowledge/kyouen-research'
WLF = f'{K}/_n11-230th-class5596-lane/input/probe-worklist.csv'
INDEX = f'{X}/walk-index-1352z.txt'
PREV = f'{X}/walk-index-1240z.txt'  # published 1240z kit walk (12:33Z state, sha256 c0de406c...)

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


def report(name, value):
    global checks
    checks += 1
    print(f'REPORT {name}: {value}')


# --- worklist ---
with open(WLF) as f:
    lines = f.read().splitlines()
rows = {}
for ln in lines[1:]:
    p = ln.split(',')
    rows[p[0]] = {'s5': p[1], 'lo': p[2], 'hi': p[3], 'legal': p[4], 'cls': p[5]}
chk('B-worklist-rows', 63758, len(rows))
chk('B-worklist-sha256',
    '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa',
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
done_files = 0; third_files = 0; esc_files = 0; variant_files = []
all_paths = []

with open(INDEX) as f:
    for raw in f:
        path = raw.rstrip('\n')
        if not path:
            continue
        all_paths.append(path)
        dp, fn = os.path.split(path)
        m = pat_std.match(fn)
        if m:
            std_done.add(m.group(1)); done_files += 1; continue
        m = pat_third.match(fn)
        if m:
            third_done.add(m.group(1)); third_files += 1; continue
        m = pat_esc.match(fn)
        if m:
            esc_done.add(m.group(1)); esc_files += 1; continue
        if fn.endswith('.done') and fn.startswith('r'):
            variant_files.append(path); continue

report('A-walk-lines', done_files + third_files + esc_files + len(variant_files))
report('A-std-done-files', done_files)
report('A-third-files', third_files)
report('A-esc-files', esc_files)
report('A-variant-files', len(variant_files))
report('A-variant-list', [os.path.basename(v) for v in variant_files])

# --- diff vs 0930z walk (attribution by directory) ---
if os.path.isfile(PREV):
    with open(PREV) as f:
        prev = set(l.rstrip('\n') for l in f if l.strip())
    new = [p for p in all_paths if p not in prev]
    gone = [p for p in prev if p not in set(all_paths)]
    by_dir = defaultdict(list)
    for p in new:
        by_dir[os.path.dirname(p)].append(os.path.basename(p))
    report('D-diff-new', len(new))
    report('D-diff-gone', len(gone))
    for d in sorted(by_dir):
        report(f'D-new-in-{d}', len(by_dir[d]))
    if gone:
        report('D-gone-list', gone)
else:
    print('SKIP D-diff (0930z walk index not staged)')

# --- forward-side open groups / far rows (criterion unchanged) ---
open_groups = []
far_rows = []
for key, members in dup.items():
    done_m = [m for m in members if m in std_done]
    if not done_m:
        continue
    open_m = [m for m in members if m not in std_done
              and int(m) > min(int(d) for d in done_m)]
    if open_m:
        open_groups.append((key, done_m, open_m))
        far_rows.extend(open_m)
report('C-open-groups', len(open_groups))
report('C-far-rows', len(far_rows))
report('C-far-row-ids', sorted(far_rows))
report('C-open-partners', sorted(d[0] for _, d, _ in open_groups))

# --- partner certified caps (mount raws: recursive glob, as published) ---
import glob as _glob
partners = sorted(d[0] for _, d, _ in open_groups)
gate_caps = defaultdict(set)
for rid in partners:
    for path in _glob.glob(f'{K}/**/r{rid}.*.pp1.out', recursive=True):
        dp, fn = os.path.split(path)
        if os.path.exists(f'{dp}/r{rid}.done'):
            m = re.match(r'^r\d+\.(\d+)\.pp1\.out$', fn)
            if m:
                gate_caps[rid].add(int(m.group(1)))
third_caps = defaultdict(set)
third_status = {}
for path in all_paths:
    fn = os.path.basename(path)
    m = pat_third.match(fn)
    if not m:
        continue
    rid = m.group(1)
    if rid not in partners:
        continue
    full = os.path.normpath(f'{K}/{path}')
    with open(full) as g:
        content = g.read().split()
    if len(content) < 4:
        continue
    res, nodes_s, cap_s, status = content[0], content[1], content[2], content[3]
    cap = int(cap_s)
    if status == 'indef':
        third_status[rid] = (cap, 'indef', ' '.join(content))
        third_caps[rid].add(cap)
        continue
    dp = os.path.dirname(path)
    a = os.path.exists(os.path.normpath(f'{K}/{dp}') + f'/r{rid}.third.A.{cap}')
    b = os.path.exists(os.path.normpath(f'{K}/{dp}') + f'/r{rid}.third.B.{cap}')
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
report('D-qualifying-rows', len(qual))
report('D-qualifying-shape', qual)
report('D-exclusions', len(excl))
report('D-exclusion-shape', excl)

# --- structural invariants from the 0930z closeout that must persist ---
chk('C-r634-group-closed', True, '634' in std_done and '3338' in std_done)
chk('C-r2026-group-closed', True, '2026' in std_done and '30015' in std_done)
chk('C-r26286-measured', True, '26286' in std_done)

print(f'SUMMARY X5CURRENT1400Z_OK checks={checks} BAD={len(bads)}')
sys.exit(1 if bads else 0)

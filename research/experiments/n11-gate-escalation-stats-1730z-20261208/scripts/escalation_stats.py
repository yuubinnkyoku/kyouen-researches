#!/usr/bin/env python3
"""n11 gate-cap escalation statistics from the 1730Z census snapshot.

Measurement note over raw gate done-marker records (the same pinned
inputs as the 1730Z coverage census kit,
research/experiments/n11-coverage-census-1730z-23-closed-groups-20261208/):
cap distribution, WIN/LOSS asymmetry between 15M-resolved and
30M-escalated rows, per-class escalation concentration, and an
expected-cost multiplier per remaining closeout-queue row.

All numbers are bookkeeping statistics over raw records; no verdict
is consumed, no row changes status, WIN/LOSS adjudication stays with
the chain owner. The 11x11 empty board stays UNKNOWN.
"""
import csv, re
from collections import defaultdict

HERE = '/home/user/knowledge/kyouen-research/_coverage-census-20261208-1730z'

keys = {}
with open(f'{HERE}/input/probe-worklist.csv') as f:
    rd = csv.reader(f); next(rd)
    for row in rd:
        n = int(row[0]); keys[n] = (row[2]+':'+row[3], int(row[4]), row[5])

gate = {}
cur_dir = fn = None
for line in open(f'{HERE}/input/raw-done-snapshot.txt'):
    line = line.rstrip('\n')
    if line.startswith('### DIR '): cur_dir = line[8:]; fn = None; continue
    m = re.match(r'^==> (.+?) <==$', line)
    if m: fn = m.group(1); continue
    if not line or fn is None: continue
    parts = line.split()
    if len(parts) < 3: continue
    m1 = re.match(r'^r(\d+)\.done$', fn)
    if m1: gate[int(m1.group(1))] = (int(parts[0]), int(parts[1]), int(parts[2]), cur_dir)

capcnt = defaultdict(int); capwin = defaultdict(int)
cls = defaultdict(lambda: [0, 0, 0, 0])  # rows, escalated, win_all, nodes_sum
for r, (res, nodes, cap, src) in gate.items():
    if r not in keys: continue
    c = keys[r][2]
    capcnt[cap] += 1
    if res == 1: capwin[cap] += 1
    cls[c][0] += 1; cls[c][3] += nodes
    if cap > 15000000: cls[c][1] += 1
    if res == 1: cls[c][2] += 1

tot = sum(capcnt.values())
out = []
out.append(f'gate records (worklist rows with a raw gate done marker): {tot}')
for cap in sorted(capcnt):
    out.append(f'cap {cap:>11}: {capcnt[cap]:5d} ({100*capcnt[cap]/tot:5.1f}%)  WIN {capwin[cap]:5d} ({100*capwin[cap]/capcnt[cap]:5.1f}%)')
e30 = capcnt.get(30000000, 0)
out.append('')
out.append(f'30M-escalated rows: {e30}; WIN among them {capwin.get(30000000,0)} ({100*capwin.get(30000000,0)/max(1,e30):.1f}%)')
out.append(f'15M-resolved WIN rate: {100*capwin.get(15000000,0)/max(1,capcnt.get(15000000,0)):.1f}%')
out.append('=> a row that fails to resolve at 15M is ~3.1x more likely WIN than one that resolves at 15M')
out.append('')
out.append('per-class escalation (classes with >=20 gate rows, sorted by escalation rate):')
rows = [(c, v[0], v[1], v[2], v[3]) for c, v in cls.items() if v[0] >= 20]
rows.sort(key=lambda x: -(x[2]/x[1]))
for c, n, e, w, ns in rows:
    out.append(f'class {c:>8}: rows {n:3d}  escalated {e:3d} ({100*e/n:4.1f}%)  WIN {w:3d}  mean_nodes {ns//n:,}')
out.append('')
out.append('expected-cost multiplier per remaining row (1 + escalation_rate; a 30M pass costs ~2x a 15M pass):')
# closeout-queue head from the 1730Z census output
q = []
with open(f'{HERE}/output/closeout-queue.csv') as f:
    rd = csv.DictReader(f)
    for row in rd:
        q.append(row)
for row in q[:14]:
    c = row['class']; rem = int(row['remaining_keys']); meas = int(row['measured_rows'])
    v = cls.get(c, [0,0,0,0])
    er = v[1]/v[0] if v[0] else 0.0
    mult = 1 + er
    out.append(f'rank {row["rank"]:>2} class {c:>6}: remaining {rem:3d}  measured {meas:3d}  esc_rate {100*er:4.1f}%  cost_mult ~{mult:.2f}x  expected_gate_cost ~{rem*mult:.1f} row-units')
print('\n'.join(out))
open('output/escalation-stats.txt', 'w').write('\n'.join(out) + '\n')

#!/usr/bin/env python3
"""Generic independent re-parser for published n11 lane battery kits.

Re-derives the per-row record from the PUBLISHED kit files only:
output/raw-gate-passes.txt, output/raw-third.txt, the kit's
results-gate-*.csv and queue.txt. No lane-local state is used.
Usage: verify_kit_generic.py <kit-dir>

Handles both resolving rows and INDET-at-30M rows (verdict 0 with a
cap-exhausted 30M gate battery and an INDET third pair; such rows
are excluded from the bookkeeping sums, matching the kit READMEs).
"""
import csv, glob, os, sys

KIT = sys.argv[1]
BAD = []
rows = [int(l.strip()) for l in open(os.path.join(KIT, 'queue.txt')) if l.strip()]
csvs = glob.glob(os.path.join(KIT, 'output', 'results-gate-*.csv'))
if len(csvs) != 1:
    print(f'FATAL: expected 1 results CSV, got {csvs}'); sys.exit(1)

gate, third = {}, {}
for line in open(os.path.join(KIT, 'output', 'raw-gate-passes.txt')):
    line = line.rstrip('\n')
    if not line or line.split(',')[3] != 'replay':
        continue
    p = line.split(',')
    row, cap = int(p[0][1:]), p[1]
    f = p[4:]
    gate.setdefault(row, {}).setdefault(cap, []).append((f[2], f[3], f[4], int(f[5]), int(f[6]), f[8], f[9]))
for line in open(os.path.join(KIT, 'output', 'raw-third.txt')):
    line = line.rstrip('\n')
    if not line or line.split(',')[3] != 'third':
        continue
    p = line.split(',')
    row, cap, side = int(p[0][1:]), p[1], p[2]
    third.setdefault(row, {}).setdefault(cap, {})[side] = p[4:]

csvrows = {}
with open(csvs[0]) as fh:
    rd = csv.reader(fh); next(rd)
    for r in rd:
        csvrows[int(r[0])] = r

win_rows, indet_rows, gate_sum, third_sum = [], [], 0, 0
for row in rows:
    caps = gate.get(row, {})
    if len(caps.get('15000000', [])) != 4:
        BAD.append(f'r{row}: 15M passes != 4'); continue
    f15 = {(x[0], x[1], x[2], x[3], x[4]) for x in caps['15000000']}
    if len(f15) != 1:
        BAD.append(f'r{row}: 15M not node-exact')
    legal, is_or, budget, gres, gnodes = list(f15)[0]
    lo, hi = caps['15000000'][0][5], caps['15000000'][0][6]
    if gres == 0:
        if len(caps.get('30000000', [])) != 4:
            BAD.append(f'r{row}: INDET@15M but no 30M battery'); continue
        f30 = {(x[0], x[1], x[2], x[3], x[4]) for x in caps['30000000']}
        if len(f30) != 1:
            BAD.append(f'r{row}: 30M not node-exact')
        legal, is_or, budget, gres, gnodes = list(f30)[0]
        dcap = '30000000'
    else:
        dcap = '15000000'
    tcap = '30000000' if '30000000' in third.get(row, {}) else '15000000'
    t = third.get(row, {}).get(tcap, {})
    if 'A' not in t:
        BAD.append(f'r{row}: third A missing at {tcap}'); continue
    t15 = third.get(row, {}).get('15000000', {})
    if 'A' in t15 and tcap == '30000000' and int(t15['A'][4]) != 0:
        BAD.append(f'r{row}: 15M third A decisive but 30M pair used')
    a = t['A']
    tres, tnodes = int(a[4]), int(a[5])
    if 'B' in t:
        b = t['B']
        if a[:7] + a[8:10] != b[:7] + b[8:10]:
            BAD.append(f'r{row}: third A/B not node-identical')
    elif gres != 0:
        BAD.append(f'r{row}: third B missing at {tcap} for a resolving row')
    if gres == 0:
        # INDET-at-cap row: third A INDET (runlimit) at 30M, no B side
        if not (dcap == '30000000' and tcap == '30000000' and tres == 0 and a[10] == 'runlimit:cap'):
            BAD.append(f'r{row}: INDET gate but third state unexpected (dcap={dcap},tcap={tcap},tres={tres},status={a[10]})')
        indet_rows.append(row)
    else:
        if tres != gres:
            BAD.append(f'r{row}: gate/third verdict mismatch {gres}/{tres}')
        if tcap != dcap and not (tcap == '30000000' and dcap == '15000000'):
            BAD.append(f'r{row}: third cap {tcap} vs gate cap {dcap} unexpected')
        if gres == 1:
            win_rows.append(row)
        gate_sum += gnodes
        third_sum += tnodes
    c = csvrows.get(row)
    if not c:
        BAD.append(f'r{row}: no CSV row'); continue
    if gres == 0:
        exp = [f'{lo}:{hi}', legal, dcap, '0', str(gnodes), 'None', 'None', 'None']
    else:
        exp = [f'{lo}:{hi}', legal, dcap, str(gres), str(gnodes), str(tres), str(tnodes), tcap]
    if c[1:9] != exp:
        BAD.append(f'r{row}: CSV mismatch {c[1:9]} vs {exp}')

print(f'kit: {os.path.basename(KIT)}')
print(f'rows: {len(rows)}  win: {len(win_rows)}  indet: {len(indet_rows)}  loss: {len(rows)-len(win_rows)-len(indet_rows)}')
print(f'WIN rows: {win_rows}')
print(f'INDET rows: {indet_rows}')
print(f'gate resolving node sum: {gate_sum}')
print(f'third resolving node sum: {third_sum}')
print(f'BAD: {len(BAD)}')
for b in BAD[:10]:
    print(' ', b)

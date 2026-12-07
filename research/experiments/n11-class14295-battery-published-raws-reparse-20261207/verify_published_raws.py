#!/usr/bin/env python3
"""Independent re-derivation of the 216th-host kit (class-14295 segment
1836-1890 battery) from PUBLISHED kit files only: output/raw-gate-passes.txt,
output/raw-third.txt, output/results-gate-14295.csv, input/rNNN.input.csv.
No lane-local state is used. Usage: verify_published_raws.py [kit-dir]
(the kit dir is a clean checkout of
research/experiments/n11-class14295-segment-1836-1890-battery-two-hundred-sixteenth-host).
Checks: 4-pass node-exactness per cap; 15M-INDET->30M escalation rule;
third A/B node-identity (wallS excluded); third-cap derivation (15M third
INDET -> 30M pair); gate-vs-third verdict agreement; input key/legal
agreement; full results-CSV agreement; WIN list and node sums."""
import csv, sys

KIT = sys.argv[1] if len(sys.argv) > 1 else '/home/user/kwork/kit14295'
ROWS = range(1836, 1891)
BAD = []

gate = {}   # row -> cap -> list of pass tuples
for line in open(f'{KIT}/output/raw-gate-passes.txt'):
    line = line.rstrip('\n')
    if not line or line.split(',')[3] != 'replay':
        continue
    p = line.split(',')
    row, cap, pp = int(p[0][1:]), p[1], p[2]
    f = p[4:]  # id,stones,legal,is_or,budget,result,nodes,wall_s,lo,hi
    gate.setdefault(row, {}).setdefault(cap, []).append(
        (pp, f[2], f[3], f[4], int(f[5]), int(f[6]), f[8], f[9]))

third = {}  # row -> cap -> side -> field tuple
for line in open(f'{KIT}/output/raw-third.txt'):
    line = line.rstrip('\n')
    if not line or line.split(',')[3] != 'third':
        continue
    p = line.split(',')
    row, cap, side = int(p[0][1:]), p[1], p[2]
    f = p[4:]  # row,stones,legal,legal2,result,nodes,X,wallS,lo,hi,clean,...
    third.setdefault(row, {}).setdefault(cap, {})[side] = f

csvrows = {}
with open(f'{KIT}/output/results-gate-14295.csv') as fh:
    rd = csv.reader(fh); next(rd)
    for r in rd:
        csvrows[int(r[0])] = r

win_rows, gate_sum, third_sum = [], 0, 0
for row in ROWS:
    caps = gate.get(row, {})
    if '15000000' not in caps or len(caps['15000000']) != 4:
        BAD.append(f'r{row}: 15M passes != 4'); continue
    p15 = caps['15000000']
    fields15 = {(x[1], x[2], x[3], x[4], x[5]) for x in p15}
    if len(fields15) != 1:
        BAD.append(f'r{row}: 15M not node-exact')
    legal, is_or, budget, gres, gnodes = list(fields15)[0][0], list(fields15)[0][1], list(fields15)[0][2], list(fields15)[0][3], list(fields15)[0][4]
    lo, hi = p15[0][6], p15[0][7]
    if gres == 0:
        if '30000000' not in caps or len(caps['30000000']) != 4:
            BAD.append(f'r{row}: INDET@15M but no 30M battery'); continue
        f30 = {(x[1], x[2], x[3], x[4], x[5]) for x in caps['30000000']}
        if len(f30) != 1:
            BAD.append(f'r{row}: 30M not node-exact')
        legal, is_or, budget, gres, gnodes = list(f30)[0]
        dcap = '30000000'
    else:
        dcap = '15000000'
    if gres == 0:
        BAD.append(f'r{row}: INDET at decisive cap'); continue
    # third pair: prefer 30M pair if present, else 15M pair
    tcap = '30000000' if '30000000' in third.get(row, {}) else '15000000'
    t = third.get(row, {}).get(tcap, {})
    if 'A' not in t or 'B' not in t:
        BAD.append(f'r{row}: third pair missing at {tcap}'); continue
    # if a 15M third A exists it must be INDET (runlimit) and 30M must be decisive
    t15 = third.get(row, {}).get('15000000', {})
    if 'A' in t15 and tcap == '30000000' and int(t15['A'][4]) != 0:
        BAD.append(f'r{row}: 15M third A decisive but 30M pair used')
    a, b = t['A'], t['B']
    if a[:7] + a[8:10] != b[:7] + b[8:10]:
        BAD.append(f'r{row}: third A/B not node-identical')
    tres, tnodes = int(a[4]), int(a[5])
    if tcap != dcap and not (tcap == '30000000' and dcap == '15000000'):
        BAD.append(f'r{row}: third cap {tcap} vs gate cap {dcap} unexpected')
    if tres != gres:
        BAD.append(f'r{row}: gate/third verdict mismatch {gres}/{tres}')
    # input.csv key/legal
    inp = open(f'{KIT}/input/r{row}.input.csv').read().strip().split(',')
    if inp[3] != lo or inp[4] != hi or inp[5] != legal:
        BAD.append(f'r{row}: input key/legal mismatch')
    # CSV agreement
    c = csvrows.get(row)
    if not c:
        BAD.append(f'r{row}: no CSV row'); continue
    if c[1] != f'{lo}:{hi}' or c[2] != legal or c[3] != dcap or c[4] != str(gres) \
       or c[5] != str(gnodes) or c[6] != str(tres) or c[7] != str(tnodes) or c[8] != tcap:
        BAD.append(f'r{row}: CSV mismatch ({c[1]},{c[2]},{c[3]},{c[4]},{c[5]},{c[6]},{c[7]},{c[8]}) vs ({lo}:{hi},{legal},{dcap},{gres},{gnodes},{tres},{tnodes},{tcap})')
    if gres == 1:
        win_rows.append(row)
    gate_sum += gnodes
    third_sum += tnodes

print(f'rows checked: {len(csvrows)}')
print(f'WIN rows: {win_rows}')
print(f'gate node sum: {gate_sum}')
print(f'third node sum: {third_sum}')
print(f'BAD: {len(BAD)}')
for b in BAD[:10]:
    print(' ', b)

#!/usr/bin/env python3
"""X2 for the b41 third-party xcheck (0329z-cont session, 2026-12-16).

Independent re-implementation of the b41 partner-ledger comparison
(no published verifier code). Primary sources: the bank kit output,
the partner lane raws (r2026: _n11-210th-class22637-lane, re-read
from the mount), and the evidence kit input files.

Checks:
  - far r30015 gate batteries @15M and @30M: 4 passes each,
    node-exact on replay fields 4-8, == partner gate ledgers
    (15M INDET 90,0,15000000,0,15000000; 30M 90,0,30000000,1,29074428)
  - gate.fields4-8 files == replay values; .done == 30M result
  - partner pre-escalation thirds @15M/@30M are INDEF
    (result=0, runlimit:cap, budget.n 15,000,001 / 30,000,001),
    partner third.done == "0 30000001 30000000 indef"
  - partner escalated third @40M: A/B pair node-identical
    (fields 1-8,10-), result=1 nodes=34,311,625, esc.done agrees
  - far third @40M: A/B pair node-identical and == partner
    escalated third on fields 3-8,10-; third.done agrees
  - cross-implementation verdict agreement (third result=1 ==
    gate 30M result=1); third nodes > gate nodes (ratio ~1.18)
  - key/stones/legal consistency across all ledgers;
    input.csv == printf form; worklist lines lo/hi/legal/class and
    shared s5_index

Verdicts are NOT consumed; result values are per-row engine
results, not board verdicts. The 11x11 empty board remains UNKNOWN.
"""
import os, sys

X = os.path.dirname(os.path.abspath(__file__))
EV = X + '/../evidence'
MOUNT = '/home/user/knowledge/kyouen-research'
BANK = f'{MOUNT}/_n11-pinhorizon41-indefesc-0350z-20261216-bank'
LANE = f'{MOUNT}/_n11-210th-class22637-lane/output'
FAR, PARTNER = 30015, 2026
LO, HI, LEGAL = '1152921504875548672', '16', '90'
ESC_CAP = 40000000
PGATE15 = '90,0,15000000,0,15000000'
PGATE30 = '90,0,30000000,1,29074428'

def replay_f(path):
    for line in open(path):
        if line.startswith('replay,'):
            return line.rstrip('\n').split(',')
    raise ValueError('no replay line ' + path)

def third_f(path):
    return open(path).read().rstrip('\n').split(',')

ok = bad = 0
def ck(name, cond, detail=''):
    global ok, bad
    if cond:
        ok += 1
    else:
        bad += 1
        print(f'BAD {name} | {detail}')

for bat, pexp in ((15000000, PGATE15), (30000000, PGATE30)):
    f48 = [replay_f(f'{BANK}/r{FAR}.{bat}.pp{i}.out')[3:8] for i in (1, 2, 3, 4)]
    ck(f'X2 far gate {bat} pp1-4 node-exact', all(g == f48[0] for g in f48), str(f48))
    ck(f'X2 far gate {bat} == partner ledger', ','.join(f48[0]) == pexp,
       ','.join(f48[0]))
    ck(f'X2 gate.{bat}.fields4-8 file == replay', 
       open(f'{BANK}/r{FAR}.gate.{bat}.fields4-8').read().strip() == ','.join(f48[0]))
    p48 = [replay_f(f'{LANE}/r{PARTNER}.{bat}.pp{i}.out')[3:8] for i in (1, 2, 3, 4)]
    ck(f'X2 partner gate {bat} pp1-4 node-exact', all(g == p48[0] for g in p48))
    ck(f'X2 partner gate {bat} == pinned ledger', ','.join(p48[0]) == pexp,
       ','.join(p48[0]))
    # key/legal consistency per battery
    rep = replay_f(f'{BANK}/r{FAR}.{bat}.pp1.out')
    ck(f'X2 far gate {bat} key == {LO}:{HI}', rep[9] == LO and rep[10] == HI)
    ck(f'X2 far gate {bat} stones/legal == 5/{LEGAL}', rep[2] == '5' and rep[3] == LEGAL)

ck('X2 far .done == "1 29074428 30000000"',
   open(f'{BANK}/r{FAR}.done').read().strip() == '1 29074428 30000000')
ck('X2 partner .done == "1 29074428 30000000"',
   open(f'{LANE}/r{PARTNER}.done').read().strip() == '1 29074428 30000000')

for cap, budget_n in ((15000000, '15000001'), (30000000, '30000001')):
    pt = third_f(f'{LANE}/r{PARTNER}.third.A.{cap}')
    ck(f'X2 partner pre-esc third @{cap} INDEF (result=0)',
       pt[5] == '0' and pt[6] == budget_n and 'runlimit:cap' in pt[11], str(pt[:12]))
    ck(f'X2 partner pre-esc third @{cap} key == {LO}:{HI}', pt[9] == LO and pt[10] == HI)
ck('X2 partner third.done == "0 30000001 30000000 indef"',
   open(f'{LANE}/r{PARTNER}.third.done').read().strip() == '0 30000001 30000000 indef')

EA = third_f(f'{BANK}/r{PARTNER}.third.A.{ESC_CAP}')
EB = third_f(f'{BANK}/r{PARTNER}.third.B.{ESC_CAP}')
PAIR = list(range(0, 8)) + list(range(9, 15))
MATCH = list(range(2, 8)) + list(range(9, 15))
def fj(v):
    return ','.join(v[i] for i in range(len(v)) if i != 8)
ck('X2 partner esc third A/B pair-identical (f1-8,10-)', fj(EA) == fj(EB))
ck('X2 partner esc third resolved (result=1 nodes=34311625)',
   EA[5] == '1' and EA[6] == '34311625', str(EA[:8]))
ck('X2 partner esc.done == "1 34311625 40000000 pair-identical"',
   open(f'{BANK}/r{PARTNER}.third.esc.done').read().strip() == '1 34311625 40000000 pair-identical')
ck('X2 partner esc third key == far key', EA[9] == LO and EA[10] == HI)
ck('X2 partner esc third no runlimit (clean)', 'runlimit' not in EA[11])

A = third_f(f'{BANK}/r{FAR}.third.A.{ESC_CAP}')
B = third_f(f'{BANK}/r{FAR}.third.B.{ESC_CAP}')
ck('X2 far third A/B pair-identical (f1-8,10-)', fj(A) == fj(B))
ck('X2 far third == partner esc third (f3-8,10-)',
   ','.join(A[i] for i in MATCH) == ','.join(EA[i] for i in MATCH),
   ','.join(A[i] for i in MATCH)[:60])
ck('X2 far third.done == "1 34311625 40000000 pair-identical"',
   open(f'{BANK}/r{FAR}.third.done').read().strip() == '1 34311625 40000000 pair-identical')
ck('X2 far third key == far gate key', A[9] == LO and A[10] == HI)
ck('X2 far third stones/legal == 5/90/90', A[2] == '5' and A[3] == LEGAL and A[4] == LEGAL)

ck('X2 cross-impl verdict agreement (third=1 == gate30=1)',
   EA[5] == '1' == PGATE30.split(',')[3])
ratio = int(EA[6]) / int(PGATE30.split(',')[4])
ck('X2 third/gate node ratio in [1.10, 1.30] (predicted ~1.19)',
   1.10 <= ratio <= 1.30, f'{ratio:.3f}')

inp = open(f'{EV}/b41kit/input/r{FAR}.input.csv').read()
ck('X2 input.csv == printf form',
   inp == f'target,0,5,{LO},{HI},{LEGAL},0,0,0,0,0\n', repr(inp))
for r, cls in ((PARTNER, '22637'), (FAR, '22309')):
    wl = open(f'{EV}/b41kit/input/worklist-lines-for-r{r}.txt').read().strip().split(',')
    ck(f'X2 r{r} worklist line lo/hi/legal/class',
       wl[2] == LO and wl[3] == HI and wl[4] == LEGAL and wl[5] == cls, str(wl[:6]))
ck('X2 both worklist lines share s5_index 719957',
   open(f'{EV}/b41kit/input/worklist-lines-for-r{PARTNER}.txt').read().split(',')[1] == '719957'
   and open(f'{EV}/b41kit/input/worklist-lines-for-r{FAR}.txt').read().split(',')[1] == '719957')

print()
if bad:
    print(f'X2PARTNER41_BAD checks={ok} BAD={bad}')
    sys.exit(1)
print(f'X2PARTNER41_OK checks={ok} BAD=0')
sys.exit(0)

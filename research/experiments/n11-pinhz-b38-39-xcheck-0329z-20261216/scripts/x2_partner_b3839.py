#!/usr/bin/env python3
"""X2 for the b38/b39 third-party xcheck (0329z session, 2026-12-16).

Independent re-implementation of the partner-ledger comparison (no
published verifier code): re-reads the partner lane raws
(r740: _n11-150th-class31600-lane, r1749: _n11-173rd-class6040-lane)
and the bank kit outputs, and checks:

  - far gate pp1-4 node-exact (replay fields 4-8) and identical to
    the partner gate ledger, same for the partner's own pp1-4
  - gate.fields4-8 file == replay fields 4-8
  - far third A/B pair node-identical on fields 1-8,10- (wallS
    excluded) and == partner third ledger on fields 3-8,10-
  - .done == gate result/nodes/budget; .third.done == third
    result/nodes/cap/pair-identical; partner .third.done agrees
  - gate result=1 with nodes<=budget; third nodes<=cap
  - key (lo:hi) and stones/legal consistency across gate/third/
    partner ledgers; input.csv == printf form; worklist line fields

Verdicts are NOT consumed; result values are per-row df-pn gate
results, not board verdicts. The 11x11 empty board remains UNKNOWN.
"""
import os, sys

X = os.path.dirname(os.path.abspath(__file__))
EV = X + '/../evidence'
MOUNT = '/home/user/knowledge/kyouen-research'

KITS = {
    'b38': ('_n11-pinhorizon38-crosscap-0322z-20261216-bank', 'b38kit'),
    'b39': ('_n11-pinhorizon39-crosscap-0333z-20261216-bank', 'b39kit'),
}
LANES = {'740': '_n11-150th-class31600-lane', '1749': '_n11-173rd-class6040-lane'}
ROWS = {
    'b38': [(30418, '740', '1152921505160503296', '32768', '78'),
            (49628, '740', '1152921505160503296', '32768', '78')],
    'b39': [(39243, '1749', '1155314041908887552', '132', '91'),
            (56312, '1749', '1155314041908887552', '132', '91')],
}

def replay_fields(path):
    for line in open(path):
        if line.startswith('replay,'):
            f = line.rstrip('\n').split(',')
            # id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
            return f
    raise ValueError('no replay line ' + path)

def third_fields(path):
    return open(path).read().rstrip('\n').split(',')

ok = bad = 0
def ck(name, cond, detail=''):
    global ok, bad
    if cond:
        ok += 1
    else:
        bad += 1
        print(f'BAD {name} | {detail}')

for tag, (bank, evkit) in KITS.items():
    OUT = f'{MOUNT}/{bank}'
    IN = f'{EV}/{evkit}/input'
    for far, part, lo, hi, legal in ROWS[tag]:
        lane = f'{MOUNT}/{LANES[part]}/output'
        fgate = [replay_fields(f'{OUT}/r{far}.15000000.pp{i}.out')[3:8] for i in (1, 2, 3, 4)]
        ck(f'X2 r{far}: far gate pp1-4 node-exact', all(g == fgate[0] for g in fgate), str(fgate))
        pgate = [replay_fields(f'{lane}/r{part}.15000000.pp{i}.out')[3:8] for i in (1, 2, 3, 4)]
        ck(f'X2 r{far}: partner gate pp1-4 node-exact', all(g == pgate[0] for g in pgate), str(pgate))
        ck(f'X2 r{far}: far gate == partner gate (fields4-8)', fgate[0] == pgate[0],
           f'{fgate[0]} vs {pgate[0]}')
        ck(f'X2 r{far}: gate.fields4-8 file == replay f4-8',
           open(f'{OUT}/r{far}.gate.fields4-8').read().strip() == ','.join(fgate[0]))
        rep = replay_fields(f'{OUT}/r{far}.15000000.pp1.out')
        prep = replay_fields(f'{lane}/r{part}.15000000.pp1.out')
        A = third_fields(f'{OUT}/r{far}.third.A.30000000')
        B = third_fields(f'{OUT}/r{far}.third.B.30000000')
        PA = third_fields(f'{lane}/r{part}.third.A.30000000')
        PB = third_fields(f'{lane}/r{part}.third.B.30000000')
        ck(f'X2 r{far}: far third A/B pair-identical (f1-8,10-)',
           ','.join(A[:8] + A[9:]) == ','.join(B[:8] + B[9:]), A[8] + ' vs ' + B[8])
        ck(f'X2 r{far}: partner third pair-identical',
           ','.join(PA[:8] + PA[9:]) == ','.join(PB[:8] + PB[9:]))
        ck(f'X2 r{far}: far third == partner third (f3-8,10-)',
           ','.join(A[2:8] + A[9:]) == ','.join(PA[2:8] + PA[9:]),
           ','.join(A[2:8] + A[9:]) + ' vs ' + ','.join(PA[2:8] + PA[9:]))
        td = open(f'{OUT}/r{far}.third.done').read().split()
        ptd = open(f'{lane}/r{part}.third.done').read().split()
        ck(f'X2 r{far}: third.done res/nodes == A ledger',
           td[:2] == [A[5], A[6]] and td[2:] == ['30000000', 'pair-identical'], str(td))
        ck(f'X2 r{far}: partner third.done res/nodes agree', ptd[:2] == [A[5], A[6]], str(ptd))
        dn = open(f'{OUT}/r{far}.done').read().split()
        ck(f'X2 r{far}: .done == gate result/nodes/budget',
           dn == [fgate[0][3], fgate[0][4], fgate[0][2]], str(dn))
        ck(f'X2 r{far}: gate result=1 budget=15M nodes<=budget',
           fgate[0][2] == '15000000' and fgate[0][3] == '1' and int(fgate[0][4]) <= 15000000)
        ck(f'X2 r{far}: third cap=30M nodes<=cap',
           int(A[6]) <= 30000000 and int(A[7]) <= 30000000)
        ck(f'X2 r{far}: gate key lo/hi == expected', rep[9] == lo and rep[10] == hi,
           rep[9] + ':' + rep[10])
        ck(f'X2 r{far}: gate stones/legal == 5/{legal}', rep[2] == '5' and rep[3] == legal)
        ck(f'X2 r{far}: third key lo/hi == gate key', A[9] == rep[9] and A[10] == rep[10])
        ck(f'X2 r{far}: third stones/legal == gate', A[2] == rep[2] and A[3] == rep[3])
        ck(f'X2 r{far}: partner replay key identical', prep[9] == lo and prep[10] == hi)
        ck(f'X2 r{far}: partner third key identical', PA[9] == lo and PA[10] == hi)
        inp = open(f'{IN}/r{far}.input.csv').read()
        ck(f'X2 r{far}: input.csv == printf form',
           inp == f'target,0,5,{lo},{hi},{legal},0,0,0,0,0\n', repr(inp))
        wl = open(f'{IN}/worklist-lines-for-r{far}.txt').read().strip().split(',')
        ck(f'X2 r{far}: worklist line contains lo/hi/legal',
           lo in wl and hi in wl and legal in wl)

print()
if bad:
    print(f'X2PARTNER3839_BAD checks={ok} BAD={bad}')
    sys.exit(1)
print(f'X2PARTNER3839_OK checks={ok} BAD=0')
sys.exit(0)

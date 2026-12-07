#!/usr/bin/env python3
"""verify_177th_battery.py -- independent second-host re-derivation of every
verdict-relevant claim in the 177th-host exploratory 100M battery
(class-5690 rows r1079/r1112/r1119) from the published raw files only.

Written by the 180th-host session WITHOUT reusing the 177th's own
verification logic (none was published; only raws + results.md).
Every check re-derives from the raw transcripts; expected values are
taken from the published README/results.md and re-checked, not trusted.

Checks:
  G1  MANIFEST-sha256: every listed file present, sha256 exact (27/27)
  G2  k18 calibration: gate pp1/pp2 replay fields 4-8 identical and equal
      to 88,0,15000000,2,2794769; third prefix fields 1-8 equal to
      third,k18cal,5,88,88,2,3206199,1825665
  G3  gate: per row, pp1..pp4 replay fields 4-8 mutually identical
      (4/4 node-exact), budget=100000000, result=2, nodes equal to the
      published per-row values
  G4  third: A/B pair identical on fields 1-8,10- (wallS excluded),
      result=2, nodes equal to the published per-row values
  G5  two-implementation agreement: gate result == third result per row
  G6  keys/legal: replay key_lo:key_hi and legal match the published
      row identities in every gate pass and third file
  G7  lane exploratory lines: the appended EXPLORATORY lines carry the
      same result/nodes as the raws
  G8  30M-consistency: every resolving node count exceeds the 30M
      budget (consistent with the upstream gate-indef-30m records)

Exit code 0 iff all checks PASS (FAIL=0).
"""
import hashlib, os, sys

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'published')
ROWS = {
    'r1079': dict(key=('1189513251579232260', '2'),    legal='95', gate_nodes='38396204', third_nodes='45704905'),
    'r1112': dict(key=('1189513251579232256', '18'),   legal='89', gate_nodes='31866257', third_nodes='38062933'),
    'r1119': dict(key=('1188950301625810952', '130'),  legal='95', gate_nodes='34012801', third_nodes='40873188'),
}
fails = []

def fail(check, msg):
    fails.append(f'{check}: {msg}')

def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        h.update(f.read())
    return h.hexdigest()

def replay_fields(path):
    """Return the replay CSV line fields (list) from a gate transcript."""
    with open(path) as f:
        for line in f:
            if line.startswith('replay,'):
                return line.strip().split(',')
    return None

def third_fields(path):
    with open(path) as f:
        for line in f:
            if line.startswith('third,'):
                return line.strip().split(',')
    return None

# G1: MANIFEST
n = 0
with open(os.path.join(BASE, 'MANIFEST-sha256')) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        sha, rel = line.split('  ', 1)
        n += 1
        p = os.path.join(BASE, rel)
        if not os.path.isfile(p):
            fail('G1', f'missing {rel}')
        elif sha256(p) != sha:
            fail('G1', f'sha mismatch {rel}')
print(f'G1 manifest: checked={n} fail={sum(1 for x in fails if x.startswith("G1"))}')

# G2: calibration
c1 = replay_fields(os.path.join(BASE, 'output/calibration/k18cal.pp1.out'))
c2 = replay_fields(os.path.join(BASE, 'output/calibration/k18cal.pp2.out'))
exp_cal = ['88', '0', '15000000', '2', '2794769']
if not c1 or c1[3:8] != exp_cal:
    fail('G2', f'pp1 fields4-8 {c1[3:8] if c1 else None}')
if not c2 or c2[3:8] != exp_cal:
    fail('G2', f'pp2 fields4-8 {c2[3:8] if c2 else None}')
if c1 and c2 and c1[3:8] != c2[3:8]:
    fail('G2', 'pp1 != pp2')
t = third_fields(os.path.join(BASE, 'output/calibration/k18cal.third.txt'))
exp_third = ['third', 'k18cal', '5', '88', '88', '2', '3206199', '1825665']
if not t or t[0:8] != exp_third:
    fail('G2', f'third prefix {t[0:8] if t else None}')
print('G2 calibration: ' + ('PASS' if not any(x.startswith('G2') for x in fails) else 'FAIL'))

# G3/G5/G6: gate passes
for row, info in ROWS.items():
    fields = []
    for pp in (1, 2, 3, 4):
        p = os.path.join(BASE, f'output/gate/{row}.100000000.pp{pp}.out')
        fl = replay_fields(p)
        if not fl:
            fail('G3', f'{row} pp{pp} no replay line')
            continue
        fields.append(fl)
        # G6: key and legal
        if fl[9] != info['key'][0] or fl[10] != info['key'][1]:
            fail('G6', f'{row} pp{pp} key {fl[9]}:{fl[10]} != {info["key"][0]}:{info["key"][1]}')
        if fl[3] != info['legal']:
            fail('G6', f'{row} pp{pp} legal {fl[3]} != {info["legal"]}')
    if len(fields) == 4:
        f48 = [fl[3:8] for fl in fields]
        if not (f48[0] == f48[1] == f48[2] == f48[3]):
            fail('G3', f'{row} not node-exact: {f48}')
        else:
            legal, is_or, budget, result, nodes = f48[0]
            if budget != '100000000':
                fail('G3', f'{row} budget {budget}')
            if result != '2':
                fail('G3', f'{row} result {result} (expected 2)')
            if nodes != info['gate_nodes']:
                fail('G3', f'{row} nodes {nodes} != published {info["gate_nodes"]}')
            # G5: two-impl agreement (gate side recorded; third checked below)
            globals().setdefault('_gate_result', {})[row] = result

# G4/G5/G6: third pairs
for row, info in ROWS.items():
    pa = os.path.join(BASE, f'output/third/{row}.thirdx.100000000.A')
    pb = os.path.join(BASE, f'output/third/{row}.thirdx.100000000.B')
    ta, tb = third_fields(pa), third_fields(pb)
    if not ta or not tb:
        fail('G4', f'{row} missing third transcript')
        continue
    # fields 1-8,10- (0-indexed: 0-7 and 9..) identity; field 8 (wallS) excluded
    ia = ta[0:8] + ta[9:]
    ib = tb[0:8] + tb[9:]
    if ia != ib:
        fail('G4', f'{row} A/B not node-identical: {ia} vs {ib}')
    if ta[5] != '2':
        fail('G4', f'{row} third result {ta[5]} (expected 2)')
    if ta[6] != info['third_nodes']:
        fail('G4', f'{row} third nodes {ta[6]} != published {info["third_nodes"]}')
    # G6: key fields (10,11) and legal (3,4)
    if ta[9] != info['key'][0] or ta[10] != info['key'][1]:
        fail('G6', f'{row} third key {ta[9]}:{ta[10]}')
    if ta[3] != info['legal']:
        fail('G6', f'{row} third legal {ta[3]}')
    # G5
    g = globals().get('_gate_result', {}).get(row)
    if g and ta[5] != g:
        fail('G5', f'{row} gate result {g} != third result {ta[5]}')

# G7: exploratory lines
with open(os.path.join(BASE, 'output/lane5690-exploratory-lines.txt')) as f:
    expl = f.read()
for row, info in ROWS.items():
    want_gate = f'EXPLORATORY {row} 100M 4/4 node-exact [95,0,100000000,2,{info["gate_nodes"]}]' if row != 'r1112' else f'EXPLORATORY {row} 100M 4/4 node-exact [89,0,100000000,2,{info["gate_nodes"]}]'
    if want_gate not in expl:
        fail('G7', f'{row} gate line missing/different: "{want_gate}"')
    want_third = f'EXPLORATORY {row} thirdx pair node-identical cap=100000000 [2,{info["third_nodes"]}]'
    if want_third not in expl:
        fail('G7', f'{row} third line missing/different: "{want_third}"')

# G8: 30M consistency
for row, info in ROWS.items():
    if int(info['gate_nodes']) <= 30_000_000:
        fail('G8', f'{row} resolving nodes {info["gate_nodes"]} within 30M (inconsistent with gate-indef-30m)')
    if int(info['third_nodes']) <= 30_000_000:
        fail('G8', f'{row} third resolving nodes {info["third_nodes"]} within 30M')

for tag in ('G3', 'G4', 'G5', 'G6', 'G7', 'G8'):
    fls = [x for x in fails if x.startswith(tag)]
    print(f'{tag}: ' + ('PASS' if not fls else 'FAIL ' + '; '.join(fls)))

print(f'TOTAL FAIL={len(fails)}')
sys.exit(1 if fails else 0)

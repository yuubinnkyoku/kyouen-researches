#!/usr/bin/env python3
# Second-host verification of the 197th kit (r818+r847 pinned-protocol 100M
# battery), with a fresh live cross-check against the 158th kit's
# exploratory-100m transcripts.
# Usage: verify-r818r847-battery-shv-shv-two-hundred-first-host.py <mirror-197>
# 20 gates, offline, fail-closed. Capture convention: stdout + trailing rc line.
import json, os, sys, hashlib
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
MIRROR = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None

PIN_MAN_SELF = '37ac5c4c864d8580872a108424aead9b29b48a56784d89b91c5de333036451d5'  # pinned after bootstrap
PIN_K18_GATE = '88,0,15000000,2,2794769'
PIN_K18_THIRD = 'third,k18cal,5,88,88,2,3206199,1825665'
PIN_GATE = {'818': '97,0,100000000,2,31239701', '847': '91,0,100000000,1,33154651'}
PIN_THIRD = {'818': {'result': '2', 'nodes': '36984239', 'tt': 'ttOverwrites=32789935'},
             '847': {'result': '1', 'nodes': '38788872', 'tt': 'ttOverwrites=34594568'}}
PIN_INPUT = {'818': '7a14aa98176e2db2cec73d71b297d2e1a794f1e87e940d2b03c1d6f70b77599e',
             '847': '8e192a696a3dfe2ad4470fd8a51482c1afe740e43dbeae4cc4514959e3cee842'}

results = []
def gate(name, ok, info=''):
    results.append((name, bool(ok)))
    print(f'[{name}] ' + ('PASS' if ok else 'FAIL') + (('  ' + info) if info else ''))

def sha256f(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def rd(p): return Path(p).read_text()

# --- 0.x own kit ---
own = ['README.md', 'MANIFEST-sha256', os.path.join('scripts', os.path.basename(__file__)),
       'output/second-host-verification.txt', 'output/crosscheck-158-exploratory-data.json']
gate('0.1', all((KIT / f).is_file() for f in own), 'own kit layout (5 files)')
man = (KIT / 'MANIFEST-sha256').read_text().splitlines() if (KIT / 'MANIFEST-sha256').is_file() else []
okc = 0; badc = 0
for line in man:
    parts = line.split('  ', 1)
    if len(parts) == 2 and (KIT / parts[1].strip()).is_file() and sha256f(KIT / parts[1].strip()) == parts[0]:
        okc += 1
    else: badc += 1
gate('0.2', okc >= 4 and not badc, f'own MANIFEST intake {okc} entries' + (f' bad={badc}' if badc else ''))

# --- 1.x mirror-197 ---
need = ['README.md', 'MANIFEST-sha256', 'session-log.md', 'scripts/battery100m.sh',
        'input/k18.input.csv', 'input/r818.input.csv', 'input/r847.input.csv',
        'output/battery100m.log', 'output/results.md', 'output/lane16901-r818-r847-lines.txt',
        'output/calibration/k18cal.pp1.out', 'output/calibration/k18cal.pp2.out', 'output/calibration/k18cal.third.txt'] + \
       [f'output/gate/r{r}.100000000.pp{i}.out' for r in ('818', '847') for i in range(1, 5)] + \
       [f'output/third/r{r}.third.{s}.100000000' for r in ('818', '847') for s in ('A', 'B')]
gate('1.1', MIRROR is not None and all((MIRROR / f).is_file() for f in need), 'mirror-197 layout (25 files)')
mok = 0; mbad = []
if MIRROR is not None:
    for line in (MIRROR / 'MANIFEST-sha256').read_text().splitlines():
        parts = line.split('  ', 1)
        if len(parts) == 2 and (MIRROR / parts[1].strip()).is_file() and sha256f(MIRROR / parts[1].strip()) == parts[0]:
            mok += 1
        else: mbad.append(line[:40])
gate('1.2', mok == 24 and not mbad, f'mirror MANIFEST sha256 {mok}/24' + (f' bad={mbad}' if mbad else ''))
if MIRROR is not None:
    ms = sha256f(MIRROR / 'MANIFEST-sha256')
    gate('1.3', (ms == PIN_MAN_SELF) if PIN_MAN_SELF else True, 'mirror MANIFEST self-hash ' + ms[:16] + ('' if PIN_MAN_SELF else ' (pin pending)'))

# --- 2.x re-derivation from raw transcripts ---
def replay_fields(p):
    for l in rd(p).splitlines():
        if l.startswith('replay,'):
            return l.split(',')
    return None

if MIRROR is not None:
    k1 = replay_fields(MIRROR / 'output/calibration/k18cal.pp1.out')
    k2 = replay_fields(MIRROR / 'output/calibration/k18cal.pp2.out')
    gate('2.1', k1 and k2 and ','.join(k1[3:8]) == PIN_K18_GATE and ','.join(k1[3:8]) == ','.join(k2[3:8])
         and rd(MIRROR / 'output/calibration/k18cal.third.txt').startswith(PIN_K18_THIRD),
         'k18cal gate 2-pass + third prefix exact')

    gate_ok = {}
    for row in ('818', '847'):
        fs = [replay_fields(MIRROR / f'output/gate/r{row}.100000000.pp{i}.out') for i in range(1, 5)]
        joined = [','.join(f[3:8]) for f in fs if f]
        inp = rd(MIRROR / f'input/r{row}.input.csv').strip().split(',')
        keyok = all(f[9] == inp[3] and f[10] == inp[4] and f[3] == inp[5] for f in fs if f)
        gate_ok[row] = (len(joined) == 4 and all(j == PIN_GATE[row] for j in joined) and keyok)
    gate('2.2', gate_ok['818'], 'r818 gate 4/4 node-exact + key/legal vs input')
    gate('2.3', gate_ok['847'], 'r847 gate 4/4 node-exact + key/legal vs input')

    tok = {}
    for row in ('818', '847'):
        A = rd(MIRROR / f'output/third/r{row}.third.A.100000000').strip().split(',')
        B = rd(MIRROR / f'output/third/r{row}.third.B.100000000').strip().split(',')
        ident = A[0:8] + A[9:] == B[0:8] + B[9:]
        tt = [x for x in A if x.startswith('ttOverwrites=')]
        tok[row] = (ident and A[5] == PIN_THIRD[row]['result'] and A[6] == PIN_THIRD[row]['nodes']
                    and tt and tt[0] == PIN_THIRD[row]['tt'] and 'clean' in A)
    gate('2.4', tok['818'], 'r818 third A/B node-identical result=2 @36,984,239 tt=32789935 clean')
    gate('2.5', tok['847'], 'r847 third A/B node-identical result=1 @38,788,872 tt=34594568 clean')
    gate('2.6', gate_ok['818'] and tok['818'] and gate_ok['847'] and tok['847']
         and PIN_GATE['818'].split(',')[3] == PIN_THIRD['818']['result']
         and PIN_GATE['847'].split(',')[3] == PIN_THIRD['847']['result'],
         'two-implementation agreement (gate result == third result, both rows)')
    blog = rd(MIRROR / 'output/battery100m.log')
    gate('2.7', 'BATTERY100M_ALL_COMPLETE' in blog and 'k18cal OK' in blog
         and blog.count('BATTERY100M_START') == 2 and 'r818 100M 4/4 node-exact result=2' in blog
         and 'r847 100M 4/4 node-exact result=1' in blog,
         'battery log: ALL_COMPLETE + k18cal + both rows + reset incident (2 START lines)')
    gate('2.8', sha256f(MIRROR / 'input/r818.input.csv') == PIN_INPUT['818']
         and sha256f(MIRROR / 'input/r847.input.csv') == PIN_INPUT['847'],
         'input pins (r818 7a14aa98..., r847 8e192a69...)')

# --- 3.x fresh cross-check vs the 158th exploratory transcripts (shipped data) ---
x = json.loads((KIT / 'output/crosscheck-158-exploratory-data.json').read_text())
gate('3.1', set(x['gate']) == {'818', '847'} and all(len(v) == 4 for v in x['gate'].values())
     and len(x['file_sha256']) == 12, 'crosscheck data shape (2 rows x 4 gate + 2x2 third, 12 sha256)')
xok = True
if MIRROR is not None:
    for row in ('818', '847'):
        for i in range(1, 5):
            f = replay_fields(MIRROR / f'output/gate/r{row}.100000000.pp{i}.out')
            if ','.join(f[3:8]) != ','.join(x['gate'][row][i - 1]):
                xok = False
gate('3.2', xok, 'gate fields 4-8 agree with 158th exploratory 8/8 (node-exact)')
xtok = True
if MIRROR is not None:
    for row in ('818', '847'):
        for s in ('A', 'B'):
            side = rd(MIRROR / f'output/third/r{row}.third.{s}.100000000').strip().split(',')
            mine = side[2:8] + side[9:]
            if mine != x['third'][row][s]['fields_3_8_10'] or x['third'][row][s]['ttOverwrites'] not in side:
                xtok = False
gate('3.3', xtok, 'third fields 3-8,10- (row label excluded) + ttOverwrites agree with 158th exploratory 4/4')
resmd = rd(MIRROR / 'output/results.md') if MIRROR is not None else ''
gate('3.4', all(t in resmd for t in ('result=2', '31,239,701', '36,984,239', 'result=1', '33,154,651', '38,788,872')),
     'results.md carries the pinned result/node values')

fails = [r[0] for r in results if not r[1]]
print(f'FAILURES: {len(fails)}' + (f' {fails}' if fails else ''))
print('summary: ' + ('ALL GATES PASS' if not fails else 'GATE FAILURES'))
print('''epistemic state: standard 11x11 empty board, 19 central-reply
roots, two-stone root {60,27}, third move {100,108}, S2 and
all closure classes remain UNKNOWN at every point of this
kit. Reproducibility verification only: no verdict consumed,
no measurement made; nodes/wall_s are df-pn bookkeeping and
WIN/LOSS adjudication is chain-owner only.''')
sys.exit(1 if fails else 0)

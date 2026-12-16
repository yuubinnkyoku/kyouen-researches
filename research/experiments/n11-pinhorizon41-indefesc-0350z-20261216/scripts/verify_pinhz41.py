#!/usr/bin/env python3
"""PINHZ41 verifier: batch 41 INDEF-third escalation + far-row dup pin
(0315z cont., 2026-12-16).

Verifies the staged kit research/experiments/n11-pinhorizon41-indefesc
-0350z-20261216 against PRIMARY sources only:
  - kit output/ (bank copy: partner escalation 3 files + far row
    2 gate batteries + far third pair + measure.log)
  - partner lane raws on the knowledge mount (210th class-22637 lane,
    re-read independently)
  - the pinned probe worklist
  - the kit script measure_pinhz41.sh (sha256-pinned)
No table input. Protocol: partner third-cap escalation ladder
(40M/60M, first third-cap escalation in the pin-horizon program,
disclosed in the claim); far-row gate 15M + 30M batteries node-exact
on replay fields 4-8 == partner gate ledgers; far-row third A/B pair
at the escalation cap node-identical on fields 1-8,10- (wallS
excluded) == partner escalated third (fields 3-8,10-). Verdicts are
NOT consumed; 11x11 empty board remains UNKNOWN."""
import hashlib, os, re, sys, glob

MOUNT = '/home/user/knowledge/kyouen-research'
KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = KIT + '/output'
DRV = KIT + '/scripts/measure_pinhz41.sh'
WORKLIST = MOUNT + '/_n11-154th-class23482-lane/input/probe-worklist.csv'

checks = []
def ck(name, cond, detail=''):
    checks.append((name, bool(cond), detail))
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + detail if detail else ''))

# ---------- rows under test ----------
PARTNER = 2026   # class 22637, 210th lane
FAR     = 30015  # class 22309, UNSTAGED before this batch
LO, HI, LEGAL = '1152921504875548672', '16', '90'
ESC_CAP = 40000000
PGATE15 = '90,0,15000000,0,15000000'
PGATE30 = '90,0,30000000,1,29074428'
# pinned facts (published on main before verification):
CLAIM_COMMIT_UTC = '2026-12-16T03:51:47Z'   # 715c1da2 (get_commit)
START_UTC        = '2026-12-16 03:52:13'    # measure.log PINHZ41_START
DRV_SHA256 = 'b2f08caf2555f3ae939ca79bd34f75c9d61115ea6351afd6d569ec4a22c0887a'
BIN_SHA256 = '36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb'
TJS_SHA256 = '08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998'

def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(65536), b''):
            h.update(b)
    return h.hexdigest()

def partner_files(pid):
    return sorted(f[len(MOUNT) + 1:] for f in glob.glob(MOUNT + '/_n11-*-lane/output/r%d.*' % pid))

def replay_f48(path):
    lines = [l for l in open(path) if l.startswith('replay,')]
    return lines[0].rstrip('\n').split(',')[3:8] if len(lines) == 1 else None

def third_vals(path):
    return open(path).read().rstrip('\n').split(',')

def f_join(v, fields):
    return ','.join(v[i] for i in fields if i < len(v))

PAIR_FIELDS = list(range(0, 8)) + list(range(9, 15))   # fields 1-8,10- (wallS=idx8 excluded; 15 fields total)
MATCH_FIELDS = list(range(2, 8)) + list(range(9, 15))  # fields 3-8,10- (row id idx1, wallS idx8 excluded)

# ---------- A. inventory ----------
expected = {'measure.log',
            'r2026.third.A.%d' % ESC_CAP, 'r2026.third.B.%d' % ESC_CAP,
            'r2026.third.esc.done'}
for i in (1, 2, 3, 4):
    expected.add('r%d.15000000.pp%d.out' % (FAR, i))
    expected.add('r%d.15000000.pp%d.err' % (FAR, i))
    expected.add('r%d.30000000.pp%d.out' % (FAR, i))
    expected.add('r%d.30000000.pp%d.err' % (FAR, i))
expected |= {'r%d.gate.15000000.fields4-8' % FAR, 'r%d.gate.30000000.fields4-8' % FAR,
             'r%d.done' % FAR,
             'r%d.third.A.%d' % (FAR, ESC_CAP), 'r%d.third.B.%d' % (FAR, ESC_CAP),
             'r%d.third.done' % FAR}
actual = set(os.listdir(OUT))
ck('A: output inventory exact (%d files)' % len(expected), actual == expected,
   'extra=%s missing=%s' % (sorted(actual - expected)[:3], sorted(expected - actual)[:3]))
ck('A: no conflict/mismatch marker files',
   not [f for f in actual if 'CONFLICT' in f or 'NOT_NODE_EXACT' in f or 'MISMATCH' in f])
ck('A: no 60M ladder files (resolved at 40M)',
   not [f for f in actual if '60000000' in f])

# ---------- B. far-row outputs ----------
for bat, pexp in ((15000000, PGATE15), (30000000, PGATE30)):
    f48s = []
    for i in (1, 2, 3, 4):
        o = '%s/r%d.%d.pp%d.out' % (OUT, FAR, bat, i)
        e = '%s/r%d.%d.pp%d.err' % (OUT, FAR, bat, i)
        body = open(o).read()
        ck('B r%d %dM pp%d: replay_done + single replay line' % (FAR, bat // 1000000, i),
           '# replay_done' in body and len([l for l in body.splitlines() if l.startswith('replay,')]) == 1)
        ck('B r%d %dM pp%d: stderr empty' % (FAR, bat // 1000000, i), os.path.getsize(e) == 0)
        f48s.append(replay_f48(o))
    ck('B r%d: gate %dM 4/4 node-exact (fields 4-8)' % (FAR, bat),
       f48s[0] is not None and f48s[0] == f48s[1] == f48s[2] == f48s[3], 'got %s' % f48s[0])
    far_gate = ','.join(f48s[0]) if f48s[0] else ''
    ck('B r%d: gate.%d.fields4-8 == gate value' % (FAR, bat),
       open('%s/r%d.gate.%d.fields4-8' % (OUT, FAR, bat)).read().strip() == far_gate)
    ck('B r%d: gate %dM == partner ledger' % (FAR, bat), far_gate == pexp,
       'far=%s partner=%s' % (far_gate, pexp))
res30, nodes30 = PGATE30.split(',')[3], PGATE30.split(',')[4]
ck('B r%d: .done == "1 29074428 30000000"' % FAR,
   open('%s/r%d.done' % (OUT, FAR)).read().strip() == '1 29074428 30000000')

A = third_vals('%s/r%d.third.A.%d' % (OUT, FAR, ESC_CAP))
B = third_vals('%s/r%d.third.B.%d' % (OUT, FAR, ESC_CAP))
ck('B r%d: third A/B prefix + result field' % FAR,
   A[0] == 'third' and B[0] == 'third' and A[5] in ('1', '2') and B[5] in ('1', '2'))
ck('B r%d: third pair node-identical (fields 1-8,10-)' % FAR,
   f_join(A, PAIR_FIELDS) == f_join(B, PAIR_FIELDS))
ck('B r%d: third.done == "res nodes %d pair-identical"' % (FAR, ESC_CAP),
   open('%s/r%d.third.done' % (OUT, FAR)).read().strip()
   == '%s %s %d pair-identical' % (A[5], A[6], ESC_CAP))
inp = '%s/input/r%d.input.csv' % (KIT, FAR)
ck('B r%d: input.csv == printf form' % FAR,
   open(inp).read() == 'target,0,5,%s,%s,%s,0,0,0,0,0\n' % (LO, HI, LEGAL))

# ---------- C. partner lane raws (independent re-read) ----------
pf = partner_files(PARTNER)
ck('C: partner lane raws found (%d files)' % len(pf), len(pf) >= 20)
for bat, pexp in ((15000000, PGATE15), (30000000, PGATE30)):
    pg = [replay_f48(MOUNT + '/' + f) for f in pf
          if re.search(r'/r%d\.%d\.pp[1-4]\.out$' % (PARTNER, bat), f)]
    ck('C: partner gate %dM 4 passes present + identical' % bat,
       len(pg) == 4 and pg[0] is not None and pg[0] == pg[1] == pg[2] == pg[3])
    ck('C: partner gate %dM == pinned ledger' % bat, pg and ','.join(pg[0]) == pexp)
pd = [f for f in pf if f.endswith('/r%d.done' % PARTNER)]
ck('C: partner gate .done == "1 29074428 30000000"',
   pd and open(MOUNT + '/' + pd[0]).read().strip() == '1 29074428 30000000')
# pre-existing INDEF thirds (escalation necessity)
for cap in (15000000, 30000000):
    f = [x for x in pf if x.endswith('/r%d.third.A.%d' % (PARTNER, cap))]
    ck('C: partner pre-escalation third.A @%d present + INDEF (runlimit:cap)' % cap,
       len(f) == 1 and third_vals(MOUNT + '/' + f[0])[5] == '0'
       and 'runlimit:cap' in third_vals(MOUNT + '/' + f[0])[11])
ptd = [f for f in pf if f.endswith('/r%d.third.done' % PARTNER)]
ck('C: partner third.done == "0 30000001 30000000 indef"',
   ptd and open(MOUNT + '/' + ptd[0]).read().strip() == '0 30000001 30000000 indef')
# escalated third (bank = kit output)
EA = third_vals('%s/r2026.third.A.%d' % (OUT, ESC_CAP))
EB = third_vals('%s/r2026.third.B.%d' % (OUT, ESC_CAP))
ck('C: partner escalated third A/B pair node-identical (fields 1-8,10-)',
   f_join(EA, PAIR_FIELDS) == f_join(EB, PAIR_FIELDS))
ck('C: partner esc.done == "1 34311625 40000000 pair-identical"',
   open('%s/r2026.third.esc.done' % OUT).read().strip() == '1 34311625 40000000 pair-identical')
ck('C: escalated third resolved (result=1, nodes=34311625)',
   EA[5] == '1' and EA[6] == '34311625', 'nodes=%s' % EA[6])
ck('C: far third == partner escalated third (fields 3-8,10-)',
   f_join(A, MATCH_FIELDS) == f_join(EA, MATCH_FIELDS),
   'far=%s' % f_join(A, MATCH_FIELDS)[:60])
ck('C: cross-impl verdict agreement (third result=1 == gate result=1)',
   EA[5] == '1' == PGATE30.split(',')[3])
ck('C: third nodes > gate nodes (34311625 > 29074428, ratio ~1.18)',
   int(EA[6]) > int(PGATE30.split(',')[4]))
# worklist lines
for r, cls in ((PARTNER, '22637'), (FAR, '22309')):
    wl = open('%s/input/worklist-lines-for-r%d.txt' % (KIT, r)).read().strip()
    w = wl.split(',')
    ck('C r%d: worklist line lo/hi/legal/class agree' % r,
       wl != '' and w[2] == LO and w[3] == HI and w[4] == LEGAL and w[5] == cls, wl)
ck('C: both worklist lines share s5_index (719957)',
   open('%s/input/worklist-lines-for-r%d.txt' % (KIT, PARTNER)).read().split(',')[1] == '719957'
   and open('%s/input/worklist-lines-for-r%d.txt' % (KIT, FAR)).read().split(',')[1] == '719957')

# ---------- D. driver pins ----------
ck('D: driver sha256 == pinned', sha256(DRV) == DRV_SHA256, sha256(DRV))
dtext = open(DRV).read()
ck('D: driver BANK/WORK constants',
   '_n11-pinhorizon41-indefesc-0350z-20261216-bank' in dtext and '/home/user/kwork/npinhz41' in dtext)
ck('D: driver escalation ladder 40M/60M',
   '40000000 60000000' in dtext and '--cap=$CAP' in dtext)
ck('D: driver gate caps 15M/30M (BAT loop)',
   'for BAT in 15000000 30000000' in dtext and '--exact-replay-budget=$BAT' in dtext)
ck('D: driver pinned partner gate ledgers', '"%s"' % PGATE15 in dtext and '"%s"' % PGATE30 in dtext)
ck('D: driver claim ref (715c1da2)', '715c1da2' in dtext)

# ---------- E. measure.log shape ----------
log = open(OUT + '/measure.log').read()
lines = log.splitlines()
ck('E: START line exactly 1 + pins + claim ref',
   len([l for l in lines if 'PINHZ41_START' in l]) == 1
   and 'bin=36542394eb3f7ab0' in log and 'third=08ea958ff59c3234' in log
   and 'claim 715c1da2' in log)
ck('E: claim-before-measure (claim 03:51:47Z < START 03:52:13)',
   CLAIM_COMMIT_UTC < START_UTC.replace(' ', 'T') + 'Z')
ck('E: ESC_START A@40M exactly 1', len([l for l in lines if 'ESC_START r2026 third.A cap=40000000' in l]) == 1)
ck('E: no ESC_START B line (B started implicitly)', len([l for l in lines if 'ESC_START r2026 third.B' in l]) == 0)
ck('E: PARTNER_THIRD_RESOLVED line exactly 1',
   len([l for l in lines if 'PARTNER_THIRD_RESOLVED' in l]) == 1)
ck('E: CROSS_IMPL_AGREE line exactly 1',
   len([l for l in lines if 'CROSS_IMPL_AGREE' in l]) == 1)
ck('E: GATE_START 15M count 4', len([l for l in lines if 'GATE_START r30015 cap=15000000' in l]) == 4)
ck('E: GATE_START 30M count 4', len([l for l in lines if 'GATE_START r30015 cap=30000000' in l]) == 4)
ck('E: 4/4 node-exact lines (2 batteries)',
   len([l for l in lines if '4/4 node-exact' in l]) == 2)
ck('E: GATE_PARTNER_MATCH lines (2)',
   len([l for l in lines if 'GATE_PARTNER_MATCH' in l]) == 2)
ck('E: THIRD_START lines (A+B)', len([l for l in lines if 'THIRD_START r30015' in l]) == 2)
ck('E: far third pair node-identical line exactly 1',
   len([l for l in lines if 'r30015 third pair node-identical' in l]) == 1)
ck('E: THIRD_PARTNER_MATCH line exactly 1',
   len([l for l in lines if 'THIRD_PARTNER_MATCH' in l]) == 1)
ck('E: PINHZ41_DONE exactly 1 and last',
   len([l for l in lines if 'PINHZ41_DONE' in l]) == 1 and 'PINHZ41_DONE' in lines[-1])
ck('E: no findings (CONFLICT/NOT_NODE_EXACT/PAIR_MISMATCH/HARD_ERROR/PARSE_FAIL/CORRUPT/DEADLINE_STOP/FINDING)',
   not re.search(r'CONFLICT|NOT_NODE_EXACT|PAIR_MISMATCH|HARD_ERROR|PARSE_FAIL|CORRUPT|DEADLINE_STOP|FINDING', log))

# ---------- F. fleet pins ----------
SRC = MOUNT + '/_n11-230th-class5596-lane'
ck('F: SRC host_bin pin', sha256(SRC + '/bin/host_bin') == BIN_SHA256)
ck('F: SRC third_impl.js pin', sha256(SRC + '/third/third_impl.js') == TJS_SHA256)

n_pass = sum(1 for c in checks if c[1])
print()
print('PINHZ41_OK checks=%d BAD=%d' % (n_pass, len(checks) - n_pass)) if n_pass == len(checks) else \
    print('PINHZ41_BAD checks=%d BAD=%d' % (len(checks), len(checks) - n_pass))
sys.exit(0 if n_pass == len(checks) else 1)

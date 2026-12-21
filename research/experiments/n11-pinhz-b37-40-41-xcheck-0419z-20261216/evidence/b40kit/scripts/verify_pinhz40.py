#!/usr/bin/env python3
"""PINHZ40 verifier: batch 40 cross-cap closure (0329z, 2026-12-16).

Verifies the staged kit research/experiments/n11-pinhorizon40-crosscap
-0338z-20261216 against PRIMARY sources only:
  - kit output/ (bank copy: 2 rows x 13 files + measure.log)
  - partner lane raws on the knowledge mount (re-read independently)
  - the pinned probe worklist
  - the kit script measure_pinhz40.sh (sha256-pinned)
No table input. Protocol: far-row gate 4 passes @15M node-exact on
replay fields 4-8 == partner gate ledger; far-row third A/B pair
@30M node-identical on fields 1-8,10- (wallS excluded) == partner
third ledger (fields 3-8,10-). Verdicts are NOT consumed; 11x11
empty board remains UNKNOWN."""
import hashlib, os, re, sys, glob

MOUNT = '/home/user/knowledge/kyouen-research'
KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = KIT + '/output'
DRV = KIT + '/scripts/measure_pinhz40.sh'
WORKLIST = MOUNT + '/_n11-230th-class5596-lane/input/probe-worklist.csv'

checks = []
def ck(name, cond, detail=''):
    checks.append((name, bool(cond), detail))
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + detail if detail else ''))

# ---------- rows under test: (far, partner, lo, hi, legal) ----------
ROWS = [
    (27534, 1768, '1155314076268625920', '128', '83'),
    (39955, 1768, '1155314076268625920', '128', '83'),
]
# pinned facts (published on main before verification):
CLAIM_COMMIT_UTC = '2026-12-16T03:37:23Z'   # 07a523ff (get_commit)
START_UTC        = '2026-12-16 03:37:52'    # measure.log PINHZ40_START
DRV_SHA256 = '38b8579d2eb9d89eff4475215fccadbf678b550cadf4fb2c94ba1a52b8aa6670'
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

# ---------- A. inventory ----------
expected = {'measure.log'}
for r, _, _, _, _ in ROWS:
    for i in (1, 2, 3, 4):
        expected.add('r%d.15000000.pp%d.out' % (r, i))
        expected.add('r%d.15000000.pp%d.err' % (r, i))
    expected.add('r%d.done' % r)
    expected.add('r%d.gate.fields4-8' % r)
    expected.add('r%d.third.A.30000000' % r)
    expected.add('r%d.third.B.30000000' % r)
    expected.add('r%d.third.done' % r)
actual = set(os.listdir(OUT))
ck('A: output inventory exact (%d files)' % len(expected), actual == expected,
   'extra=%s missing=%s' % (sorted(actual - expected)[:3], sorted(expected - actual)[:3]))
ck('A: no conflict/mismatch marker files',
   not [f for f in actual if 'CONFLICT' in f or 'NOT_NODE_EXACT' in f or 'MISMATCH' in f])

# worklist group membership (pinned worklist)
wl_ok = True
for r, p, lo, hi, legal in ROWS:
    lines = [l for l in open(WORKLIST).read().splitlines()
             if l.split(',')[0] == str(r)]
    w = lines[0].split(',')
    if not (len(lines) == 1 and w[2] == lo and w[3] == hi and w[4] == legal):
        wl_ok = False
ck('A: pinned worklist sha256', sha256(WORKLIST) ==
   '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa')
ck('A: far rows in worklist with pinned key/legal', wl_ok)

# ---------- B+C. per-row: far outputs vs partner lane raws ----------
for r, p, lo, hi, legal in ROWS:
    pf = partner_files(p)
    ck('B r%d: partner lane raws found (%d files)' % (r, len(pf)), len(pf) >= 8)
    # gate passes
    f48s = []
    for i in (1, 2, 3, 4):
        o = '%s/r%d.15000000.pp%d.out' % (OUT, r, i)
        e = '%s/r%d.15000000.pp%d.err' % (OUT, r, i)
        body = open(o).read()
        ck('B r%d pp%d: replay_done + single replay line' % (r, i),
           '# replay_done' in body and len([l for l in body.splitlines() if l.startswith('replay,')]) == 1)
        ck('B r%d pp%d: stderr empty' % (r, i), os.path.getsize(e) == 0)
        f48s.append(replay_f48(o))
    ck('B r%d: gate 4/4 node-exact (fields 4-8)' % r,
       f48s[0] is not None and f48s[0] == f48s[1] == f48s[2] == f48s[3],
       'got %s' % f48s[0])
    far_gate = ','.join(f48s[0]) if f48s[0] else ''
    ck('B r%d: .gate.fields4-8 == gate value' % r,
       open('%s/r%d.gate.fields4-8' % (OUT, r)).read().strip() == far_gate)
    res, nodes = far_gate.split(',')[3], far_gate.split(',')[4]
    ck('B r%d: .done == "res nodes 15000000"' % r,
       open('%s/r%d.done' % (OUT, r)).read().strip() == '%s %s 15000000' % (res, nodes))
    # partner gate (independent re-read)
    pg = [replay_f48(MOUNT + '/' + f) for f in pf if re.search(r'/r%d\.15000000\.pp[1-4]\.out$' % p, f)]
    ck('C r%d: partner gate 4 passes present + identical' % r,
       len(pg) == 4 and pg[0] is not None and pg[0] == pg[1] == pg[2] == pg[3])
    ck('C r%d: far gate == partner gate ledger (node-exact)' % r,
       far_gate == ','.join(pg[0]), 'far=%s partner=%s' % (far_gate, ','.join(pg[0] or [])))
    pd = [f for f in pf if f.endswith('/r%d.done' % p)]
    ck('C r%d: partner gate .done res/nodes agree' % r,
       pd and open(MOUNT + '/' + pd[0]).read().split()[:2] == [res, nodes])
    # third pair @30M
    ta = '%s/r%d.third.A.30000000' % (OUT, r)
    tb = '%s/r%d.third.B.30000000' % (OUT, r)
    A = open(ta).read().rstrip('\n').split(',')
    B = open(tb).read().rstrip('\n').split(',')
    ck('B r%d: third A/B prefix + result field' % r,
       A[0] == 'third' and B[0] == 'third' and A[5] in ('0', '1', '2') and B[5] in ('0', '1', '2'))
    ck('B r%d: third pair node-identical (fields 1-8,10-)' % r,
       ','.join(A[:8] + A[9:]) == ','.join(B[:8] + B[9:]))
    tres, tnodes = A[5], A[6]
    ck('B r%d: third.done == "res nodes 30000000 pair-identical"' % r,
       open('%s/r%d.third.done' % (OUT, r)).read().strip() == '%s %s 30000000 pair-identical' % (tres, tnodes))
    # partner third @30M (independent re-read)
    pta = [f for f in pf if re.search(r'/r%d\.third\.A\.30000000$' % p, f)]
    ptb = [f for f in pf if re.search(r'/r%d\.third\.B\.30000000$' % p, f)]
    ck('C r%d: partner third A/B @30M present' % r, len(pta) == 1 and len(ptb) == 1)
    PA = open(MOUNT + '/' + pta[0]).read().rstrip('\n').split(',')
    PB = open(MOUNT + '/' + ptb[0]).read().rstrip('\n').split(',')
    ck('C r%d: partner third pair identical' % r,
       ','.join(PA[:8] + PA[9:]) == ','.join(PB[:8] + PB[9:]))
    ck('C r%d: far third == partner third ledger (fields 3-8,10-)' % r,
       ','.join(A[2:8] + A[9:]) == ','.join(PA[2:8] + PA[9:]),
       'far=%s' % ','.join(A[2:8] + A[9:])[:60])
    ptd = [f for f in pf if f.endswith('/r%d.third.done' % p)]
    ck('C r%d: partner third.done res/nodes agree' % r,
       ptd and open(MOUNT + '/' + ptd[0]).read().split()[:2] == [tres, tnodes])
    # input.csv
    inp = '%s/input/r%d.input.csv' % (KIT, r)
    ck('B r%d: input.csv == printf form' % r,
       open(inp).read() == 'target,0,5,%s,%s,%s,0,0,0,0,0\n' % (lo, hi, legal))
    # worklist line
    wl = open('%s/input/worklist-lines-for-r%d.txt' % (KIT, r)).read().strip()
    w = wl.split(',')
    ck('B r%d: worklist line lo/hi/legal agree' % r,
       wl != '' and lo in w and hi in w and legal in w)

# ---------- D. driver pins ----------
ck('D: driver sha256 == pinned', sha256(DRV) == DRV_SHA256, sha256(DRV))
dtext = open(DRV).read()
ck('D: driver BANK/WORK constants',
   '_n11-pinhorizon40-crosscap-0338z-20261216-bank' in dtext and '/home/user/kwork/npinhz40' in dtext)
ck('D: driver gate cap 15M / third cap 30M',
   '--exact-replay-budget=15000000' in dtext and '--cap=30000000' in dtext
   and '--cap=15000000' not in dtext)
for r, p, lo, hi, legal in ROWS:
    pf = partner_files(p)
    pg = [replay_f48(MOUNT + '/' + f) for f in pf if re.search(r'/r%d\.15000000\.pp[1-4]\.out$' % p, f)]
    pta = [f for f in pf if re.search(r'/r%d\.third\.A\.30000000$' % p, f)]
    PA = open(MOUNT + '/' + pta[0]).read().rstrip('\n').split(',')
    egate = ','.join(pg[0])
    ethird = ','.join(PA[2:8] + PA[9:])
    ck('D r%d: driver pinned egate == lane raws' % r, '"%s"' % egate in dtext, egate)
    ck('D r%d: driver pinned ethird == lane raws' % r, '"%s"' % ethird in dtext)

# ---------- E. measure.log shape ----------
log = open(OUT + '/measure.log').read()
lines = log.splitlines()
ck('E: START line exactly 1 + pins + claim ref',
   len([l for l in lines if 'PINHZ40_START' in l]) == 1
   and 'bin=36542394eb3f7ab0' in log and 'third=08ea958ff59c3234' in log
   and 'claim 07a523ff' in log)
ck('E: claim-before-measure (claim 03:37:23Z < START 03:37:52)',
   CLAIM_COMMIT_UTC < START_UTC.replace(' ', 'T') + 'Z')
STARTS = {27534: 1, 39955: 1}
SKIPS  = {27534: 0, 39955: 0}
GATES  = {27534: 1, 39955: 1}
for r, _, _, _, _ in ROWS:
    ck('E r%d: START count %d' % (r, STARTS[r]),
       len([l for l in lines if (' START r%d ' % r) in l]) == STARTS[r])
    ck('E r%d: SKIP count %d' % (r, SKIPS[r]),
       len([l for l in lines if (' r%d SKIP (done)' % r) in l]) == SKIPS[r])
    ck('E r%d: gate 4/4 count %d' % (r, GATES[r]),
       len([l for l in lines if (' r%d 15M 4/4 node-exact' % r) in l]) == GATES[r])
    ck('E r%d: GATE_PARTNER_MATCH count %d' % (r, GATES[r]),
       len([l for l in lines if (' r%d GATE_PARTNER_MATCH' % r) in l]) == GATES[r])
    ck('E r%d: third pair identical line' % r,
       len([l for l in lines if (' r%d third pair node-identical cap=30000000' % r) in l]) == 1)
    ck('E r%d: THIRD_PARTNER_MATCH line' % r,
       len([l for l in lines if (' r%d THIRD_PARTNER_MATCH' % r) in l]) == 1)
ck('E: PINHZ40_DONE (2 rows) exactly 1 and last',
   len([l for l in lines if 'PINHZ40_DONE (2 rows)' in l]) == 1 and 'PINHZ40_DONE' in lines[-1])
ck('E: no findings (CONFLICT/NOT_NODE_EXACT/PAIR_MISMATCH/HARD_ERROR/PARSE_FAIL/CORRUPT/DEADLINE_STOP)',
   not re.search(r'CONFLICT|NOT_NODE_EXACT|PAIR_MISMATCH|HARD_ERROR|PARSE_FAIL|CORRUPT|DEADLINE_STOP', log))

# ---------- F. fleet pins ----------
SRC = MOUNT + '/_n11-230th-class5596-lane'
ck('F: SRC host_bin pin', sha256(SRC + '/bin/host_bin') == BIN_SHA256)
ck('F: SRC third_impl.js pin', sha256(SRC + '/third/third_impl.js') == TJS_SHA256)

n_pass = sum(1 for c in checks if c[1])
print()
print('PINHZ40_OK checks=%d BAD=%d' % (n_pass, len(checks) - n_pass)) if n_pass == len(checks) else \
    print('PINHZ40_BAD checks=%d BAD=%d' % (len(checks), len(checks) - n_pass))
sys.exit(0 if n_pass == len(checks) else 1)

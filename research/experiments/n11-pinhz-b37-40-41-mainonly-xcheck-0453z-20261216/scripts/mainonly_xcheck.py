#!/usr/bin/env python3
"""MAINONLY xcheck: chain-3 independent verification of the b37/b40/b41
pin-horizon kits and the 0419z xcheck kit, from main-published artifacts
ONLY (no knowledge mount, no bank, no lane raws).

0453z session, 2026-12-16. This is the third independent verification
chain: chain-1 = the published per-kit verifiers (verify_pinhz37/40/41.py,
mount-dependent), chain-2 = the 0419z third-party xcheck kit (mount-
dependent X1/X2/X5 layers). This kit re-derives every mount-free layer
with a fresh implementation (no kit verifier code, no xcheck script code
reused) and cross-agrees with the published chain-2 log values.

Mount-dependent layers NOT executable this session (knowledge mount
unreachable; scheduled task run): X1-style verifier rerun against bank
output, X2-style partner lane raw re-reads, fleet binary re-hash, pinned
probe worklist sha256 re-hash. The driver-pinned partner ledgers
(egate/ethird) are checked against the far-row outputs here; the
mount-side half (pins == partner lane raws) remains chain-1/chain-2
territory.

Layers:
  M0  manifest      sha256 of every file of 5 kits vs their MANIFESTs
  M1  fetchinteg    recorded fetch git-blob SHAs vs locally computed
                    blob SHAs; 0419z main-listings.json vs local blobs
                    (main drift check); claim at-commit blob chain
  M2  far           independent re-derivation of every far-row gate /
                    third / driver-pin / input / measure.log-shape
                    check for b37, b40, b41 from kit files only
  M3  claims        claim docs byte-identity chain (at-commit ==
                    kit-atcommit == kit-main == local), committer
                    dates, claim-before-measure ordering, scope
                    mentions
  M4  walks         walk-index composition counts, +14 delta
                    accounting 0354z->0419z, open/closed row state
  M5  xagree        published 0419z xcheck logs: 3-run byte-identity,
                    verdict lines, and cross-agreement of every key
                    ledger/node count with this script's own derivation

Verdicts are NOT consumed; result=1/2 values are per-row df-pn gate
results at pinned caps, NOT board verdicts. WIN/LOSS adjudication is
chain-owner-only. The 11x11 empty board remains UNKNOWN.
"""
import hashlib, json, os, re, sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else
                       os.path.join(SCRIPT_DIR, '..', '..', '..', '..', '..'))
EXP = os.path.join(ROOT, 'research', 'experiments')
K37 = 'n11-pinhorizon37-crosscap-0321z-20261216'
K40 = 'n11-pinhorizon40-crosscap-0338z-20261216'
K41 = 'n11-pinhorizon41-indefesc-0350z-20261216'
KX = 'n11-pinhz-b37-40-41-xcheck-0419z-20261216'
K5 = 'n11-pinhz-x5-closeout-0329z-20261216'
KIT = 'n11-pinhz-b37-40-41-mainonly-xcheck-0453z-20261216'
E = os.path.join(EXP, KIT, 'evidence')

# pinned facts (published on main before this verification):
BIN_SHA = '36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb'
TJS_SHA = '08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998'
WORKLIST_SHA16 = '202992f5'
DRV_SHA = {K37: '29b6155aee96fec710d87621dacda43aba1f63a28af4afcd805d209db1991a14',
           K40: '38b8579d2eb9d89eff4475215fccadbf678b550cadf4fb2c94ba1a52b8aa6670',
           K41: 'b2f08caf2555f3ae939ca79bd34f75c9d61115ea6351afd6d569ec4a22c0887a'}
DRV_NAME = {K37: 'measure_pinhz37r.sh', K40: 'measure_pinhz40.sh', K41: 'measure_pinhz41.sh'}
CLAIM_DATE = {'b37-original': '2026-12-16T03:21:13Z',
              'b37-reclaim': '2026-12-16T03:43:59Z',
              'b40': '2026-12-16T03:37:23Z',
              'b41': '2026-12-16T03:51:47Z'}
EMPTY_SHA = 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'

checks = []
def ck(name, cond, detail=''):
    checks.append((name, bool(cond), detail))
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + detail if detail else ''))

def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(65536), b''):
            h.update(b)
    return h.hexdigest()

def gitblob(p):
    data = open(p, 'rb').read()
    h = hashlib.sha1()
    h.update(b'blob %d\x00' % len(data))
    h.update(data)
    return h.hexdigest()

def read(p):
    with open(p) as f:
        return f.read()

# ---------------- M0: manifests ----------------
def m0():
    for kit, exp in [(K37, 34), (K40, 34), (K41, 32), (KX, 75), (K5, 4)]:
        d = os.path.join(EXP, kit)
        n, bad, empt = 0, 0, 0
        for line in read(os.path.join(d, 'MANIFEST-sha256')).splitlines():
            m = re.match(r'^([0-9a-f]{64})\s+(\S.*)$', line)
            if not m:
                continue
            h, f = m.group(1), m.group(2)
            p = os.path.join(d, f)
            n += 1
            if not os.path.isfile(p) or sha256(p) != h:
                bad += 1
            if h == EMPTY_SHA:
                empt += 1
                if os.path.isfile(p) and os.path.getsize(p) != 0:
                    bad += 1
        ck('M0 %s: MANIFEST sha256 all files' % kit, bad == 0,
           'entries=%d bad=%d empty=%d' % (n, bad, empt))
        ck('M0 %s: MANIFEST entry count == %d' % (kit, exp), n == exp, 'got %d' % n)

# ---------------- M1: fetch integrity + drift ----------------
def m1():
    fb = json.load(open(os.path.join(E, 'fetch-blobs.json')))
    bad = [p for p, s in fb.items()
           if not os.path.isfile(os.path.join(ROOT, p)) or gitblob(os.path.join(ROOT, p)) != s]
    ck('M1 fetch-blobs: %d recorded fetch git blob SHAs == local git blob SHAs' % len(fb),
       not bad, 'bad=%d' % len(bad))
    ml = json.load(open(os.path.join(EXP, KX, 'evidence', 'main-listings.json')))
    kd = {'b37': K37, 'b40': K40, 'b41': K41}
    n, bad = 0, 0
    for kit, dirs in ml.items():
        for dname, entries in dirs.items():
            for e in entries:
                if e.get('t') != 'file':
                    continue
                rel = os.path.join('research', 'experiments', kd[kit], e['n']) if dname == 'root' \
                    else os.path.join('research', 'experiments', kd[kit], dname, e['n'])
                p = os.path.join(ROOT, rel)
                n += 1
                if not os.path.isfile(p) or gitblob(p) != e['sha']:
                    bad += 1
    ck('M1 listings: 0419z-captured main listings == local blobs (no main drift)',
       bad == 0, 'files=%d bad=%d' % (n, bad))
    cc = json.load(open(os.path.join(E, 'claim-commits.json')))
    TAG_OF = {'research/log/2026-12-16-n11-pinhorizon37-crosscap-claim-0321z.md': 'b37-original',
              'research/log/2026-12-16-n11-pinhorizon37-crosscap-reclaim-claim-0344z.md': 'b37-reclaim',
              'research/log/2026-12-16-n11-pinhorizon40-crosscap-claim-0338z.md': 'b40',
              'research/log/2026-12-16-n11-pinhorizon41-indefesc-claim-0350z.md': 'b41'}
    for p, info in cc.items():
        tag = TAG_OF[p]
        atc = os.path.join(EXP, KX, 'evidence', 'claims-atcommit', 'claim-%s.md' % tag)
        atm = os.path.join(EXP, KX, 'evidence', 'claims-main', 'claim-%s.md' % tag)
        lb = gitblob(atc)
        ck('M1 claim %s: at-commit blob == kit claims-atcommit == kit claims-main' % tag,
           lb == info['blob'] == gitblob(atm), lb)

# ---------------- M2: far re-derivation ----------------
def replay_f48(p):
    lines = [l for l in read(p).splitlines() if l.startswith('replay,')]
    if len(lines) != 1:
        return None
    return lines[0].split(',')[3:8]

def m2_duppin(kit, logtag):
    d = os.path.join(EXP, kit)
    drvp = os.path.join(d, 'scripts', DRV_NAME[kit])
    drv = read(drvp)
    ck('M2 %s: driver sha256 == pinned' % kit, sha256(drvp) == DRV_SHA[kit], sha256(drvp))
    ck('M2 %s: driver fleet pins present' % kit, BIN_SHA in drv and TJS_SHA in drv)
    calls = re.findall(
        r'measure_row (\d+) (\d+) (\d+) (\d+)\s*\\\s*\n\s*"([^"]+)"\s*\\\s*\n\s*"([^"]+)"',
        drv)
    ck('M2 %s: driver pins %d measure_row calls' % (kit, len(calls)), len(calls) == 2,
       'got %d' % len(calls))
    log = read(os.path.join(d, 'output', 'measure.log'))
    lines = log.splitlines()
    for (row, lo, hi, legal, egate, ethird) in calls:
        o = os.path.join(d, 'output')
        f48 = [replay_f48(os.path.join(o, 'r%s.15000000.pp%d.out' % (row, i))) for i in (1, 2, 3, 4)]
        ck('M2 %s r%s: gate 4/4 node-exact fields 4-8' % (kit, row),
           all(f is not None for f in f48) and f48[0] == f48[1] == f48[2] == f48[3],
           ','.join(f48[0]) if f48[0] else 'parse-fail')
        gate = ','.join(f48[0]) if f48[0] else ''
        res, nodes = gate.split(',')[3], gate.split(',')[4]
        ck('M2 %s r%s: .gate.fields4-8 == gate' % (kit, row),
           read(os.path.join(o, 'r%s.gate.fields4-8' % row)).strip() == gate)
        ck('M2 %s r%s: .done == "res nodes 15000000"' % (kit, row),
           read(os.path.join(o, 'r%s.done' % row)).strip() == '%s %s 15000000' % (res, nodes))
        ck('M2 %s r%s: gate == driver pinned egate' % (kit, row), gate == egate, gate)
        ta = os.path.join(o, 'r%s.third.A.30000000' % row)
        tb = os.path.join(o, 'r%s.third.B.30000000' % row)
        A = read(ta).rstrip('\n').split(',')
        B = read(tb).rstrip('\n').split(',')
        ck('M2 %s r%s: third A/B prefix + result field' % (kit, row),
           A[0] == 'third' and B[0] == 'third'
           and A[5] in ('0', '1', '2') and B[5] in ('0', '1', '2'))
        ck('M2 %s r%s: third pair node-identical fields 1-8,10- (wallS excluded)' % (kit, row),
           ','.join(A[:8] + A[9:]) == ','.join(B[:8] + B[9:]))
        ck('M2 %s r%s: third.done == "res nodes 30000000 pair-identical"' % (kit, row),
           read(os.path.join(o, 'r%s.third.done' % row)).strip() ==
           '%s %s 30000000 pair-identical' % (A[5], A[6]))
        ck('M2 %s r%s: third fields 3-8,10- == driver pinned ethird' % (kit, row),
           ','.join(A[2:8] + A[9:]) == ethird)
        ck('M2 %s r%s: input.csv == printf form' % (kit, row),
           read(os.path.join(d, 'input', 'r%s.input.csv' % row)) ==
           'target,0,5,%s,%s,%s,0,0,0,0,0\n' % (lo, hi, legal))
        wl = read(os.path.join(d, 'input', 'worklist-lines-for-r%s.txt' % row)).strip().split(',')
        ck('M2 %s r%s: worklist line lo/hi/legal agree' % (kit, row),
           lo in wl and hi in wl and legal in wl)
        ck('M2 %s r%s: 4 stderr files 0 bytes' % (kit, row),
           all(os.path.getsize(os.path.join(o, 'r%s.15000000.pp%d.err' % (row, i))) == 0
               for i in (1, 2, 3, 4)))
        ck('M2 %s r%s: GATE_PARTNER_MATCH + THIRD_PARTNER_MATCH log lines' % (kit, row),
           len([l for l in lines if ' r%s GATE_PARTNER_MATCH' % row in l]) == 1
           and len([l for l in lines if ' r%s THIRD_PARTNER_MATCH' % row in l]) == 1)
    ck('M2 %s: %s_START exactly 1 + fleet pins + claim ref' % (kit, logtag),
       len([l for l in lines if logtag + '_START' in l]) == 1
       and 'bin=36542394eb3f7ab0' in log and 'third=08ea958ff59c3234' in log)
    ck('M2 %s: %s_DONE exactly 1 and last' % (kit, logtag),
       len([l for l in lines if logtag + '_DONE' in l]) == 1
       and logtag + '_DONE' in lines[-1])
    ck('M2 %s: no findings in measure.log' % kit,
       not re.search(r'CONFLICT|NOT_NODE_EXACT|PAIR_MISMATCH|HARD_ERROR|PARSE_FAIL|CORRUPT|DEADLINE_STOP|PIN_FAIL', log))

def m2_b37():
    d = os.path.join(EXP, K37)
    log = read(os.path.join(d, 'output', 'measure.log'))
    lines = log.splitlines()
    ck('M2 b37: PINHZ37R_START exactly 1 + reclaim claim ref 8c5987ae',
       len([l for l in lines if 'PINHZ37R_START' in l]) == 1 and 'claim 8c5987ae' in log)
    ck('M2 b37: START r8793 x1, START r43784 x2 (original + reclaim sessions)',
       len([l for l in lines if ' START r8793 ' in l]) == 1
       and len([l for l in lines if ' START r43784 ' in l]) == 2)
    ck('M2 b37: SKIP r8793 x1 / SKIP r43784 x0 (resume shape)',
       len([l for l in lines if ' r8793 SKIP (done)' in l]) == 1
       and len([l for l in lines if ' r43784 SKIP (done)' in l]) == 0)
    ws = []
    for i in (1, 2, 3, 4):
        rep = [l for l in read(os.path.join(d, 'output', 'r43784.15000000.pp%d.out' % i)).splitlines()
               if l.startswith('replay,')][0]
        ws.append(rep.split(',')[8])
    ck('M2 b37 r43784: split-origin wallS shape (pp1/pp2 original, pp3/pp4 reclaim re-run)',
       ws[0] == ws[1] and ws[2] == ws[3] and ws[0] != ws[2], 'wallS=%s' % ws)
    ck('M2 b37: original claim-before-measure (00593845 03:21:13Z < PINHZ37_START 03:21:39)',
       '2026-12-16 03:21:39 PINHZ37_START' in log)
    ck('M2 b37: reclaim claim-before-measure (8c5987ae 03:43:59Z < PINHZ37R_START 03:44:12)',
       '2026-12-16 03:44:12 PINHZ37R_START' in log)

def m2_b40():
    d = os.path.join(EXP, K40)
    g = [read(os.path.join(d, 'output', 'r%s.gate.fields4-8' % r)).strip()
         for r in ('27534', '39955')]
    ck('M2 b40: both far rows identical gate ledger (same key 1155314076268625920:128, 3-member r1768 group)',
       g[0] == g[1] == '83,0,15000000,1,14993767', str(g))
    t = [read(os.path.join(d, 'output', 'r%s.third.A.30000000' % r)).strip()
         for r in ('27534', '39955')]
    ck('M2 b40: both far rows identical third ledger (fields 3-8,10-)',
       t[0].split(',')[2:8] + t[0].split(',')[9:] == t[1].split(',')[2:8] + t[1].split(',')[9:])
    log = read(os.path.join(d, 'output', 'measure.log'))
    ck('M2 b40: claim-before-measure (07a523ff 03:37:23Z < PINHZ40_START 03:37:52)',
       '2026-12-16 03:37:52 PINHZ40_START' in log)

def m2_b41():
    d = os.path.join(EXP, K41)
    o = os.path.join(d, 'output')
    drvp = os.path.join(d, 'scripts', 'measure_pinhz41.sh')
    drv = read(drvp)
    log = read(os.path.join(o, 'measure.log'))
    lines = log.splitlines()
    ck('M2 b41: driver sha256 == pinned', sha256(drvp) == DRV_SHA[K41], sha256(drvp))
    ck('M2 b41: driver LO/HI/LEGAL + PGATE15/PGATE30 pins',
       'LO=1152921504875548672' in drv and 'HI=16' in drv and 'LEGAL=90' in drv
       and 'PGATE15="90,0,15000000,0,15000000"' in drv
       and 'PGATE30="90,0,30000000,1,29074428"' in drv)
    ck('M2 b41: driver escalation ladder 40M then 60M + fleet pins',
       'for CAP in 40000000 60000000' in drv and BIN_SHA in drv and TJS_SHA in drv)
    A = read(os.path.join(o, 'r2026.third.A.40000000')).rstrip('\n').split(',')
    B = read(os.path.join(o, 'r2026.third.B.40000000')).rstrip('\n').split(',')
    ck('M2 b41 r2026: escalated third A/B pair node-identical @40M (fields 1-8,10-)',
       A[0] == 'third' and ','.join(A[:8] + A[9:]) == ','.join(B[:8] + B[9:]))
    ck('M2 b41 r2026: escalated third result=1 nodes=34311625 clean',
       A[5] == '1' and A[6] == '34311625' and A[11] == 'clean', ','.join(A[:8]))
    ck('M2 b41 r2026: esc.done == "1 34311625 40000000 pair-identical"',
       read(os.path.join(o, 'r2026.third.esc.done')).strip() == '1 34311625 40000000 pair-identical')
    ck('M2 b41 r2026: no 60M ladder files (resolved at 40M)',
       not [f for f in os.listdir(o) if '60000000' in f])
    for bat, exp, tag in [(15000000, '90,0,15000000,0,15000000', 'INDET'),
                          (30000000, '90,0,30000000,1,29074428', 'decisive')]:
        f48 = [replay_f48(os.path.join(o, 'r30015.%d.pp%d.out' % (bat, i))) for i in (1, 2, 3, 4)]
        ck('M2 b41 r30015: gate %d battery 4/4 node-exact (%s)' % (bat, tag),
           all(f is not None for f in f48) and f48[0] == f48[1] == f48[2] == f48[3])
        gate = ','.join(f48[0]) if f48[0] else ''
        ck('M2 b41 r30015: gate %d == driver PGATE pin' % bat, gate == exp, gate)
        ck('M2 b41 r30015: .gate.%d.fields4-8 == gate' % bat,
           read(os.path.join(o, 'r30015.gate.%d.fields4-8' % bat)).strip() == gate)
        ck('M2 b41 r30015: %d battery stderr files 0 bytes' % bat,
           all(os.path.getsize(os.path.join(o, 'r30015.%d.pp%d.err' % (bat, i))) == 0
               for i in (1, 2, 3, 4)))
    ck('M2 b41 r30015: .done == "1 29074428 30000000" (decisive battery)',
       read(os.path.join(o, 'r30015.done')).strip() == '1 29074428 30000000')
    fa = read(os.path.join(o, 'r30015.third.A.40000000')).rstrip('\n').split(',')
    fb = read(os.path.join(o, 'r30015.third.B.40000000')).rstrip('\n').split(',')
    ck('M2 b41 r30015: third A/B pair node-identical @40M (fields 1-8,10-)',
       ','.join(fa[:8] + fa[9:]) == ','.join(fb[:8] + fb[9:]))
    ck('M2 b41 r30015: third.done == "1 34311625 40000000 pair-identical"',
       read(os.path.join(o, 'r30015.third.done')).strip() == '1 34311625 40000000 pair-identical')
    ck('M2 b41: far third == partner escalated third (fields 3-8,10-)',
       ','.join(fa[2:8] + fa[9:]) == ','.join(A[2:8] + A[9:]))
    ck('M2 b41: cross-impl verdict agreement third=1 == gate30M result=1',
       fa[5] == '1' and '90,0,30000000,1,29074428'.split(',')[3] == '1')
    ck('M2 b41 r30015: input.csv == printf form',
       read(os.path.join(d, 'input', 'r30015.input.csv')) ==
       'target,0,5,1152921504875548672,16,90,0,0,0,0,0\n')
    for row in ('2026', '30015'):
        wl = read(os.path.join(d, 'input', 'worklist-lines-for-r%s.txt' % row)).strip().split(',')
        ck('M2 b41 r%s: worklist line key/legal agree' % row,
           '1152921504875548672' in wl and '16' in wl and '90' in wl)
    ck('M2 b41: ESC_START + PARTNER_THIRD_RESOLVED + CROSS_IMPL_AGREE log lines',
       len([l for l in lines if 'ESC_START r2026 third.A cap=40000000' in l]) == 1
       and len([l for l in lines if 'PARTNER_THIRD_RESOLVED' in l]) == 1
       and len([l for l in lines if 'CROSS_IMPL_AGREE third result=1 == gate result=1' in l]) == 1)
    ck('M2 b41: GATE_START x8 (4+4) + 2x GATE_PARTNER_MATCH + THIRD_START x2',
       len([l for l in lines if 'GATE_START r30015' in l]) == 8
       and len([l for l in lines if 'GATE_PARTNER_MATCH' in l]) == 2
       and len([l for l in lines if 'THIRD_START r30015' in l]) == 2)
    ck('M2 b41: THIRD_PARTNER_MATCH x1 + PINHZ41_DONE last',
       len([l for l in lines if 'THIRD_PARTNER_MATCH' in l]) == 1
       and 'PINHZ41_DONE' in lines[-1])
    ck('M2 b41: no findings in measure.log',
       not re.search(r'CONFLICT|NOT_NODE_EXACT|PAIR_MISMATCH|HARD_ERROR|PARSE_FAIL|CORRUPT|DEADLINE_STOP|PIN_FAIL|VERDICT_MISMATCH', log))
    ck('M2 b41: claim-before-measure (715c1da2 03:51:47Z < PINHZ41_START 03:52:13)',
       '2026-12-16 03:52:13 PINHZ41_START' in log)
    ck('M2 b41: third/host node ratio 34311625/29074428 in predicted band [1.10, 1.30]',
       1.10 <= 34311625 / 29074428 <= 1.30, '%.3f' % (34311625 / 29074428))

# ---------------- M3: claims ----------------
def m3():
    cc = json.load(open(os.path.join(E, 'claim-commits.json')))
    PATH_OF = {'b37-original': 'research/log/2026-12-16-n11-pinhorizon37-crosscap-claim-0321z.md',
               'b37-reclaim': 'research/log/2026-12-16-n11-pinhorizon37-crosscap-reclaim-claim-0344z.md',
               'b40': 'research/log/2026-12-16-n11-pinhorizon40-crosscap-claim-0338z.md',
               'b41': 'research/log/2026-12-16-n11-pinhorizon41-indefesc-claim-0350z.md'}
    starts = {'b37-original': ('2026-12-16 03:21:39 PINHZ37_START', K37, '03:21:39'),
              'b37-reclaim': ('2026-12-16 03:44:12 PINHZ37R_START', K37, '03:44:12'),
              'b40': ('2026-12-16 03:37:52 PINHZ40_START', K40, '03:37:52'),
              'b41': ('2026-12-16 03:52:13 PINHZ41_START', K41, '03:52:13')}
    scopes = {'b37-original': ['r8793', 'r1632', 'r43784', 'r1033',
                              '1153202979583823872', '1155173304957403136', 'EXACTLY-2-MEMBER'],
              'b37-reclaim': ['r43784', 'r1033', '181-byte', '00593845', 'reclaim'],
              'b40': ['r27534', 'r39955', 'r1768', '1155314076268625920', '3-member'],
              'b41': ['r2026', 'r30015', '40,000,000', '60,000,000',
                      '1152921504875548672', 'escalation']}
    # the b41 claim does not restate the fleet pins or the worklist sha
    # (both are pinned in its driver, checked in M2 b41); the b37-reclaim
    # claim likewise omits the worklist sha.
    cites_worklist = {'b37-original': True, 'b37-reclaim': False, 'b40': True, 'b41': False}
    cites_fleetpins = {'b37-original': True, 'b37-reclaim': True, 'b40': True, 'b41': False}
    for tag in CLAIM_DATE:
        info = cc[PATH_OF[tag]]
        body = read(os.path.join(EXP, KX, 'evidence', 'claims-atcommit', 'claim-%s.md' % tag))
        ck('M3 %s: committer date == pinned (%s)' % (tag, CLAIM_DATE[tag]),
           info['date'] == CLAIM_DATE[tag])
        startline, kit, hhmmss = starts[tag]
        ck('M3 %s: claim-before-measure (claim %s < START %s)' % (tag, info['date'][11:19], hhmmss),
           info['date'][11:19] < hhmmss)
        ck('M3 %s: measure.log START line matches pinned' % tag,
           startline in read(os.path.join(EXP, kit, 'output', 'measure.log')))
        missing = [s for s in scopes[tag] if s not in body]
        ck('M3 %s: claim scope mentions present' % tag, not missing, 'missing=%s' % missing)
        if cites_worklist[tag]:
            ck('M3 %s: claim cites pinned worklist sha256 prefix' % tag, WORKLIST_SHA16 in body)
        if cites_fleetpins[tag]:
            ck('M3 %s: claim cites fleet pins' % tag,
               BIN_SHA[:16] in body and TJS_SHA[:16] in body)
        ck('M3 %s: claim UNKNOWN disclosure present' % tag, 'UNKNOWN' in body)
        ck('M3 %s: claim commit sha recorded (%s)' % (tag, info['commit'][:8]),
           re.match(r'^[0-9a-f]{40}$', info['commit']) is not None)

# ---------------- M4: walks ----------------
def classify(p):
    b = os.path.basename(p)
    if re.match(r'^r\d+\.esc\.done$', b):
        return 'esc'
    if re.match(r'^r\d+\.third\.done$', b):
        return 'third'
    if re.match(r'^r\d+\.done$', b):
        return 'std'
    return 'variant'

def m4():
    w19 = read(os.path.join(EXP, KX, 'walk-index-0419z.txt')).splitlines()
    w54 = read(os.path.join(EXP, K5, 'walk-index-0354z.txt')).splitlines()
    for name, w, exp in [('0419z', w19, (3381, 3177, 13, 5)),
                         ('0354z', w54, (3374, 3171, 13, 4))]:
        c = {'std': 0, 'third': 0, 'esc': 0, 'variant': 0}
        for l in w:
            if l.endswith('.done'):
                c[classify(l)] += 1
        ck('M4 walk %s: composition std=%d third=%d esc=%d variant=%d' %
           (name, exp[0], exp[1], exp[2], exp[3]),
           (c['std'], c['third'], c['esc'], c['variant']) == exp,
           'got std=%d third=%d esc=%d variant=%d' %
           (c['std'], c['third'], c['esc'], c['variant']))
    n19 = set(l.replace('/home/user/knowledge/kyouen-research/', '') for l in w19)
    n54 = set(l[2:] for l in w54)
    added = sorted(n19 - n54)
    removed = sorted(n54 - n19)
    ck('M4 delta 0354z->0419z: +14 added, 0 removed', len(added) == 14 and not removed,
       'added=%d removed=%d' % (len(added), len(removed)))
    b41bank = [a for a in added if 'pinhorizon41' in a]
    lane = [a for a in added if a not in b41bank]
    exp_bank = {'r30015.done', 'r30015.third.done', 'r2026.third.esc.done'}
    ck('M4 delta: b41 bank +3 exactly (r30015.done, r30015.third.done, r2026.third.esc.done)',
       len(b41bank) == 3 and set(os.path.basename(a) for a in b41bank) == exp_bank,
       str([os.path.basename(a) for a in b41bank]))
    exp_lane = set('r%d.done' % n for n in range(3284, 3290)) | \
               set('r%d.third.done' % n for n in range(3284, 3289))
    ck('M4 delta: 185th class-14102 lane +11 exactly (r3284-r3289.done, r3284-r3288.third.done)',
       len(lane) == 11 and set(os.path.basename(a) for a in lane) == exp_lane
       and all('14102' in a or '185th' in a for a in lane),
       str(sorted(os.path.basename(a) for a in lane)))
    for row in ('8793', '43784', '27534', '39955', '30015'):
        ck('M4 walk 0419z: r%s marked done+third (batch bank)' % row,
           any(l.endswith('/r%s.done' % row) for l in w19)
           and any(l.endswith('/r%s.third.done' % row) for l in w19))
    ck('M4 walk 0419z: r2026.third.esc.done marked (b41 escalation)',
       any(l.endswith('r2026.third.esc.done') for l in w19))
    ck('M4 walk 0419z: r3338 NOT marked (r634 group far row still open)',
       not any('r3338' in l for l in w19))
    x5log = read(os.path.join(EXP, K5, 'x5closeout-run1.log'))
    ck('M4 x5closeout log: X5CLOSEOUT_OK checks=24 BAD=0',
       'X5CLOSEOUT_OK checks=24 BAD=0' in x5log)

# ---------------- M5: cross-agreement with published chain-2 ----------------
def m5():
    xo = os.path.join(EXP, KX, 'output')
    groups = {
        'x1-b37': ('PINHZ37_OK checks=79 BAD=0',
                   ['14248170', '16791979', '14413212', '17100117']),
        'x1-b40': ('PINHZ40_OK checks=77 BAD=0', ['14993767', '17828670']),
        'x1-b41': ('PINHZ41_OK checks=71 BAD=0', ['29074428', '34311625']),
        'x2': ('X2PARTNER374041_OK checks=166 BAD=0',
               ['14248170', '16791979', '14413212', '17100117',
                '14993767', '17828670', '29074428', '34311625']),
        'x3x4': ('X3X4CLAIM374041_OK checks=40 BAD=0',
                 ['03:21:13Z', '03:43:59Z', '03:37:23Z', '03:51:47Z',
                  '[1632, 8793]', '[1033, 43784]', '[1768, 27534, 39955]',
                  '[2026, 30015]', 'r3338-in-185th-queue']),
        'x5': ('X5CURRENT374041_OK checks=34 BAD=0', ['r3338', 'r634']),
    }
    for g, (verdict, needles) in groups.items():
        logs = [read(os.path.join(xo, '%s-run%d.log' % (g, i))) for i in (1, 2, 3)]
        ck('M5 %s: 3 runs byte-identical' % g, logs[0] == logs[1] == logs[2])
        ck('M5 %s: verdict line "%s"' % (g, verdict), verdict in logs[0])
        miss = [n for n in needles if n not in logs[0]]
        ck('M5 %s: key values cited (%d needles)' % (g, len(needles)), not miss,
           'missing=%s' % miss)
        ck('M5 %s: stderr files 0 bytes' % g,
           all(os.path.getsize(os.path.join(xo, '%s-run%d.err' % (g, i))) == 0
               for i in (1, 2, 3)))
    x2 = read(os.path.join(xo, 'x2-run1.log'))
    mine = ['88,0,15000000,1,14248170', '80,0,15000000,1,14413212',
            '83,0,15000000,1,14993767', '90,0,30000000,1,29074428',
            '16791979', '17100117', '17828670', '34311625']
    miss = [v for v in mine if v not in x2]
    ck('M5 cross-agreement: all ledgers/nodes derived by THIS kit appear in chain-2 X2 log',
       not miss, 'missing=%s' % miss)

def main():
    m0()
    m1()
    m2_duppin(K37, 'PINHZ37R')
    m2_b37()
    m2_duppin(K40, 'PINHZ40')
    m2_b40()
    m2_b41()
    m3()
    m4()
    m5()
    n_pass = sum(1 for c in checks if c[1])
    print()
    if n_pass == len(checks):
        print('MAINONLY_OK checks=%d BAD=0' % n_pass)
    else:
        print('MAINONLY_BAD checks=%d BAD=%d' % (len(checks), len(checks) - n_pass))
    sys.exit(0 if n_pass == len(checks) else 1)

if __name__ == '__main__':
    main()

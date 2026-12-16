#!/usr/bin/env python3
"""X2 independent re-implementation for the b37/b40/b41 third-party xcheck
(0419z session, 2026-12-16). Written without reusing the published kit
verifiers: reads primary sources only (banks on the knowledge mount,
partner lane raws, the pinned probe worklist, kit input files fetched
from main) and re-derives every partner comparison from scratch.

Covers:
  b37 (cross-cap, orphan reclaim): far r8793==partner r1632
       (_n11-171st-class16008-lane), far r43784==partner r1033
       (_n11-160th-class30565-lane); gate 4-pass @15M node-exact,
       third A/B pair @30M, far-vs-partner third, split-origin pp3
       cross-run node-exactness, measure.log resume shape.
  b40 (cross-cap): far r27534/r39955==partner r1768
       (_n11-173rd-class6040-lane); same protocol.
  b41 (INDEF-third escalation): partner r2026
       (_n11-210th-class22637-lane) gate batteries 15M INDET + 30M
       result=1, lane thirds INDEF at both caps; escalated third
       @40M pair; far r30015 full dup pin (both gate batteries +
       third pair @40M); cross-impl verdict agreement.

Verdicts are NOT consumed; result=1/2 is a per-row engine result, not
a board verdict. The 11x11 empty board remains UNKNOWN."""
import glob
import hashlib
import os
import re
import sys

MOUNT = '/home/user/knowledge/kyouen-research'
HERE = os.path.dirname(os.path.abspath(__file__))
KITROOT = os.path.dirname(HERE)
EVID = os.path.join(KITROOT, 'evidence')
WORKLIST = MOUNT + '/_n11-230th-class5596-lane/input/probe-worklist.csv'
WORKLIST_SHA = '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa'

BANKS = {
    'b37': MOUNT + '/_n11-pinhorizon37-crosscap-0321z-20261216-bank',
    'b40': MOUNT + '/_n11-pinhorizon40-crosscap-0338z-20261216-bank',
    'b41': MOUNT + '/_n11-pinhorizon41-indefesc-0350z-20261216-bank',
}
LANES = {
    1632: MOUNT + '/_n11-171st-class16008-lane/output',
    1033: MOUNT + '/_n11-160th-class30565-lane/output',
    1768: MOUNT + '/_n11-173rd-class6040-lane/output',
    2026: MOUNT + '/_n11-210th-class22637-lane/output',
}

checks = []
bad = 0


def ck(name, cond, detail=''):
    global bad
    ok = bool(cond)
    if not ok:
        bad += 1
    checks.append(1 if ok else 0)
    print(('PASS ' if ok else 'FAIL ') + name + (' | ' + detail if detail else ''))


def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(65536), b''):
            h.update(b)
    return h.hexdigest()


def replay_line(path):
    """Return the single replay csv row (list) of a gate pass output."""
    rows = [l.rstrip('\n') for l in open(path) if l.startswith('replay,')]
    return rows[0].split(',') if len(rows) == 1 else None


def gate_f48(row):
    """fields 4-8 (1-indexed) == csv indexes 3..7 of the replay row."""
    return row[3:8]


def third_row(path):
    lines = [l.rstrip('\n') for l in open(path) if l.startswith('third,')]
    return lines[0].split(',') if len(lines) == 1 else None


def pair_key(row):
    """fields 1-8,10- (1-indexed): indexes 0..7 and 9.. (wallS idx 8 out)."""
    return row[0:8] + row[9:]


def far_partner_key(row):
    """fields 3-8,10-: indexes 2..7 and 9.. (rowid idx 1 and wallS idx 8 out)."""
    return row[2:8] + row[9:]


def worklist_row(rid):
    """row id N sits on worklist line N+1 (line 1 is the header)."""
    with open(WORKLIST) as f:
        lines = f.read().splitlines()
    return lines[rid].split(','), lines[rid]


# ---------- 0. pinned worklist ----------
ck('X2.worklist.sha256', sha256(WORKLIST) == WORKLIST_SHA, sha256(WORKLIST)[:16])

WL = {}
for rid in (8793, 43784, 27534, 39955, 2026, 30015):
    WL[rid] = worklist_row(rid)

# kit worklist-line files verbatim vs pinned worklist
for kit, rids in (('b37', (8793, 43784)), ('b40', (27534, 39955)), ('b41', (2026, 30015))):
    for rid in rids:
        p = os.path.join(EVID, kit + 'kit/input/worklist-lines-for-r%d.txt' % rid)
        got = open(p).read().strip()
        ck('X2.%s.worklist-verbatim.r%d' % (kit, rid), got == WL[rid][1])

# kit input.csv consistency with the worklist row
for kit, rids in (('b37', (8793, 43784)), ('b40', (27534, 39955)), ('b41', (30015,))):
    for rid in rids:
        p = os.path.join(EVID, kit + 'kit/input/r%d.input.csv' % rid)
        row = open(p).read().strip().split(',')
        w = WL[rid][0]
        expect = ['target', '0', '5', w[2], w[3], w[4], '0', '0', '0', '0', '0']
        ck('X2.%s.input-csv.r%d' % (kit, rid), row == expect, ','.join(row))

# ---------- UNSTAGED: no lane dir for the far rows' serving classes ----------
lane_dirs = [os.path.basename(d) for d in glob.glob(MOUNT + '/_n11-*-lane')]
for kit, rids in (('b37', (8793, 43784)), ('b40', (27534, 39955)), ('b41', (30015,))):
    for rid in rids:
        sc = WL[rid][0][5]
        pat = re.compile(r'_n11-.*-class%s-lane$' % re.escape(sc))
        hits = [d for d in lane_dirs if pat.search(d)]
        ck('X2.%s.unstaged.r%d.class%s' % (kit, rid, sc), not hits, 'lane dirs: %s' % (hits or 'none'))

# ---------- generic cross-cap row check (b37, b40) ----------

def crosscap_row(kit, far, partner, gate_cap, third_cap):
    bank = BANKS[kit]
    lane = LANES[partner]
    w = WL[far][0]
    # far gate 4 passes
    far_rows = []
    for pp in (1, 2, 3, 4):
        p = '%s/r%d.%d.pp%d.out' % (bank, far, gate_cap, pp)
        r = replay_line(p)
        ck('X2.%s.r%d.gate.pp%d.single-replay' % (kit, far, pp), r is not None)
        far_rows.append(r)
        errp = p[:-4] + '.err'
        ck('X2.%s.r%d.gate.pp%d.stderr-empty' % (kit, far, pp), os.path.getsize(errp) == 0)
    f48s = [gate_f48(r) for r in far_rows]
    ck('X2.%s.r%d.gate.4pass-node-exact' % (kit, far), len(set(map(tuple, f48s))) == 1, ','.join(f48s[0]))
    # partner gate ledger
    part_rows = []
    for pp in (1, 2, 3, 4):
        p = '%s/r%d.%d.pp%d.out' % (lane, partner, gate_cap, pp)
        r = replay_line(p)
        ck('X2.%s.r%d.partner.pp%d.single-replay' % (kit, far, pp), r is not None)
        part_rows.append(r)
    pf48s = [gate_f48(r) for r in part_rows]
    ck('X2.%s.r%d.partner.gate.4pass-node-exact' % (kit, far), len(set(map(tuple, pf48s))) == 1)
    ck('X2.%s.r%d.gate.partner-match' % (kit, far), f48s[0] == pf48s[0], ','.join(f48s[0]) + ' vs ' + ','.join(pf48s[0]))
    # key/legal/stones vs worklist and partner
    ck('X2.%s.r%d.key-lo-hi' % (kit, far), far_rows[0][9:11] == [w[2], w[3]] and far_rows[0][9:11] == part_rows[0][9:11], ':'.join(far_rows[0][9:11]))
    ck('X2.%s.r%d.legal-stones' % (kit, far), far_rows[0][3] == w[4] and far_rows[0][2] == '5' and far_rows[0][3] == part_rows[0][3])
    # .done and .gate.fields4-8
    done = open('%s/r%d.done' % (bank, far)).read().split()
    res, nodes, budget = f48s[0][3], f48s[0][4], f48s[0][2]
    ck('X2.%s.r%d.done-consistent' % (kit, far), done == [res, nodes, budget], ' '.join(done))
    f48file = open('%s/r%d.gate.fields4-8' % (bank, far)).read().strip()
    ck('X2.%s.r%d.fields48-file' % (kit, far), f48file == ','.join(f48s[0]), f48file)
    # third pair
    ta = third_row('%s/r%d.third.A.%d' % (bank, far, third_cap))
    tb = third_row('%s/r%d.third.B.%d' % (bank, far, third_cap))
    ck('X2.%s.r%d.third.pair-node-identical' % (kit, far), ta is not None and tb is not None and pair_key(ta) == pair_key(tb))
    # far third vs partner third
    pa = third_row('%s/r%d.third.A.%d' % (lane, partner, third_cap))
    pb = third_row('%s/r%d.third.B.%d' % (lane, partner, third_cap))
    ck('X2.%s.r%d.third.partner-pair' % (kit, far), pa is not None and pb is not None and pair_key(pa) == pair_key(pb))
    ck('X2.%s.r%d.third.partner-match' % (kit, far), far_partner_key(ta) == far_partner_key(pa), 'nodes %s vs %s' % (ta[6], pa[6]))
    ck('X2.%s.r%d.third.partner-match.B' % (kit, far), far_partner_key(tb) == far_partner_key(pb))
    # third.done
    tdone = open('%s/r%d.third.done' % (bank, far)).read().split()
    ck('X2.%s.r%d.third.done-consistent' % (kit, far), tdone == [ta[5], ta[6], str(third_cap), 'pair-identical'], ' '.join(tdone))
    # third status clean (no runlimit)
    ck('X2.%s.r%d.third.clean' % (kit, far), ta[11] == 'clean' and tb[11] == 'clean', ta[11])
    # third key matches
    ck('X2.%s.r%d.third.key' % (kit, far), ta[9:11] == [w[2], w[3]] and ta[9:11] == pa[9:11])
    return f48s[0], ta


for far, partner in ((8793, 1632), (43784, 1033)):
    crosscap_row('b37', far, partner, 15000000, 30000000)
for far in (27534, 39955):
    crosscap_row('b40', far, 1768, 15000000, 30000000)

# ---------- b37 split-origin: reclaim pp3 == original pp1/pp2 ----------
b = BANKS['b37']
p1 = replay_line('%s/r43784.15000000.pp1.out' % b)
p2 = replay_line('%s/r43784.15000000.pp2.out' % b)
p3 = replay_line('%s/r43784.15000000.pp3.out' % b)
p4 = replay_line('%s/r43784.15000000.pp4.out' % b)
ck('X2.b37.r43784.pp3-reenact.node-exact', gate_f48(p3) == gate_f48(p1) == gate_f48(p2) == gate_f48(p4), ','.join(gate_f48(p3)))
# replay_done present in each pass
for pp in (1, 2, 3, 4):
    txt = open('%s/r43784.15000000.pp%d.out' % (b, pp)).read()
    ck('X2.b37.r43784.pp%d.replay-done' % pp, 'replay_done rows=1' in txt)
# measure.log resume shape (original START r43784 count 2, SKIP r8793 count 1,
# PINHZ37_START/PINHZ37R_START each 1) - counted from the actual log lines
mlog = open(b + '/measure.log').read()
n_start_r43784 = len(re.findall(r'^\d\d:\d\d:\d\d START r43784 ', mlog, re.M))
n_skip = len(re.findall(r'SKIP \(done\)', mlog))
n_orig = len(re.findall(r'PINHZ37_START ', mlog))
n_recl = len(re.findall(r'PINHZ37R_START ', mlog))
ck('X2.b37.measurelog.shape', (n_start_r43784, n_skip, n_orig, n_recl) == (2, 1, 1, 1),
   'START r43784=%d SKIP=%d PINHZ37_START=%d PINHZ37R_START=%d' % (n_start_r43784, n_skip, n_orig, n_recl))
ck('X2.b37.measurelog.append-only', mlog.index('PINHZ37_START') < mlog.index('PINHZ37R_START'))
# b40 single-invocation shape
mlog40 = open(BANKS['b40'] + '/measure.log').read()
ck('X2.b40.measurelog.single-invocation',
   len(re.findall(r'PINHZ40_START ', mlog40)) == 1 and 'PINHZ40_DONE (2 rows)' in mlog40)
# b41 single-invocation shape
mlog41 = open(BANKS['b41'] + '/measure.log').read()
ck('X2.b41.measurelog.single-invocation',
   len(re.findall(r'PINHZ41_START ', mlog41)) == 1 and 'PINHZ41_DONE' in mlog41)

# ---------- b41: partner r2026 lane state ----------
lane = LANES[2026]
w = WL[2026][0]
wf = WL[30015][0]
ck('X2.b41.same-s5-index', w[1] == wf[1] and w[2:4] == wf[2:4] and w[4] == wf[4],
   's5=%s key=%s:%s legal=%s' % (w[1], w[2], w[3], w[4]))
# partner gate 15M battery: INDET
p15 = [replay_line('%s/r2026.15000000.pp%d.out' % (lane, pp)) for pp in (1, 2, 3, 4)]
f15 = [gate_f48(r) for r in p15]
ck('X2.b41.partner.gate15.4pass-node-exact', len(set(map(tuple, f15))) == 1, ','.join(f15[0]))
ck('X2.b41.partner.gate15.indef', f15[0][2:5] == ['15000000', '0', '15000000'], ','.join(f15[0]))
# partner gate 30M battery: result=1 @29,074,428
p30 = [replay_line('%s/r2026.30000000.pp%d.out' % (lane, pp)) for pp in (1, 2, 3, 4)]
f30 = [gate_f48(r) for r in p30]
ck('X2.b41.partner.gate30.4pass-node-exact', len(set(map(tuple, f30))) == 1, ','.join(f30[0]))
ck('X2.b41.partner.gate30.result1', f30[0][2:5] == ['30000000', '1', '29074428'], ','.join(f30[0]))
# partner thirds INDEF at both caps (lane)
pt15 = third_row(lane + '/r2026.third.A.15000000')
pt30 = third_row(lane + '/r2026.third.A.30000000')
ck('X2.b41.partner.third15.indef', pt15[5] == '0' and pt15[11] == 'runlimit:cap', pt15[11])
ck('X2.b41.partner.third30.indef', pt30[5] == '0' and pt30[11] == 'runlimit:cap', pt30[11])
ptdone = open(lane + '/r2026.third.done').read().split()
ck('X2.b41.partner.third.done-indef', ptdone == ['0', '30000001', '30000000', 'indef'], ' '.join(ptdone))

# ---------- b41: escalated third @40M (bank) ----------
b = BANKS['b41']
ea = third_row(b + '/r2026.third.A.40000000')
eb = third_row(b + '/r2026.third.B.40000000')
ck('X2.b41.esc.pair-node-identical', ea is not None and eb is not None and pair_key(ea) == pair_key(eb))
ck('X2.b41.esc.result1-nodes', ea[5] == '1' and ea[6] == '34311625', 'result=%s nodes=%s' % (ea[5], ea[6]))
ck('X2.b41.esc.clean', ea[11] == 'clean' and eb[11] == 'clean', ea[11])
ck('X2.b41.esc.budget-exhaustion-consistent', int(ea[6]) < 40000000)
escdone = open(b + '/r2026.third.esc.done').read().split()
ck('X2.b41.esc.done-consistent', escdone == [ea[5], ea[6], '40000000', 'pair-identical'], ' '.join(escdone))
# third/host ratio inside the predicted band (informational)
ratio = int(ea[6]) / 29074428
ck('X2.b41.esc.ratio-band', 1.15 <= ratio <= 1.25, 'ratio=%.3f' % ratio)

# ---------- b41: far r30015 full dup pin ----------
f15f = []
for pp in (1, 2, 3, 4):
    r = replay_line('%s/r30015.15000000.pp%d.out' % (b, pp))
    f15f.append(gate_f48(r))
    ck('X2.b41.r30015.gate15.pp%d.stderr-empty' % pp, os.path.getsize('%s/r30015.15000000.pp%d.err' % (b, pp)) == 0)
ck('X2.b41.r30015.gate15.4pass-node-exact', len(set(map(tuple, f15f))) == 1, ','.join(f15f[0]))
ck('X2.b41.r30015.gate15.partner-match', f15f[0] == f15[0], ','.join(f15f[0]) + ' vs ' + ','.join(f15[0]))
g15file = open(b + '/r30015.gate.15000000.fields4-8').read().strip()
ck('X2.b41.r30015.gate15.fields48-file', g15file == ','.join(f15f[0]), g15file)
f30f = []
for pp in (1, 2, 3, 4):
    r = replay_line('%s/r30015.30000000.pp%d.out' % (b, pp))
    f30f.append(gate_f48(r))
    ck('X2.b41.r30015.gate30.pp%d.stderr-empty' % pp, os.path.getsize('%s/r30015.30000000.pp%d.err' % (b, pp)) == 0)
ck('X2.b41.r30015.gate30.4pass-node-exact', len(set(map(tuple, f30f))) == 1, ','.join(f30f[0]))
ck('X2.b41.r30015.gate30.partner-match', f30f[0] == f30[0], ','.join(f30f[0]) + ' vs ' + ','.join(f30[0]))
g30file = open(b + '/r30015.gate.30000000.fields4-8').read().strip()
ck('X2.b41.r30015.gate30.fields48-file', g30file == ','.join(f30f[0]), g30file)
fdone = open(b + '/r30015.done').read().split()
ck('X2.b41.r30015.done-decisive-30M', fdone == [f30f[0][3], f30f[0][4], '30000000'], ' '.join(fdone))
# far third pair @40M
fta = third_row(b + '/r30015.third.A.40000000')
ftb = third_row(b + '/r30015.third.B.40000000')
ck('X2.b41.r30015.third.pair-node-identical', fta is not None and ftb is not None and pair_key(fta) == pair_key(ftb))
ck('X2.b41.r30015.third.partner-esc-match', far_partner_key(fta) == far_partner_key(ea), 'nodes %s vs %s' % (fta[6], ea[6]))
ck('X2.b41.r30015.third.partner-esc-match.B', far_partner_key(ftb) == far_partner_key(eb))
ftdone = open(b + '/r30015.third.done').read().split()
ck('X2.b41.r30015.third.done-consistent', ftdone == [fta[5], fta[6], '40000000', 'pair-identical'], ' '.join(ftdone))
ck('X2.b41.r30015.third.clean', fta[11] == 'clean' and ftb[11] == 'clean', fta[11])
# cross-implementation verdict agreement (verdict level only)
ck('X2.b41.cross-impl.verdict-agree', fta[5] == f30f[0][3] == '1', 'third=%s gate30=%s' % (fta[5], f30f[0][3]))
# far key matches partner key
ck('X2.b41.r30015.key', fta[9:11] == [wf[2], wf[3]] and fta[9:11] == ea[9:11], ':'.join(fta[9:11]))

total = len(checks)
print('X2PARTNER374041_OK checks=%d BAD=%d' % (total, bad) if bad == 0 else 'X2PARTNER374041_BAD checks=%d BAD=%d' % (total, bad))
sys.exit(0 if bad == 0 else 1)

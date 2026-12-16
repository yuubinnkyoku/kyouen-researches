#!/usr/bin/env python3
"""X2-lite independent re-derivation for the b33 pin-horizon kit (0120z xcheck).
Zero kit-code import. Row-side raws re-parsed from the staged kit; partner-side
values are the ones already verified from lane raws by x5lite_recount_0110z.py
(this script re-checks the kit witnesses against those pinned lane values).
Checks: gate 4/4 node-exact (fields 4-8) == gate.fields4-8 == claim expectation;
third A/B pair-identical (fields 1-8,10-, wallS excluded) == partner witness
(fields 3-8,10- modulo row id) == lane-pinned partner third; done/third.done
markers; WIN/LOSS form; input.csv + worklist-lines vs the pinned worklist;
measure.log resume shape (1 START banner, per-row START/gate/SKIP counts, 2 DONE
banners, 3 kill-induced resumes exactly as disclosed)."""
import sys
from collections import defaultdict

WORK = '/home/user/work/pinhz-b3132-xcheck'
KIT = WORK + '/staged/b33'
WORKLIST = '/home/user/knowledge/kyouen-research/_n11-154th-class23482-lane/input/probe-worklist.csv'

checks = []
def ck(name, cond, detail=''):
    checks.append((name, bool(cond)))
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + detail if detail else ''))

# row, partner, key, legal, form, gate_nodes, third_nodes, lane third fields3-8,10- (from X5-lite lane verification)
B33 = [
    (15727, 991, '1152921504606982145:8', 88, 1, 10493380, 12677765,
     '5,88,88,1,12677765,6461258,1152921504606982145,8,clean,quads=95670,ttOverwrites=8483461,memoPower=22'),
    (22737, 1611, '1154047404513689604:85899345920', 86, 2, 10603748, 12458404,
     '5,86,86,2,12458404,6766758,1154047404513689604,85899345920,clean,quads=95670,ttOverwrites=8264100,memoPower=22'),
    (40233, 2020, '1152921504875286532:16', 96, 2, 10645635, 12634108,
     '5,96,96,2,12634108,6678877,1152921504875286532,16,clean,quads=95670,ttOverwrites=8439804,memoPower=22'),
    (20217, 1614, '1153202979583557888:17825792', 78, 2, 10679198, 12636200,
     '5,78,78,2,12636200,7209186,1153202979583557888,17825792,clean,quads=95670,ttOverwrites=8441896,memoPower=22'),
    (60914, 1066, '1152921505143980032:1081344', 85, 1, 10738527, 12628072,
     '5,85,85,1,12628072,6909762,1152921505143980032,1081344,clean,quads=95670,ttOverwrites=8433768,memoPower=22'),
    (20697, 734, '1152921505160495105:32768', 88, 2, 10890331, 12230220,
     '5,88,88,2,12230220,6508297,1152921505160495105,32768,clean,quads=95670,ttOverwrites=8035916,memoPower=22'),
]
# pinned worklist rows
wl = {}
for i, line in enumerate(open(WORKLIST)):
    if i == 0: continue
    p = line.strip().split(',')
    wl[int(p[0])] = p  # probe_order, s5, lo, hi, legal, serving_class, ...

START_EXP = {15727: 1, 22737: 2, 40233: 1, 20217: 2, 60914: 2, 20697: 1}
GATE_EXP = {15727: 1, 22737: 2, 40233: 1, 20217: 1, 60914: 2, 20697: 1}
SKIP_EXP = {15727: 4, 22737: 3, 40233: 3, 20217: 2, 60914: 1, 20697: 1}

log = open(KIT + '/output/measure.log').read().splitlines()
cnt = defaultdict(int)
percnt = defaultdict(int)
for l in log:
    if 'PINHZ33_START' in l: cnt['STARTBANNER'] += 1
    elif 'PINHZ33_DONE' in l: cnt['DONEBANNER'] += 1
    elif ' SKIP (done)' in l: percnt[('SKIP', l.split()[1][1:])] += 1
    elif ' START r' in l: percnt[('START', l.split()[2][1:])] += 1
    elif ' node-exact result=' in l: percnt[('GATE', l.split()[1][1:])] += 1
    elif 'GATE_PARTNER_MATCH' in l: percnt[('GPM', l.split()[1][1:])] += 1
    elif 'third pair node-identical' in l: percnt[('TP', l.split()[1][1:])] += 1
    elif 'THIRD_PARTNER_MATCH' in l: percnt[('TPM', l.split()[1][1:])] += 1
ck('log: 1 START banner', cnt['STARTBANNER'] == 1, str(cnt['STARTBANNER']))
ck('log: 2 DONE banners', cnt['DONEBANNER'] == 2, str(cnt['DONEBANNER']))
ck('log: total lines == 54', len(log) == 54, str(len(log)))
for r in START_EXP:
    ck('log: r%d START==%d GATE==%d GPM==%d TP==1 TPM==1 SKIP==%d' % (r, START_EXP[r], GATE_EXP[r], GATE_EXP[r], SKIP_EXP[r]),
       percnt[('START', str(r))] == START_EXP[r] and percnt[('GATE', str(r))] == GATE_EXP[r]
       and percnt[('GPM', str(r))] == GATE_EXP[r] and percnt[('TP', str(r))] == 1
       and percnt[('TPM', str(r))] == 1 and percnt[('SKIP', str(r))] == SKIP_EXP[r],
       'got S%d G%d M%d T%d D%d K%d' % tuple(percnt[(k, str(r))] for k in ['START', 'GATE', 'GPM', 'TP', 'TPM', 'SKIP']))
ck('log: no bad tokens', not any(t in ' '.join(log) for t in ['FAIL', 'ERROR', 'conflict', 'INDEF']))

for row, pt, key, legal, form, gnodes, tnodes, lane3 in B33:
    pre = 'r%d' % row
    # gate pp1-4
    f48 = set()
    for p in range(1, 5):
        lines = [l for l in open('%s/output/%s.15000000.pp%d.out' % (KIT, pre, p)) if l.startswith('replay,')]
        f = l = lines[0].rstrip('\n').split(',')
        f48.add(','.join(f[3:8]))
    ck('%s gate 4/4 fields4-8 identical' % pre, len(f48) == 1, str(f48))
    got = f48.pop()
    ck('%s gate == claim expectation' % pre,
       got == '%d,0,15000000,%d,%d' % (legal, form, gnodes), got)
    gfile = open(KIT + '/output/%s.gate.fields4-8' % pre).read().strip()
    ck('%s gate.fields4-8 file == raws' % pre, gfile == got, gfile)
    # done marker
    d = open(KIT + '/output/%s.done' % pre).read().strip().split()
    ck('%s done marker' % pre, d == [str(form), str(gnodes), '15000000'], ' '.join(d))
    # third A/B
    ta = [l.rstrip('\n').split(',') for l in open(KIT + '/output/%s.third.A.15000000' % pre) if l.startswith('third,')][0]
    tb = [l.rstrip('\n').split(',') for l in open(KIT + '/output/%s.third.B.15000000' % pre) if l.startswith('third,')][0]
    ck('%s third A/B pair-identical (1-8,10-)' % pre, ta[:8] == tb[:8] and ta[9:] == tb[9:])
    ck('%s third form/nodes == claim' % pre,
       int(ta[5]) == form and int(ta[6]) == tnodes and ta[11] == 'clean',
       'res=%s n1=%s n2=%s st=%s' % (ta[5], ta[6], ta[7], ta[11]))
    ck('%s third key == claim' % pre, ta[9] + ':' + ta[10] == key)
    # third.done
    td = open(KIT + '/output/%s.third.done' % pre).read().strip().split()
    ck('%s third.done marker' % pre, td == [str(form), str(tnodes), '15000000', 'pair-identical'], ' '.join(td))
    # partner witness == lane-pinned partner third (fields 3-8,10-)
    wit = [l.rstrip('\n').split(',') for l in open('%s/input/r%d.third.A.15000000.witness' % (KIT, pt)) if l.startswith('third,')][0]
    ck('%s partner witness == lane third (3-8,10-)' % pre,
       ','.join(wit[2:8] + wit[9:]) == lane3, ','.join(wit[2:8] + wit[9:]))
    # row third == partner witness modulo row id (fields 3-8,10-)
    ck('%s row third == partner witness modulo id' % pre,
       ta[2:8] == wit[2:8] and ta[9:] == wit[9:])
    # worklist-lines
    wl_lines = open(KIT + '/input/worklist-lines-for-%s.txt' % pre).read().strip().splitlines()
    ck('%s worklist-lines: header+2' % pre, len(wl_lines) == 3 and wl_lines[0].startswith('probe_order'))
    prow = wl[pt]; rrow = wl[row]
    ck('%s worklist-lines partner line == worklist' % pre, wl_lines[1] == ','.join(prow))
    ck('%s worklist-lines row line == worklist' % pre, wl_lines[2] == ','.join(rrow))
    ck('%s worklist key/legal' % pre, rrow[2] + ':' + rrow[3] == key and int(rrow[4]) == legal)
    # input.csv
    ic = open(KIT + '/input/%s.input.csv' % pre).read().strip().split(',')
    ck('%s input.csv' % pre, ic == ['target', '0', '5', key.split(':')[0], key.split(':')[1], str(legal), '0', '0', '0', '0', '0'], ','.join(ic))
    # log values
    gl = [l for l in log if l.endswith('node-exact result=%d nodes=%d' % (form, gnodes)) and l.split()[1] == pre]
    ck('%s log gate lines == expected count' % pre, len(gl) == GATE_EXP[row], str(len(gl)))
    tl = [l for l in log if 'third pair node-identical' in l and l.split()[1] == pre]
    ck('%s log third line values' % pre,
       len(tl) == 1 and ('result=%d nodes=%d' % (form, tnodes)) in tl[0], tl[0] if tl else 'NONE')

npass = sum(1 for _, ok in checks if ok)
print('X2LITE33_%s checks=%d BAD=%d' % ('OK' if npass == len(checks) else 'BAD', len(checks), len(checks) - npass))
sys.exit(0 if npass == len(checks) else 1)

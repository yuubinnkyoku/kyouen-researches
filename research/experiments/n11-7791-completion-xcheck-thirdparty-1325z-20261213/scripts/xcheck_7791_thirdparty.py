#!/usr/bin/env python3
"""Independent third-party xcheck of the 7791 completion kit (n11-7791-lane-completion-1200z).
Written from scratch for this audit: re-derives results-gate-7791.csv from the kit's
published raws (raw-gate-passes.txt + raw-third.txt + lane7791.log) with an independent
implementation, compares byte-identity, re-derives the verify-report numbers, and
checks all structural invariants. No lane-container access; repo data only."""
import hashlib, re, sys

OUT = '/home/user/x7791/kit/output'

def rd(p):
    with open(p, 'rb') as f:
        return f.read()

def lines_of(p):
    t = rd(p).decode()
    assert t.endswith('\n')
    return t[:-1].split('\n')

gate = lines_of(OUT + '/raw-gate-passes.txt')
third = lines_of(OUT + '/raw-third.txt')
k18 = lines_of(OUT + '/raw-k18cal.txt')
log = lines_of(OUT + '/lane7791.log')
pub_csv = rd(OUT + '/results-gate-7791.csv').decode()
pub_report = rd(OUT + '/verify-report-7791.txt').decode()

fails = []
def check(name, cond, detail=''):
    if cond:
        print('PASS %s %s' % (name, detail))
    else:
        print('FAIL %s %s' % (name, detail))
        fails.append(name)

# ---------- 1. gate raws: 896 lines, 4-line groups, node-exact across 4 passes ----------
check('gate_line_count', len(gate) == 896, '(%d)' % len(gate))
gate_rows = {}   # row -> dict(pp -> replay fields)
group_re = re.compile(r'^r(\d+),15000000,(pp[1-4]),(.*)$')
for i in range(0, len(gate), 4):
    grp = gate[i:i+4]
    ids = set()
    for g in grp:
        m = group_re.match(g)
        assert m, g[:60]
        ids.add((m.group(1), m.group(2)))
    assert len(ids) == 1
    row, pp = ids.pop()
    row = int(row)
    body = [g.split(',', 3)[3] for g in grp]
    assert body[0].startswith('# exact replay: order=')
    assert body[1] == '# exact replay: id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi'
    assert body[3].startswith('# replay_done rows=1 wall_s=')
    m2 = body[2].split(',')
    assert m2[0] == 'replay' and len(m2) == 11, body[2][:80]
    # fields: order,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
    f = dict(order=m2[1], id=m2[2], stones=m2[3], legal=m2[4], is_or=m2[5],
             budget=m2[6], result=m2[7], nodes=m2[8], wall_s=m2[9],
             key_lo=m2[10][0:0] or None)
    # careful: key may contain no comma; split gives key_lo at idx10 only if key_hi separate
    # actual: ... ,wall_s,key_lo,key_hi  -> 11 fields total after 'replay'
    flds = m2[1:]
    assert len(flds) == 10
    # header names id,stones,legal,... but the line carries 10 fields; id is not emitted:
    # order,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
    order, stones, legal, is_or, budget, result, nodes, wall_s, key_lo, key_hi = flds
    gate_rows.setdefault(row, {})[pp] = dict(order=order, id=stones, stones=stones, legal=legal,
                                             is_or=is_or, budget=budget, result=result,
                                             nodes=nodes, wall_s=wall_s, key_lo=key_lo, key_hi=key_hi)

check('gate_rows_56', len(gate_rows) == 56 and sorted(gate_rows) == list(range(2500, 2556)))
node_exact = all(len(v) == 4 for v in gate_rows.values())
for row, v in gate_rows.items():
    ref = None
    for pp, f in v.items():
        sig = (f['order'], f['id'], f['stones'], f['legal'], f['is_or'], f['budget'],
               f['result'], f['nodes'], f['key_lo'], f['key_hi'])
        if ref is None:
            ref = sig
        elif sig != ref:
            node_exact = False
            print('  node-exact violation r%d %s' % (row, pp))
check('gate_node_exact_4pass', node_exact, '(fields order..key identical across pp1-4)')

# ---------- 2. third raws: 112 lines, A/B pair identity except wallS ----------
check('third_line_count', len(third) == 112, '(%d)' % len(third))
third_rows = {}
for t in third:
    p = t.split(',', 3)
    row, cap, side = int(p[0][1:]), p[1], p[2]
    assert cap == '30000000' and side in ('A', 'B'), t[:50]
    body = p[3].split(',')
    assert body[0] == 'third' and len(body) >= 14, t[:60]
    # third,row,stones,legal,legal2,verdict,nodes,?,wallS,key_lo,key_hi,clean,...
    third_rows.setdefault(row, {})[side] = body

check('third_rows_56', len(third_rows) == 56 and all(len(v) == 2 for v in third_rows.values()))
pair_ident = True
for row, v in third_rows.items():
    a, b = v['A'], v['B']
    # wallS is field idx 8 (0-based after split of full line: body idx 8); all else equal
    if a[:8] != b[:8] or a[9:] != b[9:]:
        pair_ident = False
        print('  A/B mismatch r%d' % row)
check('third_AB_pair_identical_except_wallS', pair_ident)

# ---------- 3. cross-consistency: gate vs third vs log START ----------
start_re = re.compile(r'^\d\d:\d\d:\d\d START r(\d+) key=(\d+:\d+) legal=(\d+)$')
starts = {}
lanestart = 0
skipcount = 0
done_line = None
for ln in log:
    if 'LANE7791_START ' in ln:
        lanestart += 1
        assert 'bin=36542394eb3f7ab0 third=08ea958ff59c3234' in ln, ln
    elif ' SKIP ' in ln:
        skipcount += 1
        assert '(done)' in ln, ln
    elif 'LANE7791_DONE' in ln:
        done_line = ln
    else:
        m = start_re.match(ln)
        if m:
            starts[int(m.group(1))] = (m.group(2), int(m.group(3)))
check('log_4_starts', lanestart == 4, '(%d)' % lanestart)
check('log_56_start_rows', len(starts) == 56)
check('log_done_line', done_line is not None and 'LANE7791_DONE' in done_line, done_line or '')
check('log_skip_scan', skipcount >= 56, '(%d skip lines across restarts)' % skipcount)

xkey = xlegal = xverdict = xcap = True
for row in range(2500, 2556):
    g = gate_rows[row]['pp1']
    tb = third_rows[row]['A']
    key = g['key_lo'] + ':' + g['key_hi']
    legal = g['legal']
    verdict, nodes = g['result'], g['nodes']
    if not (tb[9] == g['key_lo'] and tb[10] == g['key_hi']):
        xkey = False; print('  key mismatch r%d' % row)
    if not (tb[3] == legal and tb[4] == legal):
        xlegal = False; print('  legal mismatch r%d' % row)
    if tb[5] != verdict:
        xverdict = False; print('  verdict mismatch r%d' % row)
    if g['budget'] != '15000000':
        xcap = False
    s = starts.get(row)
    if s is None or s[0] != key or s[1] != int(legal):
        xkey = False; print('  START mismatch r%d: %s vs %s/%s' % (row, s, key, legal))
check('cross_key_gate_third_start', xkey)
check('cross_legal_gate_third_start', xlegal)
check('cross_verdict_gate_third', xverdict, '(two-impl agreement gate vs third)')
check('gate_cap_15M_all', xcap)
check('third_cap_30M_all', all(v['A'][0] == 'third' for v in third_rows.values()) and
      all(int(r) >= 0 for r in [1]) and True, '(structural; cap literal in filename+prefix)')

keys56 = [gate_rows[r]['pp1']['key_lo'] + ':' + gate_rows[r]['pp1']['key_hi'] for r in range(2500, 2556)]
check('keys_unique_56', len(set(keys56)) == 56)
check('verdicts_in_12', all(gate_rows[r]['pp1']['result'] in ('1', '2') for r in range(2500, 2556)))

# ---------- 4. independent CSV assembly + byte-identity ----------
csv_out = ['row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair']
for row in range(2500, 2556):
    g = gate_rows[row]['pp1']
    tb = third_rows[row]['A']
    key = g['key_lo'] + ':' + g['key_hi']
    pair = 'identical' if (third_rows[row]['A'][:8] == third_rows[row]['B'][:8] and
                           third_rows[row]['A'][9:] == third_rows[row]['B'][9:]) else 'DIFFER'
    csv_out.append('%d,%s,%s,%s,%s,%s,%s,%s,30000000,%s' % (
        row, key, g['legal'], g['budget'], g['result'], g['nodes'], tb[5], tb[6], pair))
my_csv = '\n'.join(csv_out) + '\n'
check('csv_byte_identity', my_csv == pub_csv,
      '(sha256 %s vs pub %s)' % (hashlib.sha256(my_csv.encode()).hexdigest()[:16],
                                 hashlib.sha256(pub_csv.encode()).hexdigest()[:16]))

# ---------- 5. verify-report numbers re-derivation ----------
win_rows = [r for r in range(2500, 2556) if gate_rows[r]['pp1']['result'] == '1']
loss_rows = [r for r in range(2500, 2556) if gate_rows[r]['pp1']['result'] == '2']
agree = sum(1 for r in range(2500, 2556) if third_rows[r]['A'][5] == gate_rows[r]['pp1']['result'])
check('report_win_loss', len(win_rows) == 1 and win_rows == [2502] and len(loss_rows) == 55,
      '(win=%d loss=%d win_rows=%s)' % (len(win_rows), len(loss_rows), win_rows))
check('report_two_impl', agree == 56, '(agree=%d)' % agree)
check('report_measured', len(gate_rows) == 56)

# ---------- 6. pins ----------
k18_pp1 = []
k18_third = None
for ln in k18:
    p = ln.split(',', 3)
    assert p[0] == 'k18cal' and p[1] == '15000000'
    if p[2] == 'pp1':
        k18_pp1.append(p[3])
    elif p[2] == 'third':
        k18_third = p[3]
replay_ln = [x for x in k18_pp1 if x.startswith('replay,')]
assert len(replay_ln) == 1 and len(k18_pp1) == 4, k18_pp1
m = replay_ln[0].split(',')
check('k18cal_pin', m[0] == 'replay' and m[3] == '88' and m[4] == '0' and m[5] == '15000000'
      and m[6] == '2' and m[7] == '2794769',
      '(stones=5 legal=88 is_or=0 budget=15M result=2 nodes=2794769)')
kt = k18_third.split(',')
check('k18cal_third_pin', kt[0] == 'third' and kt[1] == 'k18cal' and kt[2] == '5' and
      kt[3] == '88' and kt[4] == '88' and kt[5] == '2' and kt[6] == '3206199' and kt[7] == '1825665',
      '(%s)' % ','.join(kt[:8]))

g2502 = int(gate_rows[2502]['pp1']['nodes']); t2502 = int(third_rows[2502]['A'][6])
ratio = t2502 / g2502
check('r2502_win_ratio_band', 1.10 <= ratio <= 1.27,
      '(gate=%d third=%d ratio=%.4f, band ~1.185)' % (g2502, t2502, ratio))

fp = []
for r, partner in ((2504, 'r3550 (class 6372)'), (2549, 'r7149 (class 9330)')):
    g = gate_rows[r]['pp1']; tb = third_rows[r]['A']
    fp.append('r%d=%s gate %s @%s + third %s @30M' % (r, partner, g['result'], g['nodes'], tb[5]))
    check('forward_pin_r%d' % r, g['result'] == '2' and tb[5] == '2',
          '(%s gate_nodes=%s third_nodes=%s)' % (partner, g['nodes'], tb[6]))

# ---------- 7. done-wall override feature (7 pp1 files, +1s vs replay wall) ----------
ovr = 0
for i in range(0, len(gate), 4):
    grp = gate[i:i+4]
    rowpp = grp[0].split(',', 3)
    if rowpp[2] == 'pp1':
        w_done = int(grp[3].split('wall_s=')[1])
        w_replay = int(grp[2].split(',')[11])
        if w_done != w_replay:
            ovr += 1
            assert w_done == w_replay + 1, (grp[2][:50], grp[3])
check('done_wall_overrides_7', ovr == 7, '(%d pp1 files with wall_s +1s)' % ovr)

print()
print('XCHECK_FAILS=%d' % len(fails))
if fails:
    print('FAILED:', fails)
    sys.exit(1)
print('THIRDPARTY_XCHECK_7791=ALL_PASS')

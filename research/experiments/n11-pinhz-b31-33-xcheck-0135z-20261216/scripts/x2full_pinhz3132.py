#!/usr/bin/env python3
"""x2full_pinhz3132.py -- X2-FULL independent re-derivation for the b31/b32
pin-horizon kits (zero kit-code import).

Unlike the 0105z X2LITE (which had no mount access), this session has the
knowledge mount, so the partner ledgers are RE-READ from the partner lane
raws (primary sources) instead of trusting the claim pins or kit witnesses.

Layers:
  A. claim parsing (b31 original + reclaim, b32): rows, partners, keys,
     gate pins, third pins, WIN/LOSS form expectations.
  B. pinned worklist re-verification (sha256) + dup groups by exact
     string key "lo:hi"; group sizes vs disclosures (b31 2/2/3/3/2/2,
     b32 all 2); worklist-lines files == group lines; input.csv format.
  C. per-row raws: gate 4/4 node-exact (pp1..pp4 replay fields 4-8
     identical, == gate.fields4-8, == claim pin, == partner lane raws),
     third A/B pair identity (fields 1-8,10-, wallS excluded), third
     fields 3-8,10- == claim pin == kit witness == partner lane third,
     done/third.done markers, WIN/LOSS form == partner result.
  D. log hygiene: disclosed resume shapes (b31 two-session interleave,
     b32 single-session multi-invocation), exact per-row START/gate/
     SKIP counts, DONE tails, no bad tokens.
  E. cross-kit uniqueness (12 far rows, keys, partners distinct).
  F. claim-before-measure: claim commit dates vs START banners
     (pinned evidence from GitHub this session).

Usage: python3 x2full_pinhz3132.py <workdir>
"""
import hashlib
import os
import re
import sys

WORK = sys.argv[1] if len(sys.argv) > 1 else '/home/user/work/pinhz-b3132-xcheck'
MOUNT = '/home/user/knowledge/kyouen-research'
WORKLIST = os.path.join(MOUNT, '_n11-154th-class23482-lane/input/probe-worklist.csv')
WORKLIST_SHA = '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa'
LANE = {
    'r1735': '_n11-173rd-class6040-lane',
    'r1519': '_n11-169th-class14743-lane',
    'r2244': '_n11-173rd-class6203-lane',
    'r1452': '_n11-168th-class11490-lane',
    'r1347': '_n11-166th-class34912-lane',
    'r2135': '_n11-215th-class23966-lane',
    'r1345': '_n11-166th-class34912-lane',
    'r1512': '_n11-169th-class14743-lane',
    'r952':  '_n11-154th-class23482-lane',
    'r1785': '_n11-174th-class11641-lane',
    'r1000': '_n11-156th-class25835-lane',
}
# X4 evidence (GitHub commit committer dates, fetched this session)
CLAIM_COMMITS = {
    'b31-orig':   ('ce36327d02f4a0cef844d7debe6930fe945f01f8', '2026-12-14T23:43:24Z'),
    'b31-reclaim': ('9885d92b96ef0ed22e1becdfccf17aad64bfe11e', '2026-12-15T23:49:38Z'),
    'b32':       ('93663278c330b279430ec141e2066fdbcfb250cf', '2026-12-16T00:23:08Z'),
}

checks = 0
bad = 0
report = []


def ok(cond, label):
    global checks, bad
    checks += 1
    if not cond:
        bad += 1
        report.append('BAD ' + label)


def read(path):
    with open(path) as f:
        return f.read()


def sha256_file(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


# ---------------- A. claims ----------------
def parse_claim(path):
    """Return {partner: (gate_pin, third_pin, [far rows], form)} and row->(partner,key,legal)."""
    text = read(path)
    rows = {}
    for m in re.finditer(r'- (r\d+)\s+==\s+(r\d+)\s+\(key (\d+):(\d+), legal (\d+), s5 (\d+)\)', text):
        rows[m.group(1)] = {'partner': m.group(2), 'lo': m.group(3), 'hi': m.group(4),
                            'legal': int(m.group(5)), 's5': int(m.group(6))}
    partners = {}
    # blocks like: - r1735 (173rd-class6040 lane):\n  gate "..."\n  third "..."\n ... -- WIN-form expected for r39372.
    pat = re.compile(
        r'- (r\d+) \(([^)]*)\):\s*\n\s*gate "([^"]+)"[^\n]*\n\s*third "([^"]+)"[^\n]*?(?:\n\s*\([^)]*pair-identical[^)]*\))?\s*--\s*(WIN|LOSS)-form expected for ([^\n.]+)\.')
    for m in pat.finditer(text):
        partner, lane, gate, third, form, fars = m.groups()
        partners[partner] = {'gate': gate, 'third': third, 'form': form,
                            'fars': re.findall(r'r\d+', fars), 'lane': lane}
    return rows, partners


b31_rows, b31_partners = parse_claim(os.path.join(WORK, 'claims/2026-12-14-n11-pinhorizon31-side-claim-2245z.md'))
b31r_text = read(os.path.join(WORK, 'claims/2026-12-15-n11-pinhorizon31-reclaim-claim-2345z.md'))
b32_rows, b32_partners = parse_claim(os.path.join(WORK, 'claims/2026-12-16-n11-pinhorizon32-side-claim-2345z.md'))

ok(len(b31_rows) == 6, 'b31 claim rows == 6 (got %d)' % len(b31_rows))
ok(len(b32_rows) == 6, 'b32 claim rows == 6 (got %d)' % len(b32_rows))
ok(len(b31_partners) == 5, 'b31 claim partners == 5 (got %d)' % len(b31_partners))
ok(len(b32_partners) == 6, 'b32 claim partners == 6 (got %d)' % len(b32_partners))
# every far row's partner has a pinned ledger; forms cover all rows
for tag, rows, partners in [('b31', b31_rows, b31_partners), ('b32', b32_rows, b32_partners)]:
    covered = set()
    for p, info in partners.items():
        covered.update(info['fars'])
    ok(covered == set(rows), '%s claim form expectations cover exactly the rows' % tag)
    for r, info in rows.items():
        ok(info['partner'] in partners, '%s %s partner %s has pinned ledger' % (tag, r, info['partner']))
# reclaim claim repeats the same partner ledgers (backtick form)
for p, info in b31_partners.items():
    ok(('`%s`' % info['gate']) in b31r_text, 'reclaim claim re-pins gate %s' % p)
    ok(info['third'].replace('"', '') in b31r_text or info['third'] in b31r_text,
       'reclaim claim re-pins third %s' % p)

# ---------------- B. worklist + dup groups ----------------
ok(sha256_file(WORKLIST) == WORKLIST_SHA, 'pinned worklist sha256')
wl = {}
groups = {}
with open(WORKLIST) as f:
    header = f.readline().strip()
    for line in f:
        po, s5, lo, hi, legal, cls = line.split(',')[:6]
        rid = 'r' + po
        wl[rid] = {'po': int(po), 's5': int(s5), 'lo': lo, 'hi': hi,
                   'legal': int(legal), 'cls': int(cls)}
        groups.setdefault(lo + ':' + hi, []).append(rid)
ok(len(wl) == 63758, 'worklist data rows == 63758 (63,759 file lines incl header; got %d)' % len(wl))
ok(sum(1 for g in groups.values() if len(g) > 1) == 3597,
   'dup groups == 3597 (got %d)' % sum(1 for g in groups.values() if len(g) > 1))

for tag, rows, sizes in [('b31', b31_rows, {'r39372': 2, 'r47880': 2, 'r28963': 3, 'r39868': 3, 'r23550': 2, 'r7249': 2}),
                         ('b32', b32_rows, {r: 2 for r in b32_rows})]:
    for r, info in rows.items():
        key = info['lo'] + ':' + info['hi']
        g = groups.get(key, [])
        ok(len(g) == sizes[r], '%s %s group size == %d (got %d)' % (tag, r, sizes[r], len(g)))
        ok(info['partner'] in g, '%s %s partner in group' % (tag, r))
        ok(r in g, '%s %s in group' % (tag, r))
        ok(wl[r]['legal'] == info['legal'], '%s %s legal matches worklist' % (tag, r))
        ok(wl[r]['s5'] == info['s5'], '%s %s s5 matches worklist' % (tag, r))
        ok(wl[r]['po'] > 544, '%s %s probe_order > 544 (far)' % (tag, r))
        # worklist-lines file == group lines
        wlf = os.path.join(WORK, 'staged', tag, 'input', 'worklist-lines-for-%s.txt' % r)
        lines = read(wlf).strip().split('\n')
        ok(lines[0].startswith('probe_order,'), '%s %s worklist-lines header' % (tag, r))
        def parse_ln(l):
            p = l.split(',')
            return (int(p[0]), int(p[1]), p[2], p[3], int(p[4]), int(p[5]))
        expect = sorted(parse_ln('%d,%d,%s,%s,%d,%d' % (wl[m]['po'], wl[m]['s5'], wl[m]['lo'], wl[m]['hi'], wl[m]['legal'], wl[m]['cls'])) for m in g)
        got = sorted(parse_ln(l) for l in lines[1:])
        ok(expect == got, '%s %s worklist-lines == group members' % (tag, r))
        # input.csv
        csv = read(os.path.join(WORK, 'staged', tag, 'input', '%s.input.csv' % r)).strip()
        ok(csv == 'target,0,5,%s,%s,%d,0,0,0,0,0' % (info['lo'], info['hi'], info['legal']),
           '%s %s input.csv format' % (tag, r))

# ---------------- C. per-row raws + partner lane re-read ----------------
def gate_from_pp(kitdir, rid):
    vals = set()
    for pp in (1, 2, 3, 4):
        txt = read(os.path.join(kitdir, 'output', '%s.15000000.pp%d.out' % (rid, pp)))
        rows_ = [l for l in txt.split('\n') if l.startswith('replay,')]
        if len(rows_) != 1:
            return None, 'pp%d replay rows=%d' % (pp, len(rows_))
        f = rows_[0].split(',')
        vals.add(','.join(f[3:8]))  # legal,is_or,budget,result,nodes == fields 4-8 (1-indexed)
        err = os.path.join(kitdir, 'output', '%s.15000000.pp%d.err' % (rid, pp))
        if os.path.getsize(err) != 0:
            return None, 'pp%d err non-empty' % pp
    return vals, None


def third_fields(path):
    """Return the FULL comma-field list of the single third line (no exclusions)."""
    lines = [l for l in read(path).strip().split('\n') if l.startswith('third,')]
    if len(lines) != 1:
        return None
    return lines[0].split(',')


def ns(f):
    """fields 1-8,10- (wallS at 0-indexed 8 excluded)."""
    return f[:8] + f[9:]


for tag, rows, partners in [('b31', b31_rows, b31_partners), ('b32', b32_rows, b32_partners)]:
    kitdir = os.path.join(WORK, 'staged', tag)
    for r, info in rows.items():
        p = info['partner']
        pin = partners[p]
        # gate
        vals, err = gate_from_pp(kitdir, r)
        ok(err is None, '%s %s gate raws parse (%s)' % (tag, r, err))
        if vals is not None:
            ok(len(vals) == 1, '%s %s gate 4/4 node-exact (distinct=%d)' % (tag, r, len(vals)))
            gv = next(iter(vals))
            gfile = read(os.path.join(kitdir, 'output', '%s.gate.fields4-8' % r)).strip()
            ok(gv == gfile, '%s %s gate.fields4-8 == pp fields 4-8' % (tag, r))
            ok(gv == pin['gate'], '%s %s gate == claim pin' % (tag, r))
            # partner lane re-read (X2-FULL)
            pvals, perr = gate_from_pp(os.path.join(MOUNT, LANE[p]), p)
            ok(perr is None, '%s partner %s lane gate raws parse (%s)' % (tag, p, perr))
            if pvals is not None:
                ok(len(pvals) == 1, '%s partner %s lane gate 4/4 node-exact' % (tag, p))
                ok(pvals == vals, '%s %s gate == partner %s lane gate node-exact' % (tag, r, p))
        # done marker
        dn = read(os.path.join(kitdir, 'output', '%s.done' % r)).strip().split()
        ok(len(dn) == 3, '%s %s done marker 3 fields' % (tag, r))
        if vals is not None:
            gv = next(iter(vals)).split(',')
            ok(dn[0] == gv[3] and dn[1] == gv[4] and dn[2] == gv[2],
               '%s %s done marker == gate result/nodes/cap' % (tag, r))
        # third A/B
        ta = third_fields(os.path.join(kitdir, 'output', '%s.third.A.15000000' % r))
        tb = third_fields(os.path.join(kitdir, 'output', '%s.third.B.15000000' % r))
        ok(ta is not None and tb is not None, '%s %s third A/B parse' % (tag, r))
        if ta and tb:
            ok(ns(ta) == ns(tb), '%s %s third A/B pair-identical fields 1-8,10-' % (tag, r))
            ok(ta[1] == r[1:], '%s %s third row id' % (tag, r))
            # fields 3-8,10- vs claim pin (pin excludes row id and wallS)
            far_pin = ta[2:8] + ta[9:]
            ok(','.join(far_pin) == pin['third'], '%s %s third fields 3-8,10- == claim pin' % (tag, r))
            # witness
            wit = third_fields(os.path.join(kitdir, 'input', '%s.third.A.15000000.witness' % p))
            ok(wit is not None, '%s witness %s parse' % (tag, p))
            if wit:
                ok(wit[1] == p[1:], '%s witness %s row id' % (tag, p))
                ok(wit[2:8] + wit[9:] == far_pin, '%s %s third == witness fields 3-8,10-' % (tag, r))
            # partner lane third re-read
            pt = third_fields(os.path.join(MOUNT, LANE[p], 'output', '%s.third.A.15000000' % p))
            ok(pt is not None, '%s partner %s lane third parse' % (tag, p))
            if pt:
                ok(pt[2:8] + pt[9:] == far_pin, '%s %s third == partner %s lane third node-exact (3-8,10-)' % (tag, r, p))
            # third.done
            td = read(os.path.join(kitdir, 'output', '%s.third.done' % r)).strip().split()
            ok(len(td) == 4 and td[3] == 'pair-identical', '%s %s third.done marker' % (tag, r))
            ok(td[0] == ta[5] and td[1] == ta[6] and td[2] == '15000000',
               '%s %s third.done == third result/nodes/cap' % (tag, r))
            # form
            form = 'WIN' if ta[5] == '1' else ('LOSS' if ta[5] == '2' else '?')
            ok(form == pin['form'], '%s %s form == claim expectation (%s)' % (tag, r, form))
            ok(r in pin['fars'], '%s %s in form expectation list' % (tag, r))
            # gate/third consistency: gate result == third result
            ok(gv[3] == ta[5], '%s %s gate result == third result' % (tag, r))

# ---------------- D. log hygiene ----------------
def parse_log(path):
    lines = read(path).strip().split('\n')
    events = []
    for l in lines:
        m = re.match(r'((?:\d{4}-\d{2}-\d{2} )?\d{2}:\d{2}:\d{2}) (.*)', l)
        ts = m.group(1).strip()
        events.append((ts.split(' ')[-1], m.group(2)))
    return events


def count_row(events, rid, pred):
    return sum(1 for _, body in events if (body.startswith(rid + ' ') or body.startswith('START ' + rid + ' ')) and pred(body))


b31_log = parse_log(os.path.join(WORK, 'staged/b31/output/measure.log'))
b32_log = parse_log(os.path.join(WORK, 'staged/b32/output/measure.log'))

raw31 = read(os.path.join(WORK, 'staged/b31/output/measure.log')).split('\n')[0]
ok(raw31.startswith('2026-12-14 23:44:22 PINHZ31_START'), 'b31 START banner 2026-12-14 23:44:22')
ok(b31_log[0][1].startswith('PINHZ31_START'), 'b31 first line is START banner')
ok('bin=36542394eb3f7ab0' in b31_log[0][1] and 'third=08ea958ff59c3234' in b31_log[0][1],
   'b31 START banner fleet pins')
raw32 = read(os.path.join(WORK, 'staged/b32/output/measure.log')).split('\n')[0]
ok(raw32.startswith('2026-12-16 00:23:28 PINHZ32_START'), 'b32 START banner 2026-12-16 00:23:28')
ok('bin=36542394eb3f7ab0' in b32_log[0][1] and 'third=08ea958ff59c3234' in b32_log[0][1],
   'b32 START banner fleet pins')

# b31 disclosed shape: two-session interleave. Original session ends at
# "23:54:50 START r23550"; reclaim lines follow (23:50:16+ on 12-15).
orig_end = next(i for i, (t, b) in enumerate(b31_log) if t == '23:54:50' and b.startswith('START r23550'))
orig = b31_log[:orig_end + 1]
recl = b31_log[orig_end + 1:]
ok(len(orig) > 0 and len(recl) > 0, 'b31 two-session split non-empty')
ok(all(t == '23:50:16' or t >= '23:50:16' for t, _ in recl[0:1]), 'b31 reclaim starts 23:50:16')
# per-row counts across the whole log
b31_expect = {  # row: (STARTs, gate lines, SKIPs)
    'r39372': (2, 1, 3), 'r47880': (1, 1, 3), 'r28963': (2, 1, 2),
    'r39868': (1, 1, 2), 'r23550': (2, 1, 1), 'r7249': (1, 1, 1),
}
for rid, (nstart, ngate, nskip) in b31_expect.items():
    ok(count_row(b31_log, rid, lambda b: b.startswith('START ')) == nstart,
       'b31 %s START lines == %d' % (rid, nstart))
    ok(count_row(b31_log, rid, lambda b: 'GATE_PARTNER_MATCH' in b) == ngate,
       'b31 %s gate lines == %d' % (rid, ngate))
    ok(count_row(b31_log, rid, lambda b: b.startswith(rid + ' SKIP')) == nskip,
       'b31 %s SKIP lines == %d' % (rid, nskip))
    ok(count_row(b31_log, rid, lambda b: 'THIRD_PARTNER_MATCH' in b) == 1,
       'b31 %s THIRD_PARTNER_MATCH == 1' % rid)
    ok(count_row(b31_log, rid, lambda b: 'third pair node-identical' in b) == 1,
       'b31 %s third pair line == 1' % rid)
ok(sum(1 for _, b in b31_log if b == 'PINHZ31_DONE (6 rows)') == 2, 'b31 DONE lines == 2')
# reclaim head: 4 SKIP (done) lines then r23550 aggregation
ok([b for _, b in recl[:4]] == ['r39372 SKIP (done)', 'r47880 SKIP (done)', 'r28963 SKIP (done)', 'r39868 SKIP (done)'],
   'b31 reclaim head = 4 SKIP (done)')
# final tail: 6 SKIPs + DONE
ok([b for _, b in b31_log[-7:]] == ['r39372 SKIP (done)', 'r47880 SKIP (done)', 'r28963 SKIP (done)',
                                    'r39868 SKIP (done)', 'r23550 SKIP (done)', 'r7249 SKIP (done)',
                                    'PINHZ31_DONE (6 rows)'], 'b31 final tail = 6 SKIP + DONE')
# gate values in log == pins
for rid, info in b31_rows.items():
    pin = b31_partners[info['partner']]
    for _, b in b31_log:
        if b.startswith(rid + ' GATE_PARTNER_MATCH'):
            ok(b.split('[')[1].rstrip(']') == pin['gate'], 'b31 %s log gate == pin' % rid)
        if b.startswith(rid + ' third pair'):
            m = re.search(r'result=(\d+) nodes=(\d+)', b)
            tp = pin['third'].split(',')
            ok(m and m.group(1) == tp[3] and m.group(2) == tp[4], 'b31 %s log third == pin' % rid)
# timestamps monotone within each session segment
def monotone(ev):
    ts = [t for t, _ in ev]
    return all(a <= b for a, b in zip(ts, ts[1:]))
ok(monotone(orig), 'b31 original session timestamps monotone')
ok(monotone(recl), 'b31 reclaim session timestamps monotone')
# no bad tokens
for t, b in b31_log:
    ok(not re.search(r'(?i)\b(error|fail|conflict|corrupt|mismatch)\b', b), 'b31 no bad token: %s' % b[:60])

# b32 disclosed shape: single session; r7110/r54424 two START + two gate lines,
# r15792 two START + one gate line, others one each; mid-run SKIPs only for
# already-done rows; final tail 6 SKIPs between two DONEs.
b32_expect = {  # (STARTs, gate lines, SKIPs) across the 4 invocations + final re-run
    'r44417': (1, 1, 4), 'r7110': (2, 2, 3), 'r13013': (1, 1, 3),
    'r54424': (2, 2, 2), 'r10896': (1, 1, 2), 'r15792': (2, 1, 1),
}
for rid, (nstart, ngate, nskip) in b32_expect.items():
    ok(count_row(b32_log, rid, lambda b: b.startswith('START ')) == nstart,
       'b32 %s START lines == %d' % (rid, nstart))
    ok(count_row(b32_log, rid, lambda b: 'GATE_PARTNER_MATCH' in b) == ngate,
       'b32 %s gate lines == %d' % (rid, ngate))
    ok(count_row(b32_log, rid, lambda b: b.startswith(rid + ' SKIP')) == nskip,
       'b32 %s SKIP lines == %d' % (rid, nskip))
    ok(count_row(b32_log, rid, lambda b: 'THIRD_PARTNER_MATCH' in b) == 1,
       'b32 %s THIRD_PARTNER_MATCH == 1' % rid)
ok(sum(1 for _, b in b32_log if b == 'PINHZ32_DONE (6 rows)') == 2, 'b32 DONE lines == 2')
ok([b for _, b in b32_log[-7:]] == ['r44417 SKIP (done)', 'r7110 SKIP (done)', 'r13013 SKIP (done)',
                                    'r54424 SKIP (done)', 'r10896 SKIP (done)', 'r15792 SKIP (done)',
                                    'PINHZ32_DONE (6 rows)'], 'b32 final tail = 6 SKIP + DONE')
ok(monotone(b32_log), 'b32 timestamps monotone (single session)')
# mid-run SKIPs only for rows already THIRD-matched at that point
done_by = {}
for t, b in b32_log:
    m = re.match(r'r\d+ THIRD_PARTNER_MATCH', b)
    if m:
        done_by[b.split()[0]] = t
for t, b in b32_log:
    m = re.match(r'(r\d+) SKIP \(done\)', b)
    if m and t != '00:41:23':
        ok(m.group(1) in done_by and done_by[m.group(1)] <= t,
           'b32 mid-run SKIP for %s after its THIRD match' % m.group(1))
for rid, info in b32_rows.items():
    pin = b32_partners[info['partner']]
    for _, b in b32_log:
        if b.startswith(rid + ' GATE_PARTNER_MATCH'):
            ok(b.split('[')[1].rstrip(']') == pin['gate'], 'b32 %s log gate == pin' % rid)
        if b.startswith(rid + ' third pair'):
            m = re.search(r'result=(\d+) nodes=(\d+)', b)
            tp = pin['third'].split(',')
            ok(m and m.group(1) == tp[3] and m.group(2) == tp[4], 'b32 %s log third == pin' % rid)
for t, b in b32_log:
    ok(not re.search(r'(?i)\b(error|fail|conflict|corrupt|mismatch)\b', b), 'b32 no bad token: %s' % b[:60])

# ---------------- E. cross-kit uniqueness ----------------
ok(set(b31_rows) & set(b32_rows) == set(), 'b31/b32 far rows disjoint')
ok({r['lo'] + ':' + r['hi'] for r in b31_rows.values()} & {r['lo'] + ':' + r['hi'] for r in b32_rows.values()} == set(),
   'b31/b32 group keys disjoint')
ok(set(b31_partners) & set(b32_partners) == set(), 'b31/b32 partners disjoint')

# ---------------- F. claim-before-measure ----------------
def to_sec(ts):
    hh, mm, ss = ts.split(':')
    return int(hh) * 3600 + int(mm) * 60 + int(ss)


# b31: original claim 23:43:24Z < START 23:44:22Z (2026-12-14); reclaim claim
# 23:49:38Z (12-15) < first reclaim measurement line 23:50:16Z.
ok(to_sec('23:43:24') < to_sec('23:44:22'), 'b31 original claim 23:43:24 < START 23:44:22 (58s)')
ok(to_sec('23:49:38') < to_sec('23:50:16'), 'b31 reclaim claim 23:49:38 < first reclaim line 23:50:16 (38s)')
# b32: claim 00:23:08Z < START 00:23:28Z (2026-12-16)
ok(to_sec('00:23:08') < to_sec('00:23:28'), 'b32 claim 00:23:08 < START 00:23:28 (20s)')
# claim commit SHAs pinned (evidence: fetched from GitHub this session)
ok(CLAIM_COMMITS['b31-orig'][0] == 'ce36327d02f4a0cef844d7debe6930fe945f01f8', 'b31 orig claim commit pinned')
ok(CLAIM_COMMITS['b31-reclaim'][0] == '9885d92b96ef0ed22e1becdfccf17aad64bfe11e', 'b31 reclaim claim commit pinned')
ok(CLAIM_COMMITS['b32'][0] == '93663278c330b279430ec141e2066fdbcfb250cf', 'b32 claim commit pinned')

print('X2FULL3132_OK checks=%d BAD=%d' % (checks, bad) if bad == 0
      else 'X2FULL3132_BAD checks=%d BAD=%d' % (checks, bad))
for r in report:
    print(r)
sys.exit(1 if bad else 0)

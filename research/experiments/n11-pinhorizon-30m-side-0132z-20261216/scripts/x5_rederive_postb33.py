#!/usr/bin/env python3
r"""X5-style independent re-derivation, post-batch-33 point-in-time (0135z cont. session).

Third-party cross-check of the batch-34 claim (d9f110ea) and derivation of the
post-batch-34 open obligation set, from primary sources only:
  - pinned probe worklist (sha256 202992f5..., 63,759 lines, exact string keys,
    1731z erratum protocol)
  - whole-mount marker walk, batch-34 bank excluded (b34 measuring at walk time,
    point-in-time = post-b33): find _n11* -maxdepth 4 \( -name 'r*.done' -o
    -name 'r*.esc.done' \) | grep -v pinhorizon34 | sort
  - partner gate/third raws re-read from lane dirs (no kit code, no table input)
    with the lane-certified third rule (third pairs count only in a dir that
    also holds the partner's r<N>.third.done marker).

Checks:
  A. walk file counts == b34 claim walk (3,277 done + 3,129 third + 13 esc)
  B. worklist rows==63758, dup groups==3597
  C. open groups==26 / open far rows==30 (post-b33: 32/36 minus b33's 6)
  D. qualifying groups==16 / far rows==17 (15M: 9g/9r, 30M: 7g/8r), exclusions==10
     (8 cross-cap {740,1020,1033,1632,1749,1768,2037,2055}, r634 gate-only,
     r2026 indef-third)
  E. top-6 cheapest 15M rows == b34 claim selection (rows + node counts + keys
     + legal + s5), partner ledgers verbatim (gate fields 4-8, third A/B
     pair-identical fields 3-8,10-), all six far classes UNSTAGED
  F. every 30M row more expensive than every 15M row
  G. post-b34 open set == 3 x 15M rows + 7 groups / 8 rows at 30M (ranked tables)

Verdicts are NOT consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. Standard 11x11 empty board remains UNKNOWN.
"""
import re, csv, os, sys, subprocess, hashlib
from collections import defaultdict

MOUNT = '/home/user/knowledge/kyouen-research'
WALK = '/tmp/walk-postb33.txt'
WORKLIST = MOUNT + '/_n11-154th-class23482-lane/input/probe-worklist.csv'
PFILES = '/tmp/x5-partner-files-postb33.txt'

checks = []
def ck(name, cond, detail=''):
    checks.append((name, bool(cond), detail))
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + detail if detail else ''))

# ---------- worklist pin ----------
h = hashlib.sha256(open(WORKLIST, 'rb').read()).hexdigest()
ck('X5: worklist sha256==202992f5...', h == '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa', h)

# ---------- marker sets ----------
done, third_m, esc_m = set(), set(), set()
thirddone_dirs = set()
nfiles = defaultdict(int)
for line in open(WALK):
    p = line.strip()
    if not p: continue
    m = re.search(r'^(.*)/r(\d+)\.third\.done$', p)
    if m: third_m.add(int(m.group(2))); thirddone_dirs.add(m.group(1)); nfiles['third'] += 1; continue
    m = re.search(r'^(.*)/r(\d+)\.esc\.done$', p)
    if m: esc_m.add(int(m.group(2))); nfiles['esc'] += 1; continue
    m = re.search(r'^(.*)/r(\d+)\.done$', p)
    if m: done.add(int(m.group(2))); nfiles['done'] += 1
allmark = done | third_m | esc_m
# Counting convention (disclosed): the b34 claim's walk figure "3,277
# r<N>.done" counts 3,274 standard r<N>.done files PLUS 3 r6687-variant
# .done files (r6687.hostbin60m.done x2, r6687.60m.done x1), which do not
# match the standard r(\d+).done regex but belong to the already-marked
# r6687 row. The marker SET is identical under both conventions.
ck('X5: walk standard done files==3274', nfiles['done'] == 3274, 'got %d' % nfiles['done'])
variants = []
for line in open(WALK):
    p = line.strip()
    if not p or not p.endswith('.done'):
        continue
    if re.search(r'/r(\d+)\.done$', p) or re.search(r'\.third\.done$', p) or re.search(r'\.esc\.done$', p):
        continue
    variants.append(p)
ck('X5: non-standard .done walk files==3 r6687 variants',
   variants == ['_n11-r6687-gate60m-hostbin-20261212/input/raws/r6687.hostbin60m.done',
                '_n11-r6687-gate60m-hostbin-20261212/output/r6687.hostbin60m.done',
                '_n11-r6687-twoimpl60m-battery-20261212/output/r6687.60m.done'],
   'got %s' % variants)
ck('X5: r6687 already marked by standard marker', 6687 in allmark)
ck('X5: walk third files==3129 esc==13', nfiles['third'] == 3129 and nfiles['esc'] == 13,
   'got %d/%d' % (nfiles['third'], nfiles['esc']))

# ---------- worklist ----------
rows = {}
groups = defaultdict(list)
with open(WORKLIST) as f:
    for r in csv.DictReader(f):
        po = int(r['probe_order'])
        rows[po] = r
        groups[r['lo'] + ':' + r['hi']].append(po)
dupg = {k: v for k, v in groups.items() if len(v) > 1}
ck('X5: worklist rows==63758', len(rows) == 63758, 'got %d' % len(rows))
ck('X5: dup groups==3597', len(dupg) == 3597, 'got %d' % len(dupg))

# ---------- open groups (post-b33) ----------
open_groups = []
for key, members in dupg.items():
    meas = [m for m in members if m in allmark]
    far = [m for m in members if m not in allmark and m > 544]
    if meas and far:
        assert len(meas) == 1
        open_groups.append({'key': key, 'partner': meas[0], 'far': far, 'size': len(members)})
ck('X5: open groups==26 (post-b33)', len(open_groups) == 26, 'got %d' % len(open_groups))
ck('X5: open far rows==30', sum(len(g['far']) for g in open_groups) == 30,
   'got %d' % sum(len(g['far']) for g in open_groups))

# ---------- partner raws (lane-certified) ----------
pids = sorted(g['partner'] for g in open_groups)
idre = '/r(%s)[.]' % '|'.join(str(p) for p in pids)
cmd = ("find _n11* -maxdepth 4 -type f \\( -name 'r*.done' -o -name 'r*.out' "
       "-o -name 'r*.A.*' -o -name 'r*.B.*' -o -name 'r*.fields4-8' "
       "-o -name 'r*.witness' \\) | grep -v pinhorizon34 | grep -E '%s' | sort") % idre
out = subprocess.run(['bash', '-c', cmd], cwd=MOUNT, capture_output=True, text=True)
open(PFILES, 'w').write(out.stdout)
pfiles = defaultdict(list)
for line in out.stdout.splitlines():
    m = re.match(r'.*/r(\d+)\.(.+)$', line)
    if m: pfiles[int(m.group(1))].append(line)

def read_gate(pid):
    caps = defaultdict(list)
    for f in pfiles[pid]:
        m = re.search(r'/r%d\.(\d+)\.pp[1-4]\.out$' % pid, f)
        if m:
            for ln in open(MOUNT + '/' + f):
                if ln.startswith('replay,'):
                    caps[int(m.group(1))].append(ln.rstrip('\n').split(','))
    out = {}
    for cap, passes in caps.items():
        f48 = [','.join(pp[3:8]) for pp in passes]  # fields 4-8
        ok = len(passes) == 4 and len(set(f48)) == 1
        out[cap] = (ok, int(passes[0][6]), int(passes[0][7]))  # 4/4, result, nodes
    return out

def read_third(pid):
    per = defaultdict(dict)
    for f in pfiles[pid]:
        m = re.search(r'^(.*)/r%d\.third\.([AB])\.(\d+)$' % pid, f)
        if not m or m.group(1) not in thirddone_dirs:
            continue  # lane-certified thirds only
        for ln in open(MOUNT + '/' + f):
            if ln.startswith('third,'):
                per[int(m.group(3))][m.group(2)] = ln.rstrip('\n').split(',')
    out = {}
    for cap, ab in per.items():
        if 'A' in ab and 'B' in ab:
            a, b = ab['A'], ab['B']
            ident = a[:8] == b[:8] and a[9:] == b[9:]  # fields 1-8,10- (wallS excl)
            out[cap] = (True, ident, int(a[5]), a[11])
        else:
            a = ab.get('A')
            out[cap] = (False, False, int(a[5]) if a else None, a[11] if a else None)
    return out

# ---------- classification ----------
qual, excluded = [], []
for g in open_groups:
    pid = g['partner']
    gate = read_gate(pid)
    thi = read_third(pid)
    res_gates = {c: v for c, v in gate.items() if v[0] and v[1] != 0}
    clean_pairs = {c: v for c, v in thi.items() if v[0] and v[1] and v[2] != 0}
    if not thi:
        g['cls'] = 'gate-only'; excluded.append(g); continue
    if not clean_pairs:
        g['cls'] = 'indef-third'; excluded.append(g); continue
    matched = [(c, res_gates[c]) for c in clean_pairs if c in res_gates]
    if not matched:
        g['cls'] = 'cross-cap'; excluded.append(g); continue
    assert len(matched) == 1, (pid, matched)
    cap = matched[0][0]
    g['cls'] = 'qual'; g['cap'] = cap
    g['gate_result'] = res_gates[cap][1]; g['gate_nodes'] = res_gates[cap][2]
    g['third_result'] = clean_pairs[cap][2]
    qual.append(g)

q15 = [g for g in qual if g['cap'] == 15000000]
q30 = [g for g in qual if g['cap'] == 30000000]
ck('X5: qualifying groups==16', len(qual) == 16, 'got %d' % len(qual))
ck('X5: qualifying far rows==17', sum(len(g['far']) for g in qual) == 17,
   'got %d' % sum(len(g['far']) for g in qual))
ck('X5: 15M qualifying groups==9', len(q15) == 9, 'got %d' % len(q15))
ck('X5: 15M qualifying rows==9', sum(len(g['far']) for g in q15) == 9)
ck('X5: 30M qualifying groups==7', len(q30) == 7, 'got %d' % len(q30))
ck('X5: 30M qualifying rows==8', sum(len(g['far']) for g in q30) == 8)
ck('X5: exclusions==10', len(excluded) == 10, 'got %d' % len(excluded))
exc_cross = sorted(g['partner'] for g in excluded if g['cls'] == 'cross-cap')
ck('X5: cross-cap partners=={740,1020,1033,1632,1749,1768,2037,2055}',
   exc_cross == [740, 1020, 1033, 1632, 1749, 1768, 2037, 2055], 'got %s' % exc_cross)
ck('X5: gate-only partner==r634',
   [g['partner'] for g in excluded if g['cls'] == 'gate-only'] == [634])
ck('X5: indef-third partner==r2026',
   [g['partner'] for g in excluded if g['cls'] == 'indef-third'] == [2026])

# ---------- b34 claim expectations (claim d9f110ea, verbatim) ----------
B34 = [
    (44301, 1037, '1152921505143717888:1082368', 82, 752770, 11138285,
     '82,0,15000000,1,11138285',
     '5,82,82,1,12961987,7061828,1152921505143717888,1082368,clean,quads=95670,ttOverwrites=8767683,memoPower=22'),
    (15854, 1011, '1152921504607928320:67584', 82, 810370, 11337927,
     '82,0,15000000,2,11337927',
     '5,82,82,2,13377002,7346112,1152921504607928320,67584,clean,quads=95670,ttOverwrites=9182698,memoPower=22'),
    (48688, 1600, '1155454779397243136:16777216', 88, 520555, 11526355,
     '88,0,15000000,1,11526355',
     '5,88,88,1,13552513,7182206,1155454779397243136,16777216,clean,quads=95670,ttOverwrites=9358209,memoPower=22'),
    (61005, 742, '1152921509455462400:32768', 85, 922258, 11566423,
     '85,0,15000000,1,11566423',
     '5,85,85,1,13639124,7266481,1152921509455462400,32768,clean,quads=95670,ttOverwrites=9444820,memoPower=22'),
    (9147, 1568, '1153202979583557889:16777216', 88, 493942, 11579026,
     '88,0,15000000,1,11579026',
     '5,88,88,1,13702161,7560615,1153202979583557889,16777216,clean,quads=95670,ttOverwrites=9507857,memoPower=22'),
    (11142, 1787, '1152921779484819456:4100', 90, 273740, 11598999,
     '90,0,15000000,1,11598999',
     '5,90,90,1,13796540,7124186,1152921779484819456,4100,clean,quads=95670,ttOverwrites=9602236,memoPower=22'),
]
ranked15 = sorted((g['gate_nodes'], fr, g) for g in q15 for fr in g['far'])
top6 = ranked15[:6]
ck('X5: top-6 cheapest 15M rows == b34 selection (rows+nodes)',
   [fr for _, fr, _ in top6] == [b[0] for b in B34] and [n for n, _, _ in top6] == [b[5] for b in B34],
   'got %s' % ['r%d@%d' % (fr, n) for n, fr, _ in top6])
for fr, pt, key, legal, s5, nodes, gf48, tf3 in B34:
    w = rows[fr]
    ck('X5: r%d worklist key/legal/s5' % fr,
       w['lo'] + ':' + w['hi'] == key and int(w['legal']) == legal and int(w['s5_index']) == s5,
       'key=%s:%s legal=%s s5=%s' % (w['lo'], w['hi'], w['legal'], w['s5_index']))
    g = [x for x in qual if fr in x['far']][0]
    ck('X5: r%d group partner==r%d size==2 cap==15M' % (fr, pt),
       g['partner'] == pt and g['size'] == 2 and g['cap'] == 15000000)
    gfl = None
    for f in pfiles[pt]:
        if re.search(r'/r%d\.15000000\.pp1\.out$' % pt, f):
            for ln in open(MOUNT + '/' + f):
                if ln.startswith('replay,'): gfl = ln.rstrip('\n').split(',')
    ck('X5: r%d partner gate fields4-8 verbatim' % fr,
       gfl is not None and ','.join(gfl[3:8]) == gf48,
       'got %s' % (','.join(gfl[3:8]) if gfl else 'NONE'))
    ta = tb = None
    for f in pfiles[pt]:
        m = re.search(r'^(.*)/r%d\.third\.A\.15000000$' % pt, f)
        if m and m.group(1) in thirddone_dirs:
            for ln in open(MOUNT + '/' + f):
                if ln.startswith('third,'): ta = ln.rstrip('\n').split(',')
        m = re.search(r'^(.*)/r%d\.third\.B\.15000000$' % pt, f)
        if m and m.group(1) in thirddone_dirs:
            for ln in open(MOUNT + '/' + f):
                if ln.startswith('third,'): tb = ln.rstrip('\n').split(',')
    tjoin = ','.join(ta[2:8] + ta[9:]) if ta else None
    ck('X5: r%d partner third A/B pair-identical, fields3-8,10- verbatim' % fr,
       ta is not None and tb is not None and ta[:8] == tb[:8] and ta[9:] == tb[9:]
       and tjoin == tf3, 'got %s' % tjoin)
    sc = w['serving_class']
    staged = [d for d in os.listdir(MOUNT) if ('class%s' % sc) in d]
    ck('X5: r%d serving class %s UNSTAGED' % (fr, sc), not staged, 'dirs=%s' % staged[:3])

# ---------- cost ordering ----------
max15 = max(g['gate_nodes'] for g in q15)
min30 = min(g['gate_nodes'] for g in q30)
ck('X5: every 30M row more expensive than every 15M row', min30 > max15,
   'min30=%d max15=%d' % (min30, max15))

# ---------- post-b34 open set ----------
print()
print('== post-b34 open set: remaining 15M (ranked by partner gate nodes) ==')
for n, fr, g in sorted((g['gate_nodes'], f2, g) for g in q15 for f2 in g['far'])[6:]:
    print('r%-6d partner r%-5d nodes=%-9d key=%s grp_size=%d' % (fr, g['partner'], n, g['key'], g['size']))
print('== post-b34 open set: 30M side (ranked by partner gate nodes) ==')
for n, fr, g in sorted((g['gate_nodes'], f2, g) for g in q30 for f2 in g['far']):
    print('r%-6d partner r%-5d nodes=%-9d key=%s grp_size=%d' % (fr, g['partner'], n, g['key'], g['size']))
print('== excluded (unchanged) ==')
for g in excluded:
    print('partner r%-5d cls=%-11s key=%s far=%s' % (g['partner'], g['cls'], g['key'],
          ','.join('r%d' % f for f in g['far'])))

npass = sum(1 for _, ok, _ in checks if ok)
print()
print('X5POSTB33_%s checks=%d BAD=%d' % ('OK' if npass == len(checks) else 'BAD',
      len(checks), len(checks) - npass))
sys.exit(0 if npass == len(checks) else 1)

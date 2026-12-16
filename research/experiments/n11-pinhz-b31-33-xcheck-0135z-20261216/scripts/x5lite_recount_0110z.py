#!/usr/bin/env python3
r"""X5-lite independent recount for the b31/b32 xcheck kit (0110z session).
Re-derives the post-batch-32 open pin-obligation set from primary sources:
  - pinned probe worklist (exact string keys, 1731z erratum protocol)
  - whole-mount marker walk (this session's own walk, pinhorizon33 bank excluded)
  - partner gate/third raws re-read from lane dirs (no kit code, no 2225z table input)
Checks: 22 qualifying groups / 23 open far rows; 15M/30M split 15g/15r + 7g/8r;
10 exclusions (8 cross-cap, r634 gate-only, r2026 INDEF-third); every 30M row more
expensive than every 15M row; top-6 cheapest 15M rows == batch-33 claim selection
with exact node counts; b33 claim's pinned partner ledgers verbatim (gate fields
4-8, third fields 3-8,10-); group structure / s5 / legal / keys / UNSTAGED for the
six rows. Lane-certified third rule: a third pair counts only in a dir that also
holds the partner's r<N>.third.done marker (the 221st 60M battery is excluded by
this rule; r2026's lane thirds are both INDEF -> INDEF-third, not cross-cap).

Input snapshot regeneration (point-in-time, 2026-12-16 ~01:00Z, mount root =
/home/user/knowledge/kyouen-research; the b33 measurement bank
_n11-pinhorizon33-side-2345z-20261216-bank was excluded because batch 33 was
still measuring at walk time):
  walk:    find _n11* -maxdepth 4 \( -name 'r*.done' -o -name 'r*.esc.done' \) \
             | grep -v pinhorizon33 | sort
  partners: (32 partner ids from the open groups) find _n11* -maxdepth 4 -type f \
             \( -name 'r*.done' -o -name 'r*.out' -o -name 'r*.A.*' -o -name 'r*.B.*' \
             -o -name 'r*.fields4-8' -o -name 'r*.witness' \) | grep -v pinhorizon33 \
             | grep -E '/r(<ids>)[.]' | sort
Both snapshots are pinned verbatim in evidence/ (walk-all-0100z.txt,
partner-files-0100z.txt); the script reads them from /tmp as run this session.
"""
import re, csv, os, sys
from collections import defaultdict

MOUNT = '/home/user/knowledge/kyouen-research'
WALK = '/tmp/walk-all.txt'
PFILES = '/tmp/x5-partner-files.txt'
WORKLIST = MOUNT + '/_n11-154th-class23482-lane/input/probe-worklist.csv'

checks = []
def ck(name, cond, detail=''):
    checks.append((name, bool(cond), detail))
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + detail if detail else ''))

# ---------- marker sets ----------
done, third_m, esc_m = set(), set(), set()
thirddone_dirs = set()
nfiles = defaultdict(int)
for line in open(WALK):
    p = line.strip()
    if not p: continue
    m = re.search(r'^(.*)/r(\d+)\.third\.done$', p)
    if m: third_m.add(int(m.group(2))); thirddone_dirs.add(m.group(1)); nfiles['done'] += 0; nfiles['third'] += 1; continue
    m = re.search(r'^(.*)/r(\d+)\.esc\.done$', p)
    if m: esc_m.add(int(m.group(2))); nfiles['esc'] += 1; continue
    m = re.search(r'^(.*)/r(\d+)\.done$', p)
    if m: done.add(int(m.group(2))); nfiles['done'] += 1
allmark = done | third_m | esc_m
ck('X5: walk done files==3268', nfiles['done'] == 3268, 'got %d' % nfiles['done'])
ck('X5: walk third files==3123 esc==13', nfiles['third'] == 3123 and nfiles['esc'] == 13,
   'got %d/%d' % (nfiles['third'], nfiles['esc']))
ck('X5: distinct marked rows==3180', len(allmark) == 3180, 'got %d' % len(allmark))

# ---------- worklist ----------
rows = {}
groups = defaultdict(list)
with open(WORKLIST) as f:
    for r in csv.DictReader(f):
        po = int(r['probe_order'])
        rows[po] = r
        groups[r['lo'] + ':' + r['hi']].append(po)
dupg = {k: v for k, v in groups.items() if len(v) > 1}
ck('X5: worklist rows==63758', len(rows) == 63758)
ck('X5: dup groups==3597', len(dupg) == 3597, 'got %d' % len(dupg))

# ---------- open groups ----------
open_groups = []
for key, members in dupg.items():
    meas = [m for m in members if m in allmark]
    far = [m for m in members if m not in allmark and m > 544]
    if meas and far:
        assert len(meas) == 1
        open_groups.append({'key': key, 'partner': meas[0], 'far': far, 'size': len(members)})
ck('X5: open groups==32', len(open_groups) == 32, 'got %d' % len(open_groups))
ck('X5: open far rows==36', sum(len(g['far']) for g in open_groups) == 36,
   'got %d' % sum(len(g['far']) for g in open_groups))

# ---------- partner raws ----------
pfiles = defaultdict(list)
for line in open(PFILES):
    p = line.strip()
    m = re.match(r'.*/r(\d+)\.(.+)$', p)
    if m: pfiles[int(m.group(1))].append(p)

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
            continue  # lane-certified thirds only (battery dirs excluded)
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
ck('X5: qualifying groups==22', len(qual) == 22, 'got %d' % len(qual))
ck('X5: qualifying far rows==23', sum(len(g['far']) for g in qual) == 23,
   'got %d' % sum(len(g['far']) for g in qual))
ck('X5: 15M qualifying groups==15', len(q15) == 15, 'got %d' % len(q15))
ck('X5: 15M qualifying rows==15', sum(len(g['far']) for g in q15) == 15)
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

ranked = sorted((g['gate_nodes'], fr, g) for g in qual for fr in g['far'])
max15 = max(g['gate_nodes'] for g in q15)
min30 = min(g['gate_nodes'] for g in q30)
ck('X5: every 30M row more expensive than every 15M row', min30 > max15,
   'min30=%d max15=%d' % (min30, max15))

# ---------- b33 claim expectations ----------
B33 = [
    (15727, 991, '1152921504606982145:8', 88, 795081, 10493380,
     '88,0,15000000,1,10493380',
     '5,88,88,1,12677765,6461258,1152921504606982145,8,clean,quads=95670,ttOverwrites=8483461,memoPower=22'),
    (22737, 1611, '1154047404513689604:85899345920', 86, 521085, 10603748,
     '86,0,15000000,2,10603748',
     '5,86,86,2,12458404,6766758,1154047404513689604,85899345920,clean,quads=95670,ttOverwrites=8264100,memoPower=22'),
    (40233, 2020, '1152921504875286532:16', 96, 704585, 10645635,
     '96,0,15000000,2,10645635',
     '5,96,96,2,12634108,6678877,1152921504875286532,16,clean,quads=95670,ttOverwrites=8439804,memoPower=22'),
    (20217, 1614, '1153202979583557888:17825792', 78, 521270, 10679198,
     '78,0,15000000,2,10679198',
     '5,78,78,2,12636200,7209186,1153202979583557888,17825792,clean,quads=95670,ttOverwrites=8441896,memoPower=22'),
    (60914, 1066, '1152921505143980032:1081344', 85, 903065, 10738527,
     '85,0,15000000,1,10738527',
     '5,85,85,1,12628072,6909762,1152921505143980032,1081344,clean,quads=95670,ttOverwrites=8433768,memoPower=22'),
    (20697, 734, '1152921505160495105:32768', 88, 914090, 10890331,
     '88,0,15000000,2,10890331',
     '5,88,88,2,12230220,6508297,1152921505160495105,32768,clean,quads=95670,ttOverwrites=8035916,memoPower=22'),
]
top6 = [(n, fr) for n, fr, g in ranked if g['cap'] == 15000000][:6]
ck('X5: top-6 cheapest 15M rows == b33 selection (rows+nodes)',
   [fr for _, fr in top6] == [b[0] for b in B33] and [n for n, _ in top6] == [b[5] for b in B33],
   'got %s' % ['r%d@%d' % (fr, n) for n, fr in top6])
for fr, pt, key, legal, s5, nodes, gf48, tf3 in B33:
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

# ---------- summary ----------
print()
print('== qualifying 15M (ranked by partner gate nodes) ==')
for n, fr, g in sorted((g['gate_nodes'], f2, g) for g in q15 for f2 in g['far']):
    print('r%-6d partner r%-5d nodes=%-9d key=%s grp_size=%d' % (fr, g['partner'], n, g['key'], g['size']))
print('== qualifying 30M ==')
for n, fr, g in sorted((g['gate_nodes'], f2, g) for g in q30 for f2 in g['far']):
    print('r%-6d partner r%-5d nodes=%-9d key=%s grp_size=%d' % (fr, g['partner'], n, g['key'], g['size']))
print('== excluded ==')
for g in excluded:
    print('partner r%-5d cls=%-11s key=%s far=%s' % (g['partner'], g['cls'], g['key'],
          ','.join('r%d' % f for f in g['far'])))
npass = sum(1 for _, ok, _ in checks if ok)
print()
print('X5LITE3132_%s checks=%d BAD=%d' % ('OK' if npass == len(checks) else 'BAD',
      len(checks), len(checks) - npass))
sys.exit(0 if npass == len(checks) else 1)

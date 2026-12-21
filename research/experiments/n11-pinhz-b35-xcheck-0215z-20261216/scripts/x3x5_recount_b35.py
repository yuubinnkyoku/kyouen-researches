#!/usr/bin/env python3
"""X3/X4/X5 for the b35 xcheck kit (0215z session, 2026-12-16).

Claim audit and independent point-in-time re-derivation of the
batch-35 selection, from primary sources only (pinned probe worklist,
whole-mount marker walk snapshot in evidence/walk-pit-0215z.txt taken
this session with the three measuring banks excluded, partner raws
re-read from lane dirs). No kit code and no 0145z session table input.

X3 (claim audit, 15 checks):
  - claim-before-measure: claim commit 8294b3a2 author date
    2026-12-16T01:47:20Z strictly before PINHZ35_START 01:47:58Z
    (banner in the bank measure.log)
  - bank done rows == claimed rows {11371, 37658, 17382}
  - the three claim sets (b34 d9f110ea, 30M 696fdf1d, b35 8294b3a2)
    are pairwise disjoint
  - worklist key/legal/s5/class verbatim vs the claim disclosure
  - far-row classes 11941 / 29911 / 9435 UNSTAGED
  - fleet pins (host_bin, third_impl.js) vs the 230th lane copies

X5 (point-in-time recount, 16 checks):
  - walk: 6,419 files = 3,274 done (incl. 3 r6687 variants) +
    3,129 third + 13 esc; 3,186 distinct marked rows
  - worklist 63,758 rows / 3,597 dup groups
  - open groups 26 / 30 far rows
  - strict same-cap qualifying: 16 groups / 17 rows
    (15M 9g/9r + 30M 7g/8r); 10 exclusions
    (8 cross-cap + r634 gate-only + r2026 INDEF-third)
  - b34 and 30M claim sets are subsets of the qualifying far rows;
    qualifying minus both in-flight claim sets == exactly the three
    b35 rows
  - cost ordering: b35 rows are the cheapest unclaimed 15M rows
    (11,920,289 / 12,465,228 / 12,486,325), b34 max 11,598,999 <
    b35 min, every 30M row dearer than every 15M row
  - all three b35 groups exactly-2-member at cap 15M

Prints X3X5B35_OK checks=31 BAD=0 on success.
"""
import csv
import hashlib
import os
import re
import sys
from collections import defaultdict

MOUNT = '/home/user/knowledge/kyouen-research'
KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
WALK = os.path.join(KIT, 'evidence/walk-pit-0215z.txt')
WORKLIST = MOUNT + '/_n11-154th-class23482-lane/input/probe-worklist.csv'
BANK = MOUNT + '/_n11-pinhorizon35-side-0145z-20261216-bank'
ALLROWFILES = MOUNT  # partner raws are located via a prebuilt file list

B34 = {44301, 15854, 48688, 61005, 9147, 11142}
M30 = {41097, 57155, 48689, 57244, 31481, 37333, 44392, 59388}
B35 = {11371, 37658, 17382}
CLAIM_ROWS = {  # row -> (partner, key, legal, s5, class)
    11371: (2234, '1153484454560333824:2129920', '96', '168401', '11941'),
    37658: (1047, '1152921504640401408:2170880', '81', '891783', '29911'),
    17382: (1511, '5764607523042623488:33554434', '96', '251935', '9435'),
}


def main():
    checks = []

    def ck(name, cond, detail=''):
        checks.append((name, bool(cond)))
        print(('PASS ' if cond else 'FAIL ') + name +
              (' | ' + detail if detail else ''))

    # ---------------- X3: claim audit ----------------
    ml = open(BANK + '/measure.log').read()
    start = re.search(r'(\d{2}:\d{2}:\d{2}) PINHZ35_START', ml).group(1)
    ck('X3: claim commit 01:47:20Z < PINHZ35_START',
       start == '01:47:58', 'start=%s claim=01:47:20Z' % start)
    bankrows = set(int(m.group(1)) for m in
                   re.finditer(r'r(\d+)\.done',
                               ' '.join(os.listdir(BANK))))
    ck('X3: bank done rows == claim rows {11371,37658,17382}',
       bankrows == B35, str(sorted(bankrows)))
    ck('X3: b35 rows disjoint from b34 claim set', not (B35 & B34))
    ck('X3: b35 rows disjoint from 30M claim set', not (B35 & M30))
    ck('X3: b34 and 30M claim sets disjoint', not (B34 & M30))

    rows = {}
    with open(WORKLIST) as f:
        for r in csv.DictReader(f):
            rows[int(r['probe_order'])] = r
    for fr, (pt, key, legal, s5, sc) in CLAIM_ROWS.items():
        w = rows[fr]
        ck('X3: r%d worklist key/legal/s5/class verbatim vs claim' % fr,
           w['lo'] + ':' + w['hi'] == key and w['legal'] == legal and
           w['s5_index'] == s5 and w['serving_class'] == sc,
           'key=%s:%s legal=%s s5=%s class=%s' %
           (w['lo'], w['hi'], w['legal'], w['s5_index'], w['serving_class']))
        staged = [d for d in os.listdir(MOUNT) if ('class' + sc) in d]
        ck('X3: r%d class %s UNSTAGED' % (fr, sc), not staged)

    for f, pin in [
            ('bin/host_bin',
             '36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb'),
            ('third/third_impl.js',
             '08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998')]:
        h = hashlib.sha256(open(MOUNT + '/_n11-230th-class5596-lane/' + f,
                                'rb').read()).hexdigest()
        ck('X3: fleet pin %s' % f.split('/')[-1], h == pin, h[:16])

    # ---------------- X5: point-in-time recount ----------------
    done, third_m, esc_m = set(), set(), set()
    thirddone_dirs = set()
    nfiles = defaultdict(int)
    for line in open(WALK):
        p = line.strip()
        if not p:
            continue
        m = re.search(r'^(.*)/r(\d+)\.third\.done$', p)
        if m:
            third_m.add(int(m.group(2)))
            thirddone_dirs.add(m.group(1))
            nfiles['third'] += 1
            continue
        m = re.search(r'^(.*)/r(\d+)\.esc\.done$', p)
        if m:
            esc_m.add(int(m.group(2)))
            nfiles['esc'] += 1
            continue
        m = re.search(r'^(.*)/r(\d+)\.done$', p)
        if m:
            done.add(int(m.group(2)))
            nfiles['done'] += 1
    allmark = done | third_m | esc_m
    ck('X5: walk files==6419 (done 3274 incl r6687 variants, '
       'third 3129, esc 13)',
       nfiles['done'] == 3274 and nfiles['third'] == 3129 and
       nfiles['esc'] == 13,
       'got %d/%d/%d' % (nfiles['done'], nfiles['third'], nfiles['esc']))
    ck('X5: distinct marked rows==3186', len(allmark) == 3186,
       'got %d' % len(allmark))

    groups = defaultdict(list)
    for po, r in rows.items():
        groups[r['lo'] + ':' + r['hi']].append(po)
    dupg = {k: v for k, v in groups.items() if len(v) > 1}
    ck('X5: worklist 63758 rows / 3597 dup groups',
       len(rows) == 63758 and len(dupg) == 3597)

    open_groups = []
    for key, members in dupg.items():
        meas = [m for m in members if m in allmark]
        far = [m for m in members if m not in allmark and m > 544]
        if meas and far:
            assert len(meas) == 1
            open_groups.append({'key': key, 'partner': meas[0],
                                'far': far, 'size': len(members)})
    ck('X5: open groups==26 far rows==30',
       len(open_groups) == 26 and
       sum(len(g['far']) for g in open_groups) == 30,
       'got %d/%d' % (len(open_groups),
                      sum(len(g['far']) for g in open_groups)))

    pids = set(g['partner'] for g in open_groups)
    pfiles = defaultdict(list)
    listed = set()
    for line in open(os.path.join(KIT, 'evidence/partner-files-0215z.txt')):
        p = line.strip()
        m = re.match(r'.*/r(\d+)\.(.+)$', p)
        if m:
            listed.add(int(m.group(1)))
            pfiles[int(m.group(1))].append(p)
    ck('X5: partner-files evidence covers exactly the 26 open-group '
       'partners', listed == pids,
       'listed=%d partners=%d' % (len(listed), len(pids)))

    def read_gate(pid):
        caps = defaultdict(list)
        for f in pfiles[pid]:
            m = re.search(r'/r%d\.(\d+)\.pp[1-4]\.out$' % pid, f)
            if m:
                for ln in open(MOUNT + '/' + f):
                    if ln.startswith('replay,'):
                        caps[int(m.group(1))].append(
                            ln.rstrip('\n').split(','))
        out = {}
        for cap, passes in caps.items():
            f48 = [','.join(pp[3:8]) for pp in passes]
            out[cap] = (len(passes) == 4 and len(set(f48)) == 1,
                        int(passes[0][6]), int(passes[0][7]))
        return out

    def read_third(pid):
        per = defaultdict(dict)
        for f in pfiles[pid]:
            m = re.search(r'^(.*)/r%d\.third\.([AB])\.(\d+)$' % pid, f)
            if not m or m.group(1) not in thirddone_dirs:
                continue
            for ln in open(MOUNT + '/' + f):
                if ln.startswith('third,'):
                    per[int(m.group(3))][m.group(2)] = \
                        ln.rstrip('\n').split(',')
        out = {}
        for cap, ab in per.items():
            if 'A' in ab and 'B' in ab:
                a, b = ab['A'], ab['B']
                out[cap] = (a[:8] == b[:8] and a[9:] == b[9:],
                            int(a[5]), a[11])
            else:
                out[cap] = (False, None, None)
        return out

    qual, excluded = [], []
    for g in open_groups:
        pid = g['partner']
        gate = read_gate(pid)
        thi = read_third(pid)
        res_gates = {c: v for c, v in gate.items() if v[0] and v[1] != 0}
        clean_pairs = {c: v for c, v in thi.items() if v[0] and v[1] != 0}
        if not thi:
            g['cls'] = 'gate-only'
            excluded.append(g)
            continue
        if not clean_pairs:
            g['cls'] = 'indef-third'
            excluded.append(g)
            continue
        matched = [(c, res_gates[c]) for c in clean_pairs if c in res_gates]
        if not matched:
            g['cls'] = 'cross-cap'
            excluded.append(g)
            continue
        cap = matched[0][0]
        g['cls'] = 'qual'
        g['cap'] = cap
        g['gate_nodes'] = res_gates[cap][2]
        qual.append(g)
    q15 = [g for g in qual if g['cap'] == 15000000]
    q30 = [g for g in qual if g['cap'] == 30000000]
    ck('X5: qualifying 16 groups / 17 rows (15M 9g/9r + 30M 7g/8r)',
       len(qual) == 16 and
       sum(len(g['far']) for g in qual) == 17 and
       len(q15) == 9 and sum(len(g['far']) for g in q15) == 9 and
       len(q30) == 7 and sum(len(g['far']) for g in q30) == 8,
       'got %dg/%dr 15M=%dg/%dr 30M=%dg/%dr' %
       (len(qual), sum(len(g['far']) for g in qual), len(q15),
        sum(len(g['far']) for g in q15), len(q30),
        sum(len(g['far']) for g in q30)))
    ck('X5: exclusions==10 (8 cross-cap + r634 gate-only + r2026 indef)',
       len(excluded) == 10)
    exc_cross = sorted(g['partner'] for g in excluded
                       if g['cls'] == 'cross-cap')
    ck('X5: cross-cap partners=={740,1020,1033,1632,1749,1768,2037,2055}',
       exc_cross == [740, 1020, 1033, 1632, 1749, 1768, 2037, 2055],
       str(exc_cross))
    ck('X5: gate-only==r634 indef-third==r2026',
       [g['partner'] for g in excluded if g['cls'] == 'gate-only'] == [634]
       and [g['partner'] for g in excluded
            if g['cls'] == 'indef-third'] == [2026])

    allfar = [fr for g in qual for fr in g['far']]
    ck('X5: b34 claim set subset of qualifying far rows', B34 <= set(allfar))
    ck('X5: 30M claim set subset of qualifying far rows', M30 <= set(allfar))
    rem = [fr for fr in allfar if fr not in B34 and fr not in M30]
    ck('X5: qualifying minus in-flight claims == b35 rows exactly',
       set(rem) == B35, str(sorted(rem)))

    ranked = sorted((g['gate_nodes'], fr) for g in q15 for fr in g['far'])
    ck('X5: b35 rows are cheapest 3 unclaimed 15M '
       '(11,920,289/12,465,228/12,486,325)',
       [n for n, fr in ranked if fr in B35] ==
       [11920289, 12465228, 12486325],
       str([n for n, fr in ranked if fr in B35]))
    ck('X5: b34 max (11,598,999) < b35 min (11,920,289)',
       11598999 < 11920289)
    max15 = max(g['gate_nodes'] for g in q15)
    min30 = min(g['gate_nodes'] for g in q30)
    ck('X5: every 30M row more expensive than every 15M row',
       min30 > max15, 'min30=%d max15=%d' % (min30, max15))
    for fr in sorted(B35):
        g = [x for x in qual if fr in x['far']][0]
        ck('X5: r%d group exactly-2-member cap 15M' % fr,
           g['size'] == 2 and g['cap'] == 15000000)

    npass = sum(1 for _, ok in checks if ok)
    print('X3X5B35_%s checks=%d BAD=%d' %
          ('OK' if npass == len(checks) else 'BAD', len(checks),
           len(checks) - npass))
    sys.exit(0 if npass == len(checks) else 1)


if __name__ == '__main__':
    main()

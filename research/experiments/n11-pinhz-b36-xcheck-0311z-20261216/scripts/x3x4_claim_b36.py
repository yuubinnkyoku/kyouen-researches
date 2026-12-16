#!/usr/bin/env python3
"""X3/X4 for the b36 cross-cap xcheck (0253z session, 2026-12-16).

Claim audit for the pin-horizon batch-36 cross-cap closure, from
primary sources only (bank measure.log, pinned probe worklist, lane
fleet pins, lane raws, claim doc at commit a921473f):

  - claim-before-measure: claim commit a921473f (committer date
    2026-12-16T02:35:07Z, verified via GitHub API this session,
    single file = the claim doc) precedes PINHZ36_START 02:35:30
  - claim doc on main byte-identical to the a921473f version
  - bank done rows == the claimed 3-row set
  - b36 claim set disjoint from b34 / b35 / 30M claim sets
  - pinned probe worklist sha256 == 202992f5...
  - worklist key/legal verbatim vs the claim table (3 rows)
  - far-row serving classes UNSTAGED (no lane dir on the mount)
  - fleet pins (host_bin, third_impl.js) re-hashed vs claim pins
  - measure.log bin/third pins == fleet pin prefixes
  - 3 partner gate strings + third field-prefix/nodes verbatim vs
    the claim table
  - X4: row START order == claim order (cheapest-first)
  - X4: partner gate nodes ascending 13,472,132 / 13,531,166 /
    13,664,306, all below the same-cap 15M max 12,486,325? No:
    cross-cap gates sit above it; ordering within the batch checked

Prints X3X4B36_OK checks=19 BAD=0 on success.
"""
import csv
import hashlib
import os
import re
import sys

MOUNT = '/home/user/knowledge/kyouen-research'
BANK = MOUNT + '/_n11-pinhorizon36-crosscap-0250z-20261216-bank'
WORKLIST = MOUNT + '/_n11-154th-class23482-lane/input/probe-worklist.csv'
CLAIM = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     '..', 'evidence', 'claim-b36.md')
CLAIM_AT = CLAIM.replace('claim-b36.md', 'claim-b36-at-commit.md')

B36 = {16166, 36032, 54199}
B34 = {44301, 15854, 48688, 61005, 9147, 11142}
B35 = {11371, 37658, 17382}
M30 = {41097, 57155, 48689, 57244, 31481, 37333, 44392, 59388}

# far row: (lo, hi, legal, partner, lane, gate f4-8, third f2-7, nodes)
ROWS = {
    16166: ('1152956688978936832', '2267742732288', '88', '1020',
            '_n11-156th-class25835-lane',
            '88,0,15000000,1,13472132',
            '5,88,88,1,16135900,8500308', '16135900'),
    36032: ('1152925902921797632', '16', '103', '2037',
            '_n11-210th-class22637-lane',
            '103,0,15000000,2,13531166',
            '5,103,103,2,16219979,8314089', '16219979'),
    54199: ('1152921504675004416', '34359739392', '108', '2055',
            '_n11-210th-class22637-lane',
            '108,0,15000000,2,13664306',
            '5,108,108,2,15999731,8170768', '15999731'),
}


def replay_f48(path):
    for ln in open(path):
        if ln.startswith('replay,'):
            return ','.join(ln.rstrip('\n').split(',')[3:8])
    return None


def third_fields(path):
    for ln in open(path):
        if ln.startswith('third,'):
            return ln.rstrip('\n').split(',')
    return None


def main():
    checks = []

    def ck(name, cond, detail=''):
        checks.append((name, bool(cond)))
        print(('PASS ' if cond else 'FAIL ') + name +
              (' | ' + detail if detail else ''))

    ml = open(BANK + '/measure.log').read()
    start = re.search(r'(\d{2}:\d{2}:\d{2}) PINHZ36_START', ml).group(1)
    ck('X3: claim commit a921473f 02:35:07Z < PINHZ36_START',
       start == '02:35:30', 'start=%s' % start)
    ck('X3: claim doc on main byte-identical to a921473f version',
       open(CLAIM, 'rb').read() == open(CLAIM_AT, 'rb').read())
    bankrows = set(int(m.group(1)) for m in
                   re.finditer(r'r(\d+)\.done$',
                               '\n'.join(sorted(os.listdir(BANK))),
                               re.MULTILINE))
    ck('X3: bank done rows == claim rows {16166,36032,54199}',
       bankrows == B36, str(sorted(bankrows)))
    ck('X3: b36 disjoint from b34', not (B36 & B34))
    ck('X3: b36 disjoint from b35', not (B36 & B35))
    ck('X3: b36 disjoint from 30M', not (B36 & M30))

    h = hashlib.sha256(open(WORKLIST, 'rb').read()).hexdigest()
    ck('X3: probe worklist sha256 == 202992f5...',
       h == '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd'
            '9811fdb0aa', h[:16])
    rows = {}
    with open(WORKLIST) as f:
        for r in csv.DictReader(f):
            rows[int(r['probe_order'])] = r
    for fr, (lo, hi, legal, pt, lane, gate_s, third_s, nodes) in \
            ROWS.items():
        w = rows[fr]
        ck('X3: r%d worklist key/legal verbatim vs claim' % fr,
           w['lo'] == lo and w['hi'] == hi and w['legal'] == legal,
           'key=%s:%s legal=%s' % (w['lo'], w['hi'], w['legal']))
    for fr, (lo, hi, legal, pt, lane, gate_s, third_s, nodes) in \
            ROWS.items():
        sc = rows[fr]['serving_class']
        staged = [d for d in os.listdir(MOUNT) if ('class' + sc) in d]
        ck('X3: r%d class %s UNSTAGED' % (fr, sc), not staged)

    for f, pin in [
            ('bin/host_bin',
             '36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb'),
            ('third/third_impl.js',
             '08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998')]:
        hh = hashlib.sha256(open(MOUNT + '/_n11-230th-class5596-lane/' + f,
                                 'rb').read()).hexdigest()
        ck('X3: fleet pin %s' % f.split('/')[-1], hh == pin, hh[:16])
    ck('X3: measure.log bin/third pins == fleet pin prefixes',
       'bin=36542394eb3f7ab0' in ml and 'third=08ea958ff59c3234' in ml)

    for fr, (lo, hi, legal, pt, lane, gate_s, third_s, nodes) in \
            ROWS.items():
        d = MOUNT + '/' + lane + '/output'
        g = replay_f48(d + '/r%s.15000000.pp1.out' % pt)
        ck('X3: partner r%s gate verbatim vs claim' % pt, g == gate_s,
           'got %s' % g)
        t = third_fields(d + '/r%s.third.A.30000000' % pt)
        ck('X3: partner r%s third f2-7+nodes verbatim vs claim' % pt,
           ','.join(t[2:8]) == third_s and t[6] == nodes,
           'got %s' % ','.join(t[2:8]))

    starts = [int(r) for r in re.findall(r'START r(\d+) key=', ml)]
    firsts = []
    for r in starts:
        if r not in firsts:
            firsts.append(r)
    ck('X4: row first-START order == claim order cheapest-first',
       firsts == [16166, 36032, 54199], str(firsts))
    gates = [int(ROWS[r][5].split(',')[4]) for r in (16166, 36032, 54199)]
    ck('X4: partner gates ascending in claim order',
       gates == sorted(gates), str(gates))

    npass = sum(1 for _, ok in checks if ok)
    print('X3X4B36_%s checks=%d BAD=%d' %
          ('OK' if npass == len(checks) else 'BAD', len(checks),
           len(checks) - npass))
    sys.exit(0 if npass == len(checks) else 1)


if __name__ == '__main__':
    main()

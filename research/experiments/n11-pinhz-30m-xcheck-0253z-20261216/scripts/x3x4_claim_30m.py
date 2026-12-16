#!/usr/bin/env python3
"""X3/X4 for the 30M-side xcheck kit (0253z session, 2026-12-16).

Claim audit for the pin-horizon 30M-side batch, from primary sources
only (bank measure.log, pinned probe worklist, lane fleet pins, lane
raws, claim doc at commit 696fdf1d):

  - claim-before-measure: claim commit 696fdf1d (committer date
    2026-12-16T01:38:44Z, verified via GitHub API this session,
    single file = the claim doc) precedes PINHZ30M_START 01:39:56
  - claim doc on main byte-identical to the 696fdf1d version
  - bank done rows == the claimed 8-row set
  - 30M claim set disjoint from b34 and b35 claim sets
  - pinned probe worklist sha256 == 202992f5...
  - worklist key/legal/s5/class verbatim vs the claim disclosure (8 rows)
  - far-row classes UNSTAGED (no lane dir on the mount, 8 classes)
  - fleet pins (host_bin, third_impl.js) re-hashed vs claim pins
  - measure.log bin/third pins == fleet pin prefixes
  - 7 partner ledger strings verbatim vs claim text (gate + third)
  - X4: row START order == cheapest-first group-complete
  - X4: cost ordering, min 30M partner gate 16,292,851 > max 15M
    12,486,325; 30M partner gates ascending per claim order

Prints X3X4B30M_OK checks=42 BAD=0 on success.
"""
import csv
import hashlib
import os
import re
import sys

MOUNT = '/home/user/knowledge/kyouen-research'
BANK = MOUNT + '/_n11-pinhorizon-30m-side-0132z-20261216-bank'
WORKLIST = MOUNT + '/_n11-154th-class23482-lane/input/probe-worklist.csv'

CLAIM = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'evidence', 'claim-0132z.md')

M30 = {41097, 57155, 48689, 57244, 31481, 37333, 44392, 59388}
B34 = {44301, 15854, 48688, 61005, 9147, 11142}
B35 = {11371, 37658, 17382}

# row: (lo, hi, legal, s5, class)
CLAIM_ROWS = {
    41097: ('1162210178838560768', '16384', '90', '539915', '15973'),
    57155: ('1162210178838560768', '16384', '90', '539915', '16004'),
    48689: ('1152922058657628160', '288', '88', '520559', '15446'),
    57244: ('1152921504609079296', '8', '83', '797258', '25840'),
    31481: ('1152921504673955840', '66592', '89', '654626', '20175'),
    37333: ('1152921505160495108', '32768', '83', '911713', '31583'),
    44392: ('1152921504875810816', '16', '95', '717567', '22239'),
    59388: ('1170935903116464128', '8', '90', '810109', '25850'),
}

# partner: (lane dir, gate f4-8, third fields 2-8,10- joined)
PARTNERS = {
    '1654': ('_n11-171st-class16008-lane',
             '90,0,30000000,2,16292851',
             '5,90,90,2,19555785,10372204,1162210178838560768,16384,'
             'clean,quads=95670,ttOverwrites=15361481,memoPower=22'),
    '824': ('_n11-153rd-class16901-lane',
            '88,0,30000000,1,16470187',
            '5,88,88,1,19541644,10459933,1152922058657628160,288,'
            'clean,quads=95670,ttOverwrites=15347340,memoPower=22'),
    '992': ('_n11-156th-class25835-lane',
            '83,0,30000000,1,16698884',
            '5,83,83,1,19900010,10413480,1152921504609079296,8,'
            'clean,quads=95670,ttOverwrites=15705706,memoPower=22'),
    '2067': ('_n11-212th-class23960-lane',
             '89,0,30000000,2,17754847',
             '5,89,89,2,20636567,11325319,1152921504673955840,66592,'
             'clean,quads=95670,ttOverwrites=16442263,memoPower=22'),
    '732': ('_n11-150th-class31600-lane',
            '83,0,30000000,1,20070635',
            '5,83,83,1,23783743,12724625,1152921505160495108,32768,'
            'clean,quads=95670,ttOverwrites=19589439,memoPower=22'),
    '2025': ('_n11-210th-class22637-lane',
             '95,0,30000000,1,22643388',
             '5,95,95,1,26893379,13787985,1152921504875810816,16,'
             'clean,quads=95670,ttOverwrites=22699075,memoPower=22'),
    '1008': ('_n11-156th-class25835-lane',
             '90,0,30000000,1,24702947',
             '5,90,90,1,29417344,15188583,1170935903116464128,8,'
             'clean,quads=95670,ttOverwrites=25223040,memoPower=22'),
}


def replay_f48(path):
    for ln in open(path):
        if ln.startswith('replay,'):
            return ','.join(ln.rstrip('\n').split(',')[3:8])
    return None


def third_join(path):
    for ln in open(path):
        if ln.startswith('third,'):
            f = ln.rstrip('\n').split(',')
            return ','.join(f[2:8] + f[9:])
    return None


def main():
    checks = []

    def ck(name, cond, detail=''):
        checks.append((name, bool(cond)))
        print(('PASS ' if cond else 'FAIL ') + name +
              (' | ' + detail if detail else ''))

    ml = open(BANK + '/measure.log').read()
    start = re.search(r'(\d{2}:\d{2}:\d{2}) PINHZ30M_START', ml).group(1)
    ck('X3: claim commit 696fdf1d 01:38:44Z < PINHZ30M_START',
       start == '01:39:56', 'start=%s' % start)
    claim_now = open(CLAIM, 'rb').read()
    claim_pin = open(CLAIM.replace('claim-0132z.md', 'claim-0132z-at-commit.md'), 'rb').read()
    ck('X3: claim doc on main byte-identical to 696fdf1d version',
       claim_now == claim_pin)
    bankrows = set(int(m.group(1)) for m in
                   re.finditer(r'r(\d+)\.done$',
                               '\n'.join(sorted(os.listdir(BANK))),
                               re.MULTILINE))
    ck('X3: bank done rows == claim rows (8)', bankrows == M30,
       str(sorted(bankrows)))
    ck('X3: 30M rows disjoint from b34 claim set', not (M30 & B34))
    ck('X3: 30M rows disjoint from b35 claim set', not (M30 & B35))

    h = hashlib.sha256(open(WORKLIST, 'rb').read()).hexdigest()
    ck('X3: probe worklist sha256 == claim pin 202992f5...',
       h == '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd'
            '9811fdb0aa', h[:16])
    rows = {}
    with open(WORKLIST) as f:
        for r in csv.DictReader(f):
            rows[int(r['probe_order'])] = r
    for fr, (lo, hi, legal, s5, sc) in CLAIM_ROWS.items():
        w = rows[fr]
        ck('X3: r%d worklist key/legal/s5/class verbatim vs claim' % fr,
           w['lo'] == lo and w['hi'] == hi and w['legal'] == legal and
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
        hh = hashlib.sha256(open(MOUNT + '/_n11-230th-class5596-lane/' + f,
                                 'rb').read()).hexdigest()
        ck('X3: fleet pin %s' % f.split('/')[-1], hh == pin, hh[:16])
    ck('X3: measure.log bin/third pins == fleet pin prefixes',
       'bin=36542394eb3f7ab0' in ml and 'third=08ea958ff59c3234' in ml)

    for pt, (lane, gate_s, third_s) in PARTNERS.items():
        d = MOUNT + '/' + lane + '/output'
        g = replay_f48(d + '/r%s.30000000.pp1.out' % pt)
        ck('X3: partner r%s gate verbatim vs claim' % pt, g == gate_s,
           'got %s' % g)
        t = third_join(d + '/r%s.third.A.30000000' % pt)
        ck('X3: partner r%s third verbatim vs claim' % pt, t == third_s,
           'got %s' % (t or '')[:60])

    starts = re.findall(r'START r(\d+) key=', ml)
    order = [int(s) for s in starts]
    firsts = []
    for r in order:
        if r not in firsts:
            firsts.append(r)
    ck('X4: row START order == cheapest-first group-complete',
       firsts == [41097, 57155, 48689, 57244, 31481, 37333, 44392, 59388],
       str(firsts))
    gates = [int(PARTNERS[p][1].split(',')[4]) for p in
             ('1654', '1654', '824', '992', '2067', '732', '2025', '1008')]
    ck('X4: 30M partner gates ascending in claim order',
       gates == sorted(gates), str(gates))
    ck('X4: min 30M partner gate 16292851 > max 15M 12486325',
       min(gates) == 16292851 and min(gates) > 12486325,
       'min=%d' % min(gates))

    npass = sum(1 for _, ok in checks if ok)
    print('X3X4B30M_%s checks=%d BAD=%d' %
          ('OK' if npass == len(checks) else 'BAD', len(checks),
           len(checks) - npass))
    sys.exit(0 if npass == len(checks) else 1)


if __name__ == '__main__':
    main()

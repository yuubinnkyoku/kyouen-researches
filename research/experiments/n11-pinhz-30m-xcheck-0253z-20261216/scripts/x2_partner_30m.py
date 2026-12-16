#!/usr/bin/env python3
"""X2 for the 30M-side xcheck kit (0253z session, 2026-12-16).

Partner-ledger re-read for the eight 30M-side rows, from the lane
raws on the knowledge mount (no kit code, no claim text input).
The measured side is read from the append-only measurement bank
(byte-equality with the published kit output established by X0),
the witnesses from evidence/30mkit/input/ (published kit input,
fetch-verified):

  r41097 == r1654  (171st-class16008 lane)
  r57155 == r1654  (171st-class16008 lane)
  r48689 == r824   (153rd-class16901 lane)
  r57244 == r992   (156th-class25835 lane)
  r31481 == r2067  (212th-class23960 lane)
  r37333 == r732   (150th-class31600 lane)
  r44392 == r2025  (210th-class22637 lane)
  r59388 == r1008  (156th-class25835 lane)

Checks per row (7 checks x 8 rows = 56):
  - partner gate 4/4 node-exact @30M (fields 4-8, wallS excluded)
  - measured gate.fields4-8 == partner lane gate fields 4-8 verbatim
  - partner third A/B pair-identical (fields 1-8,10-, wallS excluded)
  - measured third.A fields 2-8,10- == partner lane third verbatim
  - kit witness file (published kit input) == lane third.A byte-exact
  - done marker == gate result/nodes
  - third.done marker == third result/nodes

Prints X2B30M_OK checks=56 BAD=0 on success.
"""
import os
import sys

MOUNT = '/home/user/knowledge/kyouen-research'
KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
BANK = MOUNT + '/_n11-pinhorizon-30m-side-0132z-20261216-bank'
CAP = '30000000'
PAIRS = [
    ('41097', '1654', '_n11-171st-class16008-lane'),
    ('57155', '1654', '_n11-171st-class16008-lane'),
    ('48689', '824', '_n11-153rd-class16901-lane'),
    ('57244', '992', '_n11-156th-class25835-lane'),
    ('31481', '2067', '_n11-212th-class23960-lane'),
    ('37333', '732', '_n11-150th-class31600-lane'),
    ('44392', '2025', '_n11-210th-class22637-lane'),
    ('59388', '1008', '_n11-156th-class25835-lane'),
]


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

    for fr, pt, lane in PAIRS:
        d = MOUNT + '/' + lane + '/output'
        f48 = [replay_f48(d + '/r%s.%s.pp%d.out' % (pt, CAP, i))
               for i in (1, 2, 3, 4)]
        ck('X2: r%s partner r%s gate 4/4 node-exact' % (fr, pt),
           None not in f48 and len(set(f48)) == 1)
        mg = open('%s/r%s.gate.fields4-8' % (BANK, fr)).read().strip()
        ck('X2: r%s gate.fields4-8 == partner lane gate f4-8' % fr,
           mg == f48[0], 'got %s vs %s' % (mg, f48[0]))
        ta = third_fields(d + '/r%s.third.A.%s' % (pt, CAP))
        tb = third_fields(d + '/r%s.third.B.%s' % (pt, CAP))
        ck('X2: r%s partner third A/B pair-identical (f1-8,10-)' % fr,
           ta is not None and tb is not None and
           ta[:8] == tb[:8] and ta[9:] == tb[9:])
        ma = third_fields('%s/r%s.third.A.%s' % (BANK, fr, CAP))
        majoin = ','.join(ma[2:8] + ma[9:])
        ptjoin = ','.join(ta[2:8] + ta[9:])
        ck('X2: r%s third.A fields2-8,10- == partner lane third' % fr,
           majoin == ptjoin, 'got %s' % majoin)
        wit = open('%s/evidence/30mkit/input/r%s.third.A.%s.witness'
                   % (KIT, pt, CAP), 'rb').read()
        laneline = open(d + '/r%s.third.A.%s' % (pt, CAP), 'rb').read()
        ck('X2: witness file r%s == lane third.A byte-exact' % pt,
           wit == laneline)
        dn = open('%s/r%s.done' % (BANK, fr)).read().split()
        ck('X2: r%s done == result/nodes from gate' % fr,
           dn[0] == mg.split(',')[3] and dn[1] == mg.split(',')[4])
        td = open('%s/r%s.third.done' % (BANK, fr)).read().split()
        ck('X2: r%s third.done == result/nodes from third.A' % fr,
           td[0] == ma[5] and td[1] == ma[6])

    npass = sum(1 for _, ok in checks if ok)
    print('X2B30M_%s checks=%d BAD=%d' %
          ('OK' if npass == len(checks) else 'BAD', len(checks),
           len(checks) - npass))
    sys.exit(0 if npass == len(checks) else 1)


if __name__ == '__main__':
    main()

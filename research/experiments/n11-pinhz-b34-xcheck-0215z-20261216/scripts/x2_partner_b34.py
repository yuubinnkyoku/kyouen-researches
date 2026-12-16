#!/usr/bin/env python3
"""X2 for the b34 xcheck (0215z session, 2026-12-16).

Partner-ledger re-read for the six batch-34 rows, from the lane raws
on the knowledge mount (no kit code, no claim text input):

  r44301 == r1037  (160th-class30565 lane)
  r15854 == r1011  (156th-class25835 lane)
  r48688 == r1600  (170th-class15453 lane)
  r61005 == r742   (150th-class31600 lane)
  r9147  == r1568  (170th-class15453 lane)
  r11142 == r1787  (174th-class11641 lane)

Checks per row (7 checks x 6 rows = 42):
  - partner gate 4/4 node-exact @15M (fields 4-8, wallS excluded)
  - measured gate.fields4-8 == partner lane gate fields 4-8 verbatim
  - partner third A/B pair-identical (fields 1-8,10-, wallS excluded)
  - measured third.A fields 3-8,10- == partner lane third verbatim
  - kit witness file (evidence byte-copy of the published
    kit input) == lane third.A byte-exact
  - done marker == gate result/nodes
  - third.done marker == third result/nodes

Prints X2B34_OK checks=42 BAD=0 on success.
"""
import os
import sys

MOUNT = '/home/user/knowledge/kyouen-research'
KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
BANK = MOUNT + '/_n11-pinhorizon34-side-2345z-20261216-bank'
PAIRS = [
    ('44301', '1037', '_n11-160th-class30565-lane'),
    ('15854', '1011', '_n11-156th-class25835-lane'),
    ('48688', '1600', '_n11-170th-class15453-lane'),
    ('61005', '742', '_n11-150th-class31600-lane'),
    ('9147', '1568', '_n11-170th-class15453-lane'),
    ('11142', '1787', '_n11-174th-class11641-lane'),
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
        f48 = [replay_f48(d + '/r%s.15000000.pp%d.out' % (pt, i))
               for i in (1, 2, 3, 4)]
        ck('X2: r%s partner r%s gate 4/4 node-exact' % (fr, pt),
           None not in f48 and len(set(f48)) == 1)
        mg = open('%s/r%s.gate.fields4-8' % (BANK, fr)).read().strip()
        ck('X2: r%s gate.fields4-8 == partner lane gate f4-8' % fr,
           mg == f48[0], 'got %s vs %s' % (mg, f48[0]))
        ta = third_fields(d + '/r%s.third.A.15000000' % pt)
        tb = third_fields(d + '/r%s.third.B.15000000' % pt)
        ck('X2: r%s partner third A/B pair-identical (f1-8,10-)' % fr,
           ta is not None and tb is not None and
           ta[:8] == tb[:8] and ta[9:] == tb[9:])
        ma = third_fields('%s/r%s.third.A.15000000' % (BANK, fr))
        majoin = ','.join(ma[2:8] + ma[9:])
        ptjoin = ','.join(ta[2:8] + ta[9:])
        ck('X2: r%s third.A fields3-8,10- == partner lane third' % fr,
           majoin == ptjoin, 'got %s' % majoin)
        wit = open('%s/evidence/witnesses/r%s.third.A.15000000.witness' % (KIT, pt), 'rb').read()
        laneline = open(d + '/r%s.third.A.15000000' % pt, 'rb').read()
        ck('X2: witness file r%s == lane third.A byte-exact' % pt,
           wit == laneline)
        dn = open('%s/r%s.done' % (BANK, fr)).read().split()
        ck('X2: r%s done == result/nodes from gate' % fr,
           dn[0] == mg.split(',')[3] and dn[1] == mg.split(',')[4])
        td = open('%s/r%s.third.done' % (BANK, fr)).read().split()
        ck('X2: r%s third.done == result/nodes from third.A' % fr,
           td[0] == ma[5] and td[1] == ma[6])

    npass = sum(1 for _, ok in checks if ok)
    print('X2B34_%s checks=%d BAD=%d' %
          ('OK' if npass == len(checks) else 'BAD', len(checks),
           len(checks) - npass))
    sys.exit(0 if npass == len(checks) else 1)


if __name__ == '__main__':
    main()

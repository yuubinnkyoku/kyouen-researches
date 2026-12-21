#!/usr/bin/env python3
"""X2 for the b36 cross-cap xcheck (0253z session, 2026-12-16).

Partner-ledger re-read for the three batch-36 cross-cap rows, from
the lane raws on the knowledge mount (no kit code, no claim text
input). Cross-cap structure: the partner's gate was measured @15M
and its third @30M; the side rows reproduce both at those caps:

  r16166 == r1020  (156th-class25835 lane)
  r36032 == r2037  (210th-class22637 lane)
  r54199 == r2055  (210th-class22637 lane)

The measured side is read from the append-only measurement bank
(byte-equality with the published kit output established by X0).

Checks per row (6 checks x 3 rows = 18):
  - partner gate 4/4 node-exact @15M (fields 4-8, wallS excluded)
  - measured gate.fields4-8 == partner lane gate fields 4-8 verbatim
  - partner third A/B pair-identical @30M (f1-8,10-, wallS excluded)
  - measured third.A fields 2-8,10- == partner lane third verbatim
  - done marker == gate result/nodes
  - third.done marker == third result/nodes

Prints X2B36_OK checks=18 BAD=0 on success.
"""
import os
import sys

MOUNT = '/home/user/knowledge/kyouen-research'
BANK = MOUNT + '/_n11-pinhorizon36-crosscap-0250z-20261216-bank'
PAIRS = [
    ('16166', '1020', '_n11-156th-class25835-lane'),
    ('36032', '2037', '_n11-210th-class22637-lane'),
    ('54199', '2055', '_n11-210th-class22637-lane'),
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
        ck('X2: r%s partner r%s gate 4/4 node-exact @15M' % (fr, pt),
           None not in f48 and len(set(f48)) == 1)
        mg = open('%s/r%s.gate.fields4-8' % (BANK, fr)).read().strip()
        ck('X2: r%s gate.fields4-8 == partner lane gate f4-8' % fr,
           mg == f48[0], 'got %s vs %s' % (mg, f48[0]))
        ta = third_fields(d + '/r%s.third.A.30000000' % pt)
        tb = third_fields(d + '/r%s.third.B.30000000' % pt)
        ck('X2: r%s partner third A/B pair-identical @30M' % fr,
           ta is not None and tb is not None and
           ta[:8] == tb[:8] and ta[9:] == tb[9:])
        ma = third_fields('%s/r%s.third.A.30000000' % (BANK, fr))
        majoin = ','.join(ma[2:8] + ma[9:])
        ptjoin = ','.join(ta[2:8] + ta[9:])
        ck('X2: r%s third.A fields2-8,10- == partner lane third' % fr,
           majoin == ptjoin, 'got %s' % majoin)
        dn = open('%s/r%s.done' % (BANK, fr)).read().split()
        ck('X2: r%s done == result/nodes from gate' % fr,
           dn[0] == mg.split(',')[3] and dn[1] == mg.split(',')[4])
        td = open('%s/r%s.third.done' % (BANK, fr)).read().split()
        ck('X2: r%s third.done == result/nodes from third.A' % fr,
           td[0] == ma[5] and td[1] == ma[6])

    npass = sum(1 for _, ok in checks if ok)
    print('X2B36_%s checks=%d BAD=%d' %
          ('OK' if npass == len(checks) else 'BAD', len(checks),
           len(checks) - npass))
    sys.exit(0 if npass == len(checks) else 1)


if __name__ == '__main__':
    main()

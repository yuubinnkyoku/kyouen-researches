#!/usr/bin/env python3
"""Third-party verification of the 14165 lane dup-partner preregistration.

Verifies, independently of the pinning session:
  D1  pinned probe-worklist.csv sha256
  D2  every claimed dup-partner pair has equal (lo,hi) key in the worklist
  D3  the dup map for queue rows r5828..r5853 is COMPLETE (no unlisted dup rows)
  D4  r5828 (in progress at verify time) has a unique key
  D5  partner .done files byte-match the pinned expectation strings
  D6  r5964 (open prediction) is still unmeasured on the 14170 lane mount

Read-only over the knowledge mount. No verdicts consumed. 11x11 UNKNOWN.
"""
import csv, hashlib, os, sys
from collections import defaultdict

BASE = '/home/user/knowledge/kyouen-research'
WL = BASE + '/_coverage-census-20261208-2230z/input/probe-worklist.csv'
WL_SHA = '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa'

CLAIMED = [  # (row, partner, partner_lane_dir)
    (5830, 588,  '_n11-143rd-gate-lane'),
    (5838, 641,  '_n11-143rd-gate-lane'),
    (5844, 5791, '_n11-220th-class14161-lane'),
    (5850, 5906, '_n11-177th-class14168-lane'),
    (5851, 2775, '_n11-218th-class14171-lane'),
    (5853, 5964, '_n11-178th-class14170-lane'),
    (5813, 1285, '_n11-164th-class12857-lane'),  # already driver-verified
]
EXPECT_GATE = {
    588: '2 4227341 15000000', 641: '2 4302131 15000000',
    5791: '1 14107041 15000000', 5906: '2 11864790 15000000',
    2775: '1 5114744 15000000',
}
EXPECT_THIRD = {
    5791: '1 16848100 30000000 pair-identical',
    5906: '2 13945250 15000000 pair-identical',
    2775: '1 5988723 15000000 pair-identical',
}

def main():
    ok = bad = 0
    def check(name, cond, detail=''):
        nonlocal ok, bad
        print(('OK  ' if cond else 'BAD ') + name + (' | ' + detail if detail else ''))
        ok += cond; bad += (not cond)

    # D1 worklist pin
    h = hashlib.sha256(open(WL, 'rb').read()).hexdigest()
    check('D1 worklist sha256 pin', h == WL_SHA, h)

    rows, keymap = {}, defaultdict(list)
    with open(WL) as f:
        for r in csv.DictReader(f):
            po = int(r['probe_order']); key = (int(r['lo']), int(r['hi']))
            rows[po] = key; keymap[key].append(po)
    print('# worklist data rows=%d unique keys=%d multi-row keys=%d' % (
        len(rows), len(keymap), sum(1 for v in keymap.values() if len(v) > 1)))

    # D2 claimed pairs key-equal
    for a, b, _ in CLAIMED:
        check('D2 r%d==r%d key equal' % (a, b), rows[a] == rows[b],
              'key=%s:%s' % rows[a])

    # D3 completeness of dup map for remaining queue r5828..r5853
    listed = {5830, 5838, 5844, 5850, 5851, 5853}
    unlisted = []
    for po in range(5828, 5854):
        partners = [p for p in keymap[rows[po]] if p != po]
        if partners and po not in listed:
            unlisted.append((po, partners))
    check('D3 dup map r5828..r5853 complete (no unlisted dup rows)',
          not unlisted, str(unlisted) if unlisted else 'exactly the 6 pinned rows')

    # D4 r5828 unique key
    p5828 = [p for p in keymap[rows[5828]] if p != 5828]
    check('D4 r5828 key unique (no partner)', not p5828,
          'key=%s:%s' % rows[5828])

    # D5 partner .done byte-match pinned expectations
    for a, b, lane in CLAIMED:
        if b in EXPECT_GATE:
            got = open('%s/%s/output/r%d.done' % (BASE, lane, b)).read().strip()
            check('D5 r%d.done == pinned' % b, got == EXPECT_GATE[b], repr(got))
        if b in EXPECT_THIRD:
            got = open('%s/%s/output/r%d.third.done' % (BASE, lane, b)).read().strip()
            check('D5 r%d.third.done == pinned' % b, got == EXPECT_THIRD[b], repr(got))

    # D6 r5964 open: still unmeasured on 14170 mount
    d5964 = '%s/_n11-178th-class14170-lane/output/r5964.done' % BASE
    check('D6 r5964 still unmeasured (open prediction)', not os.path.exists(d5964))

    print('VERIFY_OK=%d BAD=%d' % (ok, bad))
    sys.exit(1 if bad else 0)

if __name__ == '__main__':
    main()

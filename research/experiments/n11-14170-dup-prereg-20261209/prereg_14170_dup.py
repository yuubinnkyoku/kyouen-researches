#!/usr/bin/env python3
"""Third-party dup-partner preregistration for 14170 lane remaining queue.

Pinned BEFORE the 14170 driver reaches these rows (driver on r5959 at
pin time 2026-12-09T09:36Z). Independent recomputation from the pinned
probe-worklist; partner .done files read byte-exact at pin time.

E1  worklist sha256 pin
E2  dup map for 14170 queue r5959..r5969 recomputed from scratch
E3  partner .done byte-contents recorded (r5794, r5910, r2779 measured;
    r5853 open)
No verdicts consumed. 11x11 UNKNOWN.
"""
import csv, hashlib
from collections import defaultdict

BASE = '/home/user/knowledge/kyouen-research'
WL = BASE + '/_coverage-census-20261208-2230z/input/probe-worklist.csv'
WL_SHA = '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa'

PARTNER_FILES = {  # row -> (lane, gate_expect, third_expect or None)
    5794: ('_n11-220th-class14161-lane', '2 11227634 15000000',
           '2 13241289 15000000 pair-identical'),
    5910: ('_n11-177th-class14168-lane', '2 14766033 15000000',
           '2 17614366 30000000 pair-identical'),
    2779: ('_n11-218th-class14171-lane', '2 7147849 15000000',
           '2 8417208 15000000 pair-identical'),
}

def main():
    ok = bad = 0
    def check(name, cond, detail=''):
        nonlocal ok, bad
        print(('OK  ' if cond else 'BAD ') + name + (' | ' + detail if detail else ''))
        ok += cond; bad += (not cond)

    h = hashlib.sha256(open(WL, 'rb').read()).hexdigest()
    check('E1 worklist sha256 pin', h == WL_SHA, h)

    keymap = defaultdict(list); rows = {}
    with open(WL) as f:
        for r in csv.DictReader(f):
            po = int(r['probe_order']); key = (int(r['lo']), int(r['hi']))
            rows[po] = key; keymap[key].append(po)

    print('E2 dup map for 14170 queue r5959..r5969 (recomputed):')
    dups = {}
    for po in range(5959, 5970):
        partners = [p for p in keymap[rows[po]] if p != po]
        print('  r%d key=%s:%s partners=%s' % (po, rows[po][0], rows[po][1],
              partners if partners else 'NONE'))
        if partners: dups[po] = partners[0]
    check('E2 dup rows are exactly r5960,r5964,r5967,r5969',
          sorted(dups) == [5960, 5964, 5967, 5969], str(sorted(dups)))

    print('E3 partner .done byte-contents at pin time:')
    for prow, (lane, gexp, texp) in sorted(PARTNER_FILES.items()):
        g = open('%s/%s/output/r%d.done' % (BASE, lane, prow)).read().strip()
        t = open('%s/%s/output/r%d.third.done' % (BASE, lane, prow)).read().strip()
        check('E3 r%d.done byte-match' % prow, g == gexp, repr(g))
        check('E3 r%d.third.done byte-match' % prow, t == texp, repr(t))
    import os
    check('E3 r5853 open (unmeasured on 14165 mount)',
          not os.path.exists('%s/_n11-176th-class14165-lane/output/r5853.done' % BASE))

    print('PREREG_OK=%d BAD=%d' % (ok, bad))
    print('PINNED PREDICTIONS for 14170 driver (BEFORE measurement):')
    print('  r5960 == r5794: expect gate .done = "2 11227634 15000000"')
    print('                  expect third .done = "2 13241289 15000000 pair-identical"')
    print('  r5964 == r5853: OPEN mutual obligation (14165 lane has not reached r5853)')
    print('  r5967 == r5910: expect gate .done = "2 14766033 15000000"')
    print('                  expect third .done = "2 17614366 30000000 pair-identical"')
    print('  r5969 == r2779: expect gate .done = "2 7147849 15000000"')
    print('                  expect third .done = "2 8417208 15000000 pair-identical"')
    print('Any result-code deviation (1 vs 2) = WIN/LOSS conflict -> immediate report.')
    print('Any node-count deviation = node-exact violation -> engine/pin mismatch investigation.')

if __name__ == '__main__':
    main()

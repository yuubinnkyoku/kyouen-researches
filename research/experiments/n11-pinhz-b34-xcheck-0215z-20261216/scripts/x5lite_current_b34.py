#!/usr/bin/env python3
"""X5-lite for the b34 xcheck (0215z session, 2026-12-16).

Current-state re-derivation of the pin-horizon forward-side open set,
from primary sources only (fresh marker walk over the knowledge
mount at 02:50Z, pinned probe worklist):

  - walk counts: 6,455 marker files (done 3,292 / third 3,147 /
    esc 13), distinct marked rows 3,204
  - ALL 17 post-b33 qualifying far rows (b34 6 + b35 3 + 30M 8)
    now carry done markers: the same-cap qualifying obligation set
    is fully discharged
  - remaining open groups == 9 (the 10 exclusions minus the
    r16166 group (partner r1020), which the sibling 0250z
    cross-cap session has already closed), far rows == 12
  - remaining open-group partners == the known exclusion partner
    set minus r16166's partner
  - r36032 is in flight in the sibling b36 bank (claimed, not
    done): recorded, not touched

Prints X5B34_OK checks=8 BAD=0 on success.
"""
import csv
import os
import re
import sys
from collections import defaultdict

MOUNT = '/home/user/knowledge/kyouen-research'
WALK = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    '..', 'evidence', 'walk-cur-0250z.txt')
WORKLIST = MOUNT + '/_n11-154th-class23482-lane/input/probe-worklist.csv'

QUAL = {44301, 15854, 48688, 61005, 9147, 11142,
        11371, 37658, 17382,
        41097, 57155, 48689, 57244, 31481, 37333, 44392, 59388}
EXPECTED_PARTNERS = {740, 1033, 1632, 1749, 1768, 2037, 2055,
                     634, 2026}


def main():
    checks = []

    def ck(name, cond, detail=''):
        checks.append((name, bool(cond)))
        print(('PASS ' if cond else 'FAIL ') + name +
              (' | ' + detail if detail else ''))

    done, third_m, esc_m = set(), set(), set()
    nfiles = defaultdict(int)
    for line in open(WALK):
        p = line.strip()
        if not p:
            continue
        m = re.search(r'^(.*)/r(\d+)\.third\.done$', p)
        if m:
            third_m.add(int(m.group(2)))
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
    nlines = sum(1 for _ in open(WALK))
    ck('X5: walk files: 6455 lines = counted 6452 (done 3292, '
       'third 3147, esc 13) + 3 uncounted r6687 variant lines',
       nfiles['done'] == 3292 and nfiles['third'] == 3147 and
       nfiles['esc'] == 13 and sum(nfiles.values()) == 6452 and
       nlines == 6455,
       'got %d/%d/%d lines=%d' % (nfiles['done'], nfiles['third'],
                                  nfiles['esc'], nlines))
    ck('X5: distinct marked rows==3204', len(allmark) == 3204,
       'got %d' % len(allmark))

    ck('X5: all 17 qualifying far rows now done (full discharge)',
       QUAL <= done, 'missing=%s' % sorted(QUAL - done))

    rows = {}
    with open(WORKLIST) as f:
        for r in csv.DictReader(f):
            rows[int(r['probe_order'])] = r
    groups = defaultdict(list)
    for po, r in rows.items():
        groups[r['lo'] + ':' + r['hi']].append(po)
    dupg = {k: v for k, v in groups.items() if len(v) > 1}

    open_groups = []
    for key, members in dupg.items():
        meas = [m for m in members if m in allmark]
        far = [m for m in members if m not in allmark and m > 544]
        if meas and far:
            assert len(meas) == 1
            open_groups.append({'key': key, 'partner': meas[0],
                                'far': far, 'size': len(members)})
    nfar = sum(len(g['far']) for g in open_groups)
    ck('X5: open groups==9 far rows==12 (10 exclusions minus the '
       'r16166 group closed by the sibling 0250z cross-cap session)',
       len(open_groups) == 9 and nfar == 12,
       'got %d/%d' % (len(open_groups), nfar))

    partners = set(g['partner'] for g in open_groups)
    ck('X5: open-group partners == exclusion set minus r16166 '
       'partner r1020', partners == EXPECTED_PARTNERS,
       'got %s' % sorted(partners))

    b36 = MOUNT + '/_n11-pinhorizon36-crosscap-0250z-20261216-bank'
    b36rows = set(int(m.group(1)) for m in
                  re.finditer(r'r(\d+)\.done',
                              ' '.join(os.listdir(b36))))
    ck('X5: sibling b36 bank: r16166 done, r36032 in flight '
       '(not touched)', b36rows == {16166},
       'done=%s' % sorted(b36rows))

    ck('X5: r16166 group closed (far row done + third.done)',
       16166 in done and 16166 in third_m)

    ck('X5: r36032 still open (in-flight claim by sibling b36)',
       36032 not in allmark)

    npass = sum(1 for _, ok in checks if ok)
    print('X5B34_%s checks=%d BAD=%d' %
          ('OK' if npass == len(checks) else 'BAD', len(checks),
           len(checks) - npass))
    sys.exit(0 if npass == len(checks) else 1)


if __name__ == '__main__':
    main()

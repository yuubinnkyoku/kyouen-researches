#!/usr/bin/env python3
"""X5 for the b36 cross-cap xcheck (0311z walk, 2026-12-16).

Current-state re-derivation of the pin-horizon forward-side open set
after the b36 cross-cap closure, from primary sources only (fresh
marker walk over the knowledge mount at 03:11:59Z using the 0253z
methodology - _n11* dirs, r*.done markers - byte-identical to the
02:53:55Z walk of the 30M xcheck; pinned probe worklist):

  - walk counts: 6,471 marker lines = 3,300 standard r<N>.done
    (incl. r6687.done) + 3 r6687-variant lines + 3,155 r<N>.third.done
    + 13 esc.done, distinct marked rows 3,206
  - all 3 b36 cross-cap rows (r16166 / r36032 / r54199) carry done
    markers, and the b36 bank holds done + third.done for all 3 rows
  - no regression: all 17 post-b33 qualifying same-cap far rows
    (b34 6 + b35 3 + 30M 8) still carry done markers
  - remaining open groups == 7, far rows == 10, partners
    {634, 740, 1033, 1632, 1749, 1768, 2026} == the 10 exclusions
    minus the three b36-closed groups
  - the walk is byte-identical to the 02:53:55Z walk shipped with the
    30M xcheck kit (no marker churn between the two walks)

Prints X5B36_OK checks=6 BAD=0 on success.
"""
import csv
import os
import re
import sys
from collections import defaultdict

MOUNT = '/home/user/knowledge/kyouen-research'
HERE = os.path.dirname(os.path.abspath(__file__))
WALK = os.path.join(HERE, '..', 'evidence', 'walk-cur-0311z.txt')
WALK_0253Z = os.path.join(HERE, '..', 'evidence', 'walk-0253z.txt')
WORKLIST = MOUNT + '/_n11-154th-class23482-lane/input/probe-worklist.csv'
BANK = MOUNT + '/_n11-pinhorizon36-crosscap-0250z-20261216-bank'

B36ROWS = {16166, 36032, 54199}
QUAL = {44301, 15854, 48688, 61005, 9147, 11142,
        11371, 37658, 17382,
        41097, 57155, 48689, 57244, 31481, 37333, 44392, 59388}
EXPECTED_PARTNERS = {634, 740, 1033, 1632, 1749, 1768, 2026}


def main():
    checks = []

    def ck(name, cond, detail=''):
        checks.append((name, bool(cond)))
        print(('PASS ' if cond else 'FAIL ') + name +
              (' | ' + detail if detail else ''))

    done, third_m, esc_m = set(), set(), set()
    nfiles = defaultdict(int)
    variants = []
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
            continue
        variants.append(p)
    allmark = done | third_m | esc_m
    nlines = sum(1 for _ in open(WALK))
    ck('X5: walk 6471 lines = done 3300 + third 3155 + esc 13 + '
       '3 r6687 variants',
       nfiles['done'] == 3300 and nfiles['third'] == 3155 and
       nfiles['esc'] == 13 and len(variants) == 3 and nlines == 6471,
       'got %d/%d/%d var=%d lines=%d' %
       (nfiles['done'], nfiles['third'], nfiles['esc'],
        len(variants), nlines))
    ck('X5: distinct marked rows==3206', len(allmark) == 3206,
       'got %d' % len(allmark))
    ck('X5: walk byte-identical to the 0253z walk (no marker churn)',
       open(WALK, 'rb').read() == open(WALK_0253Z, 'rb').read())

    ck('X5: b36 rows r16166/r36032/r54199 done, bank done+third.done',
       B36ROWS <= done and
       all(('r%d.done' % r) in os.listdir(BANK) and
           ('r%d.third.done' % r) in os.listdir(BANK)
           for r in B36ROWS),
       'missing done=%s' % sorted(B36ROWS - done))
    ck('X5: no regression - all 17 qualifying far rows still done',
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
            open_groups.append({'key': key, 'partner': meas[0],
                                'far': far, 'size': len(members)})
    nfar = sum(len(g['far']) for g in open_groups)
    partners = set(g['partner'] for g in open_groups)
    ck('X5: open groups==7 far rows==10, partners == exclusions '
       'minus b36-closed {1020,2037,2055}',
       len(open_groups) == 7 and nfar == 10 and
       partners == EXPECTED_PARTNERS,
       'got %d/%d partners=%s' % (len(open_groups), nfar,
                                  sorted(partners)))

    npass = sum(1 for _, ok in checks if ok)
    print('X5B36_%s checks=%d BAD=%d' %
          ('OK' if npass == len(checks) else 'BAD', len(checks),
           len(checks) - npass))
    sys.exit(0 if npass == len(checks) else 1)


if __name__ == '__main__':
    main()

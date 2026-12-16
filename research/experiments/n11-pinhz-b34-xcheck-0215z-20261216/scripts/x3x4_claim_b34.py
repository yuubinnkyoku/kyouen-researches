#!/usr/bin/env python3
"""X3/X4 for the b34 xcheck (0215z session, 2026-12-16).

Claim audit for the orphan-reclaimed batch 34, from primary sources
only (bank measure.log, pinned probe worklist, lane fleet pins):

  - claim-before-measure for BOTH claims: the original 2345z claim
    (d9f110ea, 2026-12-16T01:25:06Z) precedes PINHZ34_START
    (01:25:22), and the 0145z reclaim claim (536b151b,
    2026-12-16T02:12:45Z) precedes PINHZ34_RECLAIM_START (02:13:23)
  - bank done rows == the claimed 6-row set
  - b34 / b35 / 30M claim sets pairwise disjoint
  - worklist key/legal/s5/class verbatim vs the claim disclosure
  - far-row classes UNSTAGED (no lane dir on the mount)
  - fleet pins (host_bin, third_impl.js) re-hashed
  - measure.log bin/third pins == fleet pin prefixes
  - cost ordering: b34 gate nodes ascending, max < b35 min 11,920,289
  - r61005 gate 4/4 node-exact (pp1-4 replay lines identical)

Prints X3X4B34_OK checks=23 BAD=0 on success.
"""
import csv
import hashlib
import os
import re
import sys

MOUNT = '/home/user/knowledge/kyouen-research'
BANK = MOUNT + '/_n11-pinhorizon34-side-2345z-20261216-bank'
WORKLIST = MOUNT + '/_n11-154th-class23482-lane/input/probe-worklist.csv'

B34 = {44301, 15854, 48688, 61005, 9147, 11142}
B35 = {11371, 37658, 17382}
M30 = {41097, 57155, 48689, 57244, 31481, 37333, 44392, 59388}

CLAIM_ROWS = {
    44301: ('1152921505143717888', '1082368', '82', '752770', '23434'),
    15854: ('1152921504607928320', '67584', '82', '810370', '26881'),
    48688: ('1155454779397243136', '16777216', '88', '520555', '15446'),
    61005: ('1152921509455462400', '32768', '85', '922258', '31604'),
    9147: ('1153202979583557889', '16777216', '88', '493942', '34767'),
    11142: ('1152921779484819456', '4100', '90', '273740', '8861'),
}


def main():
    checks = []

    def ck(name, cond, detail=''):
        checks.append((name, bool(cond)))
        print(('PASS ' if cond else 'FAIL ') + name +
              (' | ' + detail if detail else ''))

    ml = open(BANK + '/measure.log').read()
    start = re.search(r'(\d{2}:\d{2}:\d{2}) PINHZ34_START', ml).group(1)
    ck('X3: original claim d9f110ea 01:25:06Z < PINHZ34_START',
       start == '01:25:22', 'start=%s' % start)
    rstart = re.search(
        r'(\d{2}:\d{2}:\d{2}) PINHZ34_RECLAIM_START', ml).group(1)
    ck('X3: reclaim claim 536b151b 02:12:45Z < PINHZ34_RECLAIM_START',
       rstart == '02:13:23', 'start=%s' % rstart)
    bankrows = set(int(m.group(1)) for m in
                   re.finditer(r'r(\d+)\.done',
                               ' '.join(os.listdir(BANK))))
    ck('X3: bank done rows == claim rows '
       '{44301,15854,48688,61005,9147,11142}',
       bankrows == B34, str(sorted(bankrows)))
    ck('X3: b34 rows disjoint from b35 claim set', not (B34 & B35))
    ck('X3: b34 rows disjoint from 30M claim set', not (B34 & M30))
    ck('X3: b35 and 30M claim sets disjoint', not (B35 & M30))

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
        h = hashlib.sha256(open(MOUNT + '/_n11-230th-class5596-lane/' + f,
                                'rb').read()).hexdigest()
        ck('X3: fleet pin %s' % f.split('/')[-1], h == pin, h[:16])
    ck('X3: measure.log bin/third pins == fleet pin prefixes',
       'bin=36542394eb3f7ab0' in ml and 'third=08ea958ff59c3234' in ml)

    gate = {}
    for fr in sorted(B34):
        dn = open('%s/r%d.done' % (BANK, fr)).read().split()
        gate[fr] = int(dn[1])
    order = [gate[i] for i in (44301, 15854, 48688, 61005, 9147, 11142)]
    ck('X4: b34 gate nodes ascending %s' % order,
       order == sorted(order) and max(order) < 11920289,
       'max=%d < b35 min 11920289' % max(order))

    f48 = []
    for i in (1, 2, 3, 4):
        for ln in open('%s/r61005.15000000.pp%d.out' % (BANK, i)):
            if ln.startswith('replay,'):
                f48.append(','.join(ln.rstrip('\n').split(',')[3:8]))
    ck('X4: r61005 gate 4/4 node-exact (pp1-4 identical, regenerated '
       'raws included)', len(set(f48)) == 1, f48[0])

    npass = sum(1 for _, ok in checks if ok)
    print('X3X4B34_%s checks=%d BAD=%d' %
          ('OK' if npass == len(checks) else 'BAD', len(checks),
           len(checks) - npass))
    sys.exit(0 if npass == len(checks) else 1)


if __name__ == '__main__':
    main()

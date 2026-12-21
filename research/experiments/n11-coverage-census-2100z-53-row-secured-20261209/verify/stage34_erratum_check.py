#!/usr/bin/env python3
"""stage34_erratum_check.py -- machine check for the 1810z expectations
CSV stage-3/4 measured_keys_after erratum (2100Z census kit, 2026-12-09).

The 1810z kit's output/queue-drain-expectations.csv stage-3/4 rows
over-count new measured keys: the keys column subtracted only the 4
backward-dup rows per class and missed the three cross-pair second
sides (r7788 = r7721's key, measured in stage 2; r7904 = r7679's key,
stage 2; r7931 = r7822's key, stage 3). The notes and closed_groups
columns DO account for all three cross-pairs, so the CSV contradicts
itself between columns; drain_check.py D5 (internal delta consistency)
passes on both the wrong and the corrected values and cannot catch it.

Corrected values:
  stage 3 (11426): new_measured_keys 55 -> 54, measured_keys_after
                   2830 -> 2829
  stage 4 (11779): new_measured_keys 55 -> 53, measured_keys_after
                   2885 -> 2882

This check recomputes the measured row/key sets exactly the way the
pinned class_planner_v4.py does (raw snapshot parts + 170th/180th kit
results + ledger coverage; this census edition excludes the 11426 and
11779 lane dirs by design), then:

  E1  post-9001 census state == the CSV stage-2 row
      (measured_rows 2974, measured_keys 2775)
  E2  worklist partner structure of classes 11426/11779 is exactly the
      6+6 rows listed in the erratum (4 backward + cross-pairs, no
      intra-class dups, no other partners)
  E3  all 8 backward partners' keys and both stage-2 cross-pair keys
      (r7721, r7679) are in the post-9001 measured key set
  E4  stage-3 simulation: adding the 59 keys of class 11426 adds
      exactly 54 new keys (2775 -> 2829)
  E5  stage-4 simulation: adding the 59 keys of class 11779 on top
      adds exactly 53 new keys (2829 -> 2882)

Exit 0 iff all checks pass. No verdicts are consumed; 11x11 UNKNOWN.
"""
import csv
import glob
import hashlib
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INP = os.path.join(HERE, 'input')

OK = 0
BAD = 0


def check(cond, label):
    global OK, BAD
    print(('OK  ' if cond else 'BAD ') + label)
    if cond:
        OK += 1
    else:
        BAD += 1


# ---- pinned worklist ----
h = hashlib.sha256(open(f'{INP}/probe-worklist.csv', 'rb').read()).hexdigest()
assert h == '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa', h
key_of_row = {}
class_of_row = {}
for row in csv.reader(open(f'{INP}/probe-worklist.csv')):
    if row[0] == 'probe_order':
        continue
    n = int(row[0])
    key_of_row[n] = row[2] + ':' + row[3]
    class_of_row[n] = row[5]
rows_of_key = defaultdict(list)
for n, k in key_of_row.items():
    rows_of_key[k].append(n)

# ---- measured rows, exactly as class_planner_v4.py computes them ----
raw_rows = set()
fn = None
pat = re.compile(r'^==> (.+?) <==$')


def part_lines(pattern):
    for p in sorted(glob.glob(pattern)):
        yield from open(p)


for line in part_lines(f'{INP}/raw-done-snapshot.txt.part*'):
    line = line.rstrip('\n')
    if line.startswith('### DIR '):
        continue
    m = pat.match(line)
    if m:
        fn = m.group(1)
        continue
    if not line or fn is None:
        continue
    parts = line.split()
    if len(parts) < 3:
        cparts = line.split(',')
        if len(cparts) == 5 and all(p.isdigit() for p in cparts):
            m1 = re.match(r'^r(\d+)\.done$', fn)
            if m1 and int(m1.group(1)) in key_of_row:
                raw_rows.add(int(m1.group(1)))
        continue
    m1 = re.match(r'^r(\d+)\.done$', fn)
    if m1 and int(m1.group(1)) in key_of_row:
        raw_rows.add(int(m1.group(1)))
for line in open(f'{INP}/results-170th-kit.md'):
    m = re.match(r'^-\s*r(\d+):\s*`(\d+),(\d+),(\d+),([12]),(\d+)`', line.strip())
    if m and int(m.group(1)) in key_of_row:
        raw_rows.add(int(m.group(1)))
for line in open(f'{INP}/results-180th-shv.md'):
    m = re.match(r'^\|\s*r(\d+)\s*\|\s*(\d+),0,100000000,([12]),(\d+)\s*\|', line.strip())
    if m and int(m.group(1)) in key_of_row:
        raw_rows.add(int(m.group(1)))
ledger_rows = set()
fields = None
for p in sorted(glob.glob(f'{INP}/ledger-measured-rows.csv.part*')):
    f = open(p)
    if fields is None:
        rd = csv.DictReader(f)
        fields = rd.fieldnames
        for rdrow in rd:
            n = int(rdrow['probe_order'])
            if n in key_of_row:
                ledger_rows.add(n)
    else:
        for rdrow in csv.DictReader(f, fieldnames=fields):
            n = int(rdrow['probe_order'])
            if n in key_of_row:
                ledger_rows.add(n)

measured_rows = raw_rows | ledger_rows
measured_keys = {key_of_row[r] for r in measured_rows}

# E1: post-9001 census state == CSV stage-2 row
check(len(measured_rows) == 2974, f'E1.measured_rows==2974 ({len(measured_rows)})')
check(len(measured_keys) == 2775, f'E1.measured_keys==2775 ({len(measured_keys)})')

# E2: partner structure of the two classes
EXPECT_11426 = {
    7783: (1682, '5535'), 7785: (1779, '6040'), 7786: (6389, '8583'),
    7788: (7721, '9001'), 7819: (1901, '14338'), 7822: (7931, '11779'),
}
EXPECT_11779 = {
    7901: (1738, '6040'), 7903: (1697, '5535'), 7904: (7679, '9001'),
    7906: (6416, '8583'), 7911: (1899, '14338'), 7931: (7822, '11426'),
}


def partners_of(cls):
    rows = sorted(n for n in key_of_row if class_of_row[n] == cls)
    keys_c = {key_of_row[r] for r in rows}
    out = {}
    for r in rows:
        ps = [(x, class_of_row[x]) for x in rows_of_key[key_of_row[r]]
              if x != r and class_of_row[x] != cls]
        if ps:
            out[r] = ps
    return rows, keys_c, out


rows_a, keys_a, part_a = partners_of('11426')
rows_b, keys_b, part_b = partners_of('11779')
check(len(rows_a) == 59 and len(keys_a) == 59,
      'E2.class11426_rows==59_distinct_keys==59 (0 intra dups)')
check(len(rows_b) == 59 and len(keys_b) == 59,
      'E2.class11779_rows==59_distinct_keys==59 (0 intra dups)')
got_a = {r: ps[0] for r, ps in part_a.items() if len(ps) == 1}
got_b = {r: ps[0] for r, ps in part_b.items() if len(ps) == 1}
check(all(len(ps) == 1 for ps in part_a.values()) and
      {r: p for r, p in got_a.items()} == EXPECT_11426,
      'E2.class11426_partner_structure_exact (6 rows: 4 backward + r7721 + r7931)')
check(all(len(ps) == 1 for ps in part_b.values()) and
      {r: p for r, p in got_b.items()} == EXPECT_11779,
      'E2.class11779_partner_structure_exact (6 rows: 4 backward + r7679 + r7822)')

# E3: backward partners + stage-2 cross-pairs already measured
need = [1682, 1779, 6389, 1901, 1738, 1697, 6416, 1899, 7721, 7679]
missing = [r for r in need if key_of_row[r] not in measured_keys]
check(not missing, f'E3.backward+cross-pair_keys_in_post9001_set (missing: {missing})')

# E4/E5: stage simulations
s3_keys = measured_keys | keys_a
d3 = len(s3_keys) - len(measured_keys)
check(d3 == 54, f'E4.stage3_new_keys==54 ({d3}) -> measured_keys 2829')
s4_keys = s3_keys | keys_b
d4 = len(s4_keys) - len(s3_keys)
check(d4 == 53, f'E5.stage4_new_keys==53 ({d4}) -> measured_keys 2882')
check(len(s3_keys) == 2829, f'E4.stage3_measured_keys_after==2829 ({len(s3_keys)})')
check(len(s4_keys) == 2882, f'E5.stage4_measured_keys_after==2882 ({len(s4_keys)})')

print(f'== TOTAL ERRATUM_OK={OK} ERRATUM_BAD={BAD}')
if BAD:
    sys.exit(1)

#!/usr/bin/env python3
"""n11 INDET-third precedent check (1810Z kit ADDENDUM, 2026-12-09).

Question this addendum closes: r2182's pinned re-measurement ends
gate-decided (LOSS @30M) with third INDET @30M. Does a third-INDET row
block its class's row-secured / key-secured completion (and hence the
queue-drain expectations and the 1016 closeout)?

Answer, machine-derived from the sha-pinned 1445Z snapshot + the 1445Z
class planner alone: NO. A row can carry several done-markers across
snapshot dirs (a later re-measurement supersedes an earlier one), so both
readings are checked:

  ANY reading  (a row ever carried an INDET third marker):
     56 rows, 20 distinct classes -- every class row_secured=True AND
     key_secured=True with measured_rows == rows.
  FINAL reading (the row's last marker in the snapshot is INDET):
     37 rows, 15 distinct classes -- every class fully secured as well.
     Final profile: 32 rows with a DECISIVE final gate (r2182's exact
     profile: gate-decided / third-INDEF) + 5 full-INDET rows.
  19 of the 56 any-INDET rows were later superseded by a decisive third
  (INDET third is not necessarily terminal; the escalation/battery path
  can resolve it -- the indef-100m lineage).

Checks I1-I8 below pin all of these numbers.

Usage: indet_third_precedent.py [input_dir]
"""

import csv
import glob
import os
import re
import sys

INP = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'input')

OK = 0
BAD = 0
INDET_THIRD = '0 30000001 30000000 indef'


def check(cond, label):
    global OK, BAD
    print(('OK  ' if cond else 'BAD ') + label)
    if cond:
        OK += 1
    else:
        BAD += 1


def part_lines(paths):
    for p in paths:
        with open(p) as f:
            for line in f:
                yield line


def main():
    # ---- parse snapshot (keep ALL marker occurrences per row) ----
    third = {}
    third_raw = {}
    gate = {}
    cur_dir = fn = None
    pat = re.compile(r'^==> (.+?) <==$')
    parts = sorted(glob.glob(os.path.join(INP, 'raw-done-snapshot.txt.part*')))
    check(len(parts) == 5, f'I0.snapshot_parts={len(parts)} (expect 5)')
    for line in part_lines(parts):
        line = line.rstrip('\n')
        if line.startswith('### DIR '):
            cur_dir = line[8:]
            continue
        m = pat.match(line)
        if m:
            fn = m.group(1)
            continue
        if not line or cur_dir is None or fn is None:
            continue
        toks = line.split()
        m2 = re.match(r'^r(\d+)\.third\.done$', fn)
        m1 = re.match(r'^r(\d+)\.done$', fn)
        if m2 and len(toks) >= 3:
            n = int(m2.group(1))
            third.setdefault(n, []).append(toks[0])
            if toks[0] not in ('1', '2'):
                check_line = line  # collected below via third_raw
                third_raw.setdefault(n, []).append(line)
        elif m1 and len(toks) >= 3:
            gate.setdefault(int(m1.group(1)), []).append(toks[0])

    any_indet_t = sorted(n for n, v in third.items()
                         if any(x not in ('1', '2') for x in v))
    fin_indet_t = sorted(n for n, v in third.items() if v[-1] not in ('1', '2'))
    any_indet_g = sorted(n for n, v in gate.items()
                         if any(x not in ('1', '2') for x in v))
    fin_indet_g = sorted(n for n, v in gate.items() if v[-1] not in ('1', '2'))
    superseded = sorted(n for n in any_indet_t if n not in set(fin_indet_t))

    check(len(any_indet_t) == 56, f'I1.any_indet_third_rows={len(any_indet_t)} (expect 56)')
    check(all(all(x == INDET_THIRD for x in third_raw[n]) for n in any_indet_t),
          'I1b every INDET third marker byte-identical to the canonical form')
    check(len(fin_indet_t) == 37, f'I2.final_indet_third_rows={len(fin_indet_t)} (expect 37)')
    check(len(superseded) == 19,
          f'I3.superseded_indet_thirds={len(superseded)} (expect 19; '
          f'INDET third is not necessarily terminal)')

    # ---- planner ----
    planner = list(csv.DictReader(
        open(os.path.join(INP, 'baseline-class-planner.csv'))))
    check(len(planner) == 789, f'I0.planner_classes={len(planner)} (expect 789)')
    row2cls = {}
    cls_info = {}
    for r in planner:
        cls = int(r['class'])
        cls_info[cls] = r
        for n in range(int(r['first_row']), int(r['last_row']) + 1):
            row2cls[n] = cls
    check(all(n in row2cls for n in any_indet_t),
          'I4.every INDET-third row maps to a planner class')

    def secured(rows):
        clss = sorted(set(row2cls[n] for n in rows))
        ok = all(cls_info[c]['row_secured'] == 'True'
                 and cls_info[c]['key_secured'] == 'True'
                 and cls_info[c]['measured_rows'] == cls_info[c]['rows']
                 for c in clss)
        return ok, clss

    ok_any, clss_any = secured(any_indet_t)
    check(ok_any and len(clss_any) == 20,
          f'I5.ANY set: {len(any_indet_t)} rows in {len(clss_any)} classes, '
          f'all row-secured AND key-secured (expect 20 classes, all secured)')
    ok_fin, clss_fin = secured(fin_indet_t)
    check(ok_fin and len(clss_fin) == 15,
          f'I6.FINAL set: {len(fin_indet_t)} rows in {len(clss_fin)} classes, '
          f'all row-secured AND key-secured (expect 15 classes, all secured)')

    prof = {'gate_decisive': 0, 'gate_indet': 0}
    for n in fin_indet_t:
        g = gate.get(n, [None])[-1]
        prof['gate_decisive' if g in ('1', '2') else 'gate_indet'] += 1
    check(prof == {'gate_decisive': 32, 'gate_indet': 5},
          f'I7.FINAL profile {prof} (expect 32 decisive-gate [r2182 profile] '
          f'+ 5 full-INDET)')

    check(len(any_indet_g) == 24 and len(fin_indet_g) == 16,
          f'I8.indet_gate_rows any={len(any_indet_g)} final={len(fin_indet_g)} '
          f'(expect 24 / 16)')

    print()
    print('Conclusion: a third-INDET row does NOT block its class from')
    print('completing row-secured and key-secured. 32 rows share r2182\'s')
    print('exact FINAL profile (decisive gate + INDET third), and all 20')
    print('(any) / 15 (final) classes carrying INDET-third rows are fully')
    print('secured in the planner. 19 INDET thirds were later superseded by')
    print('decisive re-measurements (escalation/battery path).')
    print(f'== TOTAL OK={OK} BAD={BAD}')
    if BAD:
        sys.exit(1)


if __name__ == '__main__':
    main()

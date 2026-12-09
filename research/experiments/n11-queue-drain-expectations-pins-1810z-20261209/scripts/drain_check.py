#!/usr/bin/env python3
"""n11 queue-drain stage checker (1810Z kit ADDENDUM 2, 2026-12-09).

Tool for the NEXT census (any mount session): given a fresh class-planner
CSV (the dupkey_ledger_v4.py census output, same columns as the 1445Z
baseline planner), attribute each of the four drained classes
(1016 / 9001 / 11426 / 11779) to its drain stage and machine-check the
values against the pre-registered expectations in
output/queue-drain-expectations.csv.

Robust to other lanes: the check is PER-CLASS (other lanes' completions
move global counters but not these four classes' planner rows), so a
mismatch here means exactly one of: the class's lane is mid-drain
(partial, reported), a pinned reproduction failed (WIN/LOSS conflict
signal -> halt, chain owner), or a census regression.

Per-class expected END states (from the expectations CSV):
  1016  rows 55, measured_rows 55, remaining_keys 0, row/key_secured True
  9001  rows 59, measured_rows 59, remaining_keys 0, row/key_secured True
  11426 rows 59, measured_rows 59, remaining_keys 0, row/key_secured True
  11779 rows 59, measured_rows 59, remaining_keys 0, row/key_secured True
Mid-drain states are reported as PARTIAL with the missing count; states
that OVERSHOOT (measured_rows > rows) or disagree with the worklist
row count are BAD.

Usage: drain_check.py <class-planner.csv> [expectations.csv]
  (expectations.csv defaults to output/queue-drain-expectations.csv
   next to this kit)
"""

import csv
import os
import sys

OK = 0
BAD = 0
PARTIAL = 0


def check(cond, label):
    global OK, BAD
    print(('OK  ' if cond else 'BAD ') + label)
    if cond:
        OK += 1
    else:
        BAD += 1


def note(label):
    global PARTIAL
    print('PARTIAL  ' + label)
    PARTIAL += 1


CLASSES = {
    1016: dict(rows=55, stage=1),
    9001: dict(rows=59, stage=2),
    11426: dict(rows=59, stage=3),
    11779: dict(rows=59, stage=4),
}


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    planner_path = sys.argv[1]
    exp_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        'output', 'queue-drain-expectations.csv')

    planner = {int(r['class']): r for r in csv.DictReader(open(planner_path))}
    check(len(planner) == 789, f'D0.planner_classes={len(planner)} (expect 789)')

    exp = {int(r['class']): r for r in csv.DictReader(open(exp_path))
           if r['class'].isdigit()}
    check(len(exp) == 4, f'D0.expectation_stages={len(exp)} (expect 4)')

    for cls, want in CLASSES.items():
        r = planner.get(cls)
        if r is None:
            check(False, f'D{want["stage"]}.class_{cls}_present_in_planner')
            continue
        rows = int(r['rows'])
        measured = int(r['measured_rows'])
        remaining = int(r['remaining_keys'])
        secured = r['row_secured'] == 'True' and r['key_secured'] == 'True'
        check(rows == want['rows'],
              f'D{want["stage"]}.class_{cls}_rows={rows} (expect {want["rows"]})')
        if measured == rows and remaining == 0 and secured:
            check(True, f'D{want["stage"]}.class_{cls}_DRAIN_STAGE_COMPLETE '
                  f'({measured}/{rows} measured, remaining_keys 0, secured)')
        elif 0 < measured < rows:
            note(f'class_{cls} mid-drain: {measured}/{rows} rows measured, '
                 f'remaining_keys {remaining}, secured={secured} '
                 f'(stage {want["stage"]} not complete)')
        elif measured == 0:
            note(f'class_{cls} not started (0/{rows} rows measured; '
                 f'planner edition predates the drain)')
        else:
            check(False, f'D{want["stage"]}.class_{cls}_INCONSISTENT '
                  f'measured={measured} rows={rows} remaining={remaining} '
                  f'secured={secured} (overshoot or census regression)')

    # cross-check: expectations CSV stage arithmetic itself (re-derivation)
    base = None
    for row in csv.DictReader(open(exp_path)):
        if row['stage'] == 'baseline':
            base = row
    check(base is not None, 'D5.baseline_row_present')
    prev = {k: int(base[k]) for k in
            ('raw_gate_after', 'raw_third_after', 'measured_rows_after',
             'measured_keys_after', 'closed_groups_after')}
    for row in csv.DictReader(open(exp_path)):
        if row['stage'] == 'baseline':
            continue
        cur = {k: int(row[k]) for k in prev}
        d_rows = cur['measured_rows_after'] - prev['measured_rows_after']
        d_gate = cur['raw_gate_after'] - prev['raw_gate_after']
        d_third = cur['raw_third_after'] - prev['raw_third_after']
        d_keys = cur['measured_keys_after'] - prev['measured_keys_after']
        check(d_gate == int(row['new_raw_rows']) and d_third == int(row['new_raw_rows']),
              f'D5.stage_{row["stage"]}_raw_deltas==new_raw_rows ({d_gate}/{d_third})')
        check(d_keys == int(row['new_measured_keys']),
              f'D5.stage_{row["stage"]}_keys_delta==new_measured_keys ({d_keys})')
        check(d_rows == d_gate,
              f'D5.stage_{row["stage"]}_union_delta==gate_delta ({d_rows})')
        prev = cur

    print(f'== TOTAL OK={OK} BAD={BAD} PARTIAL={PARTIAL}')
    if BAD:
        sys.exit(1)


if __name__ == '__main__':
    main()

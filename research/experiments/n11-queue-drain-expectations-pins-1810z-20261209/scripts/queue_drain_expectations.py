#!/usr/bin/env python3
"""n11 queue-drain expectations table (2026-12-09 long-lane session, 1810Z
edition). Pre-registers, BEFORE the remaining rows are measured, the census
deltas the closeout queue drain (1016 -> 9001 -> 11426 -> 11779) is expected
to produce, so that any deviation is a machine-detectable signal (parallel
writes, pin failures, or census regressions).

Baseline = the 1815Z delta-census post-state (kit
n11-coverage-census-delta-5746-1016-1815z-20261209, commit c8876500):
raw gate 2,202 / raw third 2,069 / ledger-only 674 / measured rows 2,876 /
measured keys 2,681 / row-secured 51 / key-secured 51 / closed dup groups 49
(dup groups 3,597, a worklist property, unchanged throughout).

Per-class facts (machine-verified this session, see partner_recheck.py):
  1016  55 rows, 16 measured (r2166-r2181), 39 remaining (r2182-r2220),
        all 55 keys distinct, no remaining key measured anywhere, no ledger
        rows; its 13 forward dup pairs have UNMEASURED partners in other
        classes, so its closeout measures first sides only and closes 0
        groups;
  9001  59 rows, 0 measured, 4 keys already covered via raw partners
        (backward dups), 2 cross-pair first sides (r7679 pair A, r7721
        pair B);
  11426 59 rows, 0 measured, 4 backward dups, 1 cross-pair second side
        (r7788 closes pair B) + 1 first side (r7822 pair C);
  11779 59 rows, 0 measured, 4 backward dups, 2 cross-pair second sides
        (r7904 closes pair A, r7931 closes pair C).

A group closes when it reaches 2 raw members (census convention), so each
backward-dup closeout adds +4 and each cross-pair second side +1. INDET
markers count as raw rows (the 1445Z snapshot already carries 56 INDET third
and 24 INDET gate markers), so r2182's pinned INDET third does not change the
row arithmetic; it only keeps 1016 at 54/55 two-impl row-closed.

Usage: queue_drain_expectations.py [output_csv_path]
(output CSV uses LF line endings, matching the repo-side normalization
observed on push; CRLF would make local and published blobs differ)
"""

import csv
import os
import sys

OK = 0
BAD = 0


def check(cond, label):
    global OK, BAD
    print(('OK  ' if cond else 'BAD ') + label)
    if cond:
        OK += 1
    else:
        BAD += 1


# baseline (post-1815Z census, commit c8876500)
BASE = dict(raw_gate=2202, raw_third=2069, ledger_only=674,
            measured_rows=2876, measured_keys=2681,
            row_secured=51, key_secured=51, closed=49, dup_groups=3597)

# stage params: class, rows, measured_before, backward_dup, cross_second_sides
STAGES = [
    ('1016', 55, 16, 0, 0),
    ('9001', 59, 0, 4, 0),
    ('11426', 59, 0, 4, 1),
    ('11779', 59, 0, 4, 2),
]


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        'output', 'queue-drain-expectations.csv')

    check(BASE['raw_gate'] + BASE['ledger_only'] == BASE['measured_rows'],
          'S0.baseline union arithmetic (2202+674=2876)')
    check(BASE['row_secured'] == BASE['key_secured'] == 51,
          'S0.baseline secured classes 51/51')

    st = dict(BASE)
    rows_out = []
    rows_out.append(['baseline', '-', '-', '-', '-', '-',
                     st['raw_gate'], st['raw_third'], st['ledger_only'],
                     st['measured_rows'], st['measured_keys'],
                     st['row_secured'], st['key_secured'], st['closed'],
                     'post-1815Z delta census (commit c8876500); '
                     'dup groups 3597 (worklist property, unchanged)'])
    for cls, rows, meas_before, back_dup, cross2 in STAGES:
        new_raw = rows - meas_before
        new_keys = rows - meas_before - back_dup
        closed_delta = back_dup + cross2
        st['raw_gate'] += new_raw
        st['raw_third'] += new_raw
        st['measured_rows'] = st['raw_gate'] + st['ledger_only']
        st['measured_keys'] += new_keys
        st['row_secured'] += 1
        st['key_secured'] += 1
        st['closed'] += closed_delta
        check(new_keys >= 0 and new_raw >= new_keys,
              f'S.{cls} key arithmetic (new_raw {new_raw} >= new_keys {new_keys})')
        note = {
            '1016': ('queue head; r2182 re-measure pinned (gate LOSS '
                     '26230967 @30M, third expected INDET @30M -> 55/55 '
                     'measured but 54/55 two-impl row-closed); 13 forward '
                     'pairs measure FIRST sides only (partners unmeasured) '
                     'so 0 groups close'),
            '9001': ('+4 backward-dup groups close (r7666/r7667/r7673/r7693, '
                     'partners raw-verified); cross-pair A (r7679) and B '
                     '(r7721) first sides measured, still open'),
            '11426': ('+4 backward-dup groups close; cross-pair B closes '
                      '(r7788 second side); pair C (r7822) first side '
                      'measured; r7783 requires the 30M escalation '
                      '(partner r1682 @30M)'),
            '11779': ('+4 backward-dup groups close; cross-pairs A (r7904) '
                      'and C (r7931) close as second sides; drain complete'),
        }[cls]
        rows_out.append([f'{STAGES.index((cls, rows, meas_before, back_dup, cross2)) + 1}',
                         cls, rows, meas_before, new_raw, new_keys,
                         st['raw_gate'], st['raw_third'], st['ledger_only'],
                         st['measured_rows'], st['measured_keys'],
                         st['row_secured'], st['key_secured'], st['closed'],
                         note])
        check(st['row_secured'] == st['key_secured'],
              f'S.{cls} row-secured == key-secured ({st["row_secured"]})')

    # final pins
    check(st['raw_gate'] == 2418, f'S9.final_raw_gate={st["raw_gate"]} (expect 2418)')
    check(st['raw_third'] == 2285, f'S9.final_raw_third={st["raw_third"]} (expect 2285)')
    check(st['ledger_only'] == 674, f'S9.final_ledger_only={st["ledger_only"]} (expect 674)')
    check(st['measured_rows'] == 3092, f'S9.final_measured_rows={st["measured_rows"]} (expect 3092)')
    check(st['measured_keys'] == 2885, f'S9.final_measured_keys={st["measured_keys"]} (expect 2885)')
    check(st['row_secured'] == 55, f'S9.final_row_secured={st["row_secured"]} (expect 55)')
    check(st['key_secured'] == 55, f'S9.final_key_secured={st["key_secured"]} (expect 55)')
    check(st['closed'] == 64, f'S9.final_closed_groups={st["closed"]} (expect 64 = 49+4+5+6)')
    check(49 + 4 + 5 + 6 == 64, 'S9.closed_decomposition 49+4+5+6=64')

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['stage', 'class', 'rows_total', 'rows_measured_before',
                    'new_raw_rows', 'new_measured_keys', 'raw_gate_after',
                    'raw_third_after', 'ledger_only_after',
                    'measured_rows_after', 'measured_keys_after',
                    'row_secured_after', 'key_secured_after',
                    'closed_groups_after', 'notes'])
        w.writerows(rows_out)
    print(f'== wrote {out_path}')
    print(f'== TOTAL OK={OK} BAD={BAD}')
    if BAD:
        sys.exit(1)


if __name__ == '__main__':
    main()

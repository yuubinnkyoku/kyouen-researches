#!/usr/bin/env python3
"""n11 queue-drain expectations: machine recheck of every input fact the
expectations table rests on (2026-12-09 long-lane session, 1810Z edition).

Reads ONLY the two sha-pinned inputs inherited from the 1815Z delta-census
kit (input/raw-done-snapshot.txt.part* = the 1445Z raw done-marker snapshot,
input/ledger-measured-rows.csv.part* = the chain ledger's measured-rows CSV)
and re-derives:

  P1  the 12 backward-dup partner rows of the ranks 3-5 pins (commit a16cf405)
      are present in the snapshot with the exact pinned gate AND third values
      (24 value checks) -- i.e. every group the drain expects to close really
      has its first raw member already measured;
  P2  ZERO ledger rows inside the four drained class ranges (1016 r2166-r2220,
      9001 r7663-r7721, 11426 r7781-r7839, 11779 r7899-r7957), so
      ledger_only stays 674 through the whole drain;
  P3  the six cross-pair rows (r7679/r7721/r7822/r7788/r7904/r7931) and r2182
      are absent from the snapshot (gate AND third), i.e. both sides really
      are unmeasured and r2182 really must be re-measured;
  P4  ZERO snapshot gate rows inside the three ranks 3-5 class ranges
      (nothing of those classes is measured yet);
  P5  marker-form census: decisive third markers are 4-token
      "<v> <nodes> <cap> pair-identical"; every non-decisive third marker is
      byte-identical to the canonical INDET form "0 30000001 30000000 indef"
      (56 occurrences) -- the form the r2182 third prediction cites;
  P6  r5397.done == "2 20536013 30000000" (5746's 30M-escalated reference row,
      the space-marker form the r2182 gate prediction cites);
  P7  1016 in-snapshot measured rows are exactly r2166-r2175 (10), and
      r2176-r2181 (the gen-2 additions published as real-midlane evidence)
      plus r2182-r2220 are all snapshot-absent, so the drain's "+39 new raw
      rows" for 1016 is exactly rows r2182-r2220 re-measured fresh.

Usage: partner_recheck.py [input_dir]   (default: input/ next to this kit)
"""

import csv
import glob
import os
import re
import sys
from collections import defaultdict

INP = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'input')

OK = 0
BAD = 0


def check(cond, label):
    global OK, BAD
    print(('OK  ' if cond else 'BAD ') + label)
    if cond:
        OK += 1
    else:
        BAD += 1


# ---- pinned partner table (from the ranks 3-5 pins, commit a16cf405) ----
# (class row, partner row, gate v/n/cap, third v/n/cap)
PARTNERS = [
    ('r7666', 'r1748', (1, 5235335, 15000000), (1, 6066105, 15000000)),
    ('r7667', 'r1709', (1, 9724252, 15000000), (1, 11514405, 15000000)),
    ('r7673', 'r1896', (2, 3262828, 15000000), (2, 3772538, 15000000)),
    ('r7693', 'r6407', (2, 4816207, 15000000), (2, 5598757, 15000000)),
    ('r7783', 'r1682', (2, 15410484, 30000000), (2, 17725822, 30000000)),
    ('r7785', 'r1779', (2, 5507293, 15000000), (2, 6252973, 15000000)),
    ('r7786', 'r6389', (2, 4003276, 15000000), (2, 4657487, 15000000)),
    ('r7819', 'r1901', (1, 4103300, 15000000), (1, 4729846, 15000000)),
    ('r7901', 'r1738', (2, 6015947, 15000000), (2, 7117839, 15000000)),
    ('r7903', 'r1697', (2, 3089328, 15000000), (2, 3550888, 15000000)),
    ('r7906', 'r6416', (2, 4004771, 15000000), (2, 4650316, 15000000)),
    ('r7911', 'r1899', (2, 2922363, 15000000), (2, 3323757, 15000000)),
]

CLASS_RANGES = {
    '1016': (2166, 2220),
    '9001': (7663, 7721),
    '11426': (7781, 7839),
    '11779': (7899, 7957),
}
CROSS_PAIR_ROWS = [7679, 7721, 7822, 7788, 7904, 7931]
INDET_THIRD = '0 30000001 30000000 indef'


def parse_snapshot():
    gate = defaultdict(list)
    third = defaultdict(list)
    gate_raw = {}
    third_raw = {}
    cur_dir = fn = None
    pat = re.compile(r'^==> (.+?) <==$')
    parts = sorted(glob.glob(os.path.join(INP, 'raw-done-snapshot.txt.part*')))
    check(len(parts) == 5, f'S0.snapshot_parts={len(parts)} (expect 5)')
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
            third[n].append((int(toks[0]), int(toks[1]), toks[2], cur_dir))
            third_raw.setdefault(n, line)
        elif m1 and len(toks) >= 3:
            n = int(m1.group(1))
            gate[n].append((int(toks[0]), int(toks[1]), toks[2], cur_dir))
            gate_raw.setdefault(n, line)
    return gate, third, gate_raw, third_raw


def part_lines(paths):
    for p in paths:
        with open(p) as f:
            for line in f:
                yield line


def load_ledger():
    rows = set()
    fields = None
    for p in sorted(glob.glob(os.path.join(INP, 'ledger-measured-rows.csv.part*'))):
        with open(p) as f:
            if fields is None:
                rd = csv.DictReader(f)
                fields = rd.fieldnames
                data = list(rd)
            else:
                data = list(csv.DictReader(f, fieldnames=fields))
        for r in data:
            rows.add(int(r['probe_order']))
    return rows


def main():
    gate, third, gate_raw, third_raw = parse_snapshot()
    ledger = load_ledger()
    check(len(ledger) == 1259, f'S0.ledger_rows={len(ledger)} (expect 1259)')

    print('== P1 backward-dup partner values vs the 1445Z snapshot (24 checks)')
    for row, prow, gv, tv in PARTNERS:
        p = int(prow[1:])
        g = gate[p][0]
        t = third[p][0]
        g3 = (g[0], g[1], int(g[2]))
        t3 = (t[0], t[1], int(t[2]))
        check(g3 == gv and t3 == tv,
              f'P1 {row} partner {prow}: gate {g[0]} {g[1]} {g[2]} '
              f'+ third {t[0]} {t[1]} {t[2]} == pin')

    print('== P2 ledger absence inside the four drained class ranges')
    for cls, (lo, hi) in CLASS_RANGES.items():
        n = len([r for r in ledger if lo <= r <= hi])
        check(n == 0, f'P2 class {cls} rows r{lo}-r{hi} in ledger: {n} (expect 0)')

    print('== P3 cross-pair rows and r2182 absent from the snapshot')
    for r in CROSS_PAIR_ROWS + [2182]:
        check(r not in gate and r not in third,
              f'P3 r{r} snapshot-absent (gate and third)')

    print('== P4 ranks 3-5 classes entirely unmeasured in the snapshot')
    for cls in ('9001', '11426', '11779'):
        lo, hi = CLASS_RANGES[cls]
        n = len([r for r in gate if lo <= r <= hi])
        check(n == 0, f'P4 class {cls} snapshot gate rows: {n} (expect 0)')

    print('== P5 marker-form census')
    dec_third = [r for r, v in third.items() if v[0][0] in (1, 2)]
    indet_third = [r for r, v in third.items() if v[0][0] not in (1, 2)]
    check(len(dec_third) + len(indet_third) == len(third),
          f'P5a third partition exhaustive ({len(dec_third)}+{len(indet_third)}'
          f'={len(third)})')
    check(all(third_raw[r] == INDET_THIRD for r in indet_third),
          f'P5b all {len(indet_third)} INDET third markers byte-identical to '
          f'"{INDET_THIRD}" (canonical form)')
    check(len(indet_third) == 56, f'P5c INDET third markers = {len(indet_third)} (expect 56)')

    print('== P6 escalated-row space-marker reference (r2182 gate pin form)')
    check(gate_raw.get(5397) == '2 20536013 30000000',
          f'P6 r5397.done == "2 20536013 30000000" (got {gate_raw.get(5397)!r})')

    print('== P7 1016 in-snapshot state')
    meas = sorted(r for r in gate if 2166 <= r <= 2220)
    check(meas == list(range(2166, 2176)),
          f'P7a 1016 snapshot-measured rows == r2166-r2175 (10), got {len(meas)}')
    rest = [r for r in range(2176, 2221) if r in gate or r in third]
    check(rest == [],
          f'P7b r2176-r2220 all snapshot-absent (gen-2 six published separately;'
          f' r2182-r2220 re-measure fresh), violators={rest}')

    print(f'== TOTAL OK={OK} BAD={BAD}')
    if BAD:
        sys.exit(1)


if __name__ == '__main__':
    main()

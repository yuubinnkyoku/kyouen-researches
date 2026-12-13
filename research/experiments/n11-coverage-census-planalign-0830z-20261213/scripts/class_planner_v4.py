#!/usr/bin/env python3
"""n11 class-closeout planner v4 (2026-12-08 session).

v4 = v3 parser + CSV-format done-marker recognition (see
dupkey_ledger_v4.py; audit addendum fc204ea6).

Per-class coverage and closeout priority from the pinned worklist plus
the pinned raw/ledger snapshot (same inputs as dupkey_ledger_v2.py).

Two coverage notions, both machine-checkable:
  row-secured class : every worklist row of the class is measured
  key-secured class : every (lo:hi) key of the class is measured by
                      SOME row (possibly in another class - duplicate
                      keys cross class boundaries; a measured key
                      carries the same S5 state regardless of which
                      worklist row addresses it)
Coverage here counts a row as measured if it has a raw gate record OR
ledger coverage; verdicts are not consumed.

Large inputs are published as <name>.partNofM chunks (see
dupkey_ledger_v2.py docstring); part_lines/dict_rows rejoin them.

Outputs:
  output/class-planner.csv        per-class table
  output/closeout-queue.csv       partial classes ranked by remaining
                                  unmeasured keys, with next-segment
                                  row lists (active window 1..2165)
  output/key-secured-gain.txt     classes key-secured but not
                                  row-secured (free coverage via
                                  cross-class duplicate keys)
"""
import csv, glob, hashlib, os, re
from collections import defaultdict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INP = os.path.join(HERE, 'input')
OUT = os.path.join(HERE, 'output')


def part_lines(pattern):
    for p in sorted(glob.glob(pattern)):
        yield from open(p)


def dict_rows(pattern):
    fields = None
    for p in sorted(glob.glob(pattern)):
        f = open(p)
        if fields is None:
            rd = csv.DictReader(f)
            fields = rd.fieldnames
            yield from rd
        else:
            yield from csv.DictReader(f, fieldnames=fields)


h = hashlib.sha256(open(f'{INP}/probe-worklist.csv', 'rb').read()).hexdigest()
assert h == '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa', h

rows_of_class = defaultdict(list)     # cls -> [row]
key_of_row = {}                       # row -> key
class_of_row = {}
legal_of_row = {}                     # row -> legal (v4 CSV cross-check)
for row in csv.reader(open(f'{INP}/probe-worklist.csv')):
    if row[0] == 'probe_order': continue
    n = int(row[0]); k = row[2] + ':' + row[3]; cls = row[5]
    key_of_row[n] = k; class_of_row[n] = cls; legal_of_row[n] = int(row[4])
    rows_of_class[cls].append(n)

# measured rows: raw gate records + 170th/180th kit rows + ledger coverage
raw_rows = set()
csv_markers = []
fn = None
pat = re.compile(r'^==> (.+?) <==$')
for line in part_lines(f'{INP}/raw-done-snapshot.txt.part*'):
    line = line.rstrip('\n')
    if line.startswith('### DIR '): continue
    m = pat.match(line)
    if m: fn = m.group(1); continue
    if not line or fn is None: continue
    parts = line.split()
    if len(parts) < 3:
        # v4: CSV-formatted indef-100M battery gate markers
        # "legal,0,cap,result,nodes" (v2 silently skipped them,
        # audit addendum fc204ea6). Fail-closed legal cross-check.
        cparts = line.split(',')
        if len(cparts) == 5 and all(p.isdigit() for p in cparts):
            m1 = re.match(r'^r(\d+)\.done$', fn)
            if m1 and int(m1.group(1)) in key_of_row:
                n = int(m1.group(1))
                if int(cparts[0]) == legal_of_row[n]:
                    raw_rows.add(n)
                    csv_markers.append((n, line))
                else:
                    print(f"  CSV-LEGAL-MISMATCH r{n}: marker legal "
                          f"{cparts[0]} != worklist legal {legal_of_row[n]}")
        continue
    m1 = re.match(r'^r(\d+)\.done$', fn)
    if m1 and int(m1.group(1)) in key_of_row:
        raw_rows.add(int(m1.group(1)))
for line in open(f'{INP}/results-170th-kit.md'):
    m = re.match(r'^-\s*r(\d+):\s*`(\d+),(\d+),(\d+),([12]),(\d+)`', line.strip())
    if m and int(m.group(1)) in key_of_row: raw_rows.add(int(m.group(1)))
for line in open(f'{INP}/results-180th-shv.md'):
    m = re.match(r'^\|\s*r(\d+)\s*\|\s*(\d+),0,100000000,([12]),(\d+)\s*\|', line.strip())
    if m and int(m.group(1)) in key_of_row: raw_rows.add(int(m.group(1)))
ledger_rows = set()
for row in dict_rows(f'{INP}/ledger-measured-rows.csv.part*'):
    n = int(row['probe_order'])
    if n in key_of_row: ledger_rows.add(n)

measured_rows = raw_rows | ledger_rows
measured_keys = {key_of_row[r] for r in measured_rows}
print(f"measured rows: {len(measured_rows)} (raw {len(raw_rows)} + ledger-only {len(ledger_rows - raw_rows)})")
print(f"csv-format gate markers recognized (v4): {len(csv_markers)}")
print(f"measured keys: {len(measured_keys)}")

rows_of_key = defaultdict(list)
for n, k in key_of_row.items():
    rows_of_key[k].append(n)

stats = []
for cls, rows in rows_of_class.items():
    rows.sort()
    keys_c = {key_of_row[r] for r in rows}
    m_rows = sum(1 for r in rows if r in measured_rows)
    m_keys = sum(1 for k in keys_c if k in measured_keys)
    rem_keys = keys_c - measured_keys
    stats.append({
        'class': cls, 'rows': len(rows), 'measured_rows': m_rows,
        'keys': len(keys_c), 'measured_keys': m_keys,
        'remaining_keys': len(rem_keys),
        'row_secured': m_rows == len(rows),
        'key_secured': m_keys == len(keys_c),
        'dup_saving_rows': len(rows) - len(keys_c),
        'first_row': rows[0], 'last_row': rows[-1],
    })

row_sec = [s for s in stats if s['row_secured']]
key_sec = [s for s in stats if s['key_secured']]
gain = [s for s in stats if s['key_secured'] and not s['row_secured']]
print(f"classes: {len(stats)}  row-secured: {len(row_sec)}  key-secured: {len(key_sec)}  "
      f"key-secured-but-not-row-secured: {len(gain)}")

with open(f'{OUT}/class-planner.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(stats[0].keys()))
    w.writeheader(); w.writerows(sorted(stats, key=lambda s: int(s['class'])))

queue = [s for s in stats if not s['key_secured']]
queue.sort(key=lambda s: (s['remaining_keys'], -s['rows']))
with open(f'{OUT}/closeout-queue.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['rank', 'class', 'rows', 'measured_rows', 'keys', 'measured_keys',
                'remaining_keys', 'next_rows_active_window'])
    for i, s in enumerate(queue, 1):
        cls = s['class']
        rem = [r for r in rows_of_class[cls] if key_of_row[r] not in measured_keys]
        rem.sort()
        nxt = [r for r in rem if r <= 2165][:60]
        w.writerow([i, cls, s['rows'], s['measured_rows'], s['keys'], s['measured_keys'],
                    s['remaining_keys'], ' '.join(map(str, nxt))])

with open(f'{OUT}/key-secured-gain.txt', 'w') as f:
    f.write(f"measured rows: {len(measured_rows)} (raw {len(raw_rows)} + ledger-only {len(ledger_rows - raw_rows)})\n")
    f.write(f"measured keys: {len(measured_keys)} of {len(rows_of_key)}\n")
    f.write(f"classes: {len(stats)}  row-secured: {len(row_sec)}  key-secured: {len(key_sec)}\n")
    f.write(f"key-secured but NOT row-secured (free coverage via cross-class dup keys): {len(gain)}\n")
    for s in sorted(gain, key=lambda s: int(s['class'])):
        cls = s['class']
        unmeas = [r for r in rows_of_class[cls] if r not in measured_rows]
        cross = [(r, [x for x in rows_of_key[key_of_row[r]] if x != r and x in measured_rows])
                 for r in unmeas]
        f.write(f"  class {s['class']}: rows={s['rows']} measured={s['measured_rows']} "
                f"keys={s['keys']} measured_keys={s['measured_keys']}\n")
        for r, xs in cross:
            f.write(f"    r{r} key={key_of_row[r]} covered by rows {xs}\n")
print("wrote class-planner.csv, closeout-queue.csv, key-secured-gain.txt")
top = queue[:12]
print("closest to key-closeout (remaining_keys):")
for s in top:
    print(f"  class {s['class']}: remaining_keys={s['remaining_keys']} rows={s['rows']} measured={s['measured_rows']}")

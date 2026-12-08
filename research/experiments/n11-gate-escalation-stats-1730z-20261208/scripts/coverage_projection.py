#!/usr/bin/env python3
"""n11 free key-securing projection from the 1730Z census snapshot.

For every class: which currently-unmeasured keys would be covered
"for free" (via cross-class duplicate keys) when the currently
active full-class lanes complete? A class is key-secured when every
(lo:hi) key is measured by SOME worklist row, possibly in another
class. This projection answers: does the active fleet's completion
key-secure any class that does not have its own lane?

Inputs: the pinned 1730Z census kit inputs (probe-worklist.csv,
raw-done-snapshot.txt, ledger-measured-rows.csv parts) plus the
hand-listed active-class set (full-class lanes running or claimed
at 2026-12-08 ~17:5xZ). Bookkeeping projection only; no verdict is
consumed; the 11x11 empty board stays UNKNOWN.
"""
import csv, re, glob
from collections import defaultdict

HERE = '/home/user/knowledge/kyouen-research/_coverage-census-20261208-1730z'
ACTIVE = {'25835','16008','15453','34912','14171','14161','15601','34197',
          '14165','5160','5746','14168','1016','14170'}

keys = {}
key_rows = defaultdict(list)
with open(f'{HERE}/input/probe-worklist.csv') as f:
    rd = csv.reader(f); next(rd)
    for row in rd:
        n = int(row[0]); k = row[2]+':'+row[3]; keys[n] = (k, int(row[4]), row[5])
        key_rows[k].append(n)

measured = set()
fn = None
for line in open(f'{HERE}/input/raw-done-snapshot.txt'):
    line = line.rstrip('\n')
    m = re.match(r'^==> r(\d+)\.done <==$', line)
    if m: fn = int(m.group(1)); continue
    if not line or fn is None: continue
    if len(line.split()) >= 3: measured.add(fn); fn = None

ledger_rows = set()
fields = None
for p in sorted(glob.glob(f'{HERE}/input/ledger-measured-rows.csv.part*')):
    f = open(p)
    if fields is None:
        rd = csv.DictReader(f); fields = rd.fieldnames
        for row in rd: ledger_rows.add(int(row['probe_order']))
    else:
        for row in csv.DictReader(f, fieldnames=fields): ledger_rows.add(int(row['probe_order']))

meas = measured | ledger_rows
will_meas = {r for r,(k,l,c) in keys.items() if c in ACTIVE}

cls_keys = defaultdict(set)
for r,(k,l,c) in keys.items(): cls_keys[c].add(k)

out = []
now_secured = 0
free_inactive = []
partial = []
for c, ks in cls_keys.items():
    unmeas = {k for k in ks if not any(r in meas for r in key_rows[k])}
    if not unmeas:
        now_secured += 1
        continue
    unmeas_after = {k for k in unmeas if not any(r in will_meas for r in key_rows[k])}
    if not unmeas_after:
        (free_inactive if c not in ACTIVE else []).append((c, len(ks), len(unmeas)))
    elif len(unmeas_after) < len(unmeas):
        partial.append((c, len(ks), len(unmeas), len(unmeas_after)))

out.append(f'key-secured classes now: {now_secured}')
out.append(f'active full-class lanes: {len(ACTIVE)} (classes {", ".join(sorted(ACTIVE, key=int))})')
out.append(f'INACTIVE classes that become key-secured for free when the active fleet completes: {len(free_inactive)}')
for c, tot, u in free_inactive:
    out.append(f'  class {c}: {tot} keys, {u} unmeasured keys covered by active lanes')
out.append(f'classes partially advanced by the active fleet (via cross-class dup keys): {len(partial)}')
adv = [u - ua for _,_,u,ua in partial]
out.append(f'  keys gained per partially-advanced class: min {min(adv)}, max {max(adv)} (all classes gain <= {max(adv)})')
for c, tot, u, ua in sorted(partial, key=lambda x: (x[3], x[0]))[:10]:
    out.append(f'  class {c:>6}: {tot} keys, unmeasured {u} -> {ua} after active fleet')
txt = '\n'.join(out) + '\n'
print(txt)
open('output/coverage-projection.txt', 'w').write(txt)

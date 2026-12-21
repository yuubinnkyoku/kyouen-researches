#!/usr/bin/env python3
"""n11 plan-serving worklist extension scoping (2026-12-13 0930Z edition).

Follow-up to the 0830Z plan-alignment measurement
(n11-coverage-census-planalign-0830z-20261213, K2260), which established
that the frozen update8 joint plan's requirement R (31,859 required
S5s) is only 16.0% addressable through the current probe worklist
(5,102 rows) and that 290 of the 352 plan-selected S4 classes are not
served by it at all. This script scopes the STRUCTURAL next step the
0830Z README recorded for the plan lane: a plan-serving worklist
extension. All numbers are machine-checked against the 0830Z pins.

Measurements (all deterministic, no verdicts consumed):

  1. KEY UNIQUENESS of the dependency graph's s5_masks table: is the
     index -> "lo:hi" key mapping injective? If not, a plan-required
     index could be measurable through a different index with the same
     key, and the true addressability would be higher than the
     index-level count. (Result: injective; index-level and key-level
     addressability coincide.)
  2. MINIMUM EXTENSION SIZE: every plan-required S5 without a worklist
     row needs at least one new row, so |R \\ addr| = 26,757 is the
     minimum number of new worklist rows that makes the frozen plan
     fully addressable (a row per required key; shared keys still need
     only one row).
  3. PER-CLASS COST of the extension: required children (intersection
     with R) per plan-selected class, the rows still missing per class,
     and the duplication factor between the summed per-class costs and
     the unique-key minimum. REFINEMENT over the 0830Z reading: the
     unaddressed keys are attributed not only to the 290 unserved
     classes but also to a small set of SERVED classes whose worklist
     rows do not cover all of their plan-required children (found:
     10 served classes, 15 keys) - e.g. queue class 7791 (56/56
     plan-required rows) has 57 required children, so its selection
     cannot close through the current worklist alone.
  4. PER-ROOT EXTENSION COST: for each of the 19 central-reply roots,
     the rows needed to make that root's requirement fully addressable,
     with the served/unserved split of its selected classes and the
     count of selections already broken by measured WINs (0830Z census
     measured set, same parsing rules as plan_align.py).
  5. CUMULATIVE COVER CURVE: roots ordered by their extension cost;
     the cumulative unique-row count shows the cheapest incremental
     path to full plan addressability, root by root.
  6. COMPARISON with the recorded re-selection reference (2026-11-29
     joint greedy re-selection needed 43,163 S5s > 31,859): a full
     plan-serving extension (26,757 rows) is strictly smaller than the
     recorded re-selection cost, so "extend the worklist and keep the
     frozen plan" dominates "re-select" on this axis.

No unknown verdict is asserted anywhere. The standard 11x11 empty
board and all 19 central-reply roots remain UNKNOWN.

Pins (identical to the 0830Z plan-alignment kit):
  probe-worklist.csv              202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  repaired-joint-plan-update8.json
                                 b658290aa941c105035aa3b9b13741cd95b5032b9b7fb7d61b2aed0d0cea6719
  dependency-graph.json.gz (EXTERNAL, staged local copy)
                                 54f9c3643eeba139ea5e8d3babb1db9744d19f00f3cf024bbf192ec0d408c00b
  measured-set inputs (raw-done-snapshot parts, ledger parts, results
  170th/180th): same pins as the 0830Z census (see the census kit
  MANIFEST-sha256).
"""
import csv
import glob
import gzip
import hashlib
import json
import os
import re
from collections import defaultdict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INP = os.path.join(HERE, 'input')
OUT = os.path.join(HERE, 'output')
GRAPH = '/home/user/knowledge/kyouen-research/_19root-refresh-kit/b28-prep/repo-tree/research/experiments/n11-joint-s5-proof-planning-20261012/output/dependency-graph.json.gz'

WL_SHA = '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa'
PLAN_SHA = 'b658290aa941c105035aa3b9b13741cd95b5032b9b7fb7d61b2aed0d0cea6719'
GRAPH_SHA = '54f9c3643eeba139ea5e8d3babb1db9744d19f00f3cf024bbf192ec0d408c00b'
RESELECTION_REF = 43163  # 2026-11-29 joint greedy re-selection, recorded reference


def sha256(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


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


# ---- pinned worklist ----
h = sha256(f'{INP}/probe-worklist.csv')
assert h == WL_SHA, h
rows = {}
key_rows = defaultdict(list)
s5_rows = defaultdict(list)
with open(f'{INP}/probe-worklist.csv') as f:
    rd = csv.reader(f)
    next(rd)
    for row in rd:
        n = int(row[0])
        key = row[2] + ':' + row[3]
        rows[n] = (int(row[1]), key, int(row[5]))
        key_rows[key].append(n)
        s5_rows[int(row[1])].append(n)
print(f'worklist rows: {len(rows)} (sha256 {h[:16]}...)')
assert len(rows) == 63758

# ---- pinned plan ----
h = sha256(f'{INP}/repaired-joint-plan-update8.json')
assert h == PLAN_SHA, h
plan = json.load(open(f'{INP}/repaired-joint-plan-update8.json'))
R = set(plan['required_new_s5'])
assert len(R) == plan['union_size'] == 31859
assert plan['schema'] == 'n11-night-repaired-joint-plan-update8-v1'
assert plan['roots'] == 19 and len(plan['groups']) == 2261
print(f'plan required_new_s5: {len(R)} (union_size {plan["union_size"]}, roots {plan["roots"]}, groups {len(plan["groups"])})')

# ---- pinned dependency graph (external) ----
h = sha256(GRAPH)
assert h == GRAPH_SHA, h
g = json.load(gzip.open(GRAPH))
s5_masks = g['s5_masks']
s4_cost = g['s4_cost']
assert g['schema'] == 'n11-joint-s5-dependency-graph-v1'
assert len(s5_masks) == 962525 and len(s4_cost) == 34949
print(f'dependency graph: s5_masks {len(s5_masks)}, s4_cost {len(s4_cost)} (sha256 {h[:16]}...)')


def key_of(s5):
    m = s5_masks[s5]
    return f'{m[0]}:{m[1]}'


# ---- 1. key uniqueness of s5_masks (memory-light: sorted tuples) ----
ks = sorted(map(tuple, s5_masks))
dup = sum(1 for a, b in zip(ks, ks[1:]) if a == b)
del ks
print(f's5_masks key uniqueness: {len(s5_masks)} indices, duplicated keys: {dup}')
assert dup == 0, 's5_masks index->key NOT injective; key-level analysis required'

# ---- plan addressability (index level == key level, by uniqueness) ----
addr = {k for k in R if k in s5_rows}
not_addr = R - addr
print(f'plan-required s5 addressed: {len(addr)}; NOT addressed: {len(not_addr)}')
assert len(addr) == 5102 and len(not_addr) == 26757

# ---- 2. minimum extension size ----
min_ext = len(not_addr)
print(f'MINIMUM plan-serving extension size (one row per unaddressed required key): {min_ext}')
print(f'  vs recorded 2026-11-29 re-selection reference: {RESELECTION_REF} (extension is '
      f'{RESELECTION_REF - min_ext} rows smaller; re-selection also changes the requirement itself)')

# ---- structural attribution (single pass; only not_addr parents are stored) ----
parented = set()
for ci, cost in enumerate(s4_cost):
    for s5 in cost:
        if s5 in not_addr:
            parented.add(s5)
sel_classes = sorted(set(int(gr['s4_class_index']) for gr in plan['groups']))
wl_classes = set(cls for (_, _, cls) in rows.values())
served = [c for c in sel_classes if c in wl_classes]
unserved = [c for c in sel_classes if c not in wl_classes]
print(f'plan-selected classes: {len(sel_classes)}; served: {len(served)}; unserved: {len(unserved)}')
assert len(sel_classes) == 352 and len(served) == 62 and len(unserved) == 290
assert parented == not_addr, f'required s5 without any s4 parent: {len(not_addr - parented)}'

# ---- 3. per-class cost over ALL plan-selected classes ----
class_roots = defaultdict(set)
for gr in plan['groups']:
    class_roots[int(gr['s4_class_index'])].add(int(gr['first']))
wl_class_rows = defaultdict(int)
for (_, _, cls) in rows.values():
    wl_class_rows[cls] += 1
per_class = []
summed = 0
for ci in sel_classes:
    children = s4_cost[ci]
    req = [s for s in children if s in R]
    unaddr = [s for s in req if s not in s5_rows]
    summed += len(unaddr)
    if unaddr:
        per_class.append(dict(s4_class_index=ci, served=ci in wl_classes,
                              worklist_rows=wl_class_rows.get(ci, 0),
                              roots=';'.join(str(r) for r in sorted(class_roots[ci])),
                              total_children=len(children), required_children=len(req),
                              extension_rows=len(unaddr)))
per_class.sort(key=lambda d: (-d['extension_rows'], d['s4_class_index']))
with open(f'{OUT}/plan-ext-classes.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(per_class[0].keys()))
    w.writeheader()
    for d in per_class:
        w.writerow(d)
uniq_unaddr = set()
for ci in sel_classes:
    for s in s4_cost[ci]:
        if s in R and s not in s5_rows:
            uniq_unaddr.add(s)
assert uniq_unaddr == not_addr, 'selected-class attribution must cover not_addr exactly'
unserved_ext = [d for d in per_class if not d['served']]
served_ext = [d for d in per_class if d['served']]
u_unserved = set()
for d in unserved_ext:
    ci = d['s4_class_index']
    u_unserved |= {s for s in s4_cost[ci] if s in R and s not in s5_rows}
u_served = uniq_unaddr - u_unserved
print(f'extension attribution: {len(u_unserved)} keys from {len(unserved_ext)} unserved classes '
      f'+ {len(u_served)} keys from {len(served_ext)} SERVED classes (worklist rows do not '
      f'cover all plan-required children); overlap 0, total {min_ext}')
print(f'  ({len(unserved) - len(unserved_ext)} of the 290 unserved classes need 0 new rows: '
      f'their plan-required children are all addressed via other serving classes\' rows)')
print(f'  served classes needing extension rows:')
gap_rows = []
for d in served_ext:
    print(f"    class {d['s4_class_index']}: +{d['extension_rows']} rows "
          f"(required {d['required_children']}, worklist rows {d['worklist_rows']}, roots {d['roots']})")
    ci = d['s4_class_index']
    for s in sorted(s for s in s4_cost[ci] if s in R and s not in s5_rows):
        gap_rows.append(dict(s4_class_index=ci, s5_index=s, key=key_of(s), roots=d['roots'],
                             worklist_rows=d['worklist_rows'], required_children=d['required_children']))
gap_rows.sort(key=lambda r: (r['s4_class_index'], r['s5_index']))
with open(f'{OUT}/plan-ext-served-gaps.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(gap_rows[0].keys()))
    w.writeheader()
    for r in gap_rows:
        w.writerow(r)
print(f'  concrete gap rows written: {len(gap_rows)} (output/plan-ext-served-gaps.csv; '
      f's5_index + key identify the exact worklist rows to add)')
costs = sorted(d['extension_rows'] for d in per_class)
print(f'per-class extension costs: sum {sum(costs)}, unique {min_ext} '
      f'(duplication factor {sum(costs) / min_ext:.3f}x over {len(per_class)} classes)')
print(f'  per-class rows: min {costs[0]}, median {costs[len(costs)//2]}, max {costs[-1]}')
print('  top classes by extension rows:')
for d in per_class[:10]:
    print(f"    class {d['s4_class_index']}: +{d['extension_rows']} rows "
          f"(required {d['required_children']}/{d['total_children']} children, roots {d['roots']}, "
          f"{'served' if d['served'] else 'unserved'})")

# ---- measured set (same rules as plan_align.py; for WIN-broken counts) ----
gate = defaultdict(list)


def add_gate(row, res, nodes, cap, src):
    if row in rows:
        gate[row].append((int(res), int(nodes), str(cap), src))


cur_dir, fn = None, None
pat = re.compile(r'^==> (.+?) <==$')
for line in part_lines(f'{INP}/raw-done-snapshot.txt.part*'):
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
    parts = line.split()
    if len(parts) < 3:
        continue
    m1 = re.match(r'^r(\d+)\.done$', fn)
    if m1 and 'third' not in fn:
        add_gate(int(m1.group(1)), parts[0], parts[1], parts[2], cur_dir)

with open(f'{INP}/results-170th-kit.md') as f:
    for line in f:
        m = re.match(r'^-\s*r(\d+):\s*`(\d+),(\d+),(\d+),([12]),(\d+)`', line.strip())
        if m:
            add_gate(int(m.group(1)), m.group(5), m.group(6), m.group(4), '170th-kit-results.md')
with open(f'{INP}/results-180th-shv.md') as f:
    for line in f:
        m = re.match(r'^\|\s*r(\d+)\s*\|\s*(\d+),0,100000000,([12]),(\d+)\s*\|', line.strip())
        if m:
            add_gate(int(m.group(1)), m.group(3), m.group(4), '100000000', '180th-shv-results.md')

ledger_rows = {}
for row in dict_rows(f'{INP}/ledger-measured-rows.csv.part*'):
    n = int(row['probe_order'])
    if n in rows:
        ledger_rows[n] = int(row['verdict'])


def best(recs):
    res = [r for r in recs if r[0] != 0]
    if not res:
        res = recs
    return max(res, key=lambda r: int(r[2]))


bgate = {r: best(v) for r, v in gate.items() if v}
key_verdict = {}
conflicts = 0
for k, rlist in key_rows.items():
    if not any(n in bgate or n in ledger_rows for n in rlist):
        continue
    verdicts = set()
    for n in rlist:
        if n in bgate and bgate[n][0] != 0:
            verdicts.add((bgate[n][0], 'raw'))
        if n in ledger_rows and ledger_rows[n] != 0:
            verdicts.add((ledger_rows[n], 'ledger'))
    if not verdicts:
        key_verdict[k] = 0
        continue
    vs = {v for v, _ in verdicts}
    if len(vs) > 1:
        conflicts += 1
        key_verdict[k] = -1
        continue
    key_verdict[k] = vs.pop()
print(f'measured set rebuilt: keys with verdict info {len(key_verdict)}, conflicts {conflicts}')
assert conflicts == 0

# ---- 4. per-root extension cost ----
root_req = {}
for gr in plan['groups']:
    root_req.setdefault(int(gr['first']), set()).update(
        s for s in s4_cost[int(gr['s4_class_index'])] if s in R)
u = set()
for v in root_req.values():
    u |= v
assert u == R and len(root_req) == 19

root_classes = defaultdict(set)
for gr in plan['groups']:
    root_classes[int(gr['first'])].add(int(gr['s4_class_index']))

per_root = []
for r in sorted(root_req):
    req = root_req[r]
    ext = {s for s in req if s not in s5_rows}
    cls = root_classes[r]
    cls_served = [c for c in cls if c in wl_classes]
    cls_unserved = [c for c in cls if c not in wl_classes]
    # WIN-broken selections: a selected class is broken if any of its
    # required children is measured WIN (addressable subset only)
    broken = 0
    loss_complete = 0
    for c in cls:
        reqc = [s for s in s4_cost[c] if s in R]
        if not reqc:
            continue
        verdicts = [key_verdict.get(key_of(s), None) for s in reqc if s in s5_rows]
        if any(v == 1 for v in verdicts):
            broken += 1
        elif reqc and all(v == 2 for v in verdicts) and len(verdicts) == len(reqc):
            loss_complete += 1
    per_root.append(dict(root=r, requirement=len(req), addressable=len(req) - len(ext),
                         extension_rows=len(ext), classes=len(cls),
                         classes_served=len(cls_served), classes_unserved=len(cls_unserved),
                         selections_win_broken=broken, selections_loss_complete=loss_complete))
with open(f'{OUT}/plan-ext-per-root.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(per_root[0].keys()))
    w.writeheader()
    for d in per_root:
        w.writerow(d)
print('per-root extension cost (rows to make the root requirement fully addressable):')
for d in per_root:
    print(f"  root first={d['root']}: req {d['requirement']}, addressable {d['addressable']}, "
          f"+{d['extension_rows']} rows; classes {d['classes']} "
          f"(served {d['classes_served']} / unserved {d['classes_unserved']}); "
          f"WIN-broken {d['selections_win_broken']}, LOSS-complete {d['selections_loss_complete']}")

# ---- 5. cumulative cover curve (roots ordered by extension cost) ----
order = sorted(per_root, key=lambda d: (d['extension_rows'], d['root']))
cum = set()
print('cumulative cover curve (cheapest-first root order):')
for d in order:
    r = d['root']
    before = len(cum)
    cum |= {s for s in root_req[r] if s not in s5_rows}
    print(f'  +root first={r}: +{len(cum) - before} new rows, cumulative {len(cum)} '
          f'({100.0 * len(cum) / min_ext:.1f}% of the full extension)')
assert len(cum) == min_ext

print()
print('SUMMARY')
print(f'  s5_masks index->key injective: yes (0 duplicated keys)')
print(f'  minimum plan-serving extension: {min_ext} rows (one per unaddressed required key)')
print(f'  attribution: {len(u_unserved)} keys / {len(unserved_ext)} unserved classes '
      f'+ {len(u_served)} keys / {len(served_ext)} served classes (incl. 7791: 57 required, '
      f'56 rows -> +1 row before its selection can close)')
print(f'  per-class summed cost: {sum(costs)} rows over {len(per_class)} classes '
      f'(duplication {sum(costs) / min_ext:.3f}x)')
print(f'  recorded re-selection reference: {RESELECTION_REF} rows (and a different requirement);'
        f' the extension is smaller and keeps the frozen plan')
print('  verdicts NOT consumed; 11x11 empty board and all 19 roots: UNKNOWN')

#!/usr/bin/env python3
"""n11 plan-alignment measurement (2026-12-13 0830Z census edition).

NEW measurement (not part of any earlier census edition): joins the
FROZEN update8 joint plan's required-S5 union with the pinned probe
worklist, the frozen dependency graph, and the fresh 0830Z census
measured set, to answer, with machine-checkable numbers:

  1. INDEX SPACE (settled first): the worklist s5_index column and the
     plan's required_new_s5 are both indices into the dependency
     graph's s5_masks table (962,525 entries). Verified: all 63,758
     worklist rows' s5_index -> s5_masks -> "lo:hi" equals the row's
     own lo:hi key; all 31,859 plan indices are < 962,525 and every
     one has at least one s4_cost parent.
  2. ADDRESSABILITY: how many of the 31,859 plan-required S5s does the
     current probe worklist address at all (as a row), and how many
     are structurally outside it (children of plan-selected classes
     the worklist does not serve)?
  3. PROGRESS on the addressable subset: measured (raw/ledger) split
     by best resolved verdict (LOSS / WIN / INDET-only).
  4. PER-ROOT requirement attribution (exact: the union of the 19
     per-root requirements equals R), with addressable/measured splits.
  5. PLAN-ALIGNED QUEUE: serving classes ranked by plan-required
     unmeasured rows (vs the census closeout queue, which ranks by raw
     remaining keys with no plan-relevance column).

Coverage notion (matches the census): a key is measured if ANY
worklist row addressing it has a raw record or ledger coverage
(cross-class duplicate keys count - same S5 state). Verdicts are NOT
consumed for adjudication; raw rows stay adoption-pending scratch and
ledger rows are canonical-chain-derived. A WIN on a plan-required key
does not advance the plan (the plan needs LOSS on every required child
of a selected S4 class; a WIN breaks that selection) - WINs are
counted separately as selection-breaking.

No unknown verdict is asserted anywhere. The standard 11x11 empty
board and all 19 central-reply roots remain UNKNOWN.

Pins:
  probe-worklist.csv              202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  repaired-joint-plan-update8.json (kit input copy; provenance in README)
                                 b658290aa941c105035aa3b9b13741cd95b5032b9b7fb7d61b2aed0d0cea6719
  dependency-graph.json.gz (EXTERNAL, not republished; staged local copy
  of the repo file, provenance in README)
                                 54f9c3643eeba139ea5e8d3babb1db9744d19f00f3cf024bbf192ec0d408c00b
  ledger-measured-rows.csv parts, results-170th-kit.md,
  results-180th-shv.md, raw-done-snapshot.txt parts: same pins as the
  0830Z census gather/parser run (see output/ledger-run.log).
"""
import csv
import glob
import gzip
import hashlib
import json
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INP = os.path.join(HERE, 'input')
OUT = os.path.join(HERE, 'output')
GRAPH = '/home/user/knowledge/kyouen-research/_19root-refresh-kit/b28-prep/repo-tree/research/experiments/n11-joint-s5-proof-planning-20261012/output/dependency-graph.json.gz'

WL_SHA = '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa'
PLAN_SHA = 'b658290aa941c105035aa3b9b13741cd95b5032b9b7fb7d61b2aed0d0cea6719'
GRAPH_SHA = '54f9c3643eeba139ea5e8d3babb1db9744d19f00f3cf024bbf192ec0d408c00b'
ACTIVE_WINDOW = 2165   # census closeout-queue active window (probe_order)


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
rows = {}            # probe_order -> (s5_index, key str, serving_class)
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

# ---- pinned plan ----
h = sha256(f'{INP}/repaired-joint-plan-update8.json')
assert h == PLAN_SHA, h
plan = json.load(open(f'{INP}/repaired-joint-plan-update8.json'))
R = set(plan['required_new_s5'])
assert len(R) == len(plan['required_new_s5']) == plan['union_size'] == 31859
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
assert len(s5_masks) == g['counts']['s5_cost_universe'] == 962525
assert len(s4_cost) == g['counts']['s4_classes_total'] == 34949
print(f'dependency graph: s5_masks {len(s5_masks)}, s4_cost {len(s4_cost)} (sha256 {h[:16]}...)')

# index-space consistency: worklist s5_index -> s5_masks -> key == row key
bad = 0
for n, (s5, key, cls) in rows.items():
    m = s5_masks[s5]
    if f'{m[0]}:{m[1]}' != key:
        bad += 1
print(f'index-space check: worklist s5_index -> s5_masks -> key mismatches: {bad}')
assert bad == 0

# ---- measured set (mirrors dupkey_ledger_v4.py rules) ----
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
measured_rows = set(bgate) | set(n for n in ledger_rows if n in rows)

# ---- key-level measured status / verdicts ----
key_measured = set()
key_verdict = {}          # key -> (verdict, provenance); 1 WIN / 2 LOSS / 0 INDET-only
conflicts = []
for k, rlist in key_rows.items():
    has_raw = any(n in bgate for n in rlist)
    has_led = any(n in ledger_rows for n in rlist)
    if not (has_raw or has_led):
        continue
    key_measured.add(k)
    verdicts = set()
    for n in rlist:
        if n in bgate and bgate[n][0] != 0:
            verdicts.add((bgate[n][0], 'raw'))
        if n in ledger_rows and ledger_rows[n] != 0:
            verdicts.add((ledger_rows[n], 'ledger'))
    if not verdicts:
        key_verdict[k] = (0, 'raw' if has_raw else 'ledger')
        continue
    vs = {v for v, _ in verdicts}
    if len(vs) > 1:
        conflicts.append((k, sorted(verdicts)))
        key_verdict[k] = (-1, 'conflict')
        continue
    v = vs.pop()
    prov = 'ledger' if any(p == 'ledger' for _, p in verdicts) else 'raw'
    key_verdict[k] = (v, prov)
print(f'measured rows: {len(measured_rows)} (raw gate {len(bgate)}, ledger-only {len(set(ledger_rows) - set(bgate))})')
print(f'measured keys: {len(key_measured)} of {len(key_rows)}   key verdict conflicts: {len(conflicts)}')
for c in conflicts[:10]:
    print('  CONFLICT', c)
assert len(measured_rows) == 3296, f'measured rows {len(measured_rows)} != census 3296'
assert len(key_measured) == 3078, f'measured keys {len(key_measured)} != census 3078'
assert len(conflicts) == 0

# ---- plan addressability ----
addr = [k for k in R if k in s5_rows]        # plan-required s5 with a worklist row
not_addr = [k for k in R if k not in s5_rows]
print(f'plan-required s5 addressed by worklist rows: {len(addr)} of {len(R)} ({100.0 * len(addr) / len(R):.1f}%)')
print(f'plan-required s5 NOT addressed: {len(not_addr)} ({100.0 * len(not_addr) / len(R):.1f}%)')

# structural attribution via the graph
child_of = defaultdict(list)
for ci, cost in enumerate(s4_cost):
    for s5 in cost:
        child_of[s5].append(ci)
sel_classes = sorted(set(int(gr['s4_class_index']) for gr in plan['groups']))
wl_classes = set(cls for (_, _, cls) in rows.values())
overlap = [c for c in sel_classes if c in wl_classes]
uncovered = [c for c in sel_classes if c not in wl_classes]
orphan = [k for k in not_addr if k not in child_of]
print(f'plan-selected classes: {len(sel_classes)}; of them worklist serving classes: {len(overlap)}; NOT served: {len(uncovered)}')
assert len(orphan) == 0

# ---- progress on the addressable subset ----
def key_of(s5):
    m = s5_masks[s5]
    return f'{m[0]}:{m[1]}'


addr_keys = set(key_of(k) for k in addr)
meas_plan = {k: key_verdict.get(k, (0, 'none')) for k in addr_keys if k in key_measured}
n_loss = sum(1 for v, _ in meas_plan.values() if v == 2)
n_win = sum(1 for v, _ in meas_plan.values() if v == 1)
n_indet = sum(1 for v, _ in meas_plan.values() if v == 0)
n_rem = len(addr_keys) - len(meas_plan)
print(f'addressable plan-required keys (key space): {len(addr_keys)}')
print(f'  measured LOSS : {n_loss}')
print(f'  measured WIN  : {n_win} (selection-breaking)')
print(f'  measured INDET: {n_indet} (unresolved at cap)')
print(f'  unmeasured    : {n_rem}')

# ---- per-root attribution (exact: union of per-root == R) ----
root_req = {}
for gr in plan['groups']:
    root_req.setdefault(int(gr['first']), set()).update(
        s for s in s4_cost[int(gr['s4_class_index'])] if s in R)
u = set()
for v in root_req.values():
    u |= v
assert u == R and len(root_req) == 19
per_root = []
for r in sorted(root_req):
    req = root_req[r]
    rk = set(key_of(s) for s in req)
    addr_r = sum(1 for s in req if s in s5_rows)
    m_loss = sum(1 for k in rk if k in key_verdict and key_verdict[k][0] == 2)
    m_win = sum(1 for k in rk if k in key_verdict and key_verdict[k][0] == 1)
    m_ind = sum(1 for k in rk if k in key_verdict and key_verdict[k][0] == 0)
    m_any = sum(1 for k in rk if k in key_measured)
    per_root.append(dict(root=r, requirement=len(req), keys=len(rk),
                         addressable=addr_r, measured=m_any, loss=m_loss,
                         win=m_win, indet=m_ind, unmeasured=len(rk) - m_any))
with open(f'{OUT}/plan-align-per-root.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(per_root[0].keys()))
    w.writeheader()
    for pr in per_root:
        w.writerow(pr)
print('per-root requirement union check: == R (exact)')
for pr in per_root:
    print(f"  root first={pr['root']}: req {pr['requirement']} (keys {pr['keys']}), "
          f"addressable {pr['addressable']}, measured {pr['measured']} "
          f"(L{pr['loss']}/W{pr['win']}/I{pr['indet']}), unmeasured {pr['unmeasured']}")

# ---- per-class table ----
cls_stats = defaultdict(lambda: dict(rows=0, plan_rows=0, plan_loss=0, plan_win=0,
                                     plan_indet=0, plan_rem=0, plan_measured_any=0,
                                     first_po=None, last_po=None, selected=0))
sel_set = set(sel_classes)
for n, (s5, key, cls) in rows.items():
    st = cls_stats[cls]
    st['rows'] += 1
    st['first_po'] = n if st['first_po'] is None else min(st['first_po'], n)
    st['last_po'] = n if st['last_po'] is None else max(st['last_po'], n)
    st['selected'] = 1 if cls in sel_set else 0
    if s5 in R:
        st['plan_rows'] += 1
        if key in key_measured:
            st['plan_measured_any'] += 1
            v = key_verdict.get(key, (0, None))[0]
            if v == 2:
                st['plan_loss'] += 1
            elif v == 1:
                st['plan_win'] += 1
            else:
                st['plan_indet'] += 1
        else:
            st['plan_rem'] += 1

with open(f'{OUT}/plan-align-classes.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['serving_class', 'rows', 'plan_rows', 'plan_measured_any',
                'plan_loss', 'plan_win', 'plan_indet', 'plan_unmeasured',
                'plan_fraction', 'plan_secured', 'plan_selected',
                'first_probe_order', 'last_probe_order'])
    for cls in sorted(cls_stats, key=int):
        st = cls_stats[cls]
        pf = f"{st['plan_rows'] / st['rows']:.4f}" if st['rows'] else '0'
        secured = (st['plan_rows'] > 0 and st['plan_rem'] == 0 and st['plan_win'] == 0
                   and st['plan_indet'] == 0 and st['plan_loss'] == st['plan_rows'])
        w.writerow([cls, st['rows'], st['plan_rows'], st['plan_measured_any'],
                    st['plan_loss'], st['plan_win'], st['plan_indet'], st['plan_rem'],
                    pf, secured, st['selected'], st['first_po'], st['last_po']])

# plan-aligned queue: classes with plan-unmeasured rows, ranked by them
queue = [(st['plan_rem'], cls, st) for cls, st in cls_stats.items() if st['plan_rem'] > 0]
queue.sort(key=lambda t: (-t[0], int(t[1])))
with open(f'{OUT}/plan-align-queue.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['rank', 'serving_class', 'rows', 'plan_rows', 'plan_unmeasured',
                'plan_win_measured', 'plan_fraction', 'plan_selected',
                'first_probe_order', 'last_probe_order',
                'rows_in_active_window'])
    for i, (rem, cls, st) in enumerate(queue, 1):
        inwin = 0
        w2 = csv.writer(open(os.devnull, 'w'))
        # count rows within the active window from probe order bounds
        lo, hi = st['first_po'], st['last_po']
        inwin = max(0, min(hi, ACTIVE_WINDOW) - lo + 1)
        w.writerow([i, cls, st['rows'], st['plan_rows'], rem, st['plan_win'],
                    f"{st['plan_rows'] / st['rows']:.4f}", st['selected'],
                    lo, hi, inwin])

n_plan_classes = sum(1 for st in cls_stats.values() if st['plan_rows'] > 0)
n_secured = sum(1 for st in cls_stats.values()
                if st['plan_rows'] > 0 and st['plan_rem'] == 0 and st['plan_win'] == 0
                and st['plan_indet'] == 0 and st['plan_loss'] == st['plan_rows'])
n_win_classes = sum(1 for st in cls_stats.values() if st['plan_win'] > 0)
print(f'classes with plan-required rows: {n_plan_classes} of {len(cls_stats)}')
print(f'plan-secured classes (all plan keys LOSS-measured, 0 WIN): {n_secured}')
print(f'classes with >=1 plan-required WIN-measured key: {n_win_classes}')
print(f'plan-aligned queue length (classes with plan-unmeasured rows): {len(queue)}')

# ---- census queue alignment view ----
cq = list(csv.DictReader(open(f'{OUT}/closeout-queue.csv')))
lines = ['census closeout queue (rank by remaining_keys) vs plan-required rows:',
         'rank,class,rows,remaining_keys,plan_rows,plan_unmeasured,plan_fraction,plan_selected']
for q in cq[:20]:
    cls = int(q['class'])
    st = cls_stats[cls]
    lines.append(f"{q['rank']},{cls},{st['rows']},{q['remaining_keys']},{st['plan_rows']},"
                 f"{st['plan_rem']},{st['plan_rows'] / st['rows']:.4f},{st['selected']}")
align_view = '\n'.join(lines)
print(align_view)

# top requiring classes for the unaddressable subset
req_cls = defaultdict(int)
for k in not_addr:
    for c in child_of[k]:
        req_cls[c] += 1
top_req = sorted(req_cls.items(), key=lambda t: (-t[1], t[0]))[:15]
top_req_s = '; '.join(f'{c}:{n}' for c, n in top_req)

with open(f'{OUT}/plan-align-summary.txt', 'w') as f:
    f.write(f'''n11 plan-alignment measurement (2026-12-13 0830Z census edition)
================================================================

Frozen update8 joint plan (repaired-joint-plan-update8.json, schema
{plan['schema']}): union_size {plan['union_size']}, roots {plan['roots']},
third-move groups {len(plan['groups'])}, distinct selected S4 classes
{len(sel_classes)}, required_new_s5 {len(R)}.

INDEX SPACE (settled): worklist s5_index and plan required_new_s5 are
both indices into the dependency graph s5_masks table (962,525).
All 63,758 worklist rows verified consistent (s5_index -> s5_masks ->
"lo:hi" == row key); all plan indices have s4_cost parents (0 orphans).

ADDRESSABILITY (the headline finding):
  plan-required S5s with a worklist row : {len(addr)} ({100.0 * len(addr) / len(R):.1f}%)
  plan-required S5s with NO worklist row : {len(not_addr)} ({100.0 * len(not_addr) / len(R):.1f}%)
  plan-selected classes served by the worklist : {len(overlap)} of {len(sel_classes)}
  plan-selected classes NOT served : {len(uncovered)}
The probe worklist (789 serving classes, closure-candidate scoped) does
not serve {len(uncovered)} of the {len(sel_classes)} plan-selected S4 classes; their
required children are unreachable by the current census lane program.
Top requiring classes for the unaddressed subset (class: plan-required
children with no worklist row): {top_req_s}

PROGRESS on the addressable subset ({len(addr_keys)} keys in the worklist key space):
  measured LOSS : {n_loss}
  measured WIN  : {n_win} (selection-breaking for the plan's chosen selections)
  measured INDET: {n_indet} (no resolved verdict at any cap yet)
  unmeasured    : {n_rem}
Measured set = fresh 0830Z census (raw gate rows + published 100M kit
results + ledger coverage; cross-class duplicate keys count; verdicts
NOT consumed; raw rows adoption-pending). Measured rows {len(measured_rows)},
measured keys {len(key_measured)} of {len(key_rows)}, key-verdict conflicts {len(conflicts)}.

PER-ROOT (exact attribution: union of per-root requirements == R):
root_first,requirement,keys,addressable,measured,loss,win,indet,unmeasured
''' + '\n'.join(
        f"{pr['root']},{pr['requirement']},{pr['keys']},{pr['addressable']},"
        f"{pr['measured']},{pr['loss']},{pr['win']},{pr['indet']},{pr['unmeasured']}"
        for pr in per_root) + f'''

CLASSES: {len(cls_stats)} total, {n_plan_classes} with plan-required rows,
{n_secured} plan-secured (every plan-required key measured LOSS, zero WIN),
{n_win_classes} with at least one plan-required WIN-measured key.
Plan-aligned queue (classes with plan-unmeasured rows): {len(queue)}
(see plan-align-queue.csv; ranked by plan_unmeasured desc).

{align_view}

CAVEATS:
- "measured" here is battery/ledger coverage, NOT canonical chain
  adoption: raw lane rows are adoption-pending scratch, so these
  numbers are an optimistic upper bound of plan progress until the
  chain owner adopts. The 2026-11-29 k16 reaudit refresh (canonical)
  stood at remaining_now 31321 of 31859 (resolved 310); the
  canonical-vs-raw gap is the adoption backlog, not a contradiction.
- A WIN on a plan-required key breaks the S4 selection that required
  it; the plan can be re-selected around it (free thirds / changed
  choices machinery), so WINs are not plan-fatal, but they do not
  advance the frozen plan as-is.
- Per-root requirement attribution is exact at the s5-index level
  (union == R); per-root measured/unmeasured counts use the key space,
  so a key shared by several roots' requirements counts once per root
  (inherent to the shared-children structure).
- The 0830Z census closeout queue and this plan-aligned queue rank
  DIFFERENT objectives: the census queue banks secured/free classes
  (re-selection currency; the 2026-11-29 joint greedy re-selection
  needed 43163 > 31859, so re-selection is not currently cheaper),
  while the plan-aligned queue measures the frozen plan's own
  requirement. Both are valid; they are not the same number.

The standard 11x11 empty board and all 19 central-reply roots remain
UNKNOWN. No verdict is consumed by this measurement.
''')
print('wrote output/plan-align-summary.txt, plan-align-classes.csv, '
      'plan-align-queue.csv, plan-align-per-root.csv')

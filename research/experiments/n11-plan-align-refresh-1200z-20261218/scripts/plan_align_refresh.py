#!/usr/bin/env python3
"""n11 plan-alignment refresh (2026-12-18, 1145Z long-lane edition).

Refresh of the 2026-12-13 0830Z plan-alignment measurement
(research/experiments/n11-coverage-census-planalign-0830z-20261213/,
K2260) against the authoritative public verdict ledger after the
1015z 5th refresh (3,224 rows, INDET 0, ledger sha256 47ae3ad9...).

Measured bases (all verdicts NOT consumed; every row stays
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only):

  BASE-0830Z   raw-done-snapshot (6 parts) + results-170th-kit.md +
               results-180th-shv.md + 0830Z census ledger parts 1-2.
               == the 12-13 census measured set (reproduction check:
               must give 3,296 rows / 3,078 keys / 0 conflicts and the
               published progress numbers L516/W288/I2 and the
               747/32/74 serving-class cut).
  BASE-1015Z-L the 1015z public ledger alone (authoritative ledger
               basis; 3,224 rows / 3,015 keys).
  BASE-1015Z-C raw-done-snapshot + results-170th + results-180th +
               the 1015z public ledger (the census basis refreshed
               with the newest ledger; the most complete measured set
               reachable from public main + the pinned 12-13 raw
               snapshot).

NEW measurements (beyond the 0830Z edition):

  1. per-group SELECTION STATUS of the frozen update8 joint plan
     (2,261 third-move groups). For each group's selected S4 class,
     the plan-required children (s4_cost[class] intersect R) are
     classified as
       free        the selection had no unknown children at plan
                   freeze (empty plan-required set; == the plan's
                   free_thirds = 122),
       closed      every plan-required child measured LOSS (the
                   selection closes if the chain owner adopts:
                   children outside R were already known LOSS at
                   plan freeze),
       win_broken  at least one plan-required child measured WIN,
       pending     otherwise (unmeasured or INDET-only children).
     aggregated per root (19) and per selected class (352).
  2. the census-closable refinement: pending selections whose
     unmeasured plan-required children are ALL worklist-addressable
     (the current census lane program could in principle close them)
     vs selections that structurally need the plan-serving worklist
     extension (K2261).
  3. class-level breakage: for the 62 served plan-selected classes,
     whether the class is win_hit ANYWHERE in the ledger (any row of
     the class measured WIN kills the S4 LOSS regardless of the
     plan-required subset).
  4. the class-health cross: all_loss_full classes (re-selection
     currency) vs plan-selected classes.
  5. the raw-vs-ledger residue: records present in the pinned 12-13
     raw snapshot but absent from the 1015z public ledger, split by
     verdict, overall and on the plan-required subset.

Cross-checks (must all pass):
  X-A  1015z ledger per-class rows_measured/win/loss/indef ==
       class-health-refresh.csv (789 classes).
  X-B  1015z ledger per-root rows_measured == per-root-refresh.csv
       (19 roots).
  X-C  BASE-0830Z reproduces the published 12-13 numbers exactly
       (rows/keys/conflicts, progress L516/W288/I2/unmeasured 4296,
       serving-class cut 747/32/74).
  X-D  key-level WIN/LOSS conflicts = 0 in every base.

No unknown verdict is asserted anywhere. The standard 11x11 empty
board and all 19 central-reply roots remain UNKNOWN.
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
os.makedirs(OUT, exist_ok=True)

WL_SHA = '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa'
PLAN_SHA = 'b658290aa941c105035aa3b9b13741cd95b5032b9b7fb7d61b2aed0d0cea6719'
GRAPH_SHA = '54f9c3643eeba139ea5e8d3babb1db9744d19f00f3cf024bbf192ec0d408c00b'
LEDGER1015_SHA = '47ae3ad9039f1105ef46ce4bca6f8393ea16f9d197bda5da5916c735a5b0f7ee'
CLASSHEALTH_SHA = 'b006b19672f3533fd4604a2ec88a890c5499e3cb88418b4a9c8ebf121e81345a'
PERROOT_SHA = '3293c539178b808eb36f86da54f8975fec6069dab34d1da179fc7ca941ea1c6e'
RAW_SNAPSHOT_SHAS = [
    '08547d4d7b414653be9c5ef33dc6c69a92c9dd7153a6bd40dafc023da2fec4c7',
    'e6cdfedd54ef839d96ae9051c15b60aadbbe0c88acf4c5503c51212a8e89cc65',
    '17fb6869aaf55a2131b965cd3082e9fa3671d2ec926cf5a633ac11c723afb3d8',
    '35ed211280dffbbb8999ec2ab61654fcc48413b2d5515f5f814323b022bcdaf7',
    '79b7bdf2447da6cbea48c1b4f0738df4fa7f78c4f9acf0811e2fb20311e641f5',
    '2ea80d0a4f26252515139d03ef1c1d95e28a1b914c01763e2df275d76e483950',
]
LEDGER0830_SHAS = [
    'd0d611de2b1730e43bfa42ba48d115921d0af3bd18172faace6e33f1cc4bc596',
    '26ea737bdef5ab671c5d39c5ef56dcc9e25c724ce8e25a2f0596ce3ca7521add',
]
R170_SHA = '868320c39a2f0f008be454b404449cb7c9dd079c8755a65baaafad5e6263e9ed'
R180_SHA = '1776dd8781b671af029e666f780ec5514097ee2a5a5c29a231a0ce94645ddbf1'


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


log_lines = []


def log(s=''):
    print(s)
    log_lines.append(s)


# ===================== pinned inputs =====================
log('== pinned inputs ==')
for name, sha in [('probe-worklist.csv', WL_SHA),
                  ('repaired-joint-plan-update8.json', PLAN_SHA),
                  ('dependency-graph.json.gz', GRAPH_SHA),
                  ('ledger-measured-rows.csv', LEDGER1015_SHA),
                  ('class-health-refresh.csv', CLASSHEALTH_SHA),
                  ('per-root-refresh.csv', PERROOT_SHA),
                  ('results-170th-kit.md', R170_SHA),
                  ('results-180th-shv.md', R180_SHA)]:
    h = sha256(f'{INP}/{name}')
    assert h == sha, (name, h)
    log(f'  OK {name} {h[:16]}...')
for i, sha in enumerate(RAW_SNAPSHOT_SHAS, 1):
    h = sha256(f'{INP}/raw-done-snapshot.txt.part{i}of6')
    assert h == sha, (i, h)
log('  OK raw-done-snapshot.txt.part1..6of6 (6 pins)')
for i, sha in enumerate(LEDGER0830_SHAS, 1):
    h = sha256(f'{INP}/ledger-measured-rows.csv.part{i}of2')
    assert h == sha, (i, h)
log('  OK ledger-measured-rows.csv.part1..2of2 (0830Z census edition, 2 pins)')

# ---- worklist ----
rows = {}            # probe_order -> (s5_index, key str, serving_class)
key_rows = defaultdict(list)
s5_rows = defaultdict(list)
wl_root = {}
with open(f'{INP}/probe-worklist.csv') as f:
    rd = csv.reader(f)
    next(rd)
    for row in rd:
        n = int(row[0])
        key = row[2] + ':' + row[3]
        rows[n] = (int(row[1]), key, int(row[5]))
        key_rows[key].append(n)
        s5_rows[int(row[1])].append(n)
        wl_root[n] = int(row[7])  # closure_first
log(f'worklist rows: {len(rows)}')

# ---- plan ----
plan = json.load(open(f'{INP}/repaired-joint-plan-update8.json'))
R = set(plan['required_new_s5'])
assert len(R) == len(plan['required_new_s5']) == plan['union_size'] == 31859
assert plan['schema'] == 'n11-night-repaired-joint-plan-update8-v1'
assert plan['roots'] == 19 and len(plan['groups']) == 2261
assert plan['free_thirds'] == 122
log(f'plan required_new_s5: {len(R)} (union {plan["union_size"]}, groups {len(plan["groups"])}, free_thirds 122)')

# ---- dependency graph ----
g = json.load(gzip.open(f'{INP}/dependency-graph.json.gz'))
s5_masks = g['s5_masks']
s4_cost = g['s4_cost']
assert g['schema'] == 'n11-joint-s5-dependency-graph-v1'
assert len(s5_masks) == g['counts']['s5_cost_universe'] == 962525
assert len(s4_cost) == g['counts']['s4_classes_total'] == 34949
log(f'dependency graph: s5_masks {len(s5_masks)}, s4_cost {len(s4_cost)}')

# index-space consistency (K2260)
bad = 0
for n, (s5, key, cls) in rows.items():
    m = s5_masks[s5]
    if f'{m[0]}:{m[1]}' != key:
        bad += 1
assert bad == 0
child_of = defaultdict(list)
for ci, cost in enumerate(s4_cost):
    for s5 in cost:
        child_of[s5].append(ci)
orphan = [k for k in R if k not in child_of]
assert len(orphan) == 0
log('index-space checks: worklist key mismatches 0; plan orphans 0')


def key_of(s5):
    m = s5_masks[s5]
    return f'{m[0]}:{m[1]}'


# ===================== measured bases =====================
def load_raw_gate():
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
    return gate


def best(recs):
    res = [r for r in recs if r[0] != 0]
    if not res:
        res = recs
    return max(res, key=lambda r: int(r[2]))


def load_ledger_1015():
    out = {}
    for row in dict_rows(f'{INP}/ledger-measured-rows.csv'):
        n = int(row['probe_order'])
        if n in rows:
            out[n] = int(row['verdict'])
    return out


def load_ledger_0830():
    out = {}
    for row in dict_rows(f'{INP}/ledger-measured-rows.csv.part*of2'):
        n = int(row['probe_order'])
        if n in rows:
            out[n] = int(row['verdict'])
    return out


RAW_GATE = load_raw_gate()
raw_best = {r: best(v) for r, v in RAW_GATE.items() if v}
LED1015 = load_ledger_1015()
LED0830 = load_ledger_0830()
log(f'raw gate rows (worklist-scoped): {len(raw_best)}')
log(f'ledger-1015z rows (worklist-scoped): {len(LED1015)}')
log(f'ledger-0830z rows (worklist-scoped): {len(LED0830)}')


def build_base(name, gate_best, ledger):
    """key-level measured status/verdicts from a row-level basis."""
    measured_rows = set(gate_best) | set(ledger)
    key_measured = set()
    key_verdict = {}
    conflicts = []
    for k, rlist in key_rows.items():
        has_raw = any(n in gate_best for n in rlist)
        has_led = any(n in ledger for n in rlist)
        if not (has_raw or has_led):
            continue
        key_measured.add(k)
        verdicts = set()
        for n in rlist:
            if n in gate_best and gate_best[n][0] != 0:
                verdicts.add(gate_best[n][0])
            if n in ledger and ledger[n] != 0:
                verdicts.add(ledger[n])
        if not verdicts:
            key_verdict[k] = 0
            continue
        if len(verdicts) > 1:
            conflicts.append(k)
            key_verdict[k] = -1
            continue
        key_verdict[k] = verdicts.pop()
    return dict(name=name, rows=measured_rows, keys=key_measured,
                verdict=key_verdict, conflicts=conflicts)


BASES = {
    'BASE-0830Z': build_base('BASE-0830Z', raw_best, LED0830),
    'BASE-1015Z-L': build_base('BASE-1015Z-L', {}, LED1015),
    'BASE-1015Z-C': build_base('BASE-1015Z-C', raw_best, LED1015),
}

# X-C1 / X-D
b0 = BASES['BASE-0830Z']
assert len(b0['rows']) == 3296, len(b0['rows'])
assert len(b0['keys']) == 3078, len(b0['keys'])
assert len(b0['conflicts']) == 0
log('X-C1 PASS: BASE-0830Z rows 3296 / keys 3078 / conflicts 0 (12-13 census reproduction)')
for bn, B in BASES.items():
    assert len(B['conflicts']) == 0, (bn, len(B['conflicts']))
log('X-D PASS: key-level WIN/LOSS conflicts 0 in all three bases')

# X-A class-health cross-check from the 1015z ledger alone
ch = {}
for row in dict_rows(f'{INP}/class-health-refresh.csv'):
    ch[int(row['class_id'])] = row
led_rows_by_class = defaultdict(list)
for n, v in LED1015.items():
    led_rows_by_class[rows[n][2]].append(v)
assert len(ch) == 789
bad = 0
for cid, row in ch.items():
    vs = led_rows_by_class.get(cid, [])
    win = sum(1 for v in vs if v == 1)
    loss = sum(1 for v in vs if v == 2)
    indef = sum(1 for v in vs if v == 0)
    if (int(row['rows_measured_now']) != len(vs) or int(row['win']) != win
            or int(row['loss']) != loss or int(row['indef']) != indef):
        bad += 1
assert bad == 0, bad
log('X-A PASS: 1015z ledger per-class measured/win/loss/indef == class-health-refresh.csv (789 classes)')

# X-B per-root cross-check
pr = {}
for row in dict_rows(f'{INP}/per-root-refresh.csv'):
    pr[int(row['root'])] = row
bad = 0
for r, row in pr.items():
    got = sum(1 for n in LED1015 if wl_root[n] == r)
    if got != int(row['rows_measured']):
        bad += 1
assert bad == 0 and len(pr) == 19, bad
log('X-B PASS: 1015z ledger per-root rows_measured == per-root-refresh.csv (19 roots)')

# ===================== plan progress per base =====================
addr = [k for k in R if k in s5_rows]
not_addr = [k for k in R if k not in s5_rows]
assert len(addr) == 5102 and len(not_addr) == 26757
log(f'addressability (structural, unchanged): {len(addr)} addressed / {len(not_addr)} not addressed')
addr_keys = set(key_of(k) for k in addr)

sel_classes = sorted(set(int(gr['s4_class_index']) for gr in plan['groups']))
wl_classes = set(v[2] for v in rows.values())
overlap = [c for c in sel_classes if c in wl_classes]
uncovered = [c for c in sel_classes if c not in wl_classes]
assert len(sel_classes) == 352 and len(overlap) == 62 and len(uncovered) == 290
log(f'plan-selected classes: {len(sel_classes)}; served by worklist: {len(overlap)}; not served: {len(uncovered)}')

# per-group required children (exact; union == R); free groups == free_thirds
group_req = []
n_free_groups = 0
for gr in plan['groups']:
    req = [s for s in s4_cost[int(gr['s4_class_index'])] if s in R]
    if not req:
        n_free_groups += 1
    group_req.append((gr, req))
u = set()
for _, req in group_req:
    u.update(req)
assert u == R
assert n_free_groups == plan['free_thirds'] == 122
log(f'free selections (empty plan-required set): {n_free_groups} (== plan free_thirds)')

root_req = {}
for gr, req in group_req:
    root_req.setdefault(int(gr['first']), set()).update(req)
assert set().union(*root_req.values()) == R and len(root_req) == 19

progress_rows = []
for bname in ['BASE-0830Z', 'BASE-1015Z-L', 'BASE-1015Z-C']:
    B = BASES[bname]
    kv = B['verdict']
    meas_plan = {k: kv.get(k, None) for k in addr_keys if k in B['keys']}
    n_loss = sum(1 for v in meas_plan.values() if v == 2)
    n_win = sum(1 for v in meas_plan.values() if v == 1)
    n_indet = sum(1 for v in meas_plan.values() if v == 0)
    n_rem = len(addr_keys) - len(meas_plan)
    log(f'{bname}: addressable plan-required keys measured L{n_loss}/W{n_win}/I{n_indet}, unmeasured {n_rem}')
    progress_rows.append((bname, len(B['rows']), len(B['keys']), len(B['conflicts']),
                          n_loss, n_win, n_indet, n_rem))

# X-C2
assert progress_rows[0][4:8] == (516, 288, 2, 4296), progress_rows[0]
log('X-C2 PASS: BASE-0830Z plan progress L516/W288/I2/unmeasured4296 (published 12-13 numbers reproduced)')

with open(f'{OUT}/plan-progress-bases.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['base', 'measured_rows', 'measured_keys', 'key_conflicts',
                'plan_addr_measured_loss', 'plan_addr_measured_win',
                'plan_addr_measured_indet', 'plan_addr_unmeasured'])
    for r in progress_rows:
        w.writerow(r)

# ===================== raw-vs-ledger residue (NEW 5) =====================
res_rows = [n for n in raw_best if n not in LED1015]
res_rows_loss = sum(1 for n in res_rows if raw_best[n][0] == 2)
res_rows_win = sum(1 for n in res_rows if raw_best[n][0] == 1)
res_rows_indet = sum(1 for n in res_rows if raw_best[n][0] == 0)
res_keys = set()
for n in res_rows:
    res_keys.add(rows[n][1])
# dedupe: keys that ARE in the ledger via another row
res_keys_not_in_ledger = set()
for k in res_keys:
    if not any(n in LED1015 for n in key_rows[k]):
        res_keys_not_in_ledger.add(k)
kvC = BASES['BASE-1015Z-C']['verdict']
kvL = BASES['BASE-1015Z-L']['verdict']
res_plan_keys = [k for k in res_keys_not_in_ledger if k in addr_keys]
res_plan_loss = sum(1 for k in res_plan_keys if kvC.get(k) == 2 and kvL.get(k) is None)
res_plan_win = sum(1 for k in res_plan_keys if kvC.get(k) == 1 and kvL.get(k) is None)
log(f'raw-vs-ledger residue: {len(res_rows)} raw rows absent from the 1015z ledger '
    f'(L{res_rows_loss}/W{res_rows_win}/I{res_rows_indet}); {len(res_keys_not_in_ledger)} keys '
    f'measured only in raw; on plan-required keys: {len(res_plan_keys)} '
    f'(L{res_plan_loss}/W{res_plan_win} beyond the ledger basis)')
with open(f'{OUT}/raw-vs-ledger-residue.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['metric', 'value'])
    for k, v in [('raw_rows_absent_from_ledger', len(res_rows)),
                 ('raw_only_rows_loss', res_rows_loss),
                 ('raw_only_rows_win', res_rows_win),
                 ('raw_only_rows_indet', res_rows_indet),
                 ('keys_measured_only_in_raw', len(res_keys_not_in_ledger)),
                 ('plan_required_keys_only_in_raw', len(res_plan_keys)),
                 ('plan_required_loss_beyond_ledger', res_plan_loss),
                 ('plan_required_win_beyond_ledger', res_plan_win)]:
        w.writerow([k, v])

# ===================== per-root progress =====================
for bname in ['BASE-0830Z', 'BASE-1015Z-C']:
    B = BASES[bname]
    kv = B['verdict']
    per_root = []
    for r in sorted(root_req):
        req = root_req[r]
        rk = set(key_of(s) for s in req)
        addr_r = sum(1 for s in req if s in s5_rows)
        m_loss = sum(1 for k in rk if kv.get(k) == 2)
        m_win = sum(1 for k in rk if kv.get(k) == 1)
        m_ind = sum(1 for k in rk if kv.get(k) == 0)
        m_any = sum(1 for k in rk if k in B['keys'])
        per_root.append(dict(root=r, requirement=len(req), keys=len(rk),
                             addressable=addr_r, measured=m_any, loss=m_loss,
                             win=m_win, indet=m_ind, unmeasured=len(rk) - m_any))
    fn = 'plan-align-per-root-0830z.csv' if bname == 'BASE-0830Z' else 'plan-align-per-root-1015z.csv'
    with open(f'{OUT}/{fn}', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(per_root[0].keys()))
        w.writeheader()
        for prr in per_root:
            w.writerow(prr)

# ===================== selection status (NEW 1/2) =====================
def selection_status(B):
    """Selection status is a property of the SELECTED CLASS (all groups
    sharing a class have the same plan-required child set), so the
    per-class table aggregates by UNION over one representative group,
    while per-group rows replicate the class status for attribution."""
    kv = B['verdict']

    def class_stats(req):
        win = loss = indet = unmeas = 0
        addr_unmeas = 0
        for s in req:
            k = key_of(s)
            v = kv.get(k)
            if v == 2:
                loss += 1
            elif v == 1:
                win += 1
            elif v == 0:
                indet += 1
            else:
                unmeas += 1
                if s in s5_rows:
                    addr_unmeas += 1
        if not req:
            st = 'free'
        elif win:
            st = 'win_broken'
        elif unmeas + indet == 0:
            st = 'closed'
        else:
            st = 'pending'
        return dict(req=len(req), loss=loss, win=win, indet=indet,
                    unmeas=unmeas, addr_unmeas=addr_unmeas, status=st)

    per_group = []
    per_class = defaultdict(lambda: None)
    class_groups = defaultdict(int)
    for gr, req in group_req:
        ci = int(gr['s4_class_index'])
        class_groups[ci] += 1
        if per_class[ci] is None:
            per_class[ci] = class_stats(req)
        st = per_class[ci]['status']
        per_group.append(dict(first=int(gr['first']), third=int(gr['third']),
                              s4_class_index=ci, req=len(req),
                              loss=per_class[ci]['loss'], win=per_class[ci]['win'],
                              indet=per_class[ci]['indet'], unmeas=per_class[ci]['unmeas'],
                              status=st))
    for ci in per_class:
        per_class[ci]['groups'] = class_groups[ci]
    return per_group, per_class


sel_out = {}
for bname in ['BASE-0830Z', 'BASE-1015Z-L', 'BASE-1015Z-C']:
    per_group, per_class = selection_status(BASES[bname])
    sel_out[bname] = (per_group, per_class)
    cnt = defaultdict(int)
    for x in per_group:
        cnt[x['status']] += 1
    log(f'{bname} selections (2,261 groups): free {cnt["free"]} / closed {cnt["closed"]} '
        f'/ win_broken {cnt["win_broken"]} / pending {cnt["pending"]}')
    assert cnt['free'] == 122

# X-C4: 0830Z selection numbers must reproduce the ext-scope reading
pg0 = sel_out['BASE-0830Z'][0]
assert sum(1 for x in pg0 if x['status'] == 'closed') == 0
log('X-C4 PASS: BASE-0830Z non-free selections: closed 0 (== ext-scope "LOSS-complete selections: 0")')

# per-root selection aggregation
for bname in ['BASE-0830Z', 'BASE-1015Z-L', 'BASE-1015Z-C']:
    per_group = sel_out[bname][0]
    agg = defaultdict(lambda: dict(groups=0, free=0, closed=0, win_broken=0, pending=0))
    for x in per_group:
        a = agg[x['first']]
        a['groups'] += 1
        a[x['status']] += 1
    fn = {'BASE-0830Z': 'selection-per-root-0830z.csv',
          'BASE-1015Z-L': 'selection-per-root-1015z-ledger.csv',
          'BASE-1015Z-C': 'selection-per-root-1015z-combined.csv'}[bname]
    with open(f'{OUT}/{fn}', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['root', 'groups', 'free', 'closed', 'win_broken', 'pending'])
        for r in sorted(agg):
            a = agg[r]
            w.writerow([r, a['groups'], a['free'], a['closed'], a['win_broken'], a['pending']])

# per-selected-class tables
for bname, fn in [('BASE-0830Z', 'selection-per-class-0830z.csv'),
                  ('BASE-1015Z-L', 'selection-per-class-1015z-ledger.csv'),
                  ('BASE-1015Z-C', 'selection-per-class-1015z-combined.csv')]:
    per_class = sel_out[bname][1]
    with open(f'{OUT}/{fn}', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['s4_class_index', 'served_by_worklist', 'groups',
                    'plan_req_children', 'measured_loss', 'measured_win', 'indet_only',
                    'unmeasured', 'unmeasured_addressable', 'status',
                    'pending_fully_addressable'])
        for ci in sorted(per_class):
            d = per_class[ci]
            st = d['status']
            pfa = 1 if (st == 'pending' and d['unmeas'] > 0
                        and d['addr_unmeas'] == d['unmeas']) else 0
            w.writerow([ci, 1 if ci in wl_classes else 0, d['groups'],
                        d['req'], d['loss'], d['win'], d['indet'], d['unmeas'],
                        d['addr_unmeas'], st, pfa])

# census-closable summary (NEW 2) under BASE-1015Z-C
per_class = sel_out['BASE-1015Z-C'][1]
pfa_classes = [ci for ci, d in per_class.items()
               if d['status'] == 'pending' and d['unmeas'] > 0
               and d['addr_unmeas'] == d['unmeas']]
n_pfa_classes = len(pfa_classes)
n_pfa_groups = sum(per_class[ci]['groups'] for ci in pfa_classes)
pfa_unmeas_total = sum(per_class[ci]['unmeas'] for ci in pfa_classes)
log(f'census-closable pending selections (BASE-1015Z-C): {n_pfa_classes} classes / '
    f'{n_pfa_groups} groups, {pfa_unmeas_total} unmeasured plan-required children '
    f'(unique), all worklist-addressable')
with open(f'{OUT}/census-closable-selections.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['s4_class_index', 'served_by_worklist', 'groups',
                'plan_req_children', 'measured_loss', 'unmeasured',
                'unmeasured_addressable'])
    for ci in sorted(pfa_classes, key=lambda c: (-per_class[c]['unmeas'], c)):
        d = per_class[ci]
        w.writerow([ci, 1 if ci in wl_classes else 0, d['groups'],
                    d['req'], d['loss'], d['unmeas'], d['addr_unmeas']])

# ===================== class-level breakage (NEW 3) =====================
# any measured WIN row of a served plan-selected class kills the S4 LOSS
cls_row_verdicts = defaultdict(list)
for n, v in LED1015.items():
    cls_row_verdicts[rows[n][2]].append(v)
sel_winhit_any = []
for ci in overlap:
    vs = cls_row_verdicts.get(ci, [])
    if any(v == 1 for v in vs):
        sel_winhit_any.append(ci)
log(f'served plan-selected classes (62): {len(sel_winhit_any)} are win_hit anywhere in the '
    f'1015z ledger (class-level breakage, independent of the plan-required subset)')
with open(f'{OUT}/served-selected-class-breakage.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['s4_class_index', 'ledger_rows', 'win_rows', 'loss_rows', 'class_win_hit'])
    for ci in overlap:
        vs = cls_row_verdicts.get(ci, [])
        w.writerow([ci, len(vs), sum(1 for v in vs if v == 1),
                    sum(1 for v in vs if v == 2), 1 if any(v == 1 for v in vs) else 0])

# ===================== class-health cross (NEW 4) =====================
alf = [cid for cid, row in ch.items() if row['status_now'] == 'all_loss_full']
wh = [cid for cid, row in ch.items() if row['status_now'] == 'win_hit']
alf_selected = [c for c in alf if c in set(sel_classes)]
wh_selected = [c for c in wh if c in set(sel_classes)]
alf_served_selected = [c for c in alf_selected if c in wl_classes]
log(f'class-health cross: all_loss_full {len(alf)} classes -> plan-selected {len(alf_selected)} '
    f'(served {len(alf_served_selected)}); win_hit {len(wh)} -> plan-selected {len(wh_selected)}')
with open(f'{OUT}/classhealth-vs-plan.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['class_id', 'class_health_status', 'plan_selected', 'served_by_worklist',
                'plan_required_rows', 'plan_unmeasured_rows'])
    kvC = BASES['BASE-1015Z-C']['verdict']
    cls_plan_rows = defaultdict(set)
    for s in R:
        for n in s5_rows.get(s, []):
            cls_plan_rows[rows[n][2]].add(n)
    for cid in sorted(ch):
        prows = cls_plan_rows.get(cid, set())
        unmeas = sum(1 for n in prows if kvC.get(rows[n][1]) is None)
        w.writerow([cid, ch[cid]['status_now'], 1 if cid in set(sel_classes) else 0,
                    1 if cid in wl_classes else 0, len(prows), unmeas])

# ===================== serving-class cut + queue =====================
for bname in ['BASE-0830Z', 'BASE-1015Z-C']:
    B = BASES[bname]
    kv = B['verdict']
    cls_plan_rows = defaultdict(set)
    for s in R:
        for n in s5_rows.get(s, []):
            cls_plan_rows[rows[n][2]].add(n)
    cls_stats = {}
    for cid in sorted(wl_classes):
        prows = cls_plan_rows.get(cid, set())
        loss = win = indet = meas = 0
        for n in prows:
            k = rows[n][1]
            v = kv.get(k)
            if v == 2:
                loss += 1
            elif v == 1:
                win += 1
            elif v == 0:
                indet += 1
            if k in B['keys']:
                meas += 1
        unmeas = len(prows) - meas
        secured = (len(prows) > 0 and win == 0 and meas == len(prows))
        cls_stats[cid] = dict(plan_rows=len(prows), measured=meas, loss=loss,
                              win=win, indet=indet, unmeasured=unmeas,
                              secured=1 if secured else 0)
    n_sec = sum(1 for v in cls_stats.values() if v['secured'])
    n_winhit = sum(1 for v in cls_stats.values() if v['win'] > 0)
    n_withrows = sum(1 for v in cls_stats.values() if v['plan_rows'] > 0)
    log(f'{bname} serving-class cut: with plan rows {n_withrows}, plan-secured {n_sec}, win-hit {n_winhit}')
    if bname == 'BASE-0830Z':
        assert (n_withrows, n_sec, n_winhit) == (747, 32, 74), (n_withrows, n_sec, n_winhit)
        log('X-C3 PASS: BASE-0830Z serving-class cut 747/32/74 (published 12-13 numbers reproduced)')
    fn = 'plan-align-classes-0830z.csv' if bname == 'BASE-0830Z' else 'plan-align-classes-1015z.csv'
    with open(f'{OUT}/{fn}', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['serving_class', 'plan_required_rows', 'measured', 'loss', 'win',
                    'indet', 'unmeasured', 'plan_secured'])
        for cid in sorted(cls_stats):
            v = cls_stats[cid]
            w.writerow([cid, v['plan_rows'], v['measured'], v['loss'], v['win'],
                        v['indet'], v['unmeasured'], v['secured']])
    queue = sorted(((cid, v['unmeasured'], v['plan_rows'], v['measured'], v['win'])
                    for cid, v in cls_stats.items() if v['unmeasured'] > 0),
                   key=lambda t: (-t[1], t[0]))
    fn = 'plan-align-queue-0830z.csv' if bname == 'BASE-0830Z' else 'plan-align-queue-1015z.csv'
    with open(f'{OUT}/{fn}', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['rank', 'serving_class', 'plan_unmeasured', 'plan_rows', 'measured', 'win'])
        for i, t in enumerate(queue, 1):
            w.writerow([i, t[0], t[1], t[2], t[3], t[4]])
    log(f'{bname} plan-aligned queue: {len(queue)} classes with plan-unmeasured rows; head: ' +
        ', '.join(f'{t[0]}({t[1]})' for t in queue[:10]))

# ===================== summary =====================
cnt = defaultdict(int)
for x in sel_out['BASE-1015Z-C'][0]:
    cnt[x['status']] += 1
summary = []
summary.append('n11 plan-alignment refresh (2026-12-18 1145Z long-lane edition)')
summary.append('=' * 72)
summary.append('')
summary.append('Inputs (all sha256-pinned): the three K2260 pinned artifacts')
summary.append('(worklist 202992f5 / plan b658290a / graph 54f9c364), the 12-13')
summary.append('raw-done-snapshot + 170th/180th results + 0830Z census ledger parts')
summary.append('(reproduction basis), and the 1015z public verdict ledger')
summary.append('(47ae3ad9, 3,224 rows, INDET 0) with its class-health (b006b196)')
summary.append('and per-root (3293c539) outputs.')
summary.append('')
summary.append('STRUCTURAL (unchanged vs K2260/K2261): plan-required S5 addressed')
summary.append(f'{len(addr)} / not addressed {len(not_addr)}; selected classes')
summary.append(f'{len(sel_classes)} = served {len(overlap)} + unserved {len(uncovered)};')
summary.append(f'free selections {n_free_groups} (== plan free_thirds).')
summary.append('')
summary.append('PROGRESS ON THE ADDRESSABLE SUBSET (5,102 keys):')
for r in progress_rows:
    summary.append(f'  {r[0]:12s} rows {r[1]:5d} keys {r[2]:5d} | plan-required measured '
                   f'LOSS {r[4]} / WIN {r[5]} / INDET {r[6]} / unmeasured {r[7]}')
summary.append('')
summary.append('SELECTION STATUS (NEW measurement; 2,261 frozen-plan groups):')
for bname in ['BASE-0830Z', 'BASE-1015Z-L', 'BASE-1015Z-C']:
    c = defaultdict(int)
    for x in sel_out[bname][0]:
        c[x['status']] += 1
    summary.append(f'  {bname:12s} free {c["free"]} / closed {c["closed"]} / '
                   f'win_broken {c["win_broken"]} / pending {c["pending"]}')
summary.append('')
summary.append(f'CENSUS-CLOSABLE PENDING SELECTIONS (BASE-1015Z-C): {n_pfa_classes} classes')
summary.append(f'/ {n_pfa_groups} groups with {pfa_unmeas_total} unmeasured plan-required')
summary.append('children, ALL worklist-addressable (the current census lane program')
summary.append('could in principle close them); every other pending selection has')
summary.append('structurally unaddressable children (needs the K2261 extension).')
summary.append('')
summary.append(f'RAW-VS-LEDGER RESIDUE: {len(res_rows)} raw rows (12-13 snapshot) absent')
summary.append(f'from the 1015z ledger; {len(res_keys_not_in_ledger)} keys measured only in')
summary.append(f'raw; on plan-required keys {len(res_plan_keys)} '
               f'(L{res_plan_loss}/W{res_plan_win} beyond the ledger basis).')
summary.append('')
summary.append(f'CLASS-HEALTH CROSS: all_loss_full {len(alf)} -> plan-selected {len(alf_selected)};')
summary.append(f'win_hit {len(wh)} -> plan-selected {len(wh_selected)}; served selected')
summary.append(f'classes win_hit anywhere: {len(sel_winhit_any)} of {len(overlap)}.')
summary.append('')
summary.append('Reproduction: BASE-0830Z reproduces the published 12-13 numbers exactly')
summary.append('(rows 3296 / keys 3078 / L516 / W288 / I2 / unmeasured 4296 / serving-')
summary.append('class cut 747-32-74 / non-free closed 0). Cross-checks X-A/X-B/X-C1..4/X-D PASS.')
summary.append('')
summary.append('Caveats: measured = battery/ledger coverage, NOT canonical chain adoption')
summary.append('(optimistic upper bound); WINs are selection-breaking but re-selection can')
summary.append('route around them; the raw snapshot is the 12-13 edition, so post-12-13')
summary.append('mount-side raws that never reached a results-gate CSV are invisible here')
summary.append('(disclosed basis limit). "closed" is conditional on plan-freeze knowledge')
summary.append('(children outside R were known LOSS) and on chain-owner adoption.')
summary.append('')
summary.append('The standard 11x11 empty board and all 19 central-reply roots')
summary.append('remain UNKNOWN. No verdict is consumed by this measurement.')
with open(f'{OUT}/plan-align-refresh-summary.txt', 'w') as f:
    f.write('\n'.join(summary) + '\n')
log('')
log('== summary ==')
for s in summary:
    log(s)

with open(f'{OUT}/plan-align-refresh-run.log', 'w') as f:
    f.write('\n'.join(log_lines) + '\n')
print('DONE')

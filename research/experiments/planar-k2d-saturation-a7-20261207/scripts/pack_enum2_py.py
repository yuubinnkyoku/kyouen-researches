#!/usr/bin/env python3
# pack_enum2_py.py — independent Python reimplementation of pack_enum2.js
# (column-by-column DFS, C1/C2/row caps, incremental catalog pruning via
# complementary-pair table, iterative DFS with checkpoint/resume, L0 split).
# Mirrors the JS candidate order exactly, so nodes/dead counts must match
# the JS run bit-for-bit. Shares no code with the JS implementation.
#
# Usage: python3 pack_enum2_py.py <a> <m> <catalog.json> <ckpt.json> <budgetMs>
# Env: L0LO/L0HI. Exit 3 = budget hit (checkpoint saved), 0 = complete.
import json, os, sys
from itertools import combinations

a = int(sys.argv[1]); m = int(sys.argv[2])
quads = json.load(open(sys.argv[3]))
ckpt_file = sys.argv[4]
budget_ms = int(sys.argv[5]) if len(sys.argv) > 5 else 200000
N = a * m
import time
t0 = time.time()

# pair -> complementary pairs (CSR), same content as JS
pair_start = [0] * (N * N + 1)
for q in quads:
    for i, j in combinations(range(4), 2):
        idx = min(q[i], q[j]) * N + max(q[i], q[j])
        pair_start[idx + 1] += 2
for i in range(N * N):
    pair_start[i + 1] += pair_start[i]
pair_data = [0] * pair_start[N * N]
pos = pair_start[:-1:]
for q in quads:
    for i, j in combinations(range(4), 2):
        u, v = q[i], q[j]
        idx = min(u, v) * N + max(u, v)
        rest = [q[k] for k in range(4) if k != i and k != j]
        pair_data[pos[idx]] = rest[0]; pair_data[pos[idx] + 1] = rest[1]
        pos[idx] += 2

triples = []
for y1, y2, y3 in combinations(range(m), 3):
    triples.append(((y1, y2, y3), (y1 + y2, y1 + y3, y2 + y3)))

def refl_ok(t):
    r = (m - 1 - t[0][2], m - 1 - t[0][1], m - 1 - t[0][0])
    return not (t[0][0] > r[0] or (t[0][0] == r[0] and (t[0][1] > r[1] or (t[0][1] == r[1] and t[0][2] > r[2]))))

l0_full = [i for i, t in enumerate(triples) if refl_ok(t)]
L0LO = int(os.environ.get('L0LO', '0'))
L0HI = int(os.environ.get('L0HI', str(len(l0_full))))
# v2.1 FIX (a7 lane, 2026-12-07): L0LO/L0HI previously only annotated checkpoints;
# the search used the full l0 list, so "split" runs duplicated the full space.
# v2.1 slices the level-0 list; level-0 resume converts the absolute triple index
# in ckpt stack[0] to a slice-relative position.
l0 = l0_full[L0LO:L0HI]

col_sum_owner = [-1] * (2 * m)
row_sum_owner = [-1] * (2 * a + 1)
row_cnt = [0] * m
row_set = [[] for _ in range(m)]
in_w = bytearray(N)
w_list = [0] * N
w_n = 0
c2_journal = [[] for _ in range(a)]
nodes = 0
dead = 0

def apply_triple(x, ti):
    global w_n
    ys, sums = triples[ti]
    for s in sums:
        own = col_sum_owner[s]
        if own != -1 and own != x: return False
    for y in ys:
        if row_cnt[y] >= 3: return False
    np_ = []
    for y in ys:
        for x2 in row_set[y]:
            s = x + x2
            own = row_sum_owner[s]
            if own != -1 and own != y: return False
            np_.append((s, y))
    for i in range(len(np_)):
        for j in range(i + 1, len(np_)):
            if np_[i][0] == np_[j][0] and np_[i][1] != np_[j][1]: return False
    # catalog incremental check
    fail = False
    for k in range(3):
        pt = x + a * ys[k]
        for i in range(w_n):
            u = w_list[i]
            idx = (pt * N + u) if pt < u else (u * N + pt)
            for p in range(pair_start[idx], pair_start[idx + 1], 2):
                if in_w[pair_data[p]] and in_w[pair_data[p + 1]]:
                    fail = True; break
            if fail: break
        if fail: break
        for kk in range(k):
            u = x + a * ys[kk]
            idx = (pt * N + u) if pt < u else (u * N + pt)
            for p in range(pair_start[idx], pair_start[idx + 1], 2):
                if in_w[pair_data[p]] and in_w[pair_data[p + 1]]:
                    fail = True; break
            if fail: break
        in_w[pt] = 1
    for k in range(3):
        in_w[x + a * ys[k]] = 0
    if fail: return False
    # commit
    journal = c2_journal[x]
    journal.clear()
    for s in sums: col_sum_owner[s] = x
    for s, y in np_:
        journal.append((s, row_sum_owner[s]))
        row_sum_owner[s] = y
    for y in ys:
        row_set[y].append(x); row_cnt[y] += 1
        pt = x + a * y; in_w[pt] = 1; w_list[w_n] = pt; w_n += 1
    return True

def undo_triple(x, ti):
    global w_n
    ys, sums = triples[ti]
    for y in ys:
        row_set[y].pop(); row_cnt[y] -= 1; in_w[x + a * y] = 0
    w_n -= 3
    journal = c2_journal[x]
    for s, prev in reversed(journal):
        row_sum_owner[s] = prev
    journal.clear()
    for s in sums: col_sum_owner[s] = -1

cur = [-1] * a
idx_arr = [0] * (a + 1)

def save_ckpt(x):
    obj = {'a': a, 'm': m, 'l0lo': L0LO, 'l0hi': L0HI, 'stack': cur[:],
           'level': x, 'nextIdx': idx_arr[x], 'nodes': nodes, 'dead': dead,
           'wall': int((time.time() - t0) * 1000)}
    with open(ckpt_file, 'w') as f:
        json.dump(obj, f)

x = 0
if os.path.exists(ckpt_file):
    ck = json.load(open(ckpt_file))
    if ck['a'] == a and ck['m'] == m and ck['l0lo'] == L0LO and ck['l0hi'] == L0HI:
        for y in range(ck['level']):
            if not apply_triple(y, ck['stack'][y]):
                sys.stderr.write('RESUME FAILED at level %d\n' % y); sys.exit(4)
            cur[y] = ck['stack'][y]; idx_arr[y] = ck['stack'][y] + 1
        if ck['level'] > 0:  # v2.1: level-0 idx is slice-relative
            idx_arr[0] = l0_full.index(ck['stack'][0]) + 1 - L0LO
        nodes = ck.get('nodes', 0); dead = ck.get('dead', 0)
        x = ck['level']
        # v2.2 FIX (a7 lane, 2026-12-07): ckpt is saved after fetch (nodes includes
        # the pending candidate) but before apply_triple; the old resume skipped that
        # candidate (lost dead++ and, on success, its whole subtree). Re-process it.
        if ck['nextIdx'] > 0:
            idx_arr[x] = ck['nextIdx'] - 1; nodes = max(0, nodes - 1)
        else:
            idx_arr[x] = ck['nextIdx']
        sys.stderr.write('resumed at level %d idx %d nodes=%d dead=%d\n' % (x, ck['nextIdx'], nodes, dead))
    else:
        sys.stderr.write('checkpoint mismatch, fresh start\n')

last_ckpt = 0.0
found = False
witness = None
while x >= 0:
    if x == a:
        witness = [pp for pp in range(N) if in_w[pp]]
        found = True
        break
    lst = l0 if x == 0 else None
    n = len(lst) if lst is not None else len(triples)
    if idx_arr[x] >= n:
        if x == 0: break
        undo_triple(x - 1, cur[x - 1]); x -= 1; continue
    if lst is not None:
        ti = lst[idx_arr[x]]; idx_arr[x] += 1
    else:
        ti = idx_arr[x]; idx_arr[x] += 1
    nodes += 1
    if nodes % 65536 == 0:
        dt = (time.time() - t0) * 1000
        if dt - last_ckpt > 15000:
            last_ckpt = dt; save_ckpt(x)
            sys.stderr.write('ckpt@%dms x=%d i=%d nodes=%d dead=%d\n' % (dt, x, idx_arr[x], nodes, dead))
        if dt > budget_ms:
            save_ckpt(x)
            sys.stderr.write('BUDGET exit at %dms nodes=%d\n' % (dt, nodes))
            sys.exit(3)
    if apply_triple(x, ti):
        cur[x] = ti; x += 1; idx_arr[x] = 0
    else:
        dead += 1

if found:
    print(json.dumps({'a': a, 'm': m, 'found': True, 'witness': sorted(witness),
                      'nodes': nodes, 'dead': dead, 'wall_ms': int((time.time() - t0) * 1000)}))
else:
    print(json.dumps({'a': a, 'm': m, 'found': False,
                      'nodes': nodes, 'dead': dead, 'wall_ms': int((time.time() - t0) * 1000)}))
try:
    os.unlink(ckpt_file)
except OSError:
    pass

"""Enumerate singleton block assignments for fixed P subject to D2 capacity
(after selected pair lines). Necessary capacity pruning; outputs feasible blocks.
Independent of SAT solver, intended to check block-space size and feed neutral counting.
"""
import os, sys, time, json, argparse, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument('--idx', type=int, required=True)
ap.add_argument('--limit', type=int, default=20_000_000)
ap.add_argument('--out', default='')
args = ap.parse_args()

I = load_instance(); rows = {r['idx']: r for r in read_census_table()}
r = rows[args.idx]; pm = r['rep_mask']
pair_vars = I['pair_vars']; svs = I['sing_vars']; nvs = I['neut_vars']; dem = I['dem']; vp = I['vp']
D2set = set(I['D2'])
# residual D2 capacities after selected pair lines
cap0 = {p: dem[p] for p in I['D2']}
sel_pairs = [i for i in range(12) if (pm >> i) & 1]
for i in sel_pairs:
    j = pair_vars[i]
    for p in vp[j]:
        if p in D2set:
            cap0[p] -= 1
assert all(v >= 0 for v in cap0.values())
rem_ends = [e for e in range(24) if I['end_to_pair'][e] not in sel_pairs]
print(f'idx={args.idx} k={len(sel_pairs)} remaining endpoints={len(rem_ends)} cap hist={dict(collections.Counter(cap0.values()))}', flush=True)

# singleton vars per remaining endpoint: each var -> tuple D2 points
choices = []
for e in rem_ends:
    ch = []
    for j in I['sing_by_end'][e]:
        pts = tuple(p for p in vp[j] if p in D2set)
        assert len(pts) == 7, (j, len(pts))
        ch.append((j, pts))
    assert len(ch) == 6
    choices.append(ch)
# Also precompute singleton incidence per D2 point among remaining endpoints
inc_s = collections.defaultdict(list)  # p -> list of (endpoint_idx, choice_idx)
for ei, ch in enumerate(choices):
    for ci, (j, pts) in enumerate(ch):
        for p in pts:
            inc_s[p].append((ei, ci))

# state: cap list indexed 0..399 (only D2), allowed bitmask per endpoint (6 bits), assignment per endpoint
D2 = I['D2']; capidx = {p: i for i, p in enumerate(D2)}; cap = [cap0[p] for p in D2]
assigned = [-1] * len(choices)
allowed = [0b111111] * len(choices)
nodes = 0; solutions = []; limit_hit = False
t0 = time.time()

def propagate_forbid(p):
    """cap[p] just became 0: forbid all unassigned endpoint choices hitting p."""
    changed = []
    for ei, ci in inc_s[p]:
        if assigned[ei] == -1:
            bit = 1 << ci
            if allowed[ei] & bit:
                allowed[ei] &= ~bit
                changed.append((ei, bit))
                if allowed[ei] == 0:
                    return None, changed
    return True, changed

def undo_forbid(changed):
    for ei, bit in changed:
        allowed[ei] |= bit

def dfs(depth):
    global nodes, limit_hit
    nodes += 1
    if nodes % 500000 == 0:
        print(f'[progress] nodes={nodes} depth={depth} sols={len(solutions)} elapsed={time.time()-t0:.2f}', flush=True)
    if nodes > args.limit:
        limit_hit = True; return
    if depth == len(choices):
        solutions.append(tuple(assigned))
        return
    # MRV: unassigned endpoint with fewest allowed choices; tie-break by max capacity pressure
    best = -1; bestcnt = 7; bestscore = -1
    for ei in range(len(choices)):
        if assigned[ei] == -1:
            m = allowed[ei]; cnt = m.bit_count()
            if cnt == 0: return
            if cnt < bestcnt:
                bestcnt = cnt; best = ei
                if cnt == 1: break
    ei = best
    m = allowed[ei]
    # order choices by fewest capacity ones? deterministic bits
    for ci in range(6):
        if not (m >> ci) & 1: continue
        j, pts = choices[ei][ci]
        ok = True
        for p in pts:
            if cap[capidx[p]] <= 0: ok = False; break
        if not ok: continue
        # apply decrement
        for p in pts: cap[capidx[p]] -= 1
        assigned[ei] = ci
        changed_all = []
        good = True
        for p in pts:
            if cap[capidx[p]] == 0:
                g, ch = propagate_forbid(p)
                if g is None:
                    good = False
                changed_all.extend(ch)
                if not good: break
        if good:
            dfs(depth + 1)
            if limit_hit:
                # undo before leaving
                pass
        else:
            pass
        undo_forbid(changed_all)
        assigned[ei] = -1
        for p in pts: cap[capidx[p]] += 1
        if limit_hit: return

dfs(0)
elapsed = time.time() - t0
print(f'DONE idx={args.idx} nodes={nodes} solutions={len(solutions)} limit_hit={limit_hit} elapsed={elapsed:.2f}', flush=True)
# Convert solutions to sets of singleton vars and compare known blocks
known_blocks = []
X = np.load(os.path.join(OUT, 'known_X.npy')); pms = np.load(os.path.join(OUT, 'known_pms.npy'))
svs_set = set(svs)
for i in np.where(pms == pm)[0].tolist():
    known_blocks.append(tuple(sorted(j for j in np.nonzero(X[i])[0].tolist() if j in svs_set)))
sol_blocks = []
for sol in solutions:
    bs = []
    for ei, ci in enumerate(sol):
        bs.append(choices[ei][ci][0])
    sol_blocks.append(tuple(sorted(bs)))
print('sol blocks distinct', len(set(sol_blocks)), 'known blocks', len(set(known_blocks)), 'known subset of feasible', set(known_blocks).issubset(set(sol_blocks)), 'extra feasible blocks', len(set(sol_blocks) - set(known_blocks)))
extra_blocks = sorted(set(sol_blocks) - set(known_blocks))
if extra_blocks:
    for b in extra_blocks[:20]:
        print(' EXTRA_BLOCK', b)
outpath = args.out or os.path.join(OUT, f'blocks_idx{args.idx}.json')
json.dump(dict(idx=args.idx, nodes=nodes, n_solutions=len(solutions), limit_hit=limit_hit, elapsed=elapsed,
               solutions=sol_blocks, known_blocks=known_blocks), open(outpath, 'w'))

"""Spreads of W(3,7): existence (exact cover), count, and 'every line is in a spread'.

A spread is a set of q^2+1 = 50 pairwise disjoint lines covering all 400 points.
Exact-cover DFS with MRV on the uncovered points.

Counting: Sp(4,7) is transitive on lines and each spread has 50 lines, so
   #spreads * 50 = 400 * s,  s = #spreads through a fixed line L0,
i.e. #spreads = 8 * s.  We count s exactly (bounded by NODE_CAP, reported).
"""
import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent
N = NL = 400
DEG = 8


def read_board(p):
    toks = Path(p).read_text(encoding="utf-8").split()
    n, m = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    return n, m, [vals[i * DEG:(i + 1) * DEG] for i in range(m)]


n, m, LINES = read_board(OUT / "board_w37.txt")
assert (n, m) == (400, 400)
LM = [sum(1 << p for p in L) for L in LINES]
pt_lines = [[] for _ in range(N)]
for li, L in enumerate(LINES):
    for p in L:
        pt_lines[p].append(li)
ALL = (1 << N) - 1

NODES = [0]


def spread_completion(fixed_masks, min_point, cap_solutions=1, node_cap=None):
    """DFS: exact cover of the remaining points by lines disjoint from fixed_masks.
    Returns list of solutions (each a list of line indices)."""
    sols = []
    chosen = []

    def rec(covered, avail):
        
        NODES[0] += 1
        if node_cap and NODES[0] > node_cap:
            return
        if len(sols) >= cap_solutions:
            return
        if covered == ALL:
            sols.append(list(chosen))
            return
        # MRV on uncovered points
        unc = ALL & ~covered
        best_p, best_opts, bestn = -1, None, 10 ** 9
        u = unc
        while u:
            lb = u & -u
            p = lb.bit_length() - 1
            u ^= lb
            opts = [li for li in pt_lines[p]
                    if (LM[li] & covered) == 0 and (LM[li] & avail) == LM[li]]
            if len(opts) < bestn:
                best_p, best_opts, bestn = p, opts, len(opts)
                if bestn <= 1:
                    break
        if bestn == 0:
            return
        for li in best_opts:
            chosen.append(li)
            rec(covered | LM[li], avail)
            chosen.pop()
            if node_cap and NODES[0] > node_cap:
                return

    rec(0, ALL)
    return sols


# ---------------------------------------------------------------- find one spread
NODES = [0]
sol = spread_completion([], 0, cap_solutions=1)
assert sol, "no spread found"
SPREAD = sorted(sol[0])
assert len(SPREAD) == 50
cov = 0
for li in SPREAD:
    assert (cov & LM[li]) == 0
    cov |= LM[li]
assert cov == ALL
print("spread found (line ids):", SPREAD)

# ---------------------------------------------------------------- count through L0
L0 = SPREAD[0]
NODES = [0]
NODE_CAP = 40_000_000
sols = spread_completion([LM[L0]], 0, cap_solutions=10 ** 9, node_cap=NODE_CAP)
s = len(sols)
capped = NODES[0] > NODE_CAP
print(f"spreads through line {L0}: s = {s}   (nodes={NODES[0]} capped={capped})")
print(f"=> total spreads in W(3,7) = 8*s = {8 * s}")

# ---------------------------------------------------------------- every line in a spread
missing = []
nodes_all = 0
for li in range(NL):
    NODES[0] = 0
    got = spread_completion([LM[li]], 0, cap_solutions=1, node_cap=5_000_000)
    nodes_all += NODES[0]
    if not got:
        missing.append(li)
print(f"lines verified to lie in some spread: {NL - len(missing)}/{NL}; missing={missing[:20]}")
print(f"total nodes for the 400 completions: {nodes_all}")

res = {
    "one_spread": SPREAD,
    "spreads_through_fixed_line": s,
    "spreads_total": 8 * s,
    "count_capped": capped,
    "count_nodes": NODES[0],
    "lines_in_some_spread": NL - len(missing),
    "missing_lines": missing,
    "spread_lines_count": len(SPREAD),
    "nodes_all_completions": nodes_all,
}
(OUT / "spreads.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
print("wrote spreads.json")

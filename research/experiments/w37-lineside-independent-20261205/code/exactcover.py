"""Second, MILP-free method: an m-exact-cover search with propagation.

Problem: given the incidence data of W(3,q) (lines = columns each of which must
end up containing exactly m chosen points, points = rows each of which covers
the q+1 lines through it), find/count all sets S of points with
        |S & L| = m   for every line L.
For m = 1 the same code applied to A^T counts the m-covers (spreads).

The search is a complete backtracking search: on a fixed line L with r points
still needed from its u undecided points it branches over *all* C(u,r) subsets,
which partitions the solution set, so the number of leaves equals the number of
solutions exactly (no double counting, no omissions).

Propagation rules (applied to a fixpoint):
  * if need > avail  -> contradiction (prune)
  * if need == 0     -> every undecided point of the line is excluded
  * if need == avail -> every undecided point of the line is included

Everything is verified afterwards by recomputing the incidence products.
"""

from __future__ import annotations

import itertools
import math
import random
import time
from dataclasses import dataclass, field
from typing import Callable, Sequence

import numpy as np


@dataclass
class CoverResult:
    solutions: list[list[int]] = field(default_factory=list)
    nodes: int = 0
    leaves: int = 0
    complete: bool = False          # search space exhausted (no cap hit)
    hit_cap: str | None = None      # "solutions" | "nodes" | "time"
    seconds: float = 0.0
    count: int = 0
    free_points: list[int] = field(default_factory=list)
    leaf_multiplicity: int = 1


def m_exact_cover(
    group_contents: Sequence[Sequence[int]],
    chosen_groups: Sequence[Sequence[int]],
    m: int,
    max_solutions: int | None = None,
    max_nodes: int | None = None,
    time_limit: float | None = None,
    shuffle_seed: int | None = None,
    keep_solutions: bool = True,
) -> CoverResult:
    """Complete search for subsets S of the "chosen" objects with
    |S & group_contents[g]| = m for every group g.

    group_contents[g] = the chosen objects belonging to group g
    chosen_groups[k]  = the groups containing chosen object k

    For an m-ovoid of W(3,q)               : groups = lines,  chosen = points,
        group_contents = line_points, chosen_groups = point_lines.
    For an m-cover (spread when m = 1)     : groups = points, chosen = lines,
        group_contents = point_lines, chosen_groups = line_points.
    """
    nl, npnt = len(group_contents), len(chosen_groups)
    # points lying on no line at all are unconstrained: they multiply the
    # number of solutions by 2 each.  (This never happens for W(3,q), where
    # every point lies on q+1 lines, but the test suite feeds general systems.)
    free_pts = [p for p in range(npnt) if not chosen_groups[p]]
    free_factor = 1 << len(free_pts)
    st = bytearray(npnt)                    # 0 undecided, 1 in, 2 out
    cnt_in = [0] * nl
    avail = [len(gc) for gc in group_contents]
    trail: list[int] = []
    res = CoverResult()
    t0 = time.perf_counter()
    rng = random.Random(shuffle_seed)

    def set_in(p: int) -> None:
        st[p] = 1
        trail.append(p)
        for j in chosen_groups[p]:
            cnt_in[j] += 1
            avail[j] -= 1

    def set_out(p: int) -> None:
        st[p] = 2
        trail.append(p)
        for j in chosen_groups[p]:
            avail[j] -= 1

    def undo(mark: int) -> None:
        while len(trail) > mark:
            p = trail.pop()
            if st[p] == 1:
                for j in chosen_groups[p]:
                    cnt_in[j] -= 1
                    avail[j] += 1
            else:
                for j in chosen_groups[p]:
                    avail[j] += 1
            st[p] = 0

    def propagate() -> bool:
        changed = True
        while changed:
            changed = False
            for j in range(nl):
                need = m - cnt_in[j]
                a = avail[j]
                if need < 0 or need > a:
                    return False
                if a == 0:
                    continue
                if need == 0:
                    for p in group_contents[j]:
                        if st[p] == 0:
                            set_out(p)
                            changed = True
                elif need == a:
                    for p in group_contents[j]:
                        if st[p] == 0:
                            set_in(p)
                            changed = True
        return True

    cap_hit: list[str | None] = [None]

    def choose_line() -> int | None:
        best, best_score = None, None
        order = list(range(nl))
        if shuffle_seed is not None:
            rng.shuffle(order)
        for j in order:
            need = m - cnt_in[j]
            a = avail[j]
            if need <= 0:
                continue
            score = math.comb(a, need)
            if best_score is None or score < best_score:
                best, best_score = j, score
        return best

    solved: list[np.ndarray] = []

    def rec() -> None:
        if cap_hit[0] is not None:
            return
        res.nodes += 1
        if max_nodes is not None and res.nodes > max_nodes:
            cap_hit[0] = "nodes"
            return
        if time_limit is not None and (res.nodes & 1023) == 0:
            if time.perf_counter() - t0 > time_limit:
                cap_hit[0] = "time"
                return
        mark = len(trail)
        if propagate():
            j = choose_line()
            if j is None:
                res.leaves += 1
                sol = [p for p in range(npnt) if st[p] == 1]
                res.count += free_factor
                if keep_solutions:
                    res.solutions.append(sol)
                if max_solutions is not None and res.count >= max_solutions:
                    cap_hit[0] = "solutions"
            else:
                need = m - cnt_in[j]
                und = [p for p in group_contents[j] if st[p] == 0]
                for S in itertools.combinations(und, need):
                    mark2 = len(trail)
                    Sset = set(S)
                    for p in S:
                        set_in(p)
                    for p in und:
                        if p not in Sset:
                            set_out(p)
                    rec()
                    undo(mark2)
                    if cap_hit[0] is not None:
                        break
        undo(mark)

    rec()
    res.seconds = time.perf_counter() - t0
    res.complete = cap_hit[0] is None
    res.hit_cap = cap_hit[0]
    res.free_points = free_pts
    res.leaf_multiplicity = free_factor
    return res


def verify_sets(A: np.ndarray, sols: Sequence[Sequence[int]], m: int,
                axis: str) -> list[dict]:
    """Recheck each solution straight from the incidence matrix."""
    out = []
    n = A.shape[1] if axis == "point" else A.shape[0]
    for s in sols:
        v = np.zeros(n, dtype=np.int64)
        v[list(s)] = 1
        prod = A @ v if axis == "point" else A.T @ v
        out.append({
            "weight": int(v.sum()),
            "all_equal_m": bool(np.all(prod == m)),
            "values": sorted(set(int(x) for x in prod)),
            "binary": bool(len(set(s)) == len(s)),
        })
    return out


# --------------------------------------------------------------------------- #
# method 3: completely unpruned enumeration over spread transversals
# --------------------------------------------------------------------------- #
def spread_transversal_enum(A: np.ndarray, spread: Sequence[int], m: int,
                            ) -> dict:
    """Fix a spread (any 1-cover, i.e. a set of pairwise disjoint lines covering
    all points) and enumerate *all* selections of m points from each of its
    lines; test each by direct incidence recomputation.

    Every m-ovoid meets every line in exactly m points, so every m-ovoid occurs
    as one of these selections: this is an exhaustive method with no pruning.
    Number of candidates = C(q+1, m)^(q^2+1).
    """
    qline = sorted(set(int(i) for i in spread))
    # a spread of W(3,q) has exactly q^2+1 lines; recover q from that size
    q = int(round((len(qline) - 1) ** 0.5))
    pts_per_line = [np.nonzero(A[j])[0].tolist() for j in qline]
    sizes = {len(p) for p in pts_per_line}
    assert sizes == {q + 1}, (sizes, q)
    # spread property: pairwise disjoint and covering
    allpts = [p for pl in pts_per_line for p in pl]
    assert len(allpts) == len(set(allpts)) == A.shape[1], "not a spread"

    n_cand = math.comb(q + 1, m) ** (len(qline))
    found: list[list[int]] = []
    t0 = time.perf_counter()
    if n_cand > 2_000_000:
        return {"q": q, "m": m, "n_candidates": n_cand, "enumerated": False,
                "found": 0, "seconds": 0.0}

    x = np.zeros(A.shape[1], dtype=np.int64)
    for combo in itertools.product(*[itertools.combinations(pl, m)
                                     for pl in pts_per_line]):
        x[:] = 0
        for sel in combo:
            for p in sel:
                x[p] = 1
        if np.all(A @ x == m):
            found.append([int(i) for i in np.nonzero(x)[0]])
    return {
        "q": q, "m": m, "n_candidates": n_cand, "enumerated": True,
        "found": len(found),
        "solutions": found[:50],
        "seconds": round(time.perf_counter() - t0, 3),
    }


# --------------------------------------------------------------------------- #
# adversarial sanity: local search that *tries* to refute an UNSAT claim
# --------------------------------------------------------------------------- #
def local_search_attempt(A: np.ndarray, m: int, weight: int, restarts: int = 200,
                         steps: int = 4000, seed: int = 0) -> dict:
    """Minimise sum_L ||S & L| - m| by single swaps.  If this ever reaches 0 the
    corresponding UNSAT claim is false."""
    rng = random.Random(seed)
    n = A.shape[1]
    At = A  # lines x points
    best_seen = None
    for _ in range(restarts):
        S = set(rng.sample(range(n), weight))
        inS = np.zeros(n, dtype=np.int8)
        inS[list(S)] = 1
        counts = A @ inS
        cost = int(np.abs(counts - m).sum())
        if cost == 0:
            return {"found": True, "cost": 0, "support": sorted(S)}
        for _ in range(steps):
            p_out = rng.choice(sorted(S))
            p_in = rng.randrange(n)
            if p_in in S:
                continue
            delta = (-A[:, p_out] + A[:, p_in]).astype(np.int64)
            new_counts = counts + delta
            new_cost = int(np.abs(new_counts - m).sum())
            if new_cost <= cost:
                S.remove(p_out)
                S.add(p_in)
                inS[p_out] = 0
                inS[p_in] = 1
                counts = new_counts
                cost = new_cost
                if cost == 0:
                    return {"found": True, "cost": 0, "support": sorted(S)}
        if best_seen is None or cost < best_seen:
            best_seen = cost
    return {"found": False, "best_cost_seen": best_seen}

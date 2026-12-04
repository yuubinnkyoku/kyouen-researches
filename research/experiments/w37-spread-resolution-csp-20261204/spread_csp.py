"""Exact spread-resolution constraint solver for m-ovoids of W(3,q).

Reformulation
-------------
Freeze one spread Sigma = {l_0, ..., l_{q^2}} of the polar space: pairwise
disjoint totally isotropic lines covering all points.  Every m-ovoid S meets
every isotropic line in exactly m points, so in particular |S cap l_i| = m.
Choosing a set with |S cap l_i| = m for all i is the same thing as choosing an
m-subset T_i of each l_i.  Therefore

    S is an m-ovoid  <=>  the choice (T_0, ..., T_{q^2}) with |T_i| = m
                          satisfies |S cap L| = m for every remaining
                          isotropic line L.

The spread only *partitions* the point set, so this is not a relaxation: the
solution set is exactly the set of m-ovoids.  Raw candidates number
C(q+1,m)^(q^2+1) (56^50 for m = 3, q = 7), but the q^2(q+1) lines outside the
spread give cardinality constraints each touching q+1 variables, and the
constraint "exactly m of these booleans" has a cheap generalised-arc-
consistency test (bounds).  The search is ordinary GAC + MRV backtracking: it
is complete, so it either returns a 3-ovoid of W(3,7) or proves there is none.

A second, redundant family
--------------------------
For an m-ovoid and any point p, summing |S cap L| = m over the q+1 isotropic
lines through p counts each x in S once per isotropic line joining it to p:

    (q+1) m = |S cap p^perp| + q [p in S],   i.e.
    |S cap p^perp| = (q+1) m - q [p in S].

The spread line through p lies wholly inside p^perp, and each of the other q^2
spread lines meets p^perp in exactly one point, so

    sum_{j != i} [join(l_j, p) in S] = q (m - [p in S])                   (*)

with target q(m-1) when p in S and q m otherwise.  (*) is implied by the line
constraints, so adding it is sound; it is used only because its bounds give
propagation the line constraints alone do not see.
"""

from __future__ import annotations

import itertools
import sys
import time
from typing import List, Sequence, Tuple

from geom import FORMS, Geometry


# ---------------------------------------------------------------------------
# spread
# ---------------------------------------------------------------------------


def find_spread(G: Geometry) -> List[int]:
    """Spread: pairwise disjoint isotropic lines covering all points.

    Depth-first search that always covers the lowest still-uncovered point.
    Only the q+1 lines through that point can cover it, which keeps the
    branching tiny in practice.
    """
    v = len(G.points)
    full = (1 << v) - 1
    masks = [sum(1 << p for p in L) for L in G.lines]
    chosen: List[int] = []

    def dfs(covered: int) -> bool:
        if covered == full:
            return True
        p = 0
        while covered >> p & 1:
            p += 1
        for li in G.point_lines[p]:
            if masks[li] & covered:
                continue
            chosen.append(li)
            if dfs(covered | masks[li]):
                return True
            chosen.pop()
        return False

    if not dfs(0):
        raise RuntimeError("spread construction failed")
    return chosen


# ---------------------------------------------------------------------------
# CSP
# ---------------------------------------------------------------------------


class SpreadCSP:
    def __init__(self, q: int, m: int, form: str = "01+23", use_perp: bool = False) -> None:
        self.q = q
        self.m = m
        self.use_perp = use_perp
        G = Geometry(q, FORMS[form])
        self.G = G
        self.v = len(G.points)
        assert self.v == (q + 1) * (q * q + 1)
        adjset = [set(a) for a in G.adj]

        spread = find_spread(G)
        assert len(spread) == q * q + 1, (len(spread), q * q + 1)
        self.spread = spread
        spread_set = set(spread)

        where: List[Tuple[int, int]] = [(-1, -1)] * self.v
        for vi, li in enumerate(spread):
            for off, p in enumerate(G.lines[li]):
                assert where[p] == (-1, -1)
                where[p] = (vi, off)
        assert all(w != (-1, -1) for w in where)
        self.where = where

        self.values = [sum(1 << b for b in c) for c in itertools.combinations(range(q + 1), m)]
        self.nval = len(self.values)
        self.full = (1 << self.nval) - 1

        ALL: List[int] = []
        for b in range(q + 1):
            bits = 0
            for j, val in enumerate(self.values):
                if val >> b & 1:
                    bits |= 1 << j
            ALL.append(bits)
        self.ALL = ALL
        self.NOTALL = [self.full & ~a for a in ALL]

        # --- line family ----------------------------------------------------
        self.line_cons: List[Tuple[Tuple[int, int], ...]] = []
        for li, L in enumerate(G.lines):
            if li in spread_set:
                continue
            term = tuple(where[p] for p in L)
            assert len(set(i for i, _ in term)) == q + 1
            self.line_cons.append(term)

        # --- perp family ----------------------------------------------------
        self.perp_cons: List[Tuple[Tuple[Tuple[int, int], ...], int, int, int, int]] = []
        if use_perp:
            for p in range(self.v):
                i, off_p = where[p]
                nb = adjset[p]
                term = []
                for j, lj in enumerate(spread):
                    if j == i:
                        continue
                    hit = -1
                    for off_q, ptx in enumerate(G.lines[lj]):
                        if ptx in nb:
                            hit = off_q
                            break
                    if hit < 0:
                        raise RuntimeError("spread line misses the perp hyperplane")
                    term.append((j, hit))
                self.perp_cons.append((tuple(term), q * (m - 1), q * m, i, off_p))

        self.nline = len(self.line_cons)
        self.nperp = len(self.perp_cons)
        self.ncons = self.nline + self.nperp

        self.cons_of_var: List[List[int]] = [[] for _ in range(len(spread))]
        for ci, term in enumerate(self.line_cons):
            for vi, _ in term:
                self.cons_of_var[vi].append(ci)
        for k, (term, _a, _b, vi, _o) in enumerate(self.perp_cons):
            cid = self.nline + k
            for vj, _ in term:
                self.cons_of_var[vj].append(cid)
            self.cons_of_var[vi].append(cid)

        self.inq = bytearray(self.ncons)
        self.nodes = 0
        self.propagations = 0

    # -- propagation --------------------------------------------------------

    def _revise(self, ci: int, dom: List[int], queue: List[int]) -> bool:
        m = self.m
        ALL = self.ALL
        NOTALL = self.NOTALL
        if ci < self.nline:
            term = self.line_cons[ci]
            cmin = 0
            cmax = 0
            for vi, off in term:
                d = dom[vi]
                if not d:
                    return False
                a = ALL[off]
                if d & a == d:
                    cmin += 1
                elif d & a:
                    cmax += 1
            cmax += cmin
            if cmin > m or cmax < m:
                return False
            changed: List[int] = []
            if cmin == m:
                for vi, off in term:
                    d = dom[vi]
                    a = ALL[off]
                    if d & a == d:
                        continue
                    nd = d & NOTALL[off]
                    if nd != d:
                        if not nd:
                            return False
                        dom[vi] = nd
                        if vi not in changed:
                            changed.append(vi)
            elif cmax == m:
                for vi, off in term:
                    d = dom[vi]
                    a = ALL[off]
                    if not (d & a):
                        continue          # point already excluded: contributes 0
                    nd = d & a
                    if nd != d:
                        dom[vi] = nd
                        if vi not in changed:
                            changed.append(vi)
        else:
            term, need_in, need_out, pvi, off_p = self.perp_cons[ci - self.nline]
            lo = 0
            hi = 0
            for vj, oj in term:
                d = dom[vj]
                if not d:
                    return False
                a = ALL[oj]
                if d & a == d:
                    lo += 1
                    hi += 1
                elif d & a:
                    hi += 1
            in_ok = lo <= need_in <= hi
            out_ok = lo <= need_out <= hi
            if not in_ok and not out_ok:
                return False
            changed = []
            if not in_ok:
                nd = dom[pvi] & NOTALL[off_p]      # p cannot be in S
                if nd != dom[pvi]:
                    if not nd:
                        return False
                    dom[pvi] = nd
                    changed.append(pvi)
            elif not out_ok:
                nd = dom[pvi] & ALL[off_p]         # p must be in S
                if nd != dom[pvi]:
                    dom[pvi] = nd
                    changed.append(pvi)
        for vi in changed:
            for cj in self.cons_of_var[vi]:
                if cj != ci and not self.inq[cj]:
                    self.inq[cj] = 1
                    queue.append(cj)
        return True

    def propagate(self, dom: List[int]) -> bool:
        self.propagations += 1
        inq = self.inq
        for ci in range(self.ncons):
            inq[ci] = 1
        queue = list(range(self.ncons))
        while queue:
            ci = queue.pop()
            inq[ci] = 0
            if not self._revise(ci, dom, queue):
                return False
        return True

    # -- search -------------------------------------------------------------

    def _pick_point(self, dom: List[int]) -> int:
        """A point whose membership in S is still undetermined.

        Returns -1 when every point is decided, which means every domain is a
        singleton and the current assignment is a solution.
        """
        ALL = self.ALL
        best = -1
        best_free = 1 << 30
        for vi, d in enumerate(dom):
            n = d.bit_count()
            if n == 1:
                continue
            for off in range(self.q + 1):
                if 0 < (d & ALL[off]).bit_count() < n:
                    if n < best_free:
                        best_free = n
                        best = vi * (self.q + 1) + off
                    break
        return best

    def initial_domains(self, pin: int | None = None) -> List[int]:
        dom = [self.full] * len(self.spread)
        if pin is not None:
            vi, off = self.where[pin]
            dom[vi] = self.ALL[off]
        return dom

    def solve(self, pin: int | None = None, time_limit: float | None = None,
              node_limit: int = 10**9) -> dict:
        t0 = time.time()
        self.nodes = 0
        self.propagations = 0
        deadline = None if time_limit is None else t0 + time_limit
        dom = self.initial_domains(pin)
        if not self.propagate(dom):
            return {"status": "unsat", "nodes": 0, "seconds": time.time() - t0,
                    "propagations": self.propagations}
        stats = {"status": "unsat", "nodes": 0, "seconds": 0.0, "propagations": 0}

        def dfs(cur: List[int]) -> bool:
            if deadline is not None and time.time() > deadline:
                stats["status"] = "timeout"
                return True
            if self.nodes >= node_limit:
                stats["status"] = "node_limit"
                return True
            code = self._pick_point(cur)
            if code < 0:
                stats["status"] = "sat"
                stats["witness"] = sorted(self.extract(cur))
                return True
            vi, off = divmod(code, self.q + 1)
            self.nodes += 1
            for nd in (cur[vi] & self.ALL[off], cur[vi] & self.NOTALL[off]):
                kid = list(cur)
                kid[vi] = nd
                if self.propagate(kid) and dfs(kid):
                    return True
            return False

        dfs(dom)
        stats["nodes"] = self.nodes
        stats["seconds"] = time.time() - t0
        stats["propagations"] = self.propagations
        return stats

    # -- witness handling ---------------------------------------------------

    def extract(self, dom: List[int]) -> List[int]:
        S: List[int] = []
        for vi, d in enumerate(dom):
            assert d.bit_count() == 1
            val = self.values[d.bit_length() - 1]
            for off, p in enumerate(self.G.lines[self.spread[vi]]):
                if val >> off & 1:
                    S.append(p)
        return S

    def check(self, S: Sequence[int]) -> bool:
        mask = 0
        for p in S:
            mask |= 1 << p
        if mask.bit_count() != self.m * (self.q * self.q + 1):
            return False
        return all(sum(1 for p in L if mask >> p & 1) == self.m for L in self.G.lines)

    def check_perp_identity(self, S: Sequence[int]) -> None:
        """Assert |S cap p^perp| = (q+1)m - q[p in S] for every point p."""
        mask = 0
        for p in S:
            mask |= 1 << p
        for p in range(self.v):
            cnt = 1 if mask >> p & 1 else 0
            for x in self.G.adj[p]:
                if mask >> x & 1:
                    cnt += 1
            assert cnt == (self.q + 1) * self.m - self.q * (mask >> p & 1), (p, cnt)


# ---------------------------------------------------------------------------
# driver
# ---------------------------------------------------------------------------


CONTROLS = [
    (3, 2, "sat", "hemisystem of W(3,3), 20 points"),
    (5, 2, "sat", "2-ovoid of W(3,5)"),
    (5, 3, "sat", "3-ovoid of W(3,5)"),
    (7, 1, "unsat", "no ovoid of W(3,q) for q odd (Thas)"),
    (7, 2, "sat", "2-ovoids of W(3,7) exist (stored 4-partition)"),
    (7, 3, "sat/unsat", "THE OPEN CASE"),
]


def run(q: int, m: int, budget: float, use_perp: bool = False) -> dict:
    t0 = time.time()
    csp = SpreadCSP(q, m, use_perp=use_perp)
    build = time.time() - t0
    res = csp.solve(time_limit=budget)
    res.update(build_seconds=build, q=q, m=m, nvars=len(csp.spread),
               nvals=csp.nval, nline=csp.nline, nperp=csp.nperp, use_perp=use_perp)
    return res


def main(argv: Sequence[str]) -> int:
    budget = float(argv[1]) if len(argv) > 1 else 120.0
    only = argv[2] if len(argv) > 2 else None
    use_perp = "--perp" in argv
    for q, m, expect, note in CONTROLS:
        tag = "%d,%d" % (q, m)
        if only is not None and tag != only:
            continue
        res = run(q, m, budget, use_perp=use_perp)
        print("(%d,%d) exp=%-9s got=%-8s nodes=%-8d props=%-10d %8.2fs  vars=%d line=%d perp=%d  %s"
              % (q, m, expect, res["status"], res["nodes"], res["propagations"],
                 res["seconds"], res["nvars"], res["nline"], res["nperp"], note), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

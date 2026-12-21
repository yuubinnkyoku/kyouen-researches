"""Exact depth-first constraint solver for the m-ovoid problem in W(3,q),
in the SPREAD-RESOLUTION formulation.

Formulation
-----------
Fix one spread of W(3,q): q^2+1 isotropic lines that are pairwise disjoint and
cover all (q+1)(q^2+1) points.  Then

    S is an m-ovoid
      <=>  |S cap L| = m for every one of the q^2+1 spread lines,
      and  |S cap M| = m for every one of the remaining lines M.

The reformulation is lossless because the m-ovoid condition quantifies over ALL
isotropic lines, spread lines included, and because every non-spread line meets
exactly q+1 distinct spread lines in one point each (so it is a constraint over
q+1 blocks of the partition).  Hence the solution set of the CSP below is
EXACTLY the set of m-ovoids.

Per spread line there are C(q+1,m) allowed choices (C(8,3) = 56 for q = 7,
m = 3).  The search is over these choices; the other lines are propagated as
"exactly m of these q+1 boolean variables" constraints.

Propagation
-----------
Every line (spread or not) carries the constraint "exactly m of my q+1 points
are chosen".  Each such constraint is a cardinality constraint over booleans,
so its domain-consistent (generalised-arc-consistent) propagation is exactly the
counting rule

    nin == m                    -> force every free point of the line OUT
    nin + nfree == m            -> force every free point of the line IN
    nin > m or nin + nfree < m  -> fail

which is implemented to fixpoint with a work queue.  This is the suggested
"forbid the rest / force all" reasoning, and it is *complete* propagation for
each individual constraint (for a single cardinality constraint every assignment
of the free variables with the required count is feasible, so no stronger
filtering exists for that constraint alone).

Search
------
Depth-first, binary branching on one point (IN first, then OUT), branching on
the line with the fewest remaining completions C(nfree, m - nin) ("most
constrained variable"), and inside that line on the free point that touches the
largest amount of tightness.  Trail-based undo; no learning.
"""

import time
from collections import deque
from math import comb


class SpreadCSP:
    def __init__(self, npoints, lines, m, tag=""):
        self.tag = tag
        self.npoints = npoints
        self.lines = [tuple(sorted(l)) for l in lines]
        self.nlines = len(self.lines)
        self.m = m
        # point -> line ids
        self.inc = [[] for _ in range(npoints)]
        for li, line in enumerate(self.lines):
            for p in line:
                self.inc[p].append(li)
        # binomial table
        nmax = max(max(len(l) for l in self.lines), m)
        self.C = [[0] * (nmax + 2) for _ in range(nmax + 2)]
        for n in range(nmax + 2):
            for k in range(nmax + 2):
                self.C[n][k] = comb(n, k) if k <= n else 0
        # state
        self.state = [0] * npoints          # 0 free, 1 in, 2 out
        self.nin = [0] * self.nlines
        self.nfree = [len(l) for l in self.lines]
        self.marked = [False] * self.nlines
        self.trail = []
        self.value_order = (1, 2)     # order in which the two branches are tried

    # ------------------------------------------------------------------ basics
    def _assign(self, p, v, trail):
        """Try to set point p to value v.  Returns False on immediate failure.

        The point is appended to the trail whenever it was free, and the update
        of every line through it is always performed in full (the failure flag
        is only reported at the end).  This keeps _undo exactly symmetric: undo
        of a point touches *all* of its lines, so assign must too, even when it
        is about to report a contradiction.
        """
        st = self.state[p]
        if st != 0:
            return st == v
        self.state[p] = v
        trail.append(p)
        nin = self.nin
        nfree = self.nfree
        m = self.m
        ok = True
        if v == 1:
            for l in self.inc[p]:
                nin[l] += 1
                nfree[l] -= 1
                if nin[l] > m:
                    ok = False
        else:
            for l in self.inc[p]:
                nfree[l] -= 1
                if nin[l] + nfree[l] < m:
                    ok = False
        return ok

    def _undo(self, mark):
        trail = self.trail
        state = self.state
        nin = self.nin
        nfree = self.nfree
        inc = self.inc
        while len(trail) > mark:
            p = trail.pop()
            v = state[p]
            state[p] = 0
            if v == 1:
                for l in inc[p]:
                    nin[l] -= 1
                    nfree[l] += 1
            else:
                for l in inc[p]:
                    nfree[l] += 1

    def _propagate(self, seeds):
        """Counting propagation to fixpoint.  Returns False on contradiction."""
        marked = self.marked
        touched = []
        queue = deque()
        for l in seeds:
            if not marked[l]:
                marked[l] = True
                touched.append(l)
                queue.append(l)
        m = self.m
        while queue:
            l = queue.popleft()
            marked[l] = False
            nin = self.nin[l]
            nfree = self.nfree[l]
            if nfree == 0:
                continue
            if nin == m:
                force = 2
            elif nin + nfree == m:
                force = 1
            else:
                continue
            for p in self.lines[l]:
                if self.state[p] == 0:
                    if not self._assign(p, force, self.trail):
                        for x in touched:
                            marked[x] = False
                        return False
                    for l2 in self.inc[p]:
                        if not marked[l2]:
                            marked[l2] = True
                            touched.append(l2)
                            queue.append(l2)
        for x in touched:
            marked[x] = False
        return True

    # -------------------------------------------------------------- heuristics
    def _choose_line(self):
        """Line with the fewest remaining completions C(nfree, m-nin)."""
        best = -1
        bestkey = None
        C = self.C
        nin = self.nin
        nfree = self.nfree
        m = self.m
        for li in range(self.nlines):
            nf = nfree[li]
            if nf == 0:
                continue
            need = m - nin[li]
            if need < 0 or need > nf:      # would be a contradiction; branch here
                return li
            key = C[nf][need]
            if bestkey is None or key < bestkey:
                best = li
                bestkey = key
        return best

    def _choose_point(self, l):
        """Free point of line l with the largest summed tightness 1/slack over
        the lines through it, where slack = nfree - (m - nin) >= 1."""
        best = -1
        bestscore = -1.0
        nin = self.nin
        nfree = self.nfree
        m = self.m
        for p in self.lines[l]:
            if self.state[p] != 0:
                continue
            score = 0.0
            for l2 in self.inc[p]:
                nf = nfree[l2]
                if nf == 0:          # line already fully decided: no influence
                    continue
                slack = nf - (m - nin[l2])
                if slack <= 0:       # cannot happen once propagation has saturated
                    score += 1e6
                    continue
                score += 1.0 / slack
            if score > bestscore:
                bestscore = score
                best = p
        return best

    # ------------------------------------------------------------------ search
    def solve(self, time_limit=1e9, fixed_in=()):
        """Exact DFS.  `fixed_in` forces the listed points into the solution
        before the search starts (used only for witness hunting under a
        symmetry restriction; it is never used for an UNSAT claim)."""
        self.t0 = time.monotonic()
        self.deadline = self.t0 + time_limit
        self.nodes = 0
        self.timed_out = False
        self.max_depth = 0
        self.fixed_in = tuple(fixed_in)
        ok_fixed = all([self._assign(p, 1, self.trail) for p in self.fixed_in])
        if not ok_fixed or not self._propagate(range(self.nlines)):
            self.elapsed = time.monotonic() - self.t0
            self.status = "UNSAT"
            return "UNSAT"
        ok = self._search(0)
        self.elapsed = time.monotonic() - self.t0
        if ok:
            self.status = "SAT"
        elif self.timed_out:
            self.status = "TIMEOUT"
        else:
            self.status = "UNSAT"
        return self.status

    def _search(self, depth):
        self.nodes += 1
        if depth > self.max_depth:
            self.max_depth = depth
        if (self.nodes & 255) == 0 and time.monotonic() > self.deadline:
            self.timed_out = True
            return False
        l = self._choose_line()
        if l < 0:
            return True                      # every line has its exact quota
        p = self._choose_point(l)
        if p < 0:                            # cannot happen after propagation
            return False
        for v in self.value_order:
            mark = len(self.trail)
            if self._assign(p, v, self.trail) and self._propagate(self.inc[p]):
                if self._search(depth + 1):
                    return True
            self._undo(mark)
            if self.timed_out:
                return False
        return False

    # ------------------------------------------------------- self-verification
    def check_invariants(self):
        """Debug guard: recompute nin/nfree from the state and compare."""
        for li, line in enumerate(self.lines):
            a = sum(1 for p in line if self.state[p] == 1)
            f = sum(1 for p in line if self.state[p] == 0)
            if a != self.nin[li] or f != self.nfree[li]:
                raise AssertionError(
                    "bookkeeping broken on line %d: nin/nfree %d/%d actual %d/%d"
                    % (li, self.nin[li], self.nfree[li], a, f))
        assigned = sum(1 for x in self.state if x != 0)
        if assigned != len(self.trail):
            raise AssertionError("trail length %d != assigned %d"
                                 % (len(self.trail), assigned))
        return True

    # ------------------------------------------------------------------ output
    def selected(self):
        return [p for p in range(self.npoints) if self.state[p] == 1]

    def stats(self):
        return {
            "tag": self.tag,
            "npoints": self.npoints,
            "nlines": self.nlines,
            "m": self.m,
            "status": self.status,
            "nodes": self.nodes,
            "seconds": round(self.elapsed, 3),
            "timed_out": self.timed_out,
            "max_depth": self.max_depth,
        }

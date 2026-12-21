"""Exact solver for the m-ovoid problem in W(3,q), spread-resolution CSP,
with counting propagation AND sound conflict-directed backjumping (CBJ).

Why backjumping
---------------
Each individual constraint here is a cardinality constraint "exactly m of these
q+1 points", and its strongest possible propagation is the counting rule
(nin == m -> all free out, nin + nfree == m -> all free in).  It is easy to see
that this is already the *complete* domain consistency for one constraint
individually: a block contributes exactly one boolean to any line that meets it,
so support-checking reduces to the counting bounds.  Hence no amount of
"per-block 3-subset domain filtering" can beat it, and the only way to prune
more is to reason about *combinations* of constraints.

That is what CBJ does.  Every assignment carries a bitmask of the *decision
levels* that caused it:

    decision at depth d            -> reason = 1 << d
    p forced by line L (nin == m)  -> reason = OR of rsn[q] over q in L assigned IN
    p forced by line L (count full)
                                   -> reason = OR of rsn[q] over all assigned q in L

When propagation hits a contradiction on line L, the conflict set is the OR of
the reasons of the points that make L contradictory, and the search jumps back
to the deepest decision level in that set instead of one level.  This is sound:
decisions outside the conflict set cannot influence the contradiction, so the
subtree fails identically for both values of any such decision.

The protocol is: _search() returns True (solution found), 0 (subtree exhausted
and nothing outside is to blame -> global UNSAT), or a non-zero int bitmask of
culprit levels strictly below the current depth (jump there).
"""

import time
from collections import deque
from math import comb

_ABORT = "ABORT"


class SpreadCSP_CBJ:
    def __init__(self, npoints, lines, m, tag=""):
        self.tag = tag
        self.npoints = npoints
        self.lines = [tuple(sorted(l)) for l in lines]
        self.nlines = len(self.lines)
        self.m = m
        self.inc = [[] for _ in range(npoints)]
        for li, line in enumerate(self.lines):
            for p in line:
                self.inc[p].append(li)
        nmax = max(max(len(l) for l in self.lines), m)
        self.C = [[0] * (nmax + 2) for _ in range(nmax + 2)]
        for n in range(nmax + 2):
            for k in range(nmax + 2):
                self.C[n][k] = comb(n, k) if k <= n else 0
        self.state = [0] * npoints
        self.rsn = [0] * npoints
        self.nin = [0] * self.nlines
        self.nfree = [len(l) for l in self.lines]
        self.marked = [False] * self.nlines
        self.trail = []
        self.conflict = 0

    # ------------------------------------------------------------------ basics
    def _mask_in(self, l):
        """OR of reasons of the points of l currently assigned IN."""
        mask = 0
        rsn = self.rsn
        state = self.state
        for q in self.lines[l]:
            if state[q] == 1:
                mask |= rsn[q]
        return mask

    def _mask_all(self, l):
        """OR of reasons of every assigned point of l."""
        mask = 0
        rsn = self.rsn
        state = self.state
        for q in self.lines[l]:
            if state[q] != 0:
                mask |= rsn[q]
        return mask

    def _assign(self, p, v, reason):
        st = self.state[p]
        if st != 0:
            if st == v:
                return True
            self.conflict = self.rsn[p] | reason
            return False
        self.state[p] = v
        self.trail.append(p)
        self.rsn[p] = reason
        nin = self.nin
        nfree = self.nfree
        m = self.m
        ok = True
        conf = 0
        if v == 1:
            for l in self.inc[p]:
                nin[l] += 1
                nfree[l] -= 1
                if nin[l] > m:
                    ok = False
                    conf |= self._mask_in(l)
        else:
            for l in self.inc[p]:
                nfree[l] -= 1
                if nin[l] + nfree[l] < m:
                    ok = False
                    conf |= self._mask_all(l)
        if not ok:
            self.conflict = conf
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
            rsn = self.rsn
            rsn[p] = 0
            if v == 1:
                for l in inc[p]:
                    nin[l] -= 1
                    nfree[l] += 1
            else:
                for l in inc[p]:
                    nfree[l] += 1

    def _propagate(self, seeds):
        marked = self.marked
        touched = []
        queue = deque()
        for l in seeds:
            if not marked[l]:
                marked[l] = True
                touched.append(l)
                queue.append(l)
        m = self.m
        lines = self.lines
        while queue:
            l = queue.popleft()
            marked[l] = False
            nin = self.nin[l]
            nfree = self.nfree[l]
            if nfree == 0:
                continue
            if nin == m:
                force = 2
                mask = self._mask_in(l)
            elif nin + nfree == m:
                force = 1
                mask = self._mask_all(l)
            else:
                continue
            for p in lines[l]:
                if self.state[p] == 0:
                    if not self._assign(p, force, mask):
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
            if need < 0 or need > nf:
                return li
            k = C[nf][need]
            if bestkey is None or k < bestkey:
                best = li
                bestkey = k
        return best

    def _choose_point(self, l):
        best = -1
        bestscore = -1.0
        nin = self.nin
        nfree = self.nfree
        m = self.m
        state = self.state
        inc = self.inc
        for p in self.lines[l]:
            if state[p] != 0:
                continue
            score = 0.0
            for l2 in inc[p]:
                nf = nfree[l2]
                if nf == 0:          # line already fully decided: no influence
                    continue
                slack = nf - (m - nin[l2])
                score += (1.0 / slack) if slack > 0 else 1e6
            if score > bestscore:
                bestscore = score
                best = p
        return best

    # ------------------------------------------------------------------ search
    def solve(self, time_limit=1e9, node_limit=None):
        self.t0 = time.monotonic()
        self.deadline = self.t0 + time_limit
        self.nodes = 0
        self.jumps = 0
        self.timed_out = False
        self.node_limit_hit = False
        self.node_cap = node_limit
        self.max_depth = 0
        if not self._propagate(range(self.nlines)):
            self.elapsed = time.monotonic() - self.t0
            self.status = "UNSAT"
            return "UNSAT"
        r = self._search(0)
        self.elapsed = time.monotonic() - self.t0
        if r is True:
            self.status = "SAT"
        elif r is _ABORT:
            self.status = "TIMEOUT"
        elif r == 0:
            self.status = "UNSAT"
        else:
            raise AssertionError("unexpected backjump out of the root: %r" % (r,))
        return self.status

    def _search(self, depth):
        self.nodes += 1
        if depth > self.max_depth:
            self.max_depth = depth
        if (self.nodes & 511) == 0:
            if time.monotonic() > self.deadline:
                self.timed_out = True
                return _ABORT
            if self.node_cap is not None and self.nodes > self.node_cap:
                self.node_limit_hit = True
                return _ABORT
        l = self._choose_line()
        if l < 0:
            return True
        p = self._choose_point(l)
        if p < 0:
            return False
        d = depth + 1
        bit = 1 << d
        conf = 0
        v = 1
        while True:
            mark = len(self.trail)
            if self._assign(p, v, bit) and self._propagate(self.inc[p]):
                r = self._search(d)
                if r is True:
                    return True
                if r is _ABORT:
                    self._undo(mark)
                    return _ABORT
                conf |= r
            else:
                conf |= self.conflict
            self._undo(mark)
            if conf == 0:
                return 0
            top = conf.bit_length() - 1
            if top < d:
                self.jumps += 1
                return conf
            # top == d : this decision is to blame
            if v == 1:
                v = 2
                continue
            conf &= ~bit
            return conf if conf else 0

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
            "jumps": self.jumps,
            "seconds": round(self.elapsed, 3),
            "timed_out": self.timed_out,
            "max_depth": self.max_depth,
        }

"""Purpose-built depth-first search for the spread-reduction transversal problem.

Why not a generic SAT solver: the Cadical encoding needs ~25-45 s per UNSAT
case, which is hopeless for 156 + 520 cases.  The problem is tight in a way
that a branching-on-lines search exploits directly:

  * the 26 classes form a partition, a transversal picks exactly one point
    from each class;
  * a required line (non-spread line not hit by the extras) must be hit by
    the transversal, and branching on that line covers it immediately.

Search: repeatedly take an unhit required line, branch on its still-available
points (those whose class is unassigned), assign that class, remove all lines
hit by the chosen point.  Dead when a required line has no available point.
"""
import itertools


class Problem:
    def __init__(self, sp, extras):
        self.sp = sp
        v = sp.v
        self.v = v
        self.classes = [tuple(sorted(L)) for L in sp.spread]
        self.class_of = dict(sp.class_of)
        E = set(extras)
        self.required = [L for L in sp.nonspread if not (E & set(L))]
        self.extras = E
        # line mask per point: which required lines contain the point
        self.req_index = {L: i for i, L in enumerate(self.required)}
        self.point_mask = [0] * v
        for i, L in enumerate(self.required):
            for p in L:
                self.point_mask[p] |= (1 << i)
        self.full = (1 << len(self.required)) - 1
        self.nodes = 0
        self.solutions = []
        self.aborted = False

    def solve(self, limit_nodes=None, limit_sols=1):
        classes = self.classes
        assigned = [-1] * len(classes)
        self._rec(self.full, assigned, limit_nodes, limit_sols)
        return self.solutions

    def _rec(self, U, assigned, limit_nodes, limit_sols):
        if self.aborted:
            return
        if len(self.solutions) >= limit_sols:
            return
        self.nodes += 1
        if limit_nodes is not None and self.nodes > limit_nodes:
            self.aborted = True
            return
        if U == 0:
            # every required line is hit; complete the transversal arbitrarily
            T = []
            for ci, L in enumerate(self.classes):
                T.append(L[0] if assigned[ci] < 0 else assigned[ci])
            self.solutions.append(tuple(sorted(T)))
            return
        # branch on the unhit required line with the fewest available points
        best_L, best_cands = None, None
        u = U
        while u:
            b = u & -u
            u ^= b
            i = b.bit_length() - 1
            L = self.required[i]
            cands = [p for p in L if assigned[self.class_of[p]] < 0]
            if not cands:
                return                      # dead branch
            if best_cands is None or len(cands) < len(best_cands):
                best_L, best_cands = L, cands
                if len(cands) == 1:
                    break
        for p in best_cands:
            if self.aborted or len(self.solutions) >= limit_sols:
                return
            ci = self.class_of[p]
            assigned[ci] = p
            self._rec(U & ~self.point_mask[p], assigned, limit_nodes, limit_sols)
            assigned[ci] = -1


def find_solutions(sp, extras, limit_nodes=None, limit_sols=10 ** 6):
    pr = Problem(sp, extras)
    sols = pr.solve(limit_nodes=limit_nodes, limit_sols=limit_sols)
    return sols, pr.nodes, pr.aborted

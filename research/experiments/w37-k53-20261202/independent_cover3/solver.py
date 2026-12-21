"""Robust exact-cover utilities (MRV branching) for W(3,7) point partitions."""
import time


class Solver:
    def __init__(self, sp):
        self.line_pts = sp["lines"]
        self.point_lines = sp["point_lines"]
        self.linemask = []
        for ps in self.line_pts:
            m = 0
            for p in ps:
                m |= 1 << p
            self.linemask.append(m)
        self.nodes = 0

    def solve(self, avail, deadline=None, node_limit=None, first=True):
        """Find a set of lines from `avail` partitioning the 400 points.
        Returns (list_of_lines or None, exhausted_flag)."""
        line_pts = self.line_pts
        linemask = self.linemask
        cand = [[l for l in self.point_lines[p] if l in avail] for p in range(400)]
        chosen = []
        nodes = [0]
        exhausted = [True]

        def rec(U):
            nodes[0] += 1
            if node_limit is not None and nodes[0] > node_limit:
                exhausted[0] = False
                return False
            if deadline is not None and (nodes[0] & 1023) == 0 and time.time() > deadline:
                exhausted[0] = False
                return False
            if U == 0:
                return True
            # MRV: point with fewest feasible lines
            best_p, best_lst = -1, None
            u = U
            while u:
                b = u & -u
                p = b.bit_length() - 1
                u ^= b
                lst = [l for l in cand[p] if (linemask[l] & U) == linemask[l]]
                if best_lst is None or len(lst) < len(best_lst):
                    best_lst, best_p = lst, p
                    if len(lst) <= 1:
                        break
            if not best_lst:
                return False
            for l in best_lst:
                chosen.append(l)
                if rec(U & ~linemask[l]):
                    return True
                chosen.pop()
            return False

        ok = rec((1 << 400) - 1)
        self.nodes += nodes[0]
        return (list(chosen) if ok else None), exhausted[0]


def verify(sp, lines):
    """lines must be 150 (or m*50) distinct lines; return coverage histogram."""
    assert len(lines) == len(set(lines))
    cov = [0] * 400
    for l in lines:
        for p in sp["lines"][l]:
            cov[p] += 1
    return cov

"""Fresh, from-scratch model of W(3,q) (symplectic polar space) for the audit.

Points: 1-dim subspaces of GF(q)^4 (all are isotropic for an alternating form).
Lines: totally isotropic 2-dim subspaces (q+1 points each).
q prime only (5, 7 used here) -> integer arithmetic mod q.
"""
import numpy as np


class W3:
    def __init__(self, q):
        self.q = q
        pts = []
        for a in range(q):
            for b in range(q):
                for c in range(q):
                    for d in range(q):
                        v = (a, b, c, d)
                        if v == (0, 0, 0, 0):
                            continue
                        # normalise: first non-zero coordinate = 1
                        for i in range(4):
                            if v[i] % q:
                                inv = pow(v[i], -1, q)
                                v = tuple((t * inv) % q for t in v)
                                break
                        pts.append(v)
        pts = sorted(set(pts))
        self.points = pts
        self.pindex = {p: i for i, p in enumerate(pts)}
        n = len(pts)

        def omega(u, v):
            return (u[0] * v[2] - u[2] * v[0] + u[1] * v[3] - u[3] * v[1]) % q

        lines = set()
        for i in range(n):
            for j in range(i + 1, n):
                u, v = pts[i], pts[j]
                if omega(u, v) % q:
                    continue
                mem = set()
                for a in range(q):
                    for b in range(q):
                        if a == 0 and b == 0:
                            continue
                        w = tuple((a * u[k] + b * v[k]) % q for k in range(4))
                        for k in range(4):
                            if w[k] % q:
                                inv = pow(w[k], -1, q)
                                w = tuple((t * inv) % q for t in w)
                                break
                        mem.add(w)
                lines.add(frozenset(mem))
        lines = sorted(lines, key=lambda s: sorted(s))
        self.lines = [sorted(self.pindex[p] for p in L) for L in lines]

        A = np.zeros((len(self.lines), n), dtype=np.int64)
        for li, L in enumerate(self.lines):
            A[li, L] = 1
        self.A = A
        self.n = n

    def inc(self):
        """point -> list of line indices"""
        out = [[] for _ in range(self.n)]
        for li, L in enumerate(self.lines):
            for p in L:
                out[p].append(li)
        return out

    def check(self):
        q, n, m = self.q, self.n, len(self.lines)
        s = q + 1
        info = {
            "q": q,
            "points": n,
            "lines": m,
            "expected_points": (q + 1) * (q * q + 1),
            "line_sizes": sorted(set(len(L) for L in self.lines)),
            "point_degrees": sorted(set(len(x) for x in self.inc())),
            "pair_multiplicity": 0,
        }
        # any two points on at most one line
        from collections import Counter
        c = Counter()
        for L in self.lines:
            for i in range(len(L)):
                for j in range(i + 1, len(L)):
                    c[(L[i], L[j])] += 1
        info["pair_multiplicity"] = max(c.values())
        info["n_pairs_covered"] = len(c)
        return info

"""Compact self-contained W(3,q) model for the second-order identity study.

Points of PG(3,q) = canonical 1-space reps; B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2.
Totally isotropic lines = lines all of whose points are isotropic.
Planes = perp(p) for a unique pole p (the polarity is a point<->plane bijection).
Non-isotropic lines come in polar pairs L <-> L^perp (skew).

Everything is exact integer arithmetic mod q (q prime here: 3,5,7,11,13).
"""
from __future__ import annotations

import itertools
import json


def canon(v, q):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero vector")


class Board:
    def __init__(self, q):
        self.q = q
        qq = q
        pts = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})
        self.pts = pts
        self.idx = {p: i for i, p in enumerate(pts)}
        n = len(pts)
        self.np = n

        def B(x, y):
            return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q

        self.B = B
        self.perp = [frozenset(j for j in range(n) if B(pts[i], pts[j]) == 0) for i in range(n)]

        # all projective lines, then split
        all_lines = set()
        for i in range(n):
            pi = pts[i]
            for j in range(i + 1, n):
                span = {i, j}
                for a in range(1, q):
                    span.add(self.idx[canon(tuple((a * pi[k] + pts[j][k]) % q for k in range(4)), q)])
                if len(span) == q + 1:
                    all_lines.add(tuple(sorted(span)))
        self.all_lines = sorted(all_lines)
        # L totally isotropic  <=>  L contains a point x with L subset perp(x)
        iso = []
        non = []
        for L in self.all_lines:
            x = L[0]
            (iso if set(L) <= self.perp[x] else non).append(L)
        self.iso_lines = iso
        self.noniso_lines = non
        self.lines = iso  # GQ lines
        self.nl = len(iso)
        self.through = [[] for _ in range(n)]
        for li, L in enumerate(iso):
            for p in L:
                self.through[p].append(li)
        self.nbr = [set() for _ in range(n)]
        for L in iso:
            for p in L:
                self.nbr[p] |= set(L)
        for p in range(n):
            self.nbr[p].discard(p)

    # ------------------------------------------------------------------ sanity
    def sanity(self):
        q, n = self.q, self.np
        return {
            "q": q,
            "points": n,
            "expected_points": q ** 3 + q ** 2 + q + 1,
            "iso_lines": len(self.iso_lines),
            "expected_iso_lines": (q + 1) * (q ** 2 + 1),
            "noniso_lines": len(self.noniso_lines),
            "expected_noniso_lines": q * q * (q ** 2 + 1),
            "all_lines": len(self.all_lines),
            "expected_all_lines": (q ** 2 + 1) * (q ** 2 + q + 1),
            "lines_per_point": sorted({len(t) for t in self.through}),
            "perp_size": sorted({len(p) for p in self.perp}),
            "iso_line_size": sorted({len(L) for L in self.iso_lines}),
        }

    # ------------------------------------------------------------------ polarity
    def polar_line(self, L):
        inter = None
        for p in L:
            inter = self.perp[p] if inter is None else (inter & self.perp[p])
        return tuple(sorted(inter))

    # ------------------------------------------------------------------ counts
    def is_movoid(self, S, m):
        S = set(S)
        return all(len(S & set(L)) == m for L in self.lines)

    def nj(self, S):
        """n_j = #{non-isotropic L : |S cap L| = j}"""
        S = set(S)
        h = {}
        for L in self.noniso_lines:
            j = len(S & set(L))
            h[j] = h.get(j, 0) + 1
        return dict(sorted(h.items()))

    def moments(self, S, kmax=5):
        """M_k = sum_j C(j,k) n_j  for k = 1..kmax (M_1 = sum j n_j)."""
        h = self.nj(S)
        out = {k: sum(_binom(j, k) * c for j, c in h.items()) for k in range(1, kmax + 1)}
        return out

    def plane_counts(self, S):
        """t_pi = |S cap perp(pole)| over all planes; returns (t_in, t_out)."""
        S = set(S)
        tin = sum(1 for p in S)  # every p in S is a pole of its plane
        # |S cap perp(p)| for poles p in S and p not in S
        a = sum(1 for p in S for x in S if x in self.perp[p])  # includes p itself
        b = sum(1 for p in range(self.np) if p not in S for x in S if x in self.perp[p])
        return a, b

    def general_position4(self, S):
        """D = #{4-subsets of S spanning all of PG(3,q)} = #{det != 0}."""
        import numpy as np
        S = sorted(set(S))
        M = [self.pts[i] for i in S]
        n = len(M)
        if n < 4:
            return 0
        total = 0
        chunk = []
        pts = np.array(M, dtype=np.int64)
        # complete-graph style: batch the determinants
        combs = np.array(list(itertools.combinations(range(n), 4)), dtype=np.int64)
        q = self.q
        for s in range(0, len(combs), 200000):
            c = combs[s:s + 200000]
            A = pts[c]  # (m,4,4)
            d = (
                A[:, 0, 0] * (A[:, 1, 1] * (A[:, 2, 2] * A[:, 3, 3] - A[:, 2, 3] * A[:, 3, 2])
                              - A[:, 1, 2] * (A[:, 2, 1] * A[:, 3, 3] - A[:, 2, 3] * A[:, 3, 1])
                              + A[:, 1, 3] * (A[:, 2, 1] * A[:, 3, 2] - A[:, 2, 2] * A[:, 3, 1]))
                - A[:, 0, 1] * (A[:, 1, 0] * (A[:, 2, 2] * A[:, 3, 3] - A[:, 2, 3] * A[:, 3, 2])
                                - A[:, 1, 2] * (A[:, 2, 0] * A[:, 3, 3] - A[:, 2, 3] * A[:, 3, 0])
                                + A[:, 1, 3] * (A[:, 2, 0] * A[:, 3, 2] - A[:, 2, 2] * A[:, 3, 0]))
                + A[:, 0, 2] * (A[:, 1, 0] * (A[:, 2, 1] * A[:, 3, 3] - A[:, 2, 3] * A[:, 3, 1])
                                - A[:, 1, 1] * (A[:, 2, 0] * A[:, 3, 3] - A[:, 2, 3] * A[:, 3, 0])
                                + A[:, 1, 3] * (A[:, 2, 0] * A[:, 3, 1] - A[:, 2, 1] * A[:, 3, 0]))
                - A[:, 0, 3] * (A[:, 1, 0] * (A[:, 2, 1] * A[:, 3, 2] - A[:, 2, 2] * A[:, 3, 1])
                                - A[:, 1, 1] * (A[:, 2, 0] * A[:, 3, 2] - A[:, 2, 2] * A[:, 3, 0])
                                + A[:, 1, 2] * (A[:, 2, 0] * A[:, 3, 1] - A[:, 2, 1] * A[:, 3, 0]))
            )
            total += int(np.count_nonzero(d % q))
        return total


def _binom(n, k):
    if k < 0 or n < k:
        return 0
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


# ---------------------------------------------------------------- witness loading
def extract_pointsets(path):
    """Return a list of (q, points_or_None, label) candidates found in a json file."""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    out = []

    def as_set(v):
        if isinstance(v, list) and v and all(isinstance(x, int) for x in v):
            return set(v)
        return None

    V = (40, 156, 400, 40 + 3 * 13)   # |PG(3,q)| for q = 3,5,7
    if isinstance(data, list):
        if all(isinstance(x, int) for x in data):
            # list of 0/1 indicators of a whole board -> point set
            if all(x in (0, 1) for x in data) and len(data) in V:
                return [(None, {i for i, x in enumerate(data) if x == 1}, "indicator")]
            s = as_set(data)
            return [(None, s, "list")] if s else []
        return []
    if isinstance(data, dict):
        if "parts" in data and isinstance(data["parts"], dict):
            q = data.get("q")
            for k, v in data["parts"].items():
                s = as_set(v)
                if s:
                    out.append((q, s, f"parts[{k}]"))
            return out
        if "points" in data:
            s = as_set(data["points"])
            if s:
                out.append((data.get("q"), s, data.get("name", "points")))
            return out
        if "ovoids" in data and isinstance(data["ovoids"], list):
            for i, o in enumerate(data["ovoids"]):
                if isinstance(o, dict) and "points" in o:
                    s = as_set(o["points"])
                    if s:
                        out.append((o.get("q", data.get("q")), s, f"ovoids[{i}]"))
                else:
                    s = as_set(o)
                    if s:
                        out.append((data.get("q"), s, f"ovoids[{i}]"))
            return out
        if "ovoids" in data and isinstance(data["ovoids"], dict):
            for k, o in data["ovoids"].items():
                s = as_set(o)
                if s:
                    out.append((data.get("q"), s, f"ovoids[{k}]"))
            return out
        # nested dicts of pointsets
        for k, v in data.items():
            s = as_set(v)
            if s:
                out.append((data.get("q"), s, str(k)))
            elif isinstance(v, dict):
                if "points" in v:
                    s = as_set(v["points"])
                    if s:
                        out.append((v.get("q", data.get("q")), s, str(k)))
    return out


if __name__ == "__main__":
    for q in (3, 5, 7):
        b = Board(q)
        s = b.sanity()
        ok = (s["points"] == s["expected_points"] and s["iso_lines"] == s["expected_iso_lines"]
              and s["noniso_lines"] == s["expected_noniso_lines"]
              and s["all_lines"] == s["expected_all_lines"] and s["lines_per_point"] == [q + 1])
        print(q, "OK" if ok else "FAIL", s)

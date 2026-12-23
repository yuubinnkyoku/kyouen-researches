"""Stage 4a: q=16 spot check of the even-q Singer-orbit spectrum.

Pipeline: GF(16) (own table implementation, x^4+x+1) -> order-257 companion
matrix C -> invariant alternating form A -> transport to the standard
symplectic form B(u,v)=u0v1+u1v0+u2v3+u3v2 (sigma = G C G^-1) -> geometry of
W(3,16) in standard coordinates (perp-based line enumeration) -> sigma-orbits
(17 orbits of 257 on points and on lines) -> orbit incidence matrix P ->
Gray-code subset searches (point side: rows; line side: columns).

Saves stage4a.json for stage4b verification.
"""

import itertools
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from stage3_verify import (Lin, poly_ops, companion,  # noqa: E402
                           invariant_alternating_form, symplectic_basis, check_P)


class Gf16:
    """GF(16) as GF(2)[x]/(x^4+x+1), elements = ints 0..15 (bitmask)."""

    def __init__(self):
        self.exp = [0] * 15
        self.log = [0] * 16
        x = 1
        for i in range(15):
            self.exp[i] = x
            self.log[x] = i
            x = self._rawmul(x, 2)
        assert x == 1, "x is not primitive"

    def _rawmul(self, a, b):
        r = 0
        aa = a
        bb = b
        while aa:
            if aa & 1:
                r ^= bb
            bb <<= 1
            if bb & 16:
                bb ^= 0b10011
            aa >>= 1
        return r

    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.exp[(self.log[a] + self.log[b]) % 15]

    def add(self, a, b):
        return a ^ b

    def sub(self, a, b):
        return a ^ b

    def neg(self, a):
        return a

    def inv(self, a):
        assert a != 0
        return self.exp[(15 - self.log[a]) % 15]

    def selftest(self):
        assert sorted(self.exp) == list(range(1, 16))
        for a in range(1, 16):
            assert self.mul(a, self.inv(a)) == 1
        for a in range(16):
            for b in range(16):
                assert self.mul(a, b) == self.mul(b, a)
                for c in range(16):
                    assert self.mul(a, self.add(b, c)) == self.add(self.mul(a, b), self.mul(a, c))


def find_factor_257(Fld):
    pmul, pmod, powmod = poly_ops(Fld)
    cnt = 0
    for cs in itertools.product(range(16), repeat=4):
        g = [cs[0], cs[1], cs[2], cs[3], 1]
        if powmod([0, 1], 257, g) == [1]:
            cnt += 1
            if cnt == 1:
                first = g
    return first, cnt


def gray_search(M, k):
    """Select subsets of ROWS of M; require all column sums equal.
    Returns {m: [masks]}."""
    sols = {}
    sums = [0] * k
    mask = 0
    sols.setdefault(0, []).append(0)
    for i in range(1, 1 << k):
        b = (i & -i).bit_length() - 1
        mask ^= (1 << b)
        row = M[b]
        if (mask >> b) & 1:
            for j in range(k):
                sums[j] += row[j]
        else:
            for j in range(k):
                sums[j] -= row[j]
        m = sums[0]
        ok = True
        for s in sums:
            if s != m:
                ok = False
                break
        if ok:
            sols.setdefault(m, []).append(mask)
    return sols


def main():
    Fld = Gf16()
    Fld.selftest()
    print("GF(16) selftest PASS (x^4+x+1, table-based)")

    g, nfact = find_factor_257(Fld)
    print(f"degree-4 factors of x^257-1 over GF(16): {nfact}; using g = {g}")
    C = companion(Fld, g)
    LA = Lin(Fld, 4)

    def mat_pow(A, e):
        R = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
        B = [row[:] for row in A]
        while e > 0:
            if e & 1:
                R = LA.mat_mul(R, B)
            B = LA.mat_mul(B, B)
            e >>= 1
        return R

    I4 = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    assert mat_pow(C, 257) == I4
    print("companion matrix order 257: PASS")

    A = invariant_alternating_form(Fld, 16, C)
    assert A is not None
    Ct = [[C[r][c] for r in range(4)] for c in range(4)]
    assert LA.mat_mul(Ct, LA.mat_mul(A, C)) == A, "invariance"
    print("invariant alternating form A found; C^T A C == A PASS")

    M_std = [[0] * 4 for _ in range(4)]
    M_std[0][1] = M_std[1][0] = 1
    M_std[2][3] = M_std[3][2] = 1
    P_std = symplectic_basis(LA, M_std)
    assert check_P(LA, M_std, P_std)
    P_A = symplectic_basis(LA, A)
    assert check_P(LA, A, P_A)
    G = LA.mat_mul(P_std, LA.mat_inv(P_A))
    Gt = [[G[r][c] for r in range(4)] for c in range(4)]
    assert LA.mat_mul(LA.mat_mul(Gt, M_std), G) == A, "G^T M_std G == A"
    Ginv = LA.mat_inv(G)
    sigma = LA.mat_mul(LA.mat_mul(G, C), Ginv)
    assert mat_pow(sigma, 257) == I4, "sigma^257"
    st = [[sigma[r][c] for r in range(4)] for c in range(4)]
    assert LA.mat_mul(LA.mat_mul(st, M_std), sigma) == M_std, "sigma symplectic"
    print("sigma = G C G^-1: order 257, preserves standard form: PASS")

    # ---- geometry of W(3,16) in standard coordinates ----
    def bform(u, v):
        return (Fld.mul(u[0], v[1]) ^ Fld.mul(u[1], v[0])
                ^ Fld.mul(u[2], v[3]) ^ Fld.mul(u[3], v[2]))

    def normalize(v):
        for i in range(4):
            if v[i]:
                inv = Fld.inv(v[i])
                return (Fld.mul(v[0], inv), Fld.mul(v[1], inv),
                        Fld.mul(v[2], inv), Fld.mul(v[3], inv))
        raise AssertionError

    idx, pts = {}, []
    for v in itertools.product(range(16), repeat=4):
        if not any(v):
            continue
        w = normalize(v)
        if w not in idx:
            idx[w] = len(pts)
            pts.append(w)
    n = len(pts)
    assert n == 4369, n
    print(f"points: {n}")

    line_set = set()
    for p in pts:
        cs = [bform(p, e) for e in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))]
        piv = next(i for i, c in enumerate(cs) if c)
        basis = []
        for i in range(4):
            if i == piv:
                continue
            w = [0, 0, 0, 0]
            w[i] = 1
            w[piv] = Fld.mul(cs[i], Fld.inv(cs[piv]))
            basis.append(tuple(w))
        b1, b2, _b3 = basis
        cands = [b2] + [tuple(Fld.add(b1[i], Fld.mul(t, b2[i])) for i in range(4))
                        for t in range(16)]
        for w in cands:
            s = set()
            for t in range(16):
                z = tuple(Fld.add(p[i], Fld.mul(t, w[i])) for i in range(4))
                if any(z):
                    s.add(idx[normalize(z)])
            s.add(idx[normalize(w)])
            if len(s) == 17:
                line_set.add(frozenset(s))
    lines = sorted(line_set, key=lambda s: tuple(sorted(s)))
    assert len(lines) == 4369, len(lines)
    deg = [0] * n
    for L in lines:
        for p in L:
            deg[p] += 1
    assert all(d == 17 for d in deg)
    print(f"lines: {len(lines)}; all points on 17 lines: PASS")

    # ---- sigma orbits ----
    def sigma_point(pi):
        v = pts[pi]
        return idx[normalize(tuple(
            Fld.add(Fld.add(Fld.mul(sigma[r][0], v[0]), Fld.mul(sigma[r][1], v[1])),
                       Fld.add(Fld.mul(sigma[r][2], v[2]), Fld.mul(sigma[r][3], v[3])))
            for r in range(4)))]

    line_index = {L: i for i, L in enumerate(lines)}
    p_orbit_of = [-1] * n
    p_orbits = []
    for p in range(n):
        if p_orbit_of[p] >= 0:
            continue
        o = []
        cur = p
        while True:
            p_orbit_of[cur] = len(p_orbits)
            o.append(cur)
            cur = sigma_point(cur)
            if cur == p:
                break
        p_orbits.append(o)
    k = len(p_orbits)
    assert all(len(o) == 257 for o in p_orbits), [len(o) for o in p_orbits]
    print(f"point orbits: {k} x 257")

    def sigma_line(L):
        return line_index[frozenset(sigma_point(p) for p in L)]

    l_orbit_of = [-1] * len(lines)
    l_orbits = []
    for li in range(len(lines)):
        if l_orbit_of[li] >= 0:
            continue
        o = []
        cur = li
        while True:
            l_orbit_of[cur] = len(l_orbits)
            o.append(cur)
            cur = sigma_line(lines[cur])
            if cur == li:
                break
        l_orbits.append(o)
    assert len(l_orbits) == k
    assert all(len(o) == 257 for o in l_orbits)
    print(f"line orbits: {len(l_orbits)} x 257")

    # ---- orbit incidence matrices ----
    P = [[None] * k for _ in range(k)]
    for j, lo in enumerate(l_orbits):
        for li in lo:
            counts = [0] * k
            for p in lines[li]:
                counts[p_orbit_of[p]] += 1
            for i in range(k):
                if P[i][j] is None:
                    P[i][j] = counts[i]
                else:
                    assert P[i][j] == counts[i]
    print("P[i][j] = #points of point-orbit i on a line of line-orbit j (constant): PASS")
    Lm = [[None] * k for _ in range(k)]
    lines_through = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for p in L:
            lines_through[p].append(li)
    for i, po in enumerate(p_orbits):
        for p in po:
            counts = [0] * k
            for li in lines_through[p]:
                counts[l_orbit_of[li]] += 1
            for j in range(k):
                if Lm[i][j] is None:
                    Lm[i][j] = counts[j]
                else:
                    assert Lm[i][j] == counts[j]
    print("Lm[i][j] = #lines of line-orbit j through a point of point-orbit i (constant): PASS")

    # ---- subset searches (Gray code) ----
    Psol = gray_search(P, k)
    LmT = [[Lm[j][i] for j in range(k)] for i in range(k)]
    Lsol = gray_search(LmT, k)
    print("point-side invariant m-ovoid counts by m:",
          {m: len(v) for m, v in sorted(Psol.items())})
    print("line-side invariant m-cover counts by m:",
          {m: len(v) for m, v in sorted(Lsol.items())})

    ones = [1] * k
    special = [i for i in range(k) if P[i] == ones]
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k)
             if [P[i][t] + P[j][t] for t in range(k)] == [2] * k]
    specialL = [j for j in range(k) if all(Lm[i][j] == 1 for i in range(k))]
    pairsL = [(i, j) for i in range(k) for j in range(i + 1, k)
              if all(Lm[t][i] + Lm[t][j] == 2 for t in range(k))]
    print(f"point-side special orbit(s): {special}; pairs: {pairs}")
    print(f"line-side special orbit(s): {specialL}; pairs: {pairsL}")

    json.dump({
        "g": g, "C": C, "A": A, "G": G, "sigma": sigma,
        "pts": pts, "lines": [sorted(L) for L in lines],
        "p_orbits": p_orbits, "l_orbits": l_orbits,
        "P": P, "Lm": Lm,
        "Psol": {str(m): v for m, v in Psol.items()},
        "Lsol": {str(m): v for m, v in Lsol.items()},
        "special": special, "pairs": pairs,
        "specialL": specialL, "pairsL": pairsL,
    }, open(os.path.join(HERE, "stage4a.json"), "w"))
    print("stage4a.json written")


if __name__ == "__main__":
    main()

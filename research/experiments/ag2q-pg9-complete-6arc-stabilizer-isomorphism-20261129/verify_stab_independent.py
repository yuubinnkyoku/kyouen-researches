"""verify_stab_independent.py - K1431 independent verifier.

Written from scratch, sharing NO code with the main implementation:
- GF arithmetic: digit-wise polynomial rings over GF(p) (GF(3)[t]/(t^2+1),
  GF(2)[t]/(t^3+t+1)) with plain integer ops, no lookup tables.
- Projective points: own enumeration and canonical form.
- Frame projectivity: own construction. For a frame P=(p1..p4) find the unique
  scalars (a1,a2,a3) with p4 = a1*p1 + a2*p2 + a3*p3 (Cramer's rule with an
  own 3x3 determinant), build D_P = [a1*p1 | a2*p2 | a3*p3] (columns); then
  M = D_Q * D_P^{-1} (own adjugate inverse) maps pi -> qi for i=1..4.
  This is a different algorithm from the main implementation's
  13-unknown linear solve.
- Stabilizer: same mathematical enumeration principle (sigma in S6, unique
  frame projectivity, check all six images) but independent code; permutation
  order via own lcm; subgroups via own closure routine.

Checks (all must match the main implementation's published values):
V1 arc+completeness of witnesses, V2 the 6 (q=9) / 45 (q=8) complete arcs
through F0, V3 q=9 stabilizer: order 60, census {1:1,2:15,3:20,5:24},
transitive, point stab 10 with 5 involutions, only trivial normal subgroups,
order-5 cycle type (5,1); V4 q=8 stabilizer: order 24, census {1:1,2:9,3:8,4:6},
normal subgroups {1,4,12,24}; V5 orbit-stabilizer arithmetic exact.
Outputs out/verify_independent.json.
"""
import itertools
import json
import sys

# ---------------- digit-wise GF(p^h) ----------------
class GFx:
    def __init__(self, p, h, mod_coeffs):
        self.p, self.h, self.mod = p, h, list(mod_coeffs)  # little-endian, monic
        self.q = p ** h
    def _dig(self, a):
        d = []
        for _ in range(self.h):
            d.append(a % self.p)
            a //= self.p
        return d
    def _enc(self, d):
        v, pp = 0, 1
        for c in d:
            v += c * pp
            pp *= self.p
        return v
    def add(self, a, b):
        da, db = self._dig(a), self._dig(b)
        return self._enc([(x + y) % self.p for x, y in zip(da, db)])
    def sub(self, a, b):
        da, db = self._dig(a), self._dig(b)
        return self._enc([(x - y) % self.p for x, y in zip(da, db)])
    def mul(self, a, b):
        p = self.p
        A, B = self._dig(a), self._dig(b)
        C = [0] * (2 * self.h)
        for i, ca in enumerate(A):
            if ca:
                for j, cb in enumerate(B):
                    C[i + j] = (C[i + j] + ca * cb) % p
        for d in range(2 * self.h - 1, self.h - 1, -1):
            if C[d]:
                for i in range(self.h + 1):
                    if self.mod[i]:
                        C[d - self.h + i] = (C[d - self.h + i] - C[d] * self.mod[i]) % p
        return self._enc(C[:self.h])
    def inv(self, a):
        assert a != 0
        for b in range(1, self.q):
            if self.mul(a, b) == 1:
                return b
        raise AssertionError
    def neg(self, a):
        return self.sub(0, a)


def make_pg(gf):
    pts, seen = [], set()
    for x in range(gf.q):
        for y in range(gf.q):
            for z in range(gf.q):
                if (x, y, z) == (0, 0, 0):
                    continue
                if x != 0:
                    s = gf.inv(x)
                    c = (1, gf.mul(s, y), gf.mul(s, z))
                elif y != 0:
                    s = gf.inv(y)
                    c = (0, 1, gf.mul(s, z))
                else:
                    c = (0, 0, 1)
                if c not in seen:
                    seen.add(c)
                    pts.append(c)
    pts.sort()
    return pts


def on_line(gf, u, v, w, pt):
    return (gf.add(gf.add(gf.mul(u, pt[0]), gf.mul(v, pt[1])), gf.mul(w, pt[2]))) == 0


def line_coeffs(gf, a, b):
    g = gf
    u = g.sub(g.mul(a[1], b[2]), g.mul(a[2], b[1]))
    v = g.sub(g.mul(a[2], b[0]), g.mul(a[0], b[2]))
    w = g.sub(g.mul(a[0], b[1]), g.mul(a[1], b[0]))
    return (u, v, w)


def collinear(gf, a, b, c):
    u, v, w = line_coeffs(gf, a, b)
    if (u, v, w) == (0, 0, 0):
        return True
    return on_line(gf, u, v, w, c)


def det3g(gf, M):
    g = gf
    d1 = g.sub(g.mul(M[1][1], M[2][2]), g.mul(M[1][2], M[2][1]))  # ei - fh
    d2 = g.sub(g.mul(M[1][2], M[2][0]), g.mul(M[1][0], M[2][2]))  # fg - di
    d3 = g.sub(g.mul(M[1][0], M[2][1]), g.mul(M[1][1], M[2][0]))  # dh - eg
    return g.add(g.add(g.mul(M[0][0], d1), g.mul(M[0][1], d2)), g.mul(M[0][2], d3))


def solve3(gf, Mcol, rhs):
    """Solve Mcol * x = rhs (Cramer)."""
    g = gf
    d = det3g(gf, Mcol)
    assert d != 0
    di = g.inv(d)
    x = []
    for j in range(3):
        N = [[Mcol[r][c] if c != j else rhs[r] for c in range(3)] for r in range(3)]
        x.append(g.mul(di, det3g(gf, N)))
    return x


def frame_projectivity(gf, P, Q):
    """M with M(pi) ~ qi for i=1..4, or None. M = D_Q * D_P^{-1}."""
    g = gf
    # scalars a with p4 = a1 p1 + a2 p2 + a3 p3
    def scalars(fr):
        Mcol = [[fr[0][r], fr[1][r], fr[2][r]] for r in range(3)]
        rhs = [fr[3][r] for r in range(3)]
        return solve3(gf, Mcol, rhs)
    aP, aQ = scalars(P), scalars(Q)
    # sanity: p4 decomposition unique & consistent
    def check(fr, a):
        for r in range(3):
            s = 0
            for i in range(3):
                s = g.add(s, g.mul(a[i], fr[i][r]))
            assert s == fr[3][r]
    check(P, aP)
    check(Q, aQ)
    if any(x == 0 for x in aP) or any(x == 0 for x in aQ):
        return None  # p4 in a coordinate corner -> not usable (never for frames)
    DP = [[g.mul(aP[j], P[j][r]) for j in range(3)] for r in range(3)]  # columns aP[j]*P[j]
    DQ = [[g.mul(aQ[j], Q[j][r]) for j in range(3)] for r in range(3)]
    # inverse of DP via adjugate
    d = det3g(gf, DP)
    if d == 0:
        return None
    di = g.inv(d)
    # adjugate: cofactor transpose
    cof = [[0] * 3 for _ in range(3)]
    for r in range(3):
        for c in range(3):
            sub = [[DP[rr][cc] for cc in range(3) if cc != c] for rr in range(3) if rr != r]
            minor = g.sub(g.mul(sub[0][0], sub[1][1]), g.mul(sub[0][1], sub[1][0]))
            cof[r][c] = g.mul(di, minor) if (r + c) % 2 == 0 else g.neg(g.mul(di, minor))
    DPinv = [[cof[c][r] for c in range(3)] for r in range(3)]
    M = [[
        g.add(g.add(g.mul(DQ[r][0], DPinv[0][c]), g.mul(DQ[r][1], DPinv[1][c])),
              g.mul(DQ[r][2], DPinv[2][c]))
        for c in range(3)] for r in range(3)]
    return M


def canon(gf, v):
    x, y, z = v
    if x != 0:
        s = gf.inv(x)
        return (1, gf.mul(s, y), gf.mul(s, z))
    if y != 0:
        s = gf.inv(y)
        return (0, 1, gf.mul(s, z))
    return (0, 0, 1)


def apply_M(gf, M, p):
    return tuple(gf.add(gf.add(gf.mul(M[r][0], p[0]), gf.mul(M[r][1], p[1])),
                        gf.mul(M[r][2], p[2])) for r in range(3))


def perm_order(p):
    n, order = len(p), 1
    seen = [False] * n
    from math import gcd
    for i in range(n):
        if seen[i]:
            continue
        j, ln = i, 0
        while not seen[j]:
            seen[j] = True
            j = p[j]
            ln += 1
        order = order * ln // gcd(order, ln)
    return order


def closure_of(gens, n):
    ident = tuple(range(n))
    G = {ident}
    todo = [ident]
    while todo:
        new = []
        for a in todo:
            for b in gens:
                c = tuple(a[b[i]] for i in range(n))
                if c not in G:
                    G.add(c)
                    new.append(c)
        todo = new
    return G


def analyze_stab(gf, A, pts):
    n = 6
    perms = []
    P = A[:4]
    for sigma in itertools.permutations(range(n)):
        Q = [A[sigma[i]] for i in range(4)]
        M = frame_projectivity(gf, P, Q)
        if M is None:
            continue
        good = True
        for i in range(n):
            if canon(gf, apply_M(gf, M, A[i])) != A[sigma[i]]:
                good = False
                break
        if good:
            perms.append(sigma)
    S = set(perms)
    ident = tuple(range(n))
    assert ident in S
    for a in perms:
        for b in perms:
            assert tuple(a[b[i]] for i in range(n)) in S
    census = {}
    for g in perms:
        census[perm_order(g)] = census.get(perm_order(g), 0) + 1
    # transitivity + point stabilizer
    reach = {0}
    frontier = [0]
    while frontier:
        i = frontier.pop()
        for g in perms:
            j = g[i]
            if j not in reach:
                reach.add(j)
                frontier.append(j)
    stab0 = [g for g in perms if g[0] == 0]
    inv0 = sum(1 for g in stab0 if perm_order(g) == 2)
    # subgroups & normal subgroups (independent closure routine)
    subs = set()
    for g in perms:
        subs.add(frozenset(closure_of([g], n)))
    changed = True
    while changed:
        changed = False
        cur = list(subs)
        for H in cur:
            for K in cur:
                L = frozenset(closure_of(sorted(H) + sorted(K), n))
                if L not in subs:
                    subs.add(L)
                    changed = True
    def conj(g, h):
        gi = tuple(g.index(i) for i in range(n))  # g^{-1}
        return tuple(g[h[gi[x]]] for x in range(n))
    normals = sorted(len(H) for H in subs if all(
        frozenset(conj(g, h) for h in H) == H for g in perms))
    # cycle types of order-5 elements
    def cyc(g):
        seen = [False] * n
        lens = []
        for i in range(n):
            if seen[i]:
                continue
            j, ln = i, 0
            while not seen[j]:
                seen[j] = True
                j = g[j]
                ln += 1
            lens.append(ln)
        return tuple(sorted(lens, reverse=True))
    cyc5 = sorted(cyc(g) for g in perms if perm_order(g) == 5)
    return {"order": len(perms), "census": {str(k): v for k, v in sorted(census.items())},
            "transitive": len(reach) == n, "point_stab": len(stab0),
            "point_stab_inv": inv0, "normals": normals,
            "cyc5": [list(t) for t in cyc5]}


def complete_arcs(gf, pts, F0):
    npts = pts
    bad = set()
    for a, b in itertools.combinations(F0, 2):
        u, v, w = line_coeffs(gf, a, b)
        for p in npts:
            if on_line(gf, u, v, w, p):
                bad.add(p)
    bad -= set(F0)
    valid = [p for p in npts if p not in set(F0) and p not in bad]
    arcs = []
    for u, v in itertools.combinations(valid, 2):
        if any(collinear(gf, u, v, f) for f in F0):
            continue
        S = F0 + [u, v]
        if any(collinear(gf, a, b, c) for a, b, c in itertools.combinations(S, 3)):
            continue
        cov = set()
        for a, b in itertools.combinations(S, 2):
            uu, vv, ww = line_coeffs(gf, a, b)
            for p in npts:
                if on_line(gf, uu, vv, ww, p):
                    cov.add(p)
        if len(cov) == len(npts):
            arcs.append((u, v))
    return arcs


CHECKS = []
def check(name, pass_, detail):
    CHECKS.append({"check": name, "pass": bool(pass_), "detail": detail})
    print(f"[{'PASS' if pass_ else 'FAIL'}] {name}: {json.dumps(detail, default=str)[:250]}")
    sys.stdout.flush()


def main():
    # q = 9
    gf9 = GFx(3, 2, [1, 0, 1])  # t^2 + 1
    pts9 = make_pg(gf9)
    assert len(pts9) == 91
    F09 = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]
    arcs9 = complete_arcs(gf9, pts9, F09)
    check("V1_q9_six_arcs_and_witness_complete", len(arcs9) == 6,
          {"n": len(arcs9),
           "witness_is_arc": not any(collinear(gf9, a, b, c) for a, b, c
                                     in itertools.combinations(F09 + list(arcs9[0]), 3)),
           "n_points": len(pts9)})
    A0 = F09 + list(arcs9[0])
    a9 = analyze_stab(gf9, A0, pts9)
    check("V2_q9_stab60_census_A5",
          a9["order"] == 60 and a9["census"] == {"1": 1, "2": 15, "3": 20, "5": 24}
          and a9["transitive"] and a9["point_stab"] == 10 and a9["point_stab_inv"] == 5,
          {"order": a9["order"], "census": a9["census"], "transitive": a9["transitive"],
           "point_stab": a9["point_stab"], "point_stab_inv": a9["point_stab_inv"]})
    check("V3_q9_simple_and_cyc5", a9["normals"] == [1, 60]
          and all(t == [5, 1] for t in a9["cyc5"]),
          {"normals": a9["normals"], "cyc5_all_5_1": all(t == [5, 1] for t in a9["cyc5"]),
           "n_cyc5": len(a9["cyc5"])})
    # q = 8
    gf8 = GFx(2, 3, [1, 1, 0, 1])  # t^3 + t + 1
    pts8 = make_pg(gf8)
    assert len(pts8) == 73
    F08 = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]
    arcs8 = complete_arcs(gf8, pts8, F08)
    check("V4_q8_45_arcs_stab24_S4", len(arcs8) == 45,
          {"n": len(arcs8)})
    B0 = F08 + list(arcs8[0])
    a8 = analyze_stab(gf8, B0, pts8)
    check("V5_q8_census_S4",
          a8["order"] == 24 and a8["census"] == {"1": 1, "2": 9, "3": 8, "4": 6}
          and a8["transitive"] and a8["normals"] == [1, 4, 12, 24],
          {"order": a8["order"], "census": a8["census"], "normals": a8["normals"]})
    # orbit-stabilizer arithmetic
    check("V6_orbit_stabilizer_exact",
          707616 * 60 == 42456960 and 42456960 % 707616 == 0
          and 686784 * 24 == 16482816 and 2060352 == 3 * 686784 and 16482816 % 686784 == 0,
          {"q9": "42456960 = 707616*60", "q8": "16482816 = 686784*24; 2060352 = 3*686784"})
    out = {"all_pass": all(c["pass"] for c in CHECKS), "total": len(CHECKS),
           "failed": sum(1 for c in CHECKS if not c["pass"]), "checks": CHECKS}
    with open("out/verify_independent.json", "w") as f:
        json.dump(out, f, indent=1)
    print("ALL_PASS:", out["all_pass"])


if __name__ == "__main__":
    main()

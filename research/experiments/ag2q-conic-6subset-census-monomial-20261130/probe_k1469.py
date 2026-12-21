#!/usr/bin/env python3
# K1469 probe: exhaustive conic 6-subset census of the monomial hyperovals M_d.
#
# Headline results (see PROOF.md):
#  * Theorem CN: for d in {2, 2^(h-1), q-2} the hyperoval M_d is a
#    "conic + nucleus" set: M_d = C_d u {n_d} with an explicit conic and
#    nucleus, giving the K1468-style collapse trichotomy with count
#    C(q+1,6). The d = q-2 family (conic XY+Z^2, nucleus P(0)) is new.
#  * Proposition M: the tau-mirror (d <-> 2^h/d) has an identical census.
#  * Census: EXHAUSTIVE for q = 8 (d=2,4,6), q = 16 (d=2,8,14),
#    q = 32 (d=2,4,6,8,16,30). Non-conic-nucleus d (4, 8, 6 at q=32) have
#    THOUSANDS of conic 6-subsets (conics meeting M_d in k = 6,7,8 points),
#    refuting the "no sporadic conic 6-subsets" extrapolation.
#
# Checks:
#  C1  q=8 census d in {2,4,6} (each: single conic k=9, total 84, identity)
#  C2  q=16 census d in {2,8,14}
#  C3  q=32 census d in {2,4,6,8,16,30}
#  C4  arc validity: no 3 collinear points of M_d (exhaustive triples)
#  C5  pentagon-collapse cross-check (D6c): collapse count == census total
#  C6  q=64 samples d in {2,32} (valid hyperovals only): only the
#      big-section conic (k=65) appears

import json
from itertools import combinations
from math import comb

PROBE_MOD = {3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1000011}

class GF:
    def __init__(self, h, mod):
        self.h = h; self.mod = mod; self.q = 1 << h
        self.logt = [0] * self.q
        self.expt = [0] * (2 * self.q)
        x = 1
        for i in range(self.q - 1):
            self.expt[i] = x
            self.logt[x] = i
            x <<= 1
            if x & self.q:
                x ^= mod
        for i in range(self.q - 1, 2 * self.q):
            self.expt[i] = self.expt[i - (self.q - 1)]
        assert self.expt[self.q - 1] == 1
    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.expt[self.logt[a] + self.logt[b]]
    def inv(self, a):
        assert a != 0
        return self.expt[(self.q - 1) - self.logt[a]]
    def pw(self, a, e):
        if a == 0:
            return 0
        return self.expt[(self.logt[a] * (e % (self.q - 1))) % (self.q - 1)]
    def rref_kernel(self, M):
        M = [row[:] for row in M]
        rows = len(M); cols = len(M[0])
        piv = []
        r = 0
        for c in range(cols):
            pr = None
            for rr in range(r, rows):
                if M[rr][c] != 0:
                    pr = rr; break
            if pr is None:
                continue
            M[r], M[pr] = M[pr], M[r]
            iv = self.inv(M[r][c])
            for cc in range(cols):
                M[r][cc] = self.mul(M[r][cc], iv)
            for rr in range(rows):
                if rr != r and M[rr][c] != 0:
                    f = M[rr][c]
                    for cc in range(cols):
                        M[rr][cc] ^= self.mul(f, M[r][cc])
            piv.append(c); r += 1
            if r == rows:
                break
        free = [c for c in range(cols) if c not in piv]
        basis = []
        for fc in free:
            v = [0] * cols
            v[fc] = 1
            for i, pc in enumerate(piv):
                v[pc] = M[i][fc]
            basis.append(v)
        return basis

F = None
def cross(a, b):
    return (F.mul(a[1], b[2]) ^ F.mul(a[2], b[1]),
            F.mul(a[2], b[0]) ^ F.mul(a[0], b[2]),
            F.mul(a[0], b[1]) ^ F.mul(a[1], b[0]))
def dot(a, b):
    return F.mul(a[0], b[0]) ^ F.mul(a[1], b[1]) ^ F.mul(a[2], b[2])
def norm_pt(p):
    for c in p:
        if c != 0:
            iv = F.inv(c)
            return tuple(F.mul(x, iv) for x in p)
    return p
def pt_eq(a, b):
    return cross(a, b) == (0, 0, 0)
def veronese(p):
    p = norm_pt(p)
    x, y, z = p
    return [F.mul(x, x), F.mul(y, y), F.mul(z, z), F.mul(x, y), F.mul(x, z), F.mul(y, z)]

def diag_points(quad):
    p1, p2, p3, p4 = quad
    X = cross(cross(p1, p2), cross(p3, p4))
    Y = cross(cross(p1, p3), cross(p2, p4))
    Zp = cross(cross(p1, p4), cross(p2, p3))
    return X, Y, Zp

def pentagon(S):
    deltas = []
    for i in range(5):
        Q = [S[j] for j in range(5) if j != i]
        X, Y, Zp = diag_points(Q)
        d = cross(X, Y)
        assert dot(d, Zp) == 0
        deltas.append(d)
    w = cross(deltas[0], deltas[1])
    for d in deltas:
        assert dot(d, w) == 0
    return norm_pt(w)

def points_M(d):
    pts = [(F.pw(t, d), t, 1) for t in range(F.q)]
    return pts, (1, 0, 0), (0, 1, 0)

def census(d):
    """fit the conic of every 5-subset of M_d; return
    ({conic key: k}, total = sum C(k,6), k-histogram)."""
    pts, INF, N = points_M(d)
    M = pts + [INF, N]
    rows = [veronese(p) for p in M]
    big = {}
    for cb in combinations(range(len(M)), 5):
        ker = F.rref_kernel([rows[i] for i in cb])
        assert len(ker) == 1
        v = norm_pt(tuple(ker[0]))
        k = 0
        for r in rows:
            s = 0
            for i in range(6):
                s ^= F.mul(v[i], r[i])
            if s == 0:
                k += 1
        if k >= 6:
            big[v] = k
    hist = {}
    for k in big.values():
        hist[k] = hist.get(k, 0) + 1
    total = sum(comb(k, 6) for k in big.values())
    return big, total, hist

CHECKS = []
def check(name, ok, details):
    CHECKS.append({"name": name, "status": "PASS" if ok else "FAIL", **details})
    print("PASS" if ok else "FAIL", name)

# conic identities (a1..a6 in row order X^2, Y^2, Z^2, XY, XZ, YZ)
X2YZ = (1, 0, 0, 0, 0, 1)    # d = 2^(h-1) section
XZY2 = (0, 1, 0, 0, 1, 0)    # d = 2 section
XYZ2 = (0, 0, 1, 1, 0, 0)    # d = q-2 section (XY + Z^2)

def run_census(h, d, expected_conic=None, expected_total=None):
    global F
    F = GF(h, PROBE_MOD[h])
    big, total, hist = census(d)
    good = True
    if expected_conic is not None:
        good = len(big) == 1 and big.get(expected_conic) == (1 << h) + 1
    if expected_total is not None:
        good = good and total == expected_total
    return {"total": total, "num_conics": len(big), "k_hist": dict(sorted(hist.items())),
            "expected_total": expected_total, "good": good,
            "conic_keys": [list(k) for k in sorted(big)] if len(big) <= 4 else None}

def collapse_count(h, d):
    """hexagons of M_d whose six pentagon points all coincide."""
    global F
    F = GF(h, PROBE_MOD[h])
    pts, INF, N = points_M(d)
    M = pts + [INF, N]
    collapsed = 0
    for cb in combinations(range(len(M)), 6):
        S = [M[i] for i in cb]
        pentas = [pentagon([S[j] for j in range(6) if j != i]) for i in range(6)]
        if all(pt_eq(pentas[0], w) for w in pentas[1:]):
            collapsed += 1
    return collapsed

def arc_ok(h, d):
    global F
    F = GF(h, PROBE_MOD[h])
    pts, INF, N = points_M(d)
    M = pts + [INF, N]
    for cb in combinations(range(len(M)), 3):
        l = cross(M[cb[0]], M[cb[1]])
        if l != (0, 0, 0) and dot(l, M[cb[2]]) == 0:
            return False
    return True

class LCG:
    def __init__(self, seed):
        self.s = seed & 0xFFFFFFFFFFFFFFFF
    def next(self):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) & 0xFFFFFFFFFFFFFFFF
        return self.s >> 33
    def below(self, n):
        return self.next() % n
    def sample_indices(self, n, k):
        pool = list(range(n))
        for i in range(k):
            j = i + self.below(n - i)
            pool[i], pool[j] = pool[j], pool[i]
        return pool[:k]

def main():
    ok = True
    # C1: q=8 exhaustive
    out = {}
    for d, exp_conic in ((2, XZY2), (4, X2YZ), (6, XYZ2)):
        r = run_census(3, d, exp_conic, comb(9, 6))
        out["q8_d%d" % d] = r
        ok = ok and r["good"]
    check("C1_q8_census", ok, out)

    # C2: q=16 exhaustive
    out = {}; ok = True
    for d, exp_conic in ((2, XZY2), (8, X2YZ), (14, XYZ2)):
        r = run_census(4, d, exp_conic, comb(17, 6))
        out["q16_d%d" % d] = r
        ok = ok and r["good"]
    check("C2_q16_census", ok, out)

    # C3: q=32 exhaustive
    out = {}; ok = True
    for d, exp_conic in ((2, XZY2), (16, X2YZ), (30, XYZ2)):
        r = run_census(5, d, exp_conic, comb(33, 6))
        out["q32_d%d" % d] = r
        ok = ok and r["good"]
    # mirror pair d=4 / d=8: identical censuses (Proposition M)
    r4 = run_census(5, 4)
    r8 = run_census(5, 8)
    out["q32_d4"] = r4
    out["q32_d8"] = r8
    ok = ok and (r4["k_hist"] == r8["k_hist"]) and (r4["total"] == r8["total"])
    # Segre d=6: record (no closed-form expectation)
    r6 = run_census(5, 6)
    out["q32_d6"] = r6
    check("C3_q32_census", ok, out)

    # C4: arc validity
    out = {}; ok = True
    for h, d in ((3, 2), (3, 4), (3, 6), (4, 2), (4, 8), (4, 14),
                 (5, 2), (5, 4), (5, 6), (5, 8), (5, 16), (5, 30)):
        good = arc_ok(h, d)
        out["q%d_d%d" % (1 << h, d)] = good
        ok = ok and good
    check("C4_arc_validity", ok, out)

    # C5: pentagon-collapse cross-check (D6c)
    out = {}; ok = True
    for h, d, exp in ((3, 2, comb(9, 6)), (3, 4, comb(9, 6)), (3, 6, comb(9, 6)),
                      (4, 2, comb(17, 6)), (4, 8, comb(17, 6)), (4, 14, comb(17, 6))):
        c = collapse_count(h, d)
        out["q%d_d%d" % (1 << h, d)] = {"collapsed": c, "expected": exp}
        ok = ok and c == exp
    check("C5_pentagon_collapse_crosscheck", ok, out)

    # C6: q=64 samples (valid d in {2, 32} only)
    out = {}; ok = True
    for d, exp_conic in ((2, XZY2), (32, X2YZ)):
        global F
        F = GF(6, PROBE_MOD[6])
        pts, INF, N = points_M(d)
        M = pts + [INF, N]
        rows = [veronese(p) for p in M]
        rng = LCG(0xC0FFEE123456789 ^ (d << 20))
        big = {}
        n = len(M)
        for _ in range(60000):
            cb = rng.sample_indices(n, 5)
            ker = F.rref_kernel([rows[i] for i in cb])
            v = norm_pt(tuple(ker[0]))
            k = 0
            for r in rows:
                s = 0
                for i in range(6):
                    s ^= F.mul(v[i], r[i])
                if s == 0:
                    k += 1
            if k >= 6:
                big[v] = k
        good = len(big) == 1 and big.get(exp_conic) == 65
        out["q64_d%d" % d] = {"num_conics": len(big),
                              "k_hist": dict(sorted({}.fromkeys([]).items())) if not big else
                              {kk: sum(1 for v in big.values() if v == kk) for kk in sorted(set(big.values()))},
                              "good": good}
        ok = ok and good
    check("C6_q64_samples", ok, out)

    res = {"kit": "K1469-probe", "checks": CHECKS,
           "all_pass": all(c["status"] == "PASS" for c in CHECKS)}
    with open("out/probe_k1469.json", "w") as f:
        json.dump(res, f, indent=1, sort_keys=True)
        f.write("\n")
    print("ALL_PASS" if res["all_pass"] else "SOME_FAIL")

if __name__ == "__main__":
    main()

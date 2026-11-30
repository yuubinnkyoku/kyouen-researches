#!/usr/bin/env python3
# K1468 probe: conic-trace hexagon classification for M_d, d in {2, 2^(h-1)}.
# Probe route: fully geometric pentagon machinery (diagonal points -> delta
# lines -> common point), first-moduli fields, log/exp tables.
#
# Claims exercised (see PROOF.md):
#  S1  conic sections: for d = 2^(h-1): {P(t)} u {N} on C: X^2+YZ (nucleus INF);
#      for d = 2: {P(t)} u {INF} on C': XZ+Y^2 (nucleus N); tangents concur at
#      the nucleus; the extra point is off the conic.
#  S2  Lemma BS (big sections, linear system): the kernel of
#      {F(P(t)) = 0 for all t} + {F(N) = 0} is 1-dimensional exactly for
#      d = 2^(h-1) (spanned by X^2+YZ), 0 otherwise; with F(INF) instead the
#      kernel is 1-dim exactly for d = 2 (spanned by XZ+Y^2); the full
#      (q+2)-point system always has kernel 0 (a conic has only q+1 points).
#  N0  q=4 edge: the unique hexagon (whole M_2) has pentagon set
#      {INF, N, 4 x Wn-type}, all distinct.
#  N1  exhaustive q=8 d=4: INF in S <=> six pentagon points NOT all INF;
#      INF not in S <=> all six = INF (collapse); INF in S: exactly one
#      pentagon point is INF, other five distinct, det6 != 0, hexagon itself
#      not co-conic; collapsed count = C(q+1,6).
#  N2  same, exhaustive q=16 d=8.
#  N3  mirror: exhaustive q=8 d=2 and q=16 d=2 with roles N <-> INF swapped.
#  N4  samples q=32 (d=16, d=2), q=64 (d=32, d=2), q=128 (d=64, d=2):
#      stratified hexagon patterns, same invariants.
#  N5  all 5-subsets of the conic section collapse at the nucleus
#      (q=4/8/16 exhaustive).

import json, sys
from itertools import combinations

# ---------------- field ----------------
# probe moduli (first modulus per degree; verify uses different ones)
PROBE_MOD = {3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1000011, 7: 0b10001001}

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
        assert self.expt[self.q - 1] == 1, "modulus not primitive"
    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.expt[self.logt[a] + self.logt[b]]
    def inv(self, a):
        assert a != 0
        return self.expt[(self.q - 1) - self.logt[a]]
    def pw(self, a, e):
        if e == 0:
            return 1 if a != 0 else 1  # 0^0 = 1 in our point formulas (t=0 rows)
        if a == 0:
            return 0
        return self.expt[(self.logt[a] * (e % (self.q - 1))) % (self.q - 1)]
    def det(self, M):
        M = [row[:] for row in M]
        n = len(M); d = 1
        for c in range(n):
            piv = None
            for r in range(c, n):
                if M[r][c] != 0:
                    piv = r; break
            if piv is None:
                return 0
            if piv != c:
                M[c], M[piv] = M[piv], M[c]
                d = self.mul(d, 1)  # row swap: sign unaffected in char 2
            inv = self.inv(M[c][c])
            d = self.mul(d, M[c][c])
            for r in range(n):
                if r != c and M[r][c] != 0:
                    f = self.mul(M[r][c], inv)
                    for cc in range(c, n):
                        M[r][cc] ^= self.mul(f, M[c][cc])
        return d
    def rref_kernel(self, M):
        """kernel basis of matrix M over GF (columns = unknowns)."""
        M = [row[:] for row in M]
        rows = len(M); cols = len(M[0]) if rows else 0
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
            inv = self.inv(M[r][c])
            for cc in range(cols):
                M[r][cc] = self.mul(M[r][cc], inv)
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

# ---------------- projective helpers ----------------
def cross(a, b):
    return (F.mul(a[1], b[2]) ^ F.mul(a[2], b[1]),
            F.mul(a[2], b[0]) ^ F.mul(a[0], b[2]),
            F.mul(a[0], b[1]) ^ F.mul(a[1], b[0]))
def dot(a, b):
    return F.mul(a[0], b[0]) ^ F.mul(a[1], b[1]) ^ F.mul(a[2], b[2])

def norm_pt(F, p):
    for c in p:
        if c != 0:
            inv = F.inv(c)
            return tuple(F.mul(x, inv) for x in p)
    return p
def pt_eq(a, b):
    return cross(a, b) == (0, 0, 0)

def conic_eval(coeffs, p):
    a1, a2, a3, a4, a5, a6 = coeffs
    x, y, z = p
    return (F.mul(a1, F.mul(x, x)) ^ F.mul(a2, F.mul(y, y)) ^ F.mul(a3, F.mul(z, z))
            ^ F.mul(a4, F.mul(x, y)) ^ F.mul(a5, F.mul(x, z)) ^ F.mul(a6, F.mul(y, z)))

def polar_B(coeffs):
    a1, a2, a3, a4, a5, a6 = coeffs
    return [[0, a4, a5], [a4, 0, a6], [a5, a6, 0]]

def nucleus(F, coeffs):
    B = polar_B(coeffs)
    ker = F.rref_kernel(B)
    assert len(ker) == 1, ("conic polar kernel not 1-dim", coeffs, ker)
    return norm_pt(F, tuple(ker[0]))

def veronese(F, p):
    p = norm_pt(F, p)
    x, y, z = p
    return [F.mul(x, x), F.mul(y, y), F.mul(z, z), F.mul(x, y), F.mul(x, z), F.mul(y, z)]

# ---------------- pentagon (probe route: diagonal lines) ----------------
def diag_points(F, quad):
    """three diagonal points of a 4-arc quad=(p1,p2,p3,p4)."""
    p1, p2, p3, p4 = quad
    X = cross(cross(p1, p2), cross(p3, p4))
    Y = cross(cross(p1, p3), cross(p2, p4))
    Zp = cross(cross(p1, p4), cross(p2, p3))
    return X, Y, Zp

def pentagon(F, S):
    """common point of the five delta(Q_i) of a 5-arc S (geometric route)."""
    deltas = []
    for i in range(5):
        Q = [S[j] for j in range(5) if j != i]
        X, Y, Zp = diag_points(F, Q)
        d = cross(X, Y)
        assert dot(d, Zp) == 0, "diagonal points not collinear (K1445 D')"
        assert d != (0, 0, 0)
        deltas.append(d)
    w = cross(deltas[0], deltas[1])
    assert w != (0, 0, 0), "delta lines coincide"
    for d in deltas:
        assert dot(d, w) == 0, "pentagon concurrence failed"
    return norm_pt(F, w)

# ---------------- M_d ----------------
def points_M(F, d):
    pts = [ (F.pw(t, d), t, 1) for t in range(F.q) ]
    INF = (1, 0, 0); N = (0, 1, 0)
    return pts, INF, N

def comb(n, k):
    from math import comb as _c
    return _c(n, k)

# ---------------- LCG for sampling ----------------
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

# ---------------- checks ----------------
CHECKS = []
def check(name, ok, details):
    CHECKS.append({"name": name, "status": "PASS" if ok else "FAIL", **details})
    if not ok:
        print("FAIL", name, details)
    else:
        print("PASS", name)

F = None  # set per check (module-level helpers use it)

def do_S1():
    ok = True
    det = {}
    for h in (3, 4, 5, 6, 7):
        global F
        F = GF(h, PROBE_MOD[h])
        q = F.q
        d = q // 2  # 2^(h-1)
        pts, INF, N = points_M(F, d)
        CX = (1, 0, 0, 0, 0, 1)   # X^2 + YZ
        bad = 0
        for t in range(q):
            if conic_eval(CX, pts[t]) != 0:
                bad += 1
        if conic_eval(CX, N) != 0:
            bad += 1
        if conic_eval(CX, INF) == 0:
            bad += 1
        nuc = nucleus(F, CX)
        if not pt_eq(nuc, INF):
            bad += 1
        # tangents through nucleus
        B = polar_B(CX)
        for t in range(q):
            tg = (dot((B[0][0], B[1][0], B[2][0]), pts[t]),
                  dot((B[0][1], B[1][1], B[2][1]), pts[t]),
                  dot((B[0][2], B[1][2], B[2][2]), pts[t]))
            if dot(tg, INF) != 0:
                bad += 1
        # mirror d=2
        CX2 = (0, 1, 0, 0, 1, 0)  # XZ + Y^2
        pts2, INF2, N2 = points_M(F, 2)
        for t in range(q):
            if conic_eval(CX2, pts2[t]) != 0:
                bad += 1
        if conic_eval(CX2, INF2) != 0:
            bad += 1
        if conic_eval(CX2, N2) == 0:
            bad += 1
        nuc2 = nucleus(F, CX2)
        if not pt_eq(nuc2, N2):
            bad += 1
        B2 = polar_B(CX2)
        for t in range(q):
            tg = (dot((B2[0][0], B2[1][0], B2[2][0]), pts2[t]),
                  dot((B2[0][1], B2[1][1], B2[2][1]), pts2[t]),
                  dot((B2[0][2], B2[1][2], B2[2][2]), pts2[t]))
            if dot(tg, N2) != 0:
                bad += 1
        det["q%d" % q] = bad
        ok = ok and bad == 0
    check("S1_conic_sections", ok, {"bad_counts": det})

def kernel_of(F, rows):
    return F.rref_kernel(rows)

def do_S2():
    ok = True
    det = {}
    grid = [(3, [2, 4]), (4, [2, 8]), (5, [2, 4, 8, 16]), (6, [2, 8, 32]), (7, [2, 4, 8, 16, 32, 64])]
    for h, ds in grid:
        global F
        F = GF(h, PROBE_MOD[h])
        q = F.q
        row = {}
        for d in ds:
            pts, INF, N = points_M(F, d)
            # system: F(P(t)) = 0 all t, plus one extra point
            base = []
            for t in range(q):
                x, y, z = pts[t]
                base.append([F.mul(x, x), F.mul(y, y), F.mul(z, z), F.mul(x, y), F.mul(x, z), F.mul(y, z)])
            sysN = base + [[0, 1, 0, 0, 0, 0]]           # F(N)=0
            sysI = base + [[1, 0, 0, 0, 0, 0]]           # F(INF)=0
            sysAll = base + [[0, 1, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0]]
            kN = kernel_of(F, sysN)
            kI = kernel_of(F, sysI)
            kA = kernel_of(F, sysAll)
            expN = 1 if d == q // 2 or (h == 2) else 0
            expI = 1 if d == 2 else 0
            good = (len(kN) == expN) and (len(kI) == expI) and (len(kA) == 0)
            # identify the expected generator when 1-dim
            if len(kN) == 1 and d == q // 2:
                v = norm_pt(F, tuple(kN[0]))
                good = good and v == (1, 0, 0, 0, 0, 1)
            if len(kI) == 1 and d == 2:
                v = norm_pt(F, tuple(kI[0]))
                good = good and v == (0, 1, 0, 0, 1, 0)
            row["d%d" % d] = {"kN": len(kN), "kI": len(kI), "kAll": len(kA), "good": good}
            ok = ok and good
        det["q%d" % q] = row
    check("S2_big_sections", ok, {"grid": det})

def analyze_hexagons(F, d, nucleus_pt, extra_pt, combos, collect_types=False):
    """For each 6-subset S of M_d (given as index combos):
    returns stats dict. collapse means all six pentagon points equal nucleus_pt."""
    pts, INF, N = points_M(F, d)
    M = pts + [INF, N]
    idx_extra = None
    for i, p in enumerate(M):
        if pt_eq(p, extra_pt):
            idx_extra = i
    collapsed = 0; with_extra = 0; bad = 0
    type_counts = {}
    for cb in combos:
        S = [M[i] for i in cb]
        has_extra = any(pt_eq(p, extra_pt) for p in S)
        pentas = []
        for i in range(6):
            S5 = [S[j] for j in range(6) if j != i]
            pentas.append(pentagon(F, S5))
        all_nuc = all(pt_eq(w, nucleus_pt) for w in pentas)
        if has_extra:
            with_extra += 1
            # exactly one pentagon point = nucleus, others distinct & != nucleus
            nuc_count = sum(1 for w in pentas if pt_eq(w, nucleus_pt))
            others = [w for w in pentas if not pt_eq(w, nucleus_pt)]
            distinct_others = all(not pt_eq(others[i], others[j]) for i in range(5) for j in range(i + 1, 5))
            d6 = F.det([veronese(F, w) for w in pentas])
            d6_hex = F.det([veronese(F, p) for p in S])
            good = (nuc_count == 1) and distinct_others and d6 != 0 and d6_hex != 0 and not all_nuc
            if not good:
                bad += 1
            if collect_types:
                key = tuple(sorted(("INF" if pt_eq(w, INF) else
                                    "N" if pt_eq(w, N) else "W") for w in pentas))
                type_counts[key] = type_counts.get(key, 0) + 1
        else:
            if all_nuc:
                collapsed += 1
            else:
                bad += 1
            d6 = F.det([veronese(F, w) for w in pentas])
            if d6 != 0:
                bad += 1
    return {"collapsed": collapsed, "with_extra": with_extra, "bad": bad, "types": type_counts}

def do_N0():
    global F
    # q=4: use GF(4) with modulus x^2+x+1
    F = GF2q4()
    pts, INF, N = points_M(F, 2)
    M = pts + [INF, N]
    assert len(M) == 6
    pentas = [pentagon(F, [M[j] for j in range(6) if j != i]) for i in range(6)]
    n_inf = sum(1 for w in pentas if pt_eq(w, INF))
    n_n = sum(1 for w in pentas if pt_eq(w, N))
    distinct = all(not pt_eq(pentas[i], pentas[j]) for i in range(6) for j in range(i + 1, 6))
    d6 = F.det([veronese(F, w) for w in pentas])
    ok = (n_inf == 1) and (n_n == 1) and distinct and d6 != 0
    check("N0_q4_edge", ok, {"INF_count": n_inf, "N_count": n_n, "distinct": distinct, "det6_nonzero": d6 != 0})

class GF2q4(GF):
    def __init__(self):
        # x^2+x+1 = 0b111
        h = 2; mod = 0b111
        self.h = h; self.mod = mod; self.q = 4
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

def do_N1():
    global F
    F = GF(3, PROBE_MOD[3])
    q = F.q; d = 4
    pts, INF, N = points_M(F, d)
    M = pts + [INF, N]
    combos = list(combinations(range(len(M)), 6))
    stats = analyze_hexagons(F, d, INF, INF, combos, collect_types=True)
    exp_collapsed = comb(q + 1, 6)
    ok = (stats["bad"] == 0) and (stats["collapsed"] == exp_collapsed) and (stats["with_extra"] == len(combos) - exp_collapsed)
    check("N1_q8_d4_exhaustive", ok,
          {"hexagons": len(combos), "collapsed": stats["collapsed"], "expected_collapsed": exp_collapsed,
           "with_INF": stats["with_extra"], "bad": stats["bad"], "types": {str(k): v for k, v in stats["types"].items()}})

def do_N2():
    global F
    F = GF(4, PROBE_MOD[4])
    q = F.q; d = 8
    pts, INF, N = points_M(F, d)
    M = pts + [INF, N]
    combos = list(combinations(range(len(M)), 6))
    stats = analyze_hexagons(F, d, INF, INF, combos)
    exp_collapsed = comb(q + 1, 6)
    ok = (stats["bad"] == 0) and (stats["collapsed"] == exp_collapsed)
    check("N2_q16_d8_exhaustive", ok,
          {"hexagons": len(combos), "collapsed": stats["collapsed"], "expected_collapsed": exp_collapsed,
           "with_INF": stats["with_extra"], "bad": stats["bad"]})

def do_N3():
    global F
    out = {}
    ok = True
    for h in (3, 4):
        F = GF(h, PROBE_MOD[h])
        q = F.q; d = 2
        pts, INF, N = points_M(F, d)
        M = pts + [INF, N]
        combos = list(combinations(range(len(M)), 6))
        stats = analyze_hexagons(F, d, N, N, combos)
        exp_collapsed = comb(q + 1, 6)
        good = (stats["bad"] == 0) and (stats["collapsed"] == exp_collapsed)
        ok = ok and good
        out["q%d" % q] = {"hexagons": len(combos), "collapsed": stats["collapsed"],
                          "expected": exp_collapsed, "with_N": stats["with_extra"], "bad": stats["bad"]}
    check("N3_mirror_d2", ok, out)

def do_N4():
    global F
    out = {}
    ok = True
    plan = [(5, 16, 1200), (5, 2, 1200), (6, 32, 400), (6, 2, 400), (7, 64, 150), (7, 2, 150)]
    for h, d, nsamp in plan:
        F = GF(h, PROBE_MOD[h])
        q = F.q
        pts, INF, N = points_M(F, d)
        M = pts + [INF, N]
        nuc = INF if d == q // 2 else N
        extra = nuc
        rng = LCG(0x9E3779B97F4A7C15 ^ (q * 131071 + d))
        combos = []
        # stratified: half without extra point, half with (mix of 5f+extra and 4f+extra+other)
        for i in range(nsamp):
            if i % 2 == 0:
                # avoid extra: sample 6 from the other q+1 points
                pool = [j for j, p in enumerate(M) if not pt_eq(p, extra)]
                idx = rng.sample_indices(len(pool), 6)
                combos.append(tuple(pool[j] for j in idx))
            else:
                # include extra + 5 others (half of these also include the other special point)
                other = N if pt_eq(extra, INF) else INF
                oi = next(j for j, p in enumerate(M) if pt_eq(p, other))
                if (i // 2) % 2 == 0:
                    pool = [j for j, p in enumerate(M) if not pt_eq(p, extra)]
                    k5 = 5
                else:
                    pool = [j for j, p in enumerate(M) if not pt_eq(p, extra) and j != oi]
                    k5 = 4
                idx = rng.sample_indices(len(pool), k5)
                cb = [pool[j] for j in idx]
                if k5 == 4:
                    cb.append(oi)
                eidx = next(j for j, p in enumerate(M) if pt_eq(p, extra))
                cb.append(eidx)
                combos.append(tuple(cb))
        stats = analyze_hexagons(F, d, nuc, extra, combos)
        good = stats["bad"] == 0 and stats["collapsed"] + stats["with_extra"] == len(combos)
        ok = ok and good
        out["q%d_d%d" % (q, d)] = {"samples": len(combos), "collapsed_expected_INFfree": stats["collapsed"],
                                   "with_extra": stats["with_extra"], "bad": stats["bad"]}
    check("N4_samples", ok, out)

def do_N5():
    global F
    out = {}
    ok = True
    for h in (2, 3, 4):
        if h == 2:
            F = GF2q4(); d = 2; nuc = INF_ = None
        else:
            F = GF(h, PROBE_MOD[h])
        q = F.q
        for d in (2, q // 2):
            pts, INF, N = points_M(F, d)
            if d == q // 2:
                section = pts + [N]; nuc = INF
            else:
                section = pts + [INF]; nuc = N
            subs = list(combinations(range(len(section)), 5))
            bad = 0
            for cb in subs:
                S5 = [section[i] for i in cb]
                w = pentagon(F, S5)
                if not pt_eq(w, nuc):
                    bad += 1
            good = bad == 0
            ok = ok and good
            out["q%d_d%d" % (q, d)] = {"subsets": len(subs), "bad": bad}
    check("N5_section_5subsets_collapse", ok, out)

def main():
    INF_G = (1, 0, 0); N_G = (0, 1, 0)
    do_S1()
    do_S2()
    do_N0()
    do_N1()
    do_N2()
    do_N3()
    do_N4()
    do_N5()
    res = {"kit": "K1468-probe", "checks": CHECKS,
           "all_pass": all(c["status"] == "PASS" for c in CHECKS)}
    with open("out/probe_k1468.json", "w") as f:
        json.dump(res, f, indent=1, sort_keys=True)
        f.write("\n")
    print("ALL_PASS" if res["all_pass"] else "SOME_FAIL")

if __name__ == "__main__":
    main()

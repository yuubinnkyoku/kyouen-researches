#!/usr/bin/env python3
# K1472 probe: structure of the sporadic conic 6-subsets of M_d at q = 32.
#
# K1469 recorded (exhaustively, q <= 32) that the non-conic+nucleus
# hyperovals M_4, M_8 (translation class i = 2 of h = 5) and M_6 (Segre)
# at q = 32 have thousands of conic 6-subsets but left their structure
# open.  This kit establishes:
#
#  * Lemma SY (machine-supported, proof in PROOF.md): the multiplicative
#    collineation sigma_lambda(x,y,z) = (lambda^d x, lambda y, z) fixes
#    M_d for EVERY d, so the sporadic conic sets are C_{q-1}-invariant.
#  * Corollary DIV31 (proof in PROOF.md; machine asserts): at q = 32
#    (q-1 = 31 prime) every recorded sporadic conic has orbit size
#    exactly 31, so each census bin count is divisible by 31:
#    d=4/8: k=6: 21824 = 704*31, k=7: 992 = 32*31, k=8: 620 = 20*31;
#    d=6:   k=6: 16368 = 528*31, k=7: 1023 = 33*31, k=8: 930 = 30*31.
#  * Proposition V (d = 4, q = 32; proof of the bijection in PROOF.md,
#    both directions machine-verified EXHAUSTIVELY): the conics C with
#    |C n M_4| = 8 are in bijection with the 8-subsets T c GF(32) whose
#    elementary symmetric functions satisfy e1 = e2 = e5 = 0
#    (equivalently prod_{t in T}(x + t) has support in {0,1,2,4,5,8}),
#    via  g(t) = F(t^4, t, 1) = prod_{t in T}(t + u)  (monic, degree 8);
#    moreover e6 != 0 (N not on C) for every such T.  The bijection is
#    verified in both directions: (a) every k=8 census conic's T-set
#    satisfies e1 = e2 = e5 = 0 with coefficient match, and (b) a full
#    independent enumeration of ALL C(32,8) = 10,518,300 8-subsets finds
#    exactly 620 sets with e1 = e2 = e5 = 0 and their conic keys are
#    exactly the 620 census keys of K1469.
#  * Enrichment statistic (finite observation, q = 32): the fraction of
#    affine 5-subsets {P(t)} whose conic meets M_d in >= 6 points is
#    100% for the conic+nucleus d = 2 and far above the "random sparse
#    polynomial" model for d = 4 and d = 6.
#
# Checks:
#  S1  q=32 census d in {4, 8, 6} reproduces the published K1469
#      histograms exactly.
#  S2  C_31-orbit structure: closure of every sporadic census under all
#      31 sigma_lambda, all orbit sizes 31, orbit counts per bin, plus
#      the Frobenius-combined orbit counts.
#  S3  Proposition V, necessary direction (620 conics -> T -> e's).
#  S4  Proposition V, sufficiency + count (independent enumeration of
#      all 10,518,300 8-subsets -> exactly the 620 census keys).
#  S5  enrichment statistic d in {2, 4, 6}.
#
# GF route: first irreducible modulus (0b100101 for h = 5), log/exp
# tables, Veronese-kernel conic fitting (as in K1469 probe).
# verify_k1472.py is fully independent (second primitive modulus,
# carryless arithmetic, sparse-g fitting route).

import json
import time
from itertools import combinations
from math import comb

PROBE_MOD = {5: 0b100101}
MODS = {4: 0b10011, 6: 0b1000011, 7: 0b10000011}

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

def veronese_key(p):
    # normalized conic-coefficient row (X^2, Y^2, Z^2, XY, XZ, YZ)
    x, y, z = p
    v = [F.mul(x, x), F.mul(y, y), F.mul(z, z), F.mul(x, y), F.mul(x, z), F.mul(y, z)]
    for c in v:
        if c != 0:
            iv = F.inv(c)
            return [F.mul(t, iv) for t in v]
    return v

def points_M(d):
    pts = [(F.pw(t, d), t, 1) for t in range(F.q)]
    return pts, (1, 0, 0), (0, 1, 0)

def census(d):
    pts, INF, N = points_M(d)
    M = pts + [INF, N]
    rows = [veronese_key(p) for p in M]
    big = {}
    for cb in combinations(range(len(M)), 5):
        ker = F.rref_kernel([rows[i] for i in cb])
        assert len(ker) == 1
        v = ker[0]
        k = 0
        for r in rows:
            s = 0
            for i in range(6):
                s ^= F.mul(v[i], r[i])
            if s == 0:
                k += 1
        if k >= 6:
            # normalize like K1469 (first nonzero coordinate = 1)
            v = list(v)
            for i in range(6):
                if v[i] != 0:
                    iv = F.inv(v[i])
                    v = [F.mul(t, iv) for t in v]
                    break
            big[tuple(v)] = k
    hist = {}
    for k in big.values():
        hist[k] = hist.get(k, 0) + 1
    total = sum(comb(k, 6) for k in big.values())
    return big, total, hist

# --- Lemma SY machinery -------------------------------------------------
# sigma_lambda(x,y,z) = (lambda^d x, lambda y, z); image conic defined by
# F'(X,Y,Z) = F(lambda^{-d} X, lambda^{-1} Y, Z).  Key order
# (X^2, Y^2, Z^2, XY, XZ, YZ) -> (a l^{-2d}, e l^{-2}, g0, b l^{-(d+1)},
# c l^{-d}, f l^{-1}), then renormalized.
def sigma_lambda_key(key, d, lm1, lm1d, lm12, lm1dd1, lm2d):
    a, e, g0, b, c, f = key
    v = [F.mul(a, lm2d), F.mul(e, lm12), g0,
         F.mul(b, lm1dd1), F.mul(c, lm1d), F.mul(f, lm1)]
    for i in range(6):
        if v[i] != 0:
            iv = F.inv(v[i])
            return tuple(F.mul(t, iv) for t in v)
    return tuple(v)

def frob_key(key):
    return tuple(F.pw(t, 2) for t in key)

def orbit_analysis(big, d):
    lams = list(range(1, F.q))
    # per-lambda scale factors for the key transform
    scales = []
    for l in lams:
        i1 = F.inv(l)
        idd = F.inv(F.pw(l, d))       # lambda^{-d}
        i2 = F.mul(i1, i1)           # lambda^{-2}
        i2d = F.mul(idd, idd)        # lambda^{-2d}
        iddd = F.mul(i1, idd)        # lambda^{-(d+1)}
        scales.append((i1, idd, i2, i2d, iddd))
    # closure + orbit sizes
    reps = {}
    orbit_sizes = {}
    for key in big:
        if key in reps:
            continue
        orb = {key}
        frontier = [key]
        while frontier:
            nxt = []
            for kk in frontier:
                for (i1, idd, i2, i2d, iddd) in scales:
                    a, e, g0, b, c, f = kk
                    v = [F.mul(a, i2d), F.mul(e, i2), g0,
                         F.mul(b, iddd), F.mul(c, idd), F.mul(f, i1)]
                    for i in range(6):
                        if v[i] != 0:
                            iv = F.inv(v[i])
                            v = [F.mul(t, iv) for t in v]
                            break
                    v = tuple(v)
                    if v not in orb:
                        orb.add(v)
                        nxt.append(v)
            frontier = nxt
        mn = min(orb)
        for kk in orb:
            reps[kk] = mn
            orbit_sizes[kk] = len(orb)
    # per-k orbit counts
    per_k = {}
    for key, k in big.items():
        per_k.setdefault(k, set()).add(reps[key])
    orbit_counts = {k: len(s) for k, s in sorted(per_k.items())}
    all_sizes = sorted(set(orbit_sizes.values()))
    # Frobenius-combined orbits on the C_31 representatives
    lam_reps = sorted(set(reps.values()))
    rep_index = {r: i for i, r in enumerate(lam_reps)}
    parent = list(range(len(lam_reps)))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            parent[max(rx, ry)] = min(rx, ry)
    for r in lam_reps:
        i = rep_index[r]
        for _ in range(F.h):
            r2 = frob_key(r)
            r2 = reps[r2]
            union(i, rep_index[r2])
            r = r2
    combined = {}
    for r in lam_reps:
        root = find(rep_index[r])
        combined.setdefault(root, []).append(r)
    comb_per_k = {}
    for root, rs in combined.items():
        ks = {big[r] for r in rs}
        assert len(ks) == 1
        comb_per_k.setdefault(big[rs[0]], 0)
        comb_per_k[big[rs[0]]] += 1
    return {"orbit_counts": orbit_counts, "all_orbit_sizes": all_sizes,
            "combined_orbit_counts": dict(sorted(comb_per_k.items())),
            "lam_reps": lam_reps}

# --- Proposition V machinery (d = 4) ------------------------------------
def eval_conic_on_M(key, d):
    """k and T = {t : P(t) on C} for conic key (a, e, g0, b, c, f)."""
    a, e, g0, b, c, f = key
    T = []
    for t in range(F.q):
        td = F.pw(t, d)
        g = F.mul(a, F.pw(t, 2 * d))
        g ^= F.mul(b, F.pw(t, d + 1))
        g ^= F.mul(c, td)
        g ^= F.mul(e, F.pw(t, 2))
        g ^= F.mul(f, t)
        g ^= g0
        if g == 0:
            T.append(t)
    # INF: (1,0,0) -> a ; N: (0,1,0) -> e
    return T, (a == 0), (e == 0)

def elementary_symmetric(T):
    """ascending coefficient list of prod_{t in T}(x + t);
    poly[i] = coeff of x^i, so e_j = poly[len(T)-j]."""
    poly = [1]
    for t in T:
        new = [0] * (len(poly) + 1)
        for i, coef in enumerate(poly):
            new[i] ^= F.mul(coef, t)
            new[i + 1] ^= coef
        poly = new
    return poly

def vieta_check(big, d=4):
    res = {"num_k8": 0, "e_cond_ok": True, "coeff_match_ok": True,
           "e6_nonzero_ok": True}
    for key, k in big.items():
        if k != 2 * d:
            continue
        res["num_k8"] += 1
        T, inf_on, n_on = eval_conic_on_M(key, d)
        assert not inf_on and len(T) == 2 * d
        poly = elementary_symmetric(T)
        # poly[i] = coeff of x^i (ascending), e_j = poly[8-j]
        e1, e2, e3, e4 = poly[7], poly[6], poly[5], poly[4]
        e5, e6, e7, e8 = poly[3], poly[2], poly[1], poly[0]
        a, e, g0, b, c, f = key
        if not (e1 == 0 and e2 == 0 and e5 == 0):
            res["e_cond_ok"] = False
        if not (b == e3 and c == e4 and e == e6 and f == e7 and g0 == e8):
            res["coeff_match_ok"] = False
        if e6 == 0:
            res["e6_nonzero_ok"] = False
    return res

def enumerate_T_sets():
    """all 8-subsets T of GF(32) with e1 = e2 = e5 = 0 (EXHAUSTIVE)."""
    LOG = F.logt; EXP = F.expt
    found = []
    elems = tuple(range(F.q))
    for T in combinations(elems, 8):
        a, b, c, dd, ee, ff, gg, hh = T
        s = a ^ b ^ c ^ dd ^ ee ^ ff ^ gg ^ hh
        if s != 0:
            continue
        # e2
        s2 = 0
        for i in range(8):
            ti = T[i]
            if ti == 0:
                continue
            li = LOG[ti]
            for j in range(i + 1, 8):
                tj = T[j]
                if tj:
                    s2 ^= EXP[li + LOG[tj]]
        if s2 != 0:
            continue
        # e5 (coefficient of x^3): full product
        poly = elementary_symmetric(list(T))
        if poly[3] == 0:  # e5
            found.append(list(T))
    return found

CHECKS = []
def check(name, ok, details):
    CHECKS.append({"name": name, "status": "PASS" if ok else "FAIL", **details})
    print(("PASS" if ok else "FAIL"), name, flush=True)

# --- Theorem F machinery: affine 3-flats of GF(32) -----------------------
def enumerate_subspaces():
    """all 3-dimensional GF(2)-subspaces of GF(32), as frozensets."""
    seen = set()
    subs = []
    nz = list(range(1, F.q))
    for i, a in enumerate(nz):
        for b in nz[i + 1:]:
            ab = a ^ b
            for c in nz:
                if c <= b:
                    continue
                if c in (a, b, ab):
                    continue
                span = set()
                for x in (0, a, b, ab):
                    for y in (0, c):
                        span.add(x ^ y)
                fs = frozenset(span)
                if fs not in seen:
                    seen.add(fs)
                    subs.append(fs)
    return subs

def subspace_poly(U):
    """ascending coefficients of prod_{u in U}(x + u) (linearized, degree 8)."""
    poly = [1]
    for u in sorted(U):
        new = [0] * (len(poly) + 1)
        for i, coef in enumerate(poly):
            new[i] ^= F.mul(coef, u)
            new[i + 1] ^= coef
        poly = new
    return poly

def eval_poly_asc(poly, v):
    s = 0
    for i, coef in enumerate(poly):
        if coef:
            s ^= F.mul(coef, F.pw(v, i))
    return s

def flats_theorem(big):
    """Theorem F, both directions, EXHAUSTIVE.
    (a) every affine 3-flat (coset v+U, U 3-dim) gives, via
        g(x) = P_U(x) + P_U(v), a conic key that lies in the census k=8
        bin (so k = 8 for every flat);
    (b) every k=8 census conic's affine root set T is an affine 3-flat
        (closure check)."""
    subs = enumerate_subspaces()
    num_subs = len(subs)
    census_k8 = {k for k, v in big.items() if v == 8}
    flat_keys = set()
    a2_zero = 0
    for U in subs:
        pU = subspace_poly(U)   # ascending; pU[8]=1, pU[0]=0
        if pU[2] == 0:
            a2_zero += 1
        covered = set()
        for v in range(F.q):
            if v in covered:
                continue
            coset = frozenset(v ^ u for u in U)
            covered |= coset
            pv = eval_poly_asc(pU, v)
            # g(x) = x^8 + pU[4] x^4 + pU[2] x^2 + pU[1] x + pv
            # key (a, e, g0, b, c, f) = (1, pU[2], pv, 0, pU[4], pU[1])
            flat_keys.add((1, pU[2], pv, 0, pU[4], pU[1]))
    suff_ok = flat_keys == census_k8 and len(flat_keys) == 620
    # necessary direction
    is_flat_ok = True
    for key in census_k8:
        T, inf_on, n_on = eval_conic_on_M(key, 4)
        v0 = T[0]
        U = frozenset(t ^ v0 for t in T)
        if 0 not in U or len(U) != 8:
            is_flat_ok = False
            continue
        for x in U:
            for y in U:
                if (x ^ y) not in U:
                    is_flat_ok = False
                    break
    return {"num_subspaces": num_subs, "num_flats": len(flat_keys),
            "a2_zero_subspaces": a2_zero, "flat_keys_eq_census_k8": suff_ok,
            "all_k8_T_are_flats": is_flat_ok}

def main():
    global F
    t0 = time.time()
    F = GF(5, PROBE_MOD[5])
    ok_all = True

    # S1: census reproduction (published K1469 numbers)
    out = {}; ok = True
    published = {4: {"6": 21824, "7": 992, "8": 620},
                  8: {"6": 21824, "7": 992, "8": 620},
                  6: {"6": 16368, "7": 1023, "8": 930}}
    censuses = {}
    for d in (4, 8, 6):
        big, total, hist = census(d)
        censuses[d] = big
        h = {str(k): v for k, v in sorted(hist.items())}
        good = h == published[d] and total == (46128 if d != 6 else 49569)
        out["q32_d%d" % d] = {"k_hist": h, "total": total, "good": good}
        ok = ok and good
    check("S1_census_reproduction", ok, out)

    # S2: orbit structure under Lemma SY
    out = {}; ok = True
    expected_orbits = {4: {6: 704, 7: 32, 8: 20},
                       8: {6: 704, 7: 32, 8: 20},
                       6: {6: 528, 7: 33, 8: 30}}
    for d in (4, 8, 6):
        r = orbit_analysis(censuses[d], d)
        good = r["all_orbit_sizes"] == [31] and r["orbit_counts"] == expected_orbits[d]
        out["q32_d%d" % d] = {"all_orbit_sizes": r["all_orbit_sizes"],
                              "orbit_counts": {str(k): v for k, v in r["orbit_counts"].items()},
                              "combined_orbit_counts": {str(k): v for k, v in r["combined_orbit_counts"].items()},
                              "good": good}
        if d == 4:
            out["q32_d4"]["k8_lam_reps"] = [list(r) for r in r["lam_reps"] if censuses[d][r] == 8]
        if d == 6:
            out["q32_d6"]["k8_lam_reps"] = [list(r) for r in r["lam_reps"] if censuses[d][r] == 8]
        ok = ok and good
    check("S2_orbit_structure", ok, out)

    # S3: Proposition V, necessary direction (d = 4); strengthened: for
    # every k=8 conic also b = e3 = 0 (g is a shifted LINEARIZED
    # polynomial, support {0,1,2,4,8}).
    res = vieta_check(censuses[4], 4)
    b_zero_ok = all(k[3] == 0 for k, v in censuses[4].items() if v == 8)
    ok = (res["num_k8"] == 620 and res["e_cond_ok"]
          and res["coeff_match_ok"] and res["e6_nonzero_ok"] and b_zero_ok)
    check("S3_vieta_necessary", ok,
          {"num_k8": res["num_k8"], "e_cond_ok": res["e_cond_ok"],
           "coeff_match_ok": res["coeff_match_ok"], "e6_nonzero_ok": res["e6_nonzero_ok"],
           "b_zero_ok": b_zero_ok})

    # S4: Proposition V, sufficiency + independent count
    t1 = time.time()
    Tsets = enumerate_T_sets()
    enum_time = round(time.time() - t1, 1)
    keys_from_T = set()
    e6_nonzero_all = True
    for T in Tsets:
        poly = elementary_symmetric(T)
        # poly[i] = coeff of x^i (ascending): e3=poly[5], e4=poly[4],
        # e6=poly[2], e7=poly[1], e8=poly[0]
        e3, e4, e6, e7, e8 = poly[5], poly[4], poly[2], poly[1], poly[0]
        if e6 == 0:
            e6_nonzero_all = False
        key = (1, e6, e8, e3, e4, e7)  # (X^2, Y^2, Z^2, XY, XZ, YZ)
        keys_from_T.add(key)
    census_k8 = {k for k, v in censuses[4].items() if v == 8}
    ok = (len(Tsets) == 620 and keys_from_T == census_k8
          and len(keys_from_T) == 620 and e6_nonzero_all)
    print("  T-enumeration seconds:", enum_time)
    check("S4_vieta_sufficient_count", ok,
          {"num_T_sets": len(Tsets), "keys_match_census": keys_from_T == census_k8,
           "e6_nonzero_all": e6_nonzero_all})

    # S5: enrichment statistic
    out = {}; ok = True
    for d in (2, 4, 6):
        pts, INF, N = points_M(d)
        M = pts + [INF, N]
        rows = [veronese_key(p) for p in M]
        bigd = censuses.get(d)
        if bigd is None:
            bigd, _, _ = census(d)
        hit = 0
        tot = 0
        for cb in combinations(range(F.q), 5):
            tot += 1
            ker = F.rref_kernel([rows[i] for i in cb])
            v = ker[0]
            vv = list(v)
            for i in range(6):
                if vv[i] != 0:
                    iv = F.inv(vv[i])
                    vv = [F.mul(t, iv) for t in vv]
                    break
            if tuple(vv) in bigd:
                hit += 1
        frac = hit / tot
        out["q32_d%d" % d] = {"affine_5subsets": tot, "with_k_ge_6": hit,
                              "fraction": round(frac, 6)}
    model = 1.0 - (31.0 / 32.0) ** 27
    out["random_model"] = round(model, 6)
    check("S5_enrichment", ok, out)

    # S7: subspace survey h in {4,5,6,7}: number of 3-dim subspaces,
    # how many have a vanishing x^2 coefficient in the subspace
    # polynomial (k=9 prediction), flat counts.
    out = {}; ok = True
    for h in (4, 5, 6, 7):
        Fh = GF(h, PROBE_MOD.get(h) or MODS[h])
        saved = F
        globals()['F'] = Fh
        subs = enumerate_subspaces()
        a2z = 0
        for U in subs:
            if subspace_poly(U)[2] == 0:
                a2z += 1
        n = len(subs)
        out["q%d" % (1 << h)] = {"subspaces_3dim": n, "a2_zero": a2z,
                                "flats": n * (1 << (h - 3)),
                                "a2_nonzero": n - a2z}
        globals()['F'] = saved
        ok = ok and n > 0
    check("S7_subspace_survey", ok, out)

    # S6: Theorem F (affine 3-flats <-> k=8 conics at d=4), both directions
    fr = flats_theorem(censuses[4])
    ok = (fr["num_subspaces"] == 155 and fr["num_flats"] == 620
          and fr["a2_zero_subspaces"] == 0 and fr["flat_keys_eq_census_k8"]
          and fr["all_k8_T_are_flats"])
    check("S6_flats_theorem", ok, fr)

    result = {"all_pass": all(c["status"] == "PASS" for c in CHECKS),
              "checks": CHECKS, "kit": "K1472-probe"}
    with open("out/probe_k1472.json", "w") as f:
        json.dump(result, f, indent=1, sort_keys=True)
    print("all_pass", result["all_pass"], "elapsed", round(time.time() - t0, 1))

if __name__ == "__main__":
    main()

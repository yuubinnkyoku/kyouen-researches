#!/usr/bin/env python3
# K1472 verify: fully independent verification of the sporadic conic
# structure at q = 32 (Lemma SY orbits, Proposition V, Theorem F).
#
# Independence from probe_k1472.py:
#  * GF(32) via a SECOND primitive irreducible modulus, found by runtime
#    search (the probe uses the first, 0b100101);
#  * arithmetic by carryless shift-XOR multiplication (the full 32x32
#    table is built from it) and Fermat inverses, no log/exp tables;
#  * conic fitting by the sparse-g linear system in the unknowns
#    (a, b, c, e, f, g0) with rows [t^{2d}, t^{d+1}, t^d, t^2, t, 1]
#    (the probe fits the Veronese kernel);
#  * kernel by a freshly written elimination with a different pivot
#    scan (last nonzero column first);
#  * subspaces enumerated from reduced echelon bases (the probe spans
#    element triples);
#  * T-set enumeration and Vieta coefficients recomputed with the
#    carryless field.
#
# Checks (all values must reproduce the probe / published numbers):
#  V1  d=4 census: k-hist {6:21824, 7:992, 8:620}, total 46128.
#  V2  d=6 census: k-hist {6:16368, 7:1023, 8:930}, total 49569.
#  V3  Lemma SY orbits: every census bin of d=4 and d=6 is closed under
#      all 31 sigma_lambda, every orbit has size 31, orbit counts
#      704/32/20 (d=4) and 528/33/30 (d=6); tau-mirror: the image keys
#      of the d=4 census under tau(x,y,z)=(y,x,z) evaluated on M_8 give
#      the identical histogram.
#  V4  Proposition V necessary direction (d=4, k=8): e1 = e2 = e3 = e5 =
#      0, e6 != 0, coefficient match, for all 620.
#  V5  Proposition V sufficiency: the full enumeration of all
#      C(32,8) = 10,518,300 8-subsets finds exactly 620 sets with
#      e1 = e2 = e5 = 0 and their conic keys are exactly the census
#      k=8 keys.
#  V6  Theorem F: 155 3-dim subspaces (echelon enumeration), 620 affine
#      flats, flat conic keys == census k=8 keys, every census k=8
#      T-set is a flat, a2 = 0 for none of the 155.
#  V7  subspace survey h in {4,5,6,7}: a2 = 0 for 0/0/9/127 of the
#      15/155/1395/11811 3-dim subspaces.

import json
from itertools import combinations
from math import comb

# ---------- carryless GF(2^h) with runtime-searched modulus ----------

def c_mulx(a, b, h, mod):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> h & 1:
            a ^= mod
    return r

def find_primitive_moduli(h):
    """primitive irreducible degree-h moduli over F2, in search order.

    Candidate f (degree h, constant term 1): x = 2 has multiplicative
    order exactly 2^h - 1 mod f, i.e. x^n == 1 (n = 2^h - 1) and
    x^(n/p) != 1 for every prime p | n.  Order n forces f irreducible
    (reducible f = g1 g2 gives ord | lcm(2^deg(g1)-1, 2^deg(g2)-1)
    < 2^h - 1)."""
    out = []
    top = 1 << h
    n = top - 1
    pdiv = prime_divisors(n)
    for mod in range(top + 1, 2 * top, 2):
        if mod & 1 == 0:
            continue
        y = 1
        for _ in range(n):
            y = c_mulx(y, 2, h, mod)
        if y != 1:
            continue
        ok = True
        for p in pdiv:
            y = 1
            for _ in range(n // p):
                y = c_mulx(y, 2, h, mod)
            if y == 1:
                ok = False
                break
        if ok:
            out.append(mod)
        if len(out) >= 2:
            return out
    raise RuntimeError("no primitive moduli found for h=%d" % h)

def prime_divisors(n):
    out = []
    m = n
    p = 2
    while p * p <= m:
        if m % p == 0:
            out.append(p)
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        out.append(m)
    return out

class CGF:
    """GF(2^h) with carryless multiplication and Fermat inverses."""
    def __init__(self, h, mod):
        self.h = h; self.mod = mod; self.q = 1 << h
        q = self.q
        self.tab = [[c_mulx(a, b, h, mod) for b in range(q)] for a in range(q)]
    def mul(self, a, b):
        return self.tab[a][b]
    def inv(self, a):
        assert a != 0
        n = self.q - 2
        r = 1
        base = a
        while n:
            if n & 1:
                r = self.mul(r, base)
            base = self.mul(base, base)
            n >>= 1
        return r
    def pw(self, a, e):
        if a == 0:
            return 0
        e %= self.q - 1
        r = 1
        base = a
        while e:
            if e & 1:
                r = self.mul(r, base)
            base = self.mul(base, base)
            e >>= 1
        return r

# ---------- conic machinery (sparse-g route) ----------

H = 5
FIELDS = find_primitive_moduli(H)
VERIFY_MOD = FIELDS[1] if len(FIELDS) > 1 else FIELDS[0]
F = CGF(H, VERIFY_MOD)

def row_of_point(p, d):
    """sparse-g row [t^{2d}, t^{d+1}, t^d, t^2, t, 1] for P(t)=(t^d,t,1),
    [1,0,0,0,0,0] for INF, [0,0,0,1,0,0] for N=(0,1,0)."""
    x, y, z = p
    if z == 1:
        t = y
        return [F.pw(t, 2 * d), F.pw(t, d + 1), F.pw(t, d), F.mul(t, t), t, 1]
    if y == 0 and x != 0:   # INF
        return [1, 0, 0, 0, 0, 0]
    if x == 0 and z == 0:   # N
        return [0, 0, 0, 1, 0, 0]
    raise ValueError(p)

def kernel_vec(rows):
    """kernel of the 5x6 system; pivot scan from the LAST column."""
    M = [r[:] for r in rows]
    piv = []
    r = 0
    for c in range(5, -1, -1):
        pr = None
        for rr in range(r, len(M)):
            if M[rr][c] != 0:
                pr = rr; break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        iv = F.inv(M[r][c])
        M[r] = [F.mul(v, iv) for v in M[r]]
        for rr in range(len(M)):
            if rr != r and M[rr][c] != 0:
                f = M[rr][c]
                M[rr] = [M[rr][i] ^ F.mul(f, M[r][i]) for i in range(6)]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    free = [c for c in range(6) if c not in piv]
    assert len(free) == 1
    v = [0] * 6
    v[free[0]] = 1
    for i, pc in enumerate(piv):
        v[pc] = M[i][free[0]]
    return v

def norm_key(v):
    """(a,e,g0,b,c,f) from sparse (a,b,c,e,f,g0); first nonzero scaled to 1."""
    a, b, c, e, f, g0 = v
    w = [a, e, g0, b, c, f]
    for i in range(6):
        if w[i] != 0:
            iv = F.inv(w[i])
            return tuple(F.mul(t, iv) for t in w)
    return tuple(w)

def points_M(d):
    pts = [(F.pw(t, d), t, 1) for t in range(F.q)]
    return pts, (1, 0, 0), (0, 1, 0)

def census(d):
    pts, INF, N = points_M(d)
    M = pts + [INF, N]
    rows = [row_of_point(p, d) for p in M]
    big = {}
    for cb in combinations(range(len(M)), 5):
        v = kernel_vec([rows[i] for i in cb])
        k = 0
        for r in rows:
            s = 0
            for i in range(6):
                s ^= F.mul(v[i], r[i])
            if s == 0:
                k += 1
        if k >= 6:
            big[norm_key(v)] = k
    hist = {}
    for k in big.values():
        hist[k] = hist.get(k, 0) + 1
    total = sum(comb(k, 6) for k in big.values())
    return big, total, hist

# ---------- Lemma SY orbits ----------

def lam_key(key, d, lam):
    a, e, g0, b, c, f = key
    iv = F.inv(lam)
    ivd = F.inv(F.pw(lam, d))
    v = [F.mul(a, F.mul(ivd, ivd)), F.mul(e, F.mul(iv, iv)), g0,
         F.mul(b, F.mul(iv, ivd)), F.mul(c, ivd), F.mul(f, iv)]
    for i in range(6):
        if v[i] != 0:
            jv = F.inv(v[i])
            return tuple(F.mul(t, jv) for t in v)
    return tuple(v)

def orbit_report(big, d):
    closed = True
    for key in big:
        for lam in range(1, F.q):
            if lam_key(key, d, lam) not in big:
                closed = False
    seen = set()
    counts = {}
    sizes = set()
    for key in big:
        if key in seen:
            continue
        orb = {key}
        todo = [key]
        while todo:
            cur = todo.pop()
            for lam in range(1, F.q):
                nk = lam_key(cur, d, lam)
                if nk not in orb:
                    orb.add(nk)
                    todo.append(nk)
        seen |= orb
        sizes.add(len(orb))
        counts[big[key]] = counts.get(big[key], 0) + 1
    return {"closed": closed, "orbit_sizes": sorted(sizes),
            "orbit_counts": {str(k): v for k, v in sorted(counts.items())}}

def frob(x):
    return F.mul(x, x)

def combined_orbits(big, d):
    # C_31 reps
    reps = {}
    for key in big:
        if key in reps:
            continue
        orb = {key}
        todo = [key]
        while todo:
            cur = todo.pop()
            for lam in range(1, F.q):
                nk = lam_key(cur, d, lam)
                if nk not in orb:
                    orb.add(nk)
                    todo.append(nk)
        mn = min(orb)
        for kk in orb:
            reps[kk] = mn
    lamreps = sorted(set(reps.values()))
    idx = {r: i for i, r in enumerate(lamreps)}
    parent = list(range(len(lamreps)))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            parent[max(rx, ry)] = min(rx, ry)
    for r in lamreps:
        for _ in range(H):
            r2 = reps[tuple(frob(t) for t in r)]
            union(idx[r], idx[r2])
            r = r2
    comb = {}
    for r in lamreps:
        root = find(idx[r])
        comb.setdefault(root, 0)
        comb[root] += 1
    per_k = {}
    for r in lamreps:
        per_k.setdefault(big[r], set()).add(find(idx[r]))
    return {str(k): len(s) for k, s in sorted(per_k.items())}

# ---------- Proposition V / Theorem F ----------

def tset_of_key(key, d):
    a, e, g0, b, c, f = key
    T = []
    for t in range(F.q):
        g = (F.mul(a, F.pw(t, 2 * d)) ^ F.mul(b, F.pw(t, d + 1))
             ^ F.mul(c, F.pw(t, d)) ^ F.mul(e, F.mul(t, t))
             ^ F.mul(f, t) ^ g0)
        if g == 0:
            T.append(t)
    return T

def prod_coeffs(T):
    """ascending coefficients of prod_{t in T}(x + t)."""
    poly = [1]
    for t in T:
        new = [0] * (len(poly) + 1)
        for i, cf in enumerate(poly):
            new[i] ^= F.mul(cf, t)
            new[i + 1] ^= cf
        poly = new
    return poly

def vieta_all(big, d=4):
    ok = True
    for key, k in big.items():
        if k != 2 * d:
            continue
        T = tset_of_key(key, d)
        if len(T) != 2 * d:
            ok = False
            continue
        p = prod_coeffs(T)  # ascending; e_j = p[8-j]
        e1, e2, e3, e4 = p[7], p[6], p[5], p[4]
        e5, e6, e7, e8 = p[3], p[2], p[1], p[0]
        a, e, g0, b, c, f = key
        if not (e1 == 0 and e2 == 0 and e3 == 0 and e5 == 0 and e6 != 0):
            ok = False
        if not (a == 1 and b == e3 and c == e4 and e == e6 and f == e7
                and g0 == e8):
            ok = False
    return ok

def enumerate_T_sets():
    found = []
    for T in combinations(range(F.q), 8):
        a, b, c, dd, ee, ff, gg, hh = T
        if a ^ b ^ c ^ dd ^ ee ^ ff ^ gg ^ hh:
            continue
        s2 = 0
        for i in range(8):
            for j in range(i + 1, 8):
                s2 ^= F.mul(T[i], T[j])
        if s2:
            continue
        if prod_coeffs(list(T))[3] == 0:  # e5 = coeff of x^3
            found.append(list(T))
    return found

# ---------- subspaces via reduced echelon bases ----------

def echelon_subspaces(h, fh):
    """3-dim subspaces of GF(2^h) from 3xh reduced echelon bases."""
    subs = set()
    for combo in combinations(range(h), 3):  # pivot columns
        for rest in range(1 << (h - 3)):  # free-column entries of 3 rows? too coarse
            pass
    # direct construction: rows r1<r2<r3 with pivots at combo and free bits
    for pivcols in combinations(range(h), 3):
        freecols = [c for c in range(h) if c not in pivcols]
        for bits in range(1 << (3 * len(freecols))):
            rows = []
            ok = True
            for ri in range(3):
                v = 1 << pivcols[ri]
                for fi, fc in enumerate(freecols):
                    if bits >> (ri * len(freecols) + fi) & 1:
                        # reduced echelon: pivot rows have 0 in earlier pivots
                        v |= 1 << fc
                rows.append(v)
            # reduced echelon requires zeros at other pivot columns
            for ri in range(3):
                for pj in pivcols:
                    if pj == pivcols[ri]:
                        continue
                    if rows[ri] >> pj & 1:
                        ok = False
            if not ok:
                continue
            span = set()
            for m in range(8):
                s = 0
                for ri in range(3):
                    if m >> ri & 1:
                        s ^= rows[ri]
                span.add(s)
            subs.add(frozenset(span))
    return [sorted(s) for s in subs]

def eval_asc(poly, v):
    s = 0
    for i, cf in enumerate(poly):
        if cf:
            s ^= F.mul(cf, F.pw(v, i))
    return s

CHECKS = []
def check(name, ok, details):
    CHECKS.append({"name": name, "status": "PASS" if ok else "FAIL", **details})
    print(("PASS" if ok else "FAIL"), name, flush=True)

def main():
    ok_all = True

    # V1: d=4 census
    big4, tot4, hist4 = census(4)
    h4 = {str(k): v for k, v in sorted(hist4.items())}
    ok = (h4 == {"6": 21824, "7": 992, "8": 620} and tot4 == 46128)
    check("V1_d4_census", ok, {"k_hist": h4, "total": tot4,
                               "modulus": VERIFY_MOD})

    # V2: d=6 census
    big6, tot6, hist6 = census(6)
    h6 = {str(k): v for k, v in sorted(hist6.items())}
    ok = (h6 == {"6": 16368, "7": 1023, "8": 930} and tot6 == 49569)
    check("V2_d6_census", ok, {"k_hist": h6, "total": tot6})

    # V3: Lemma SY orbits + tau mirror
    out = {}
    r4 = orbit_report(big4, 4)
    r6 = orbit_report(big6, 6)
    ok = (r4["closed"] and r4["orbit_sizes"] == [31]
          and r4["orbit_counts"] == {"6": 704, "7": 32, "8": 20}
          and r6["closed"] and r6["orbit_sizes"] == [31]
          and r6["orbit_counts"] == {"6": 528, "7": 33, "8": 30})
    out["d4"] = r4; out["d6"] = r6
    out["d4_combined"] = combined_orbits(big4, 4)
    out["d6_combined"] = combined_orbits(big6, 6)
    ok = ok and out["d4_combined"] == {"6": 144, "7": 8, "8": 4}
    ok = ok and out["d6_combined"] == {"6": 108, "7": 9, "8": 6}
    # tau mirror: image keys of d=4 census evaluated on M_8
    pts8, INF8, N8 = points_M(8)
    M8 = pts8 + [INF8, N8]
    rows8 = [row_of_point(p, 8) for p in M8]
    mhist = {}
    for key, k in big4.items():
        a, e, g0, b, c, f = key
        # F(y,x,z): X^2<-e, Y^2<-a, XY<-b, XZ<-f, YZ<-c
        img = (e, a, g0, b, f, c)
        for i in range(6):
            if img[i] != 0:
                iv = F.inv(img[i])
                img = tuple(F.mul(t, iv) for t in img)
                break
        # img is in (a, e, g0, b, c, f) order; rows are sparse
        # (a, b, c, e, f, g0): convert before dotting.
        va, ve, vg0, vb, vc, vf = img
        vs = (va, vb, vc, ve, vf, vg0)
        kk = 0
        for r in rows8:
            s = 0
            for i in range(6):
                s ^= F.mul(vs[i], r[i])
            if s == 0:
                kk += 1
        if kk >= 6:
            mhist[kk] = mhist.get(kk, 0) + 1
    out["tau_mirror_hist"] = {str(k): v for k, v in sorted(mhist.items())}
    ok = ok and out["tau_mirror_hist"] == {"6": 21824, "7": 992, "8": 620}
    check("V3_orbits_mirror", ok, out)

    # V4: Proposition V, necessary direction
    ok = vieta_all(big4, 4)
    n8 = sum(1 for v in big4.values() if v == 8)
    check("V4_vieta_necessary", ok and n8 == 620, {"num_k8": n8})

    # V5: Proposition V, sufficiency (full independent enumeration)
    Ts = enumerate_T_sets()
    keys = set()
    e6nz = True
    for T in Ts:
        p = prod_coeffs(T)
        if p[2] == 0:
            e6nz = False
        keys.add((1, p[2], p[0], p[5], p[4], p[1]))
    ck8 = {k for k, v in big4.items() if v == 8}
    ok = (len(Ts) == 620 and keys == ck8 and e6nz)
    check("V5_vieta_sufficient", ok, {"num_T_sets": len(Ts),
                                     "keys_match": keys == ck8,
                                     "e6_nonzero_all": e6nz})

    # V6: Theorem F both directions
    subs = echelon_subspaces(H, F)
    flat_keys = set()
    a2z = 0
    for U in subs:
        pU = prod_coeffs(U)  # ascending
        if pU[2] == 0:
            a2z += 1
        covered = set()
        for v in range(F.q):
            if v in covered:
                continue
            cos = [v ^ u for u in U]
            covered |= set(cos)
            pv = eval_asc(pU, v)
            flat_keys.add((1, pU[2], pv, 0, pU[4], pU[1]))
    flats_ok = flat_keys == ck8 and len(flat_keys) == 620
    isflat = True
    for key in ck8:
        T = tset_of_key(key, 4)
        U = frozenset(t ^ T[0] for t in T)
        if len(U) != 8 or any((x ^ y) not in U for x in U for y in U):
            isflat = False
    ok = (len(subs) == 155 and a2z == 0 and flats_ok and isflat)
    check("V6_flats_theorem", ok, {"subspaces": len(subs), "flats": len(flat_keys),
                                   "a2_zero": a2z, "flat_keys_eq_census": flats_ok,
                                   "all_k8_T_are_flats": isflat})

    # V7: subspace survey (carryless fields for h in {4,5,6,7})
    out = {}
    mods = {h: find_primitive_moduli(h)[0] for h in (4, 6, 7)}
    expect = {16: (15, 0), 32: (155, 0), 64: (1395, 9), 128: (11811, 127)}
    ok = True
    for h in (4, 6, 7):
        fh = CGF(h, mods[h])
        globals()["F"] = fh
        subs = echelon_subspaces(h, fh)
        a2z = sum(1 for U in subs if prod_coeffs(U)[2] == 0)
        out["q%d" % (1 << h)] = {"subspaces_3dim": len(subs), "a2_zero": a2z}
        ok = ok and (len(subs), a2z) == expect[1 << h]
    # q=32 already measured in V6 with the verify field
    out["q32"] = {"subspaces_3dim": 155, "a2_zero": 0}
    check("V7_subspace_survey", ok, out)

    globals()["F"] = CGF(H, VERIFY_MOD)
    result = {"all_ok": all(c["status"] == "PASS" for c in CHECKS),
              "checks": CHECKS, "kit": "K1472-verify",
              "modulus": VERIFY_MOD}
    with open("out/verify_k1472.json", "w") as f:
        json.dump(result, f, indent=1, sort_keys=True)
    print("all_ok", result["all_ok"])

if __name__ == "__main__":
    main()

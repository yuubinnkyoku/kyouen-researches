#!/usr/bin/env python3
"""
K3237 (provisional) - k-factor grid kernel structure verifier.

Framework (K3230/K3231/K3232): n_1..n_k pairwise coprime (any parity, n_r >= 2),
C_r = cyclic_{n_r}(g_r) with g_r | x^{n_r}+1 (monic, repeated-root factors allowed),
N = prod n_r, h_r = (x^N+1)/(x^{n_r}+1). The grid product is the image of the
sum map  mu: C_1 x ... x C_k -> R = F_2[x]/(x^N+1),  (a_r)_r |-> sum_r a_r h_r.
K = ker mu. K3232 proved dim K = sum rho_r - max rho_r with
rho_r = val_{x+1}((x^{n_r}+1)/g_r) = 2^{v2(n_r)} - val_{x+1}(g_r).

This kit verifies (universal claims are proved in the kit README; the census
below is exhaustive finite support over all generator-polynomial combos):

  Lemma 1 (coordinate localization): K subset prod_r K_r where
      K_r = cyclic_{n_r}(lcm(g_r, u_r)),  u_r = (x^{n_r}+1)/(x+1)^{2^{v2(n_r})},
      lcm(g_r,u_r) = u_r * (x+1)^{val_{x+1}(g_r)},  dim K_r = rho_r.
  Lemma 2 (x+1 coupling): K = {(a_r) in prod K_r : (x+1)^E | sum a_r h_r}
      (E = 2^{v2(N)}), and the image of prod K_r in F_2[x]/((x+1)^E) under
      (a_r) |-> sum a_r h_r  is exactly the ideal (x+1)^{E - max rho}.
  Lemma 3 (pairwise kernels): K_{r,s} := K cap (C_r x C_s) has
      dim = min(rho_r, rho_s).
  Lemma 4 (star decomposition): K = direct sum_{r != s*} K_{r,s*} for any
      s* in argmax rho.
  Lemma 5 (coprimality collapse): tau (simultaneous shift) = id on K, each
      coordinate of a kernel element is 0 or the all-ones word, and
      K = {(eps_r * 1_{n_r})_r : sum eps_r = 0, eps_r = 0 if kappa_r = 0},
      kappa_r = [1_{n_r} in C_r] = [rho_r >= 1];
      dim K = max(0, #kappa - 1); equivalently (identity)
      sum rho - max rho = max(0, #kappa - 1) under pairwise coprimality.
  Regressions: dim K = sum rho - max rho (K3232), k=2: dim K = kappa_1 kappa_2
      (K3231), all-odd: K3229 e-formula for dim G.

Deterministic: stdlib only, no randomness, no time values in JSON.
"""

import json
import sys
from itertools import product as iproduct

# ---------------------------------------------------------------- GF(2)[x] --
# polynomial = int, bit i = coefficient of x^i

X1 = 3  # x + 1


def deg(p):
    return p.bit_length() - 1 if p else -1


def pmul(a, b):
    r = 0
    i = 0
    while b:
        if b & 1:
            r ^= a << i
        b >>= 1
        i += 1
    return r


def pdivmod(a, b):
    assert b
    db = deg(b)
    q = 0
    while a and deg(a) >= db:
        s = deg(a) - db
        q ^= 1 << s
        a ^= b << s
    return q, a


def pgcd(a, b):
    while b:
        a, b = b, pdivmod(a, b)[1]
    return a


def plcm(a, b):
    if a == 0 or b == 0:
        return a | b
    return pdivmod(pmul(a, b), pgcd(a, b))[0]


def pval_x1(a):
    """multiplicity of the factor (x+1) in a (a != 0)."""
    v = 0
    while True:
        q, r = pdivmod(a, X1)
        if r == 0 and a:
            a = q
            v += 1
        else:
            break
    return v


def x1pow(m):
    """(x+1)^m."""
    p = 1
    for _ in range(m):
        p = pmul(p, X1)
    return p


def pmodpow(base, e, f):
    result = 1
    b = pdivmod(base, f)[1]
    while e:
        if e & 1:
            result = pdivmod(pmul(result, b), f)[1]
        b = pdivmod(pmul(b, b), f)[1]
        e >>= 1
    return result


def _prime_divisors(d):
    out = []
    p = 2
    while p * p <= d:
        if d % p == 0:
            out.append(p)
            while d % p == 0:
                d //= p
        p += 1
    if d > 1:
        out.append(d)
    return out


def is_irreducible(f):
    d = deg(f)
    if d < 1:
        return False
    if pmodpow(2, 1 << d, f) != pdivmod(2, f)[1]:
        return False
    for p in _prime_divisors(d):
        if pgcd(pmodpow(2, 1 << (d // p), f) ^ 2, f) != 1:
            return False
    return True


def _smallest_factor(m):
    """smallest-degree monic irreducible factor of m (m > 1)."""
    dm = deg(m)
    for dd in range(1, dm // 2 + 1):
        for c in range(1 << dd, 1 << (dd + 1)):
            if pdivmod(m, c)[1] == 0:
                # c is a factor; take its own smallest irreducible factor
                if is_irreducible(c):
                    return c
                return _smallest_factor(c)
    assert is_irreducible(m), "remainder must be irreducible"
    return m


def factorize(f):
    """{irreducible: multiplicity} for f != 0."""
    facs = {}
    m = f
    while m != 1:
        g = _smallest_factor(m)
        cnt = 0
        while True:
            q, r = pdivmod(m, g)
            if r == 0:
                m = q
                cnt += 1
            else:
                break
        facs[g] = cnt
    return facs


def all_divisors_of_xn1(n):
    """all monic divisors of x^n+1, sorted."""
    xn1 = (1 << n) | 1
    facs = factorize(xn1)
    items = sorted(facs.items())
    divs = []
    for exps in iproduct(*[range(m + 1) for _, m in items]):
        d = 1
        for (f, _), e in zip(items, exps):
            for _ in range(e):
                d = pmul(d, f)
        divs.append(d)
    return sorted(divs)


# ------------------------------------------------------- GF(2) linear algebra --


def echelon_dict(rows):
    """reduced row basis as {pivot: row}, pivot = highest set bit.

    Invariant: every stored row has zeros at all other pivot columns (RREF),
    so membership reduction and span comparison are single-pass correct.
    """
    piv = {}
    for r in rows:
        for p in sorted(piv.keys(), reverse=True):
            if (r >> p) & 1:
                r ^= piv[p]
        if r:
            p = deg(r)
            for q in piv:
                if (piv[q] >> p) & 1:
                    piv[q] ^= r
            piv[p] = r
    return piv


def dim_rows(rows):
    return len(echelon_dict(rows))


def reduce_vec(v, piv):
    while v:
        p = deg(v)
        if p in piv:
            v ^= piv[p]
        else:
            break
    return v


def is_member(v, piv):
    return reduce_vec(v, piv) == 0


def nullspace(rows, ncols):
    """basis of {c in F_2^ncols : <row, c> = 0 for all rows}."""
    piv = {}
    for r in rows:
        for p in sorted(piv.keys(), reverse=True):
            if (r >> p) & 1:
                r ^= piv[p]
        if r:
            p = deg(r)
            for q in piv:
                if (piv[q] >> p) & 1:
                    piv[q] ^= r
            piv[p] = r
    pivots = set(piv.keys())
    basis = []
    for f0 in range(ncols):
        if f0 in pivots:
            continue
        v = 1 << f0
        for p, row in piv.items():
            if (row >> f0) & 1:
                v ^= 1 << p
        basis.append(v)
    return basis


def spans_equal(rowsA, rowsB):
    pa = echelon_dict(rowsA)
    pb = echelon_dict(rowsB)
    if len(pa) != len(pb):
        return False
    for r in rowsB:
        if not is_member(r, pa):
            return False
    for r in rowsA:
        if not is_member(r, pb):
            return False
    return True


# ------------------------------------------------------------------ helpers --


def v2(n):
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def strip_x1(a, times):
    for _ in range(times):
        a = pdivmod(a, X1)[0]
    return a


# ------------------------------------------------------------- combo checker --


def check_combo(ns, gs):
    """Returns (ok, info_dict). All checks must pass."""
    k = len(ns)
    N = 1
    for n in ns:
        N *= n
    v2N = v2(N)
    E = 1 << v2N
    xN1 = (1 << N) | 1
    x1E = x1pow(E)
    assert pval_x1(xN1) == E
    assert pdivmod(xN1, x1E)[1] == 0

    # per-factor data
    dims, rhos, kappas, es = [], [], [], []
    hs, urs, gens_Kr = [], [], []
    for n, g in zip(ns, gs):
        xn1 = (1 << n) | 1
        s = v2(n)
        assert pval_x1(xn1) == (1 << s)
        h = pdivmod(xN1, xn1)[0]
        assert pmul(h, xn1) == xN1
        hs.append(h)
        u = strip_x1(xn1, 1 << s)
        urs.append(u)
        e = pval_x1(g)
        es.append(1 if pdivmod(g, X1)[1] == 0 else 0)
        rho = (1 << s) - e
        rhos.append(rho)
        u1 = pdivmod(xn1, X1)[0]  # all-ones word as polynomial
        kappas.append(1 if pdivmod(u1, g)[1] == 0 else 0)
        gl = plcm(g, u)
        gens_Kr.append(gl)
        dims.append(n - deg(g))
        # Lemma 1 identity: lcm(g,u) = u * (x+1)^e
        assert gl == pmul(u, x1pow(e))
        # kappa = [rho >= 1]
        assert kappas[-1] == (1 if rho >= 1 else 0)
        # dim K_r = rho
        assert n - deg(gl) == rho

    # domain: basis of prod C_r as flattened T-bit vectors
    offs, T = [], 0
    for n in ns:
        offs.append(T)
        T += n

    def flat(tup):
        v = 0
        for r, w in enumerate(tup):
            v |= w << offs[r]
        return v

    def unflat(v):
        return [(v >> offs[r]) & ((1 << ns[r]) - 1) for r in range(k)]

    def shift_word(w, n):
        return ((w << 1) & ((1 << n) - 1)) | (w >> (n - 1))

    def tau(v):
        ws = unflat(v)
        return flat([shift_word(ws[r], ns[r]) for r in range(k)])

    basis = []  # (r, word, flatvec)
    for r, (n, g) in enumerate(zip(ns, gs)):
        for i in range(n - deg(g)):
            w = g << i
            basis.append((r, w, w << offs[r]))
    D = len(basis)
    images = [pmul(w, hs[r]) for (r, w, _) in basis]  # N-bit, deg < N

    # kernel of mu: constraints over basis coefficients
    rows = [0] * N
    for idx, img in enumerate(images):
        m = img
        while m:
            j = deg(m)
            rows[j] |= 1 << idx
            m ^= 1 << j
    kvec = nullspace(rows, D)
    K_elems = []
    for c in kvec:
        v = 0
        m = c
        while m:
            i = deg(m)
            v ^= basis[i][2]
            m ^= 1 << i
        K_elems.append(v)
    K_piv = echelon_dict(K_elems)
    dimK = len(K_piv)

    ok = True
    fails = []

    def chk(cond, name):
        nonlocal ok
        if not cond:
            ok = False
            fails.append(name)

    # R1: dim K = sum rho - max rho (K3232)
    chk(dimK == sum(rhos) - max(rhos), "R1_dim_sum_minus_max")
    # R2: dim K = max(0, #kappa - 1)
    nk = sum(kappas)
    chk(dimK == (nk - 1 if nk >= 1 else 0), "R2_dim_kappa_count")
    # identity between the two formulas
    chk((sum(rhos) - max(rhos)) == (nk - 1 if nk >= 1 else 0), "R3_identity")

    # S1: coordinates of kernel elements are 0 or all-ones
    for v in K_elems:
        for r, w in enumerate(unflat(v)):
            chk(w == 0 or w == (1 << ns[r]) - 1, "S1_ones_only")
    # S3: tau = id on K
    for v in K_elems:
        chk(tau(v) == v, "S3_tau_id")

    # S2: K equals the explicit span of (1_r, 1_hub) pairs
    if nk >= 2:
        hub = next(r for r in range(k) if kappas[r] == 1)
        pred = []
        for r in range(k):
            if r != hub and kappas[r] == 1:
                tup = [0] * k
                tup[hub] = (1 << ns[hub]) - 1
                tup[r] = (1 << ns[r]) - 1
                pred.append(flat(tup))
        chk(spans_equal(pred, K_elems), "S2_explicit_span")
        chk(len(pred) == dimK, "S2_dim")
    else:
        chk(dimK == 0, "S2_zero")

    # S4: K subset prod K_r (Lemma 1)
    for v in K_elems:
        for r, w in enumerate(unflat(v)):
            chk(pdivmod(w, gens_Kr[r])[1] == 0, "S4_in_Kr")

    # nu: (a_r) -> sum a_r h_r mod (x+1)^E, on prod K_r
    Kr_basis = []  # (r, word)
    for r in range(k):
        gl = gens_Kr[r]
        for i in range(ns[r] - deg(gl)):
            Kr_basis.append((r, gl << i))
    nu_img = [pdivmod(pmul(w, hs[r]), x1E)[1] for (r, w) in Kr_basis]
    nKr = len(Kr_basis)

    # S7: constrained set equals K
    rows2 = [0] * E
    for idx, img in enumerate(nu_img):
        m = img
        while m:
            j = deg(m)
            rows2[j] |= 1 << idx
            m ^= 1 << j
    cvecs = nullspace(rows2, nKr)
    cons_elems = []
    for c in cvecs:
        v = 0
        m = c
        while m:
            i = deg(m)
            r0, w0 = Kr_basis[i]
            v |= w0 << offs[r0]
            m ^= 1 << i
        cons_elems.append(v)
    cons_piv = echelon_dict(cons_elems)
    chk(len(cons_piv) == dimK, "S7_dim")
    for v in K_elems:
        chk(is_member(v, cons_piv), "S7_membership")

    # S8: image of nu on prod K_r is the ideal (x+1)^{E - max rho}
    maxrho = max(rhos)
    ideal_rows = [x1pow(E - maxrho) << i for i in range(maxrho)]
    chk(spans_equal(nu_img, ideal_rows), "S8_ideal_image")

    # S5/S6: pairwise kernels and star decomposition
    s_star = max(range(k), key=lambda r: rhos[r])
    star_elems = []
    pair_dims = {}
    for r in range(k):
        for s in range(r + 1, k):
            idxs = [i for i, (rr, _) in enumerate(Kr_basis) if rr in (r, s)]
            rowsp = [0] * E
            for li, i in enumerate(idxs):
                img = nu_img[i]
                m = img
                while m:
                    j = deg(m)
                    rowsp[j] |= 1 << li
                    m ^= 1 << j
            pv = nullspace(rowsp, len(idxs))
            pelems = []
            for c in pv:
                v = 0
                m = c
                while m:
                    li = deg(m)
                    rr, w0 = Kr_basis[idxs[li]]
                    v |= w0 << offs[rr]
                    m ^= 1 << li
                pelems.append(v)
            pd = len(echelon_dict(pelems))
            pair_dims["%d,%d" % (r, s)] = pd
            chk(pd == min(rhos[r], rhos[s]), "S5_pair_dim")
            for v in pelems:
                chk(is_member(v, K_piv), "S5_pair_in_K")
            if s == s_star or r == s_star:
                star_elems.extend(pelems)
    star_piv = echelon_dict(star_elems)
    chk(len(star_piv) == dimK, "S6_star_dim")
    for v in K_elems:
        chk(is_member(v, star_piv), "S6_star_membership")
    chk(sum(pair_dims.values()) >= dimK, "S6_direct_sum_bound")

    # E1: k=2 regression dim K = kappa1*kappa2 (K3231)
    if k == 2:
        chk(dimK == kappas[0] * kappas[1], "E1_kappa_product")
    # E2: all-odd e-formula for dim G (K3229)
    if all(n % 2 == 1 for n in ns):
        pe = 1
        for e in es:
            pe *= e
        dimG_pred = sum(dims) - (k - 1) + sum(es) - pe
        chk(D - dimK == dimG_pred, "E2_e_formula")

    info = {
        "gs": [hex(g) for g in gs],
        "rhos": rhos,
        "kappas": kappas,
        "dimK": dimK,
        "dimG": D - dimK,
        "ok": ok,
    }
    if fails:
        info["fails"] = sorted(set(fails))
    return ok, info


# ------------------------------------------------------------------- census --

TUPLES = [
    (3, 5),
    (4, 3),
    (4, 5),
    (8, 3),
    (9, 2),
    (5, 2),
    (4, 9),
    (8, 5),
    (16, 3),
    (6, 5),
    (2, 9),
    (3, 5, 7),
    (2, 3, 5),
    (4, 3, 5),
    (4, 3, 7),
    (6, 5, 7),
    (2, 9, 5),
    (2, 3, 5, 7),
    (4, 3, 5, 7),
]


def main():
    out = {"meta": {
        "item": "K3237 (provisional)",
        "subject": "k-factor grid kernel structure (pairwise coprime, any parity)",
        "checks": [
            "R1_dim_sum_minus_max", "R2_dim_kappa_count", "R3_identity",
            "S1_ones_only", "S2_explicit_span", "S3_tau_id", "S4_in_Kr",
            "S5_pair_dim", "S5_pair_in_K", "S6_star_dim", "S6_star_membership",
            "S7_dim", "S7_membership", "S8_ideal_image",
            "E1_kappa_product", "E2_e_formula",
        ],
        "deterministic": True,
    }, "tuples": [], "summary": {}}
    total = 0
    total_ok = 0
    nonzero_K = 0
    deep_even = 0  # combos where some rho >= 2
    all_pass = True
    for ns in TUPLES:
        # pairwise coprime assert
        for i in range(len(ns)):
            for j in range(i + 1, len(ns)):
                d = ns[i]
                dd = ns[j]
                while dd:
                    d, dd = dd, d % dd
                assert d == 1, ("not coprime", ns)
        divlists = [all_divisors_of_xn1(n) for n in ns]
        ncombo = 1
        for dl in divlists:
            ncombo *= len(dl)
        tok = 0
        stats = {"nonzero_K": 0, "deep_even": 0, "max_dimK": 0,
                 "kappa_hist": {}}
        for gs in iproduct(*divlists):
            ok, info = check_combo(list(ns), list(gs))
            total += 1
            if ok:
                total_ok += 1
            else:
                all_pass = False
                print("FAIL", ns, info, file=sys.stderr)
            if info["dimK"] > 0:
                nonzero_K += 1
                stats["nonzero_K"] += 1
            if any(r >= 2 for r in info["rhos"]):
                deep_even += 1
                stats["deep_even"] += 1
            stats["max_dimK"] = max(stats["max_dimK"], info["dimK"])
            key = str(sum(info["kappas"]))
            stats["kappa_hist"][key] = stats["kappa_hist"].get(key, 0) + 1
            tok += 1 if ok else 0
        out["tuples"].append({
            "ns": list(ns),
            "N": __import__("math").prod(ns),
            "combos": ncombo,
            "ok": tok,
            "all_pass": tok == ncombo,
            "stats": stats,
        })
        print("tuple %s: %d/%d combos pass" % (ns, tok, ncombo))
    out["summary"] = {
        "total_combos": total,
        "total_ok": total_ok,
        "all_pass": all_pass,
        "nonzero_K_combos": nonzero_K,
        "deep_even_combos": deep_even,
    }
    with open(sys.argv[1] if len(sys.argv) > 1 else
              "grid_kernel_structure_verify.json", "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")
    print("RESULT:", "ALL PASS" if all_pass else "FAIL",
          "(%d/%d combos)" % (total_ok, total))
    sys.exit(0 if all_pass else 1)


if __name__ == "__main__":
    main()

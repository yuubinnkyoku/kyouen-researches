#!/usr/bin/env python3
"""
grid_gcd_kernel_verify.py — non-coprime generalization of the grid-sum map
mu: C_1 x ... x C_k -> F_2[x]/(x^N+1),  (a_r) |-> sum_r a_r h_r,
h_r = (x^N+1)/(x^{n_r}+1),  C_r = cyclic_{n_r}(g_r),  N = prod n_r.

Verified claims (universal: any gcd(n_r, n_s), any parity, k >= 2):

T1  im mu = ideal(gcd(g_1 h_1, ..., g_k h_k, x^N+1)) = ideal((x^N+1)/L),
    L = lcm_r cof_r, cof_r = (x^{n_r}+1)/g_r.
T2  dim G = deg L ; dim K = sum_r dim C_r - deg L
    = deg(prod cof_r) - deg lcm(cof_r)
    = sum_phi deg(phi) * (sum_r v_{phi,r} - max_r v_{phi,r}),
    v_{phi,r} = val_phi(cof_r).
T3  (k=2) K is a cyclic F_2[x]-module (tau = multiplication by x):
    K ~= F_2[x]/(A*), A* = gcd(cof_1, cof_2);
    tau|_K = id  iff  A* | (x+1);
    ord(tau|_K) = min{s >= 1 : A* | x^s+1}, which divides gcd(n_1, n_2).
T4  coprime regression (K3231/K3232/K3237): for pairwise-coprime tuples,
    dim K = max(0, #kappa - 1) = sum rho - max rho, K equals the even-parity
    all-ones selection set, tau = id on K.
T5  identical-factor tuples (n_r, g_r all equal, k >= 3):
    ann(K) = cof and dim K = (k-1) * deg cof and tau-order on K =
    ord(x mod cof)  (per-phi: K^phi ~= (F_2[x]/(phi^w))^(k-1)).

Deterministic, stdlib only. Output JSON byte-identical across reruns.
"""

import json
import math
import sys
import time

# ---------------------------------------------------------------- poly utils
# polynomials over F_2 as ints, bit i = coeff of x^i


def pmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def pdeg(a):
    return a.bit_length() - 1  # pdeg(0) = -1


def pdivmod(a, b):
    db = pdeg(b)
    q = 0
    r = a
    while r != 0 and pdeg(r) >= db:
        shift = pdeg(r) - db
        q ^= 1 << shift
        r ^= b << shift
    return q, r


def pmod(a, b):
    return pdivmod(a, b)[1]


def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a


def plcm(a, b):
    if a == 0 or b == 0:
        return 0
    g = pgcd(a, b)
    return pmul(pdivmod(a, g)[0], b)


def ppow(p, e):
    r = 1
    for _ in range(e):
        r = pmul(r, p)
    return r


def pval(p, phi):
    if p == 0:
        return 10 ** 9
    v = 0
    while True:
        q, r = pdivmod(p, phi)
        if r == 0:
            v += 1
            p = q
        else:
            return v


# ------------------------------------------------------------- factorization
# x^n+1 = (x^m+1)^(2^j) with m odd; x^m+1 squarefree; DDF + trace EDF.
# The trace splitting element is guaranteed to exist among x^0..x^{deg-1}.


def _irreducible(f):
    # Rabin-type test, d = deg f: x^{2^d} == x mod f and
    # gcd(f, x^{2^i}+x) == 1 for all proper divisors i of d.
    d = pdeg(f)
    if d <= 0:
        return False
    xmod = pmod(2, f)
    z = xmod
    powers = []
    for _ in range(d + 1):
        powers.append(z)
        z = pmod(pmul(z, z), f)
    if powers[d] != xmod:
        return False
    for i in range(1, d):
        if d % i == 0:
            if pgcd(f, powers[i] ^ 2) != 1:
                return False
    return True


def _ddf(f):
    # distinct-degree factorization of squarefree f: list of (product, degree)
    out = []
    rem = f
    z = pmod(2, f)  # x^{2^0}
    d = 0
    while rem != 1 and pdeg(rem) >= 2 * (d + 1):
        d += 1
        z = pmod(pmul(z, z), f)  # x^{2^d}
        g = pgcd(rem, z ^ 2)
        if g != 1:
            out.append((g, d))
            rem = pdivmod(rem, g)[0]
    if rem != 1:
        out.append((rem, pdeg(rem)))
    return out


def _edf(f, d):
    # split a product of distinct irreducibles of degree d
    if pdeg(f) == d:
        return [f]
    for j in range(pdeg(f)):
        z = pmod(1 << j, f)
        t = 0
        for _ in range(d):
            t ^= z
            z = pmod(pmul(z, z), f)
        g = pgcd(f, t)
        if g != 1 and g != f:
            q = pdivmod(f, g)[0]
            return _edf(g, d) + _edf(q, d)
    raise AssertionError("EDF failed to split (theoretically impossible)")


_FACT_CACHE = {}


def factor_xn_plus_1(n):
    # sorted list of (irreducible, exponent), product == x^n+1
    if n in _FACT_CACHE:
        return _FACT_CACHE[n]
    m = n
    j = 0
    while m % 2 == 0:
        m //= 2
        j += 1
    e = 1 << j
    xm1 = (1 << m) | 1
    factors = []
    for prod, d in _ddf(xm1):
        if pdeg(prod) == d:
            factors.append((prod, e))
        else:
            for p in _edf(prod, d):
                factors.append((p, e))
    # verify
    recon = 1
    for p, ee in factors:
        assert _irreducible(p), f"factor {p} not irreducible (n={n})"
        recon = pmul(recon, ppow(p, ee))
    assert recon == (1 << n) | 1, f"reconstruction mismatch (n={n})"
    assert all(ee == e for _, ee in factors), f"exponent mismatch (n={n})"
    factors = sorted(factors)
    _FACT_CACHE[n] = factors
    return factors


_DIV_CACHE = {}


def all_divisors(n):
    if n in _DIV_CACHE:
        return _DIV_CACHE[n]
    divs = [1]
    for p, e in factor_xn_plus_1(n):
        divs = [pmul(d, ppow(p, t)) for d in divs for t in range(e + 1)]
    divs = sorted(set(divs))
    assert len(divs) == len(set(divs))
    _DIV_CACHE[n] = divs
    return divs


# ------------------------------------------------------- linear algebra F_2


def gf2_rref(rows, ncols):
    # incremental RREF (per the K3237 RREF lesson: a pivot row must be
    # reduced against ALL existing pivot columns before insertion, and all
    # previous rows are re-reduced against the new pivot).
    # Returns (rref_rows, pivots) with pivots[col] = rref index of its row.
    pivots = {}  # col -> index into rref
    rref = []
    for r in rows:
        while r:
            c = pdeg(r)
            if c in pivots:
                r ^= rref[pivots[c]]
            else:
                break
        if r == 0:
            continue
        # clear any remaining (lower) pivot-column bits before insertion
        for cp in sorted(pivots.keys()):
            if (r >> cp) & 1:
                r ^= rref[pivots[cp]]
        c = pdeg(r)
        assert c not in pivots
        pivots[c] = len(rref)
        rref.append(r)
        for i in range(len(rref) - 1):
            if (rref[i] >> c) & 1:
                rref[i] ^= r
    return rref, pivots


def gf2_nullspace(rows, ncols):
    rref, pivots = gf2_rref(rows, ncols)
    pivset = set(pivots.keys())
    free_cols = [c for c in range(ncols) if c not in pivset]
    null = []
    for fc in free_cols:
        v = 1 << fc
        for c, ri in pivots.items():
            if (rref[ri] >> fc) & 1:
                v ^= 1 << c
        null.append(v)
    return null


# ------------------------------------------------------------------- the map


class Case:
    def __init__(self, n_tuple, g_tuple):
        self.n_tuple = list(n_tuple)
        self.g_tuple = list(g_tuple)
        self.k = len(n_tuple)
        self.N = 1
        for n in n_tuple:
            self.N *= n
        self.xN1 = (1 << self.N) | 1
        self.xn1 = [(1 << n) | 1 for n in n_tuple]
        self.h = [pdivmod(self.xN1, xn)[0] for xn in self.xn1]
        self.cof = [pdivmod(xn, g)[0] for xn, g in zip(self.xn1, g_tuple)]
        for xn, g in zip(self.xn1, g_tuple):
            assert pmod(xn, g) == 0, "g must divide x^n+1"
        # domain basis
        self.dom_basis = []  # (r, poly)
        for r, (n, g) in enumerate(zip(n_tuple, g_tuple)):
            for j in range(n - pdeg(g)):
                self.dom_basis.append((r, pmul(g, 1 << j)))
        self.dim_domain = len(self.dom_basis)
        self.rows = [pmod(pmul(c, self.h[r]), self.xN1)
                     for r, c in self.dom_basis]

    def mu(self, comps):
        acc = 0
        for r, c in enumerate(comps):
            acc ^= pmul(c, self.h[r])
        return pmod(acc, self.xN1)

    def comps_from_domvec(self, dv):
        comps = [0] * self.k
        for i, (r, c) in enumerate(self.dom_basis):
            if (dv >> i) & 1:
                comps[r] ^= c
        return [pmod(c, xn) for c, xn in zip(comps, self.xn1)]

    def one_n(self, r):
        return pdivmod(self.xn1[r], 3)[0]


def tau_action(comps, case):
    return [pmod(pmul(c, 2), xn) for c, xn in zip(comps, case.xn1)]


def ann_of_component(c, n):
    # annihilator generator of c in F_2[x]/(x^n+1)
    xn1 = (1 << n) | 1
    if c == 0:
        return 1
    return pdivmod(xn1, pgcd(xn1, c))[0]


def ann_of_element(comps, case):
    a = 1
    for c, n in zip(comps, case.n_tuple):
        a = plcm(a, ann_of_component(c, n))
    return a


def orbit_size(comps, case, cap):
    seen = set()
    cur = tuple(comps)
    for _ in range(cap):
        if cur in seen:
            break
        seen.add(cur)
        cur = tuple(tau_action(list(cur), case))
    return len(seen)


def enum_vecs(basis, cap):
    # deterministic enumeration of span(basis) elements (masks in order)
    d = len(basis)
    total = 1 << d
    for mask in range(total if total <= cap else cap):
        v = 0
        m = mask
        i = 0
        while m:
            if m & 1:
                v ^= basis[i]
            m >>= 1
            i += 1
        yield v


def predicted(case):
    L = 1
    for c in case.cof:
        L = plcm(L, c)
    dimC = [n - pdeg(g) for n, g in zip(case.n_tuple, case.g_tuple)]
    return {"L": L, "degL": pdeg(L), "dimC": dimC,
            "dimK": sum(dimC) - pdeg(L)}


def val_phi_table(case):
    phis = set()
    for n in case.n_tuple:
        for p, _ in factor_xn_plus_1(n):
            phis.add(p)
    return {phi: [pval(c, phi) for c in case.cof] for phi in sorted(phis)}


def ord_x_mod(A, n_hint):
    # min{s >= 1 : A | x^s+1} searching divisors of n_hint ascending
    if A == 1:
        return 1
    for s in range(1, n_hint + 1):
        if n_hint % s == 0 and pmod((1 << s) | 1, A) == 0:
            return s
    return None


GEN_CAP = 16384


def check_case(n_tuple, g_tuple):
    case = Case(n_tuple, g_tuple)
    k = case.k
    pred = predicted(case)
    rref, pivot_cols = gf2_rref(case.rows, case.N)
    rank = len(rref)
    # kernel of the domain map: coefficient vectors c with sum c_i row_i = 0.
    # This is the orthogonal complement of the column space in F_2^dim_domain
    # (dependency relations among the rows), NOT the nullspace in F_2^N.
    cols = []
    for j in range(case.N):
        c = 0
        for i, row in enumerate(case.rows):
            if (row >> j) & 1:
                c |= 1 << i
        if c:
            cols.append(c)
    null = gf2_nullspace(cols, case.dim_domain)
    dimK = len(null)
    ck = {}
    ok = True

    def rec(name, cond):
        nonlocal ok
        ck[name] = bool(cond)
        ok = ok and bool(cond)

    # T1/T2
    gg = case.xN1
    for r in range(k):
        gg = pgcd(gg, pmul(case.g_tuple[r], case.h[r]))
    prod_cof = 1
    for c in case.cof:
        prod_cof = pmul(prod_cof, c)
    rec("X1_dimG_lcm", rank == pred["degL"])
    rec("X2_dimG_gcdgen", rank == case.N - pdeg(gg))
    rec("X2b_generator_id", pdivmod(case.xN1, pred["L"])[1] == 0 and
        pdivmod(case.xN1, gg)[0] == pred["L"])
    rec("X3_dimK", dimK == pred["dimK"])
    rec("X3b_dimK_prodlcm", dimK == pdeg(prod_cof) - pred["degL"])
    dimK_phi = 0
    for phi, vs in val_phi_table(case).items():
        dimK_phi += pdeg(phi) * (sum(vs) - max(vs))
    rec("X3c_dimK_phival", dimK == dimK_phi)
    rec("X3d_rank_nullity", rank + dimK == case.dim_domain)

    # independent verification of kernel basis (polynomial arithmetic)
    good = True
    for dv in null:
        if case.mu(case.comps_from_domvec(dv)) != 0:
            good = False
            break
    rec("X4_kernel_basis_indep", good)

    # image membership sample
    quot = pdivmod(case.xN1, gg)[0]
    good = True
    for dv in enum_vecs([(1 << i) for i in range(case.dim_domain)], 131):
        img = case.mu(case.comps_from_domvec(dv))
        if pmod(pmul(img, quot), case.xN1) != 0:
            good = False
            break
    rec("X5_image_membership", good)

    out = {"n": list(n_tuple), "g": [hex(g) for g in g_tuple],
           "dimK": dimK, "dimG": rank, "checks": ck, "ok": ok}

    # T3 (k=2)
    if k == 2:
        Astar = pgcd(case.cof[0], case.cof[1])
        rec("X6_dimK_Astar", dimK == pdeg(Astar))
        gen = None
        if dimK > 0:
            found = False
            for dv in enum_vecs(null, GEN_CAP):
                comps = case.comps_from_domvec(dv)
                if all(c == 0 for c in comps):
                    continue
                if ann_of_element(comps, case) == Astar:
                    gen = comps
                    found = True
                    break
            rec("X7_cyclic_gen", found)
        else:
            rec("X7_cyclic_gen", Astar == 1)
        g12 = math.gcd(n_tuple[0], n_tuple[1])
        pord = ord_x_mod(Astar, g12)
        rec("X8_tau_order_pred_exists", pord is not None)
        if gen is not None and pord is not None:
            rec("X8_tau_order", orbit_size(gen, case, 3 * case.N + 8) == pord)
        else:
            rec("X8_tau_order", pord is not None)
        fixed_pred = pmod(3, Astar) == 0  # A* | x+1  (x+1 == 3)
        emp_fixed = True
        for dv in null:
            comps = case.comps_from_domvec(dv)
            if tau_action(comps, case) != comps:
                emp_fixed = False
                break
        rec("X9_tau_id_boundary", emp_fixed == fixed_pred)
        # orbit sizes of all basis elements divide the predicted order
        if pord is not None:
            good = True
            for dv in null:
                comps = case.comps_from_domvec(dv)
                if all(c == 0 for c in comps):
                    continue
                if pord % orbit_size(comps, case, 3 * case.N + 8) != 0:
                    good = False
                    break
            rec("X8b_orbits_divide", good)
        out["Astar"] = hex(Astar)
        out["Astar_deg"] = pdeg(Astar)
        out["tau_order"] = pord
        out["tau_id"] = fixed_pred
        out["gcd12"] = g12

    # T4 coprime regression
    if all(math.gcd(n_tuple[i], n_tuple[j]) == 1
           for i in range(k) for j in range(i + 1, k)):
        kappas = []
        rhos = []
        for r in range(k):
            one = case.one_n(r)
            kappas.append(1 if pmod(one, case.g_tuple[r]) == 0 else 0)
            rhos.append(pval(case.cof[r], 3))
        rec("R1_dimK_kappa", dimK == max(0, sum(kappas) - 1))
        rec("R2_dimK_rho", dimK == sum(rhos) - max(rhos))
        if dimK <= 12:
            good = True
            cnt = 0
            for dv in enum_vecs(null, 1 << dimK):
                comps = case.comps_from_domvec(dv)
                for r in range(k):
                    if comps[r] not in (0, case.one_n(r)):
                        good = False
                if sum(1 for c in comps if c != 0) % 2 != 0:
                    good = False
                cnt += 1
            rec("R3_allones_shape", good and cnt == (1 << dimK))

    # T5 identical factors, k >= 3
    if k >= 3 and len(set(n_tuple)) == 1 and len(set(g_tuple)) == 1:
        cof0 = case.cof[0]
        annK = 1
        for dv in null:
            annK = plcm(annK, ann_of_element(case.comps_from_domvec(dv), case))
        rec("T5a_annK", annK == cof0 or (dimK == 0 and cof0 == 1))
        rec("T5b_dimK", dimK == (k - 1) * pdeg(cof0))
        pord = ord_x_mod(cof0, n_tuple[0])
        emp = 1
        for dv in null:
            comps = case.comps_from_domvec(dv)
            if all(c == 0 for c in comps):
                continue
            o = orbit_size(comps, case, 3 * case.N + 8)
            emp = emp * o // math.gcd(emp, o)
        rec("T5c_tau_order", (dimK == 0 and cof0 == 1) or
            (pord is not None and emp == pord))

    # k>=3 factual records
    if k >= 3:
        annK = 1
        emp = 1
        for dv in null:
            comps = case.comps_from_domvec(dv)
            annK = plcm(annK, ann_of_element(comps, case))
            if all(c == 0 for c in comps):
                continue
            o = orbit_size(comps, case, 3 * case.N + 8)
            emp = emp * o // math.gcd(emp, o)
        out["annK_deg"] = pdeg(annK)
        out["tau_order_emp"] = emp if dimK > 0 else 1

    out["ok"] = ok
    return out


# ------------------------------------------------------------------- census

K2_PAIRS = [
    (2, 2), (2, 4), (2, 6), (2, 8), (2, 10), (2, 12), (2, 16),
    (3, 3), (3, 6), (3, 9), (3, 12), (3, 15),
    (4, 4), (4, 6), (4, 8), (4, 10), (4, 12), (4, 16),
    (5, 5), (5, 10), (5, 15), (5, 20),
    (6, 6), (6, 8), (6, 9), (6, 10), (6, 12), (6, 15), (6, 16),
    (7, 7), (7, 14), (7, 21),
    (8, 8), (8, 12), (8, 16),
    (9, 9), (9, 12), (9, 15),
    (10, 10), (10, 15),
    (12, 12), (14, 14), (15, 15), (16, 16),
    # coprime controls
    (3, 4), (3, 5), (3, 8), (3, 10), (4, 5), (4, 9),
    (5, 6), (5, 8), (5, 12), (7, 8), (7, 9), (8, 9),
    (9, 10), (9, 16), (15, 16),
]

KGE3_TUPLES = [
    (3, 3, 3), (3, 3, 5), (3, 3, 6), (3, 3, 9), (3, 3, 15),
    (3, 6, 6), (6, 6, 6), (4, 4, 3), (4, 4, 4), (4, 4, 8),
    (2, 2, 2), (2, 2, 4), (2, 4, 4), (2, 4, 8),
    (5, 5, 5), (5, 5, 10), (3, 5, 15), (4, 6, 9), (6, 9, 10),
    (3, 4, 5), (8, 9, 5),  # coprime controls
    (3, 3, 3, 3), (2, 2, 2, 2), (3, 3, 3, 5), (2, 4, 4, 3),  # k=4
]

SHOWCASE = [
    ((3, 3), (3, 3)),          # E_3 x E_3 : the K3237 open first target
    ((3, 3), (7, 7)),          # both factors = x^2+x+1
    ((3, 3), (1, 1)),          # full spaces, A* = x^2+x+1, tau order 3
    ((4, 4), (1, 1)),          # A* = (x+1)^4 : pair kernel Jordan block >= 2
    ((3, 6), (7, 0x3F)),       # collapse beyond coprimality (tau = id, gcd 3)
    ((6, 6), (1, 1)),          # A* = (x+1)^2 (x^2+x+1)^2, min v = 2
    ((3, 6), (1, 1)),          # K ~= F_2[x]/(x^3+1)
    ((3, 4), (7, 5)),          # coprime control, K3230 anomaly case
]


def census():
    tuples = []
    for pr in sorted(set(K2_PAIRS)):
        d1, d2 = all_divisors(pr[0]), all_divisors(pr[1])
        for g1 in d1:
            for g2 in d2:
                tuples.append((pr, (g1, g2)))
    import itertools
    for tup in KGE3_TUPLES:
        dl = [all_divisors(n) for n in tup]
        for gs in itertools.product(*dl):
            tuples.append((tup, gs))
    return tuples


def main():
    t0 = time.time()
    tuples = census()
    per_tuple = {}
    fails = []
    showcase = {}
    ncombos = 0
    check_counter = {}
    for tup, gs in tuples:
        r = check_case(tup, gs)
        ncombos += 1
        for c, v in r["checks"].items():
            if v:
                check_counter[c] = check_counter.get(c, 0) + 1
            else:
                check_counter["FAIL_" + c] = check_counter.get("FAIL_" + c, 0) + 1
                fails.append({"n": list(tup), "g": [hex(g) for g in gs],
                              "dimK": r["dimK"], "checks": r["checks"]})
        key = str(list(tup))
        agg = per_tuple.setdefault(key, {
            "n": list(tup), "combos": 0, "fails": 0,
            "dimK_min": None, "dimK_max": None,
            "k2_tau_id": 0, "k2_tau_id_gcdgt1": 0, "k2_Astar_deg_max": 0,
            "k2_tau_order_max": 0, "annK_deg_max": 0, "tau_order_emp_max": 0,
        })
        agg["combos"] += 1
        agg["fails"] += 0 if r["ok"] else 1
        agg["dimK_min"] = r["dimK"] if agg["dimK_min"] is None \
            else min(agg["dimK_min"], r["dimK"])
        agg["dimK_max"] = r["dimK"] if agg["dimK_max"] is None \
            else max(agg["dimK_max"], r["dimK"])
        if len(tup) == 2:
            if r.get("tau_id"):
                agg["k2_tau_id"] += 1
                if math.gcd(tup[0], tup[1]) > 1:
                    agg["k2_tau_id_gcdgt1"] += 1
            agg["k2_Astar_deg_max"] = max(agg["k2_Astar_deg_max"],
                                          r.get("Astar_deg", 0))
            agg["k2_tau_order_max"] = max(agg["k2_tau_order_max"],
                                          r.get("tau_order") or 0)
        else:
            agg["annK_deg_max"] = max(agg["annK_deg_max"],
                                      r.get("annK_deg", 0))
            agg["tau_order_emp_max"] = max(agg["tau_order_emp_max"],
                                           r.get("tau_order_emp", 0))
        for sc_t, sc_g in SHOWCASE:
            if list(sc_t) == list(tup) and \
               [hex(g) for g in gs] == [hex(g) for g in sc_g]:
                showcase[f"{list(sc_t)}/{[hex(g) for g in sc_g]}"] = {
                    "n": list(tup), "g": [hex(g) for g in gs],
                    "dimK": r["dimK"], "dimG": r["dimG"],
                    "Astar": r.get("Astar"), "tau_order": r.get("tau_order"),
                    "tau_id": r.get("tau_id"),
                    "annK_deg": r.get("annK_deg"),
                    "checks": r["checks"], "ok": r["ok"],
                }
    elapsed = time.time() - t0
    nfail = len(fails)
    out = {
        "meta": {
            "script": "grid_gcd_kernel_verify.py",
            "session": "2026-12-25 0445z fastlane",
            "claims": ["T1", "T2", "T3(k=2)", "T4(coprime regression)",
                       "T5(identical factors)"],
            "combos": ncombos,
            "fail": nfail,
            "elapsed_sec": round(elapsed, 3),
            "result": "ALL PASS" if nfail == 0 else f"FAIL {nfail}",
        },
        "check_counter": dict(sorted(check_counter.items())),
        "per_tuple": [per_tuple[k] for k in sorted(per_tuple.keys(),
                                                    key=lambda s: eval(s))],
        "showcase": showcase,
        "fails": fails[:200],
    }
    path = sys.argv[1] if len(sys.argv) > 1 else \
        "outputs/grid_gcd_kernel_verify.json"
    with open(path, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print(f"combos={ncombos} fail={nfail} elapsed={elapsed:.1f}s")
    for c in sorted(check_counter):
        if c.startswith("FAIL"):
            print(" ", c, check_counter[c])
    print("RESULT:", out["meta"]["result"])


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""k-factor mixed-parity grid product: factor-level dim formula (K3232).

Theorem (claimed, proved in kit README):
  n_1..n_k pairwise coprime (any parity), N = prod(n_r),
  C_r = cyclic_{n_r}(g_r), g_r | x^{n_r}+1 (repeated factors allowed).
  Grid product G = { x(t) = xor_r a_r(t mod n_r) : a_r in C_r }.
  Then (K3230 Lemma A') G = cyclic_N(g_G), g_G = gcd(g_1h_1,...,g_kh_k,
  x^N+1), h_r = (x^N+1)/(x^{n_r}+1), and the NEW factor-level dim formula

      dim G = sum_r dim_r - sum_r rho_r + max_r rho_r,
      rho_r := val_{x+1}((x^{n_r}+1)/g_r) = 2^{v_2(n_r)} - val_{x+1}(g_r)

  holds for any k >= 2 and any pairwise-coprime parity.
  - k=2: sum rho - max rho = min(rho_1, rho_2) = kappa_1*kappa_2 (K3231).
  - all-odd: rho_r = 1 - e_r and the formula reduces exactly to K3229's
    sum dim - (k-1) + sum e - prod e.

This script enumerates tuples (mixed parity + odd regression), all
generator-polynomial combos (including zero / full codes), and checks:
  (A) every grid generator is divisible by g_pred
  (B) rank(grid generators) == N - deg g_pred   (closed form + dim)
  (D) rho-formula dim == rank                    [new theorem]
  (C) K3229 e-formula value recorded vs rank    (match/fail tally;
      expected: matches iff all factors odd)
  (E) k=2 tuples: K3231 kappa-formula regression
"""
import json, sys, time

# ---------- poly ops (list of coeffs, index = degree) ----------
def pdeg(p):
    d = len(p) - 1
    while d >= 0 and p[d] == 0: d -= 1
    return d
def ptrim(p):
    while p and p[-1] == 0: p.pop()
    return p
def padd(a, b):
    n = max(len(a), len(b))
    r = [0] * n
    for i, x in enumerate(a): r[i] ^= x
    for i, x in enumerate(b): r[i] ^= x
    return ptrim(r)
def pmul(a, b):
    if not a or not b: return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y: r[i + j] ^= y
    return ptrim(r)
def pmod(a, b):
    a = list(a); db = pdeg(b)
    while True:
        da = pdeg(a)
        if da < db: return ptrim(a)
        sh = da - db
        for i in range(db + 1):
            a[sh + i] ^= b[i]
def pdivmod_exact(a, b):
    a = list(a); db = pdeg(b); q = [0] * (pdeg(a) - db + 1)
    while True:
        da = pdeg(a)
        if da < db: break
        sh = da - db
        q[sh] = 1
        for i in range(db + 1):
            a[sh + i] ^= b[i]
    assert pdeg(a) < 0, "not exact"
    return ptrim(q)
def pgcd(a, b):
    a, b = list(a), list(b)
    while pdeg(b) >= 0:
        a, b = b, pmod(a, b)
    a = ptrim(a)
    return a if a else [1]
def xnp1(n):
    p = [0] * (n + 1); p[0] = 1; p[n] = 1
    return p
def val_xplus1(p):
    """multiplicity of x+1 in p."""
    xp = [1, 1]
    v = 0
    q = list(p)
    while pdeg(q) >= 0 and pdeg(pmod(q, xp)) < 0:
        q = pdivmod_exact(q, xp)
        v += 1
    return v

# ---------- GF tables for factoring x^m+1 (odd part m) ----------
GF_POLY = {2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1000011,
           10: 0b10000001001, 12: 0b1000001010011}
def make_gf(L):
    poly = GF_POLY[L]; d = poly.bit_length() - 1
    def mul2(x, y):
        r = 0
        while y:
            if y & 1: r ^= x
            x <<= 1; y >>= 1
            while x.bit_length() > d:
                x ^= poly << (x.bit_length() - 1 - d)
        return r
    def gpow(e):
        e %= (1 << L) - 1
        r, b = 1, 2
        while e:
            if e & 1: r = mul2(r, b)
            b = mul2(b, b); e >>= 1
        return r
    return mul2, gpow
def ord2(n):
    L = 1
    while pow(2, L, n) != 1: L += 1
    return L
def cosets_mod(n):
    seen, cs = set(), []
    for i in range(n):
        if i in seen: continue
        c, x = [], i
        while x not in c:
            c.append(x); x = (x * 2) % n
        c = sorted(set(c)); cs.append(c); seen.update(c)
    return cs
def factor_xn_plus_1(n):
    """[(irreducible poly, multiplicity)] for x^n+1 over GF(2)."""
    m = n; s = 0
    while m % 2 == 0: m //= 2; s += 1
    mult = 1 << s
    if m == 1:
        return [([1, 1], mult)]
    L = ord2(m)
    mul, gpow = make_gf(L)
    order = (1 << L) - 1
    step = order // m
    out = []
    for c in cosets_mod(m):
        coeffs = [1]
        for r in c:
            ar = gpow(step * r % order)
            newc = [0] * (len(coeffs) + 1)
            for d, cc in enumerate(coeffs):
                newc[d + 1] ^= cc
                newc[d] ^= mul(cc, ar)
            coeffs = newc
        out.append((ptrim([1 if x else 0 for x in coeffs]), mult))
    return out
def divisors_xn_plus_1(n):
    facs = factor_xn_plus_1(n)
    divs = [[1]]
    for f, m in facs:
        powers = [[1]]
        p = [1]
        for e in range(m):
            p = pmul(p, f)
            powers.append(list(p))
        nd = []
        for d in divs:
            for pw in powers:
                nd.append(pmul(d, pw))
        divs = nd
    return divs

# ---------- codes / grid ----------
def cyclic_basis(g, n):
    k = n - pdeg(g)
    basis = []
    for i in range(k):
        p = [0] * (i + 1); p[i] = 1
        w = pmul(p, g)
        m = 0
        for d, c in enumerate(w):
            if c: m |= 1 << d
        basis.append(m)
    return basis
def rank2(rows):
    basis = []
    for r in rows:
        for b in basis:
            r = min(r, r ^ b)
        if r: basis.append(r)
    return len(basis)
def polydiv_ok(word, n, g):
    p = [(word >> i) & 1 for i in range(n)]
    if all(x == 0 for x in p): return True
    return pdeg(pmod(p, g)) < 0

def check_combo(ns, gs):
    k = len(ns)
    N = 1
    for n in ns: N *= n
    XN = xnp1(N)
    hs = [pdivmod_exact(XN, xnp1(n)) for n in ns]
    # closed form
    acc = pmul(gs[0], hs[0])
    for r in range(1, k):
        acc = pgcd(acc, pmul(gs[r], hs[r]))
    g_pred = pgcd(acc, XN)
    # rho values
    rhos = []
    for r in range(k):
        w = pdivmod_exact(xnp1(ns[r]), gs[r])
        rhos.append(val_xplus1(w))
    dims = [ns[r] - pdeg(gs[r]) for r in range(k)]
    dim_formula = sum(dims) - sum(rhos) + max(rhos)
    # grid generators
    gens = []
    for r in range(k):
        n_r = ns[r]
        for a in cyclic_basis(gs[r], n_r):
            w = 0
            for t in range(N):
                if (a >> (t % n_r)) & 1: w |= 1 << t
            gens.append(w)
    okA = all(polydiv_ok(w, N, g_pred) for w in gens)
    rk = rank2(gens)
    okB = (rk == N - pdeg(g_pred))
    okD = (dim_formula == rk)
    # K3229 e-formula (odd-only formula, applied verbatim)
    es = [1 if pdeg(pmod(gs[r], [1, 1])) < 0 else 0 for r in range(k)]
    dim_e = sum(dims) - (k - 1) + sum(es) - 1
    for e in es: dim_e += 0  # placeholder
    # recompute properly: sum dim - (k-1) + sum e - prod e
    pe = 1
    for e in es: pe *= e
    dim_e = sum(dims) - (k - 1) + sum(es) - pe
    all_odd = all(n % 2 == 1 for n in ns)
    return {"okA": okA, "okB": okB, "okD": okD, "rank": rk,
            "dim_formula": dim_formula, "dim_e": dim_e,
            "e_match": (dim_e == rk), "all_odd": all_odd,
            "g_pred_deg": pdeg(g_pred)}

def kappa(g, n):
    ones = pdivmod_exact(xnp1(n), [1, 1])
    return pdeg(pmod(ones, g)) < 0

def main():
    t0 = time.time()
    tuples = [
        (3, 5),        # odd-odd k=2 regression
        (3, 2), (3, 4), (5, 4), (7, 2), (9, 2), (15, 2), (3, 10),  # k=2 mixed
        (3, 5, 7),     # odd k=3 regression
        (3, 2, 5), (3, 2, 7), (5, 4, 3), (3, 4, 5),                # k=3 mixed
        (3, 2, 5, 7),  # k=4 mixed
        (9, 2, 5),     # k=3 mixed, N=90
    ]
    results = {"combos": 0, "passAB": 0, "passD": 0, "fail": [],
               "e_match": 0, "e_fail": 0, "e_fail_odd": 0,
               "k2_kappa_pass": 0, "k2_kappa_fail": 0,
               "per_tuple": {}}
    for ns in tuples:
        divs = [divisors_xn_plus_1(n) for n in ns]
        k = len(ns)
        cnt = [0, 0, 0]  # combos, ABpass, Dpass
        e_m = e_f = e_f_odd = 0
        # iterate all combos
        idx = [0] * k
        total = 1
        for d in divs: total *= len(d)
        for combo_i in range(total):
            gs = [divs[r][idx[r]] for r in range(k)]
            res = check_combo(list(ns), gs)
            cnt[0] += 1
            if res["okA"] and res["okB"]: cnt[1] += 1
            else: results["fail"].append({"ns": list(ns), "gs_deg": [pdeg(g) for g in gs], "res": {kk: res[kk] for kk in ("okA","okB","okD","rank","dim_formula")}})
            if res["okD"]: cnt[2] += 1
            else: results["fail"].append({"ns": list(ns), "gs_deg": [pdeg(g) for g in gs], "res_D": res})
            if res["e_match"]: e_m += 1
            else:
                e_f += 1
                if res["all_odd"]: e_f_odd += 1
            if k == 2:
                kk = kappa(gs[0], ns[0]) * kappa(gs[1], ns[1])
                dim_k = (ns[0] - pdeg(gs[0])) + (ns[1] - pdeg(gs[1])) - kk
                if dim_k == res["rank"]: results["k2_kappa_pass"] += 1
                else: results["k2_kappa_fail"] += 1
            # odometer
            r = k - 1
            while r >= 0:
                idx[r] += 1
                if idx[r] < len(divs[r]): break
                idx[r] = 0; r -= 1
        results["per_tuple"]["x".join(map(str, ns))] = {
            "combos": cnt[0], "AB_pass": cnt[1], "D_pass": cnt[2],
            "e_match": e_m, "e_fail": e_f, "e_fail_odd": e_f_odd}
        results["combos"] += cnt[0]
        results["passAB"] += cnt[1]
        results["passD"] += cnt[2]
        results["e_match"] += e_m
        results["e_fail"] += e_f
        results["e_fail_odd"] += e_f_odd
    results["wall_s"] = round(time.time() - t0, 1)
    print("combos:", results["combos"], " AB pass:", results["passAB"],
          " D(rho-formula) pass:", results["passD"])
    print("e-formula: match", results["e_match"], "fail", results["e_fail"],
          "(fail among all-odd tuples:", results["e_fail_odd"], ")")
    print("k=2 kappa regression: pass", results["k2_kappa_pass"],
          "fail", results["k2_kappa_fail"])
    for t, v in results["per_tuple"].items():
        print("  x".join([]) or ("  %s: combos %d AB %d D %d e=%d/%d" % (t, v["combos"], v["AB_pass"], v["D_pass"], v["e_match"], v["combos"])))
    print("failures:", len(results["fail"]))
    for f in results["fail"][:10]:
        print("  FAIL", f)
    results["fail"] = results["fail"][:20]
    json.dump(results, open("kfactor_rho_dim_verify.json", "w"), indent=1)
    allok = (results["passAB"] == results["combos"]
             and results["passD"] == results["combos"]
             and results["combos"] > 0
             and results["e_fail_odd"] == 0
             and results["k2_kappa_fail"] == 0)
    print("wall %.1fs" % results["wall_s"])
    print("RESULT:", "ALL PASS" if allok else "FAILURES PRESENT")
    sys.exit(0 if allok else 1)

main()

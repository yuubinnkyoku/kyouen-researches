#!/usr/bin/env python3
"""Census: does K3227 Lemma A's grid gcd closed form
    g_G = gcd(g1*h1, g2*h2, x^N+1),  h_i = (x^N+1)/(x^{n_i}+1)
extend to coprime pairs with EVEN factors (repeated-root regime)?

K3227 (published, 0050z) states Lemma A for odd coprime n1,n2 and lists
even length as open (K3225 side handles E_m x E_n with explicit
repeated-root generators). K3225 published E4xE3 -> (x+1)Phi3^3,
E4xE5 -> (x+1)Phi5^3, E6xE5 -> (x+1)Phi5*Phi15^2.

Method per (n1,n2,g1,g2):
  G' = grid product {a xor b : a in C1, b in C2} relabeled by
  CRT (t = a mod n1, t = b mod n2), as a LINEAR code spanned by
  dim1+dim2 generators (row-broadcasts of C1 basis + col-broadcasts
  of C2 basis). Checks:
  (A) every generator divisible by g_pred (=> G' subset of ideal (g_pred))
  (B) rank(G') == N - deg g_pred   (=> equality, since F2[x]/(x^N+1)
      ideals are (h), h | x^N+1, and |(g)| = 2^(N-deg g))
  (C) dim formula dim1+dim2-1+e1+e2-e1e2 == rank (K3227's formula,
      e_i = [(x+1) | g_i]) — recorded separately.
Also: K3225 special cases (E4xE3, E4xE5, E6xE5) generator comparison,
and E3 x R31 (N=93, outside cap) vs the published 929 class generator.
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
    a = list(a); db = pdeg(b); inv = 1
    while True:
        da = pdeg(a)
        if da < db: return ptrim(a)
        sh = da - db
        for i in range(db + 1):
            a[sh + i] ^= b[i]
def pdivmod_exact(a, b):
    # exact division (b divides a)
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
    if not a: return [1]
    # normalize monic
    lead = a[-1]
    if lead == 1: return a
    return [x for x in a]  # over GF(2) lead is always 1
def xnp1(n):
    p = [0] * (n + 1); p[0] = 1; p[n] = 1
    return p
def pdiff_str(a, b):
    return str(pdeg(a)) + ":" + "".join(map(str, reversed(a)))

# ---------- GF for factoring x^m+1 (m odd part) ----------
GF_POLY = {2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1000011,
           10: 0b10000001001, 12: 0b1000001010011}
def make_gf(L):
    poly = GF_POLY[L]; pdeg_ = poly.bit_length() - 1
    def mul(x, y):
        r = 0
        while y:
            if y & 1: r ^= x
            x <<= 1; y >>= 1
            if x.bit_length() > pdeg_: x ^= poly << (x.bit_length() - 1 - pdeg_)
        # note: reduce after each shift
        return r
    # simpler correct mul
    def mul2(x, y):
        r = 0
        while y:
            if y & 1: r ^= x
            x <<= 1; y >>= 1
            while x.bit_length() > pdeg_:
                x ^= poly << (x.bit_length() - 1 - pdeg_)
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
    """Return [(irreducible poly, multiplicity)] for x^n+1 over GF(2)."""
    m = n
    s = 0
    while m % 2 == 0: m //= 2; s += 1
    mult = 1 << s
    if m == 1:
        return [([1, 1], mult)]  # x+1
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
        out.append((ptrim(coeffs), mult))
    return out
def divisors_xn_plus_1(n):
    facs = factor_xn_plus_1(n)
    divs = [[1]]
    for f, m in facs:
        powers = [[1]]  # f^0 = 1 (constant one)
        cur = []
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
    """basis words (bitmasks over n positions) of cyclic_n(g)."""
    k = n - pdeg(g)
    basis = []
    for i in range(k):
        p = [0] * (i + 1); p[i] = 1
        w = pmul(p, g)
        # reduce mod x^n+1 (deg < n already since deg(g)+i <= n-1)
        m = 0
        for d, c in enumerate(w):
            if c: m |= 1 << d
        basis.append(m)
    return basis
def rank2(rows, nbits):
    basis = []
    for r in rows:
        for b in basis:
            r = min(r, r ^ b)
        if r: basis.append(r)
    return len(basis)
def polydiv_ok(word, n, g):
    """word bitmask over n positions -> poly; check g | poly."""
    p = [(word >> i) & 1 for i in range(n)]
    if all(x == 0 for i, x in enumerate(p)): return True
    return pdeg(pmod(p, g)) < 0

def check_pair(n1, n2, g1, g2):
    N = n1 * n2
    XN = xnp1(N)
    h1 = pdivmod_exact(XN, xnp1(n1))
    h2 = pdivmod_exact(XN, xnp1(n2))
    g_pred = pgcd(pgcd(pmul(g1, h1), pmul(g2, h2)), XN)
    # generators: row broadcasts of C1 basis, col broadcasts of C2 basis
    gens = []
    for a in cyclic_basis(g1, n1):
        w = 0
        for t in range(N):
            if (a >> (t % n1)) & 1: w |= 1 << t
        gens.append(w)
    for b in cyclic_basis(g2, n2):
        w = 0
        for t in range(N):
            if (b >> (t % n2)) & 1: w |= 1 << t
        gens.append(w)
    okA = all(polydiv_ok(w, N, g_pred) for w in gens)
    rk = rank2(gens, N)
    okB = (rk == N - pdeg(g_pred))
    e1 = 1 if pdeg(pmod(g1, [1, 1])) < 0 else 0
    e2 = 1 if pdeg(pmod(g2, [1, 1])) < 0 else 0
    dimf = (n1 - pdeg(g1)) + (n2 - pdeg(g2)) - 1 + e1 + e2 - e1 * e2
    # kernel indicator: kappa_i = [1_{n_i} in C_i] = [g_i | (x^{n_i}+1)/(x+1)]
    def kappa(g, n):
        ones = pdivmod_exact(xnp1(n), [1, 1])
        return pdeg(pmod(ones, g)) < 0
    k1 = kappa(g1, n1); k2 = kappa(g2, n2)
    dimk = (n1 - pdeg(g1)) + (n2 - pdeg(g2)) - k1 * k2
    return okA, okB, (dimf == rk), (dimk == rk), rk, N - pdeg(g_pred), g_pred


def gen_from_cosets(used, n, L):
    mul, gpow = make_gf(L)
    order = (1 << L) - 1
    step = order // n
    g = [1]
    for c in used:
        # minpoly of gpow(step*c)
        coeffs = [1]
        for r in c:
            ar = gpow(step * r % order)
            newc = [0] * (len(coeffs) + 1)
            for d, cc in enumerate(coeffs):
                newc[d + 1] ^= cc
                newc[d] ^= mul(cc, ar)
            coeffs = newc
        mp = [1 if x else 0 for x in coeffs]
        ng = [0] * (len(g) + len(mp) - 1)
        for d1, c1 in enumerate(g):
            if c1:
                for d2, c2 in enumerate(mp):
                    if c2: ng[d1 + d2] ^= c1 * c2
        g = ng
    return ptrim(g)

def special_93_check():
    """E3 x R31 (N=93): grid gcd vs published 929 class generator."""
    n1, n2 = 3, 31
    N = 93
    # R31 generator from defining reps {0,1,5,11,15} (T_R = {0} u H u 9H)
    cs31 = cosets_mod(31)
    repsR = [0, 1, 5, 11, 15]
    usedR = [next(c for c in cs31 if c[0] == r) for r in repsR]
    gR = gen_from_cosets(usedR, 31, 5)
    # published 93-class generator reps
    cs93 = cosets_mod(93)
    reps93 = [0, 1, 5, 7, 9, 11, 15, 17, 21, 23, 33]
    used93 = [next(c for c in cs93 if c[0] == r) for r in reps93]
    g93 = gen_from_cosets(used93, 93, 10)
    XN = xnp1(93)
    h1 = pdivmod_exact(XN, xnp1(3))
    h2 = pdivmod_exact(XN, xnp1(31))
    g_pred = pgcd(pgcd(pmul([1, 1], h1), pmul(gR, h2)), XN)
    match = (g_pred == g93)
    return {"match": match, "deg_pred": pdeg(g_pred), "deg_pub": pdeg(g93),
            "gen_pred": "".join(map(str, reversed(g_pred))),
            "gen_pub": "".join(map(str, reversed(g93)))}

def main():
    t0 = time.time()
    results = {"pairs": 0, "pass": 0, "dim_formula_pass": 0, "dim_kernel_formula_pass": 0, "fail": [], "old_only": [], "new_only": []}
    parity_stat = {"even-involved": [0, 0], "odd-odd": [0, 0]}
    pairs = []
    for n1 in range(2, 17):
        for n2 in range(n1 + 1, 17):
            if n1 * n2 > 90: continue
            import math
            if math.gcd(n1, n2) != 1: continue
            pairs.append((n1, n2))
    for (n1, n2) in pairs:
        d1s = divisors_xn_plus_1(n1)
        d2s = divisors_xn_plus_1(n2)
        par = "even-involved" if (n1 % 2 == 0 or n2 % 2 == 0) else "odd-odd"
        for g1 in d1s:
            for g2 in d2s:
                okA, okB, okC, okD, rk, dimpred, _ = check_pair(n1, n2, g1, g2)
                results["pairs"] += 1
                parity_stat[par][0] += 1
                if okA and okB:
                    results["pass"] += 1
                    parity_stat[par][1] += 1
                else:
                    results["fail"].append({"n1": n1, "n2": n2,
                        "g1": pdiff_str(g1, 0), "g2": pdiff_str(g2, 0),
                        "okA": okA, "okB": okB, "rank": rk, "dimpred": dimpred})
                if okC: results["dim_formula_pass"] += 1
                if okD: results["dim_kernel_formula_pass"] += 1
                if okC and not okD: results["old_only"].append(1)
                if okD and not okC: results["new_only"].append({"n1": n1, "n2": n2, "g1deg": pdeg(g1), "g2deg": pdeg(g2), "e1": e1 if False else None})
    # K3225 special cases: E_m x E_n with g1=g2=x+1
    specials = {}
    for (n1, n2) in [(4, 3), (4, 5), (6, 5)]:
        okA, okB, okC, okD, rk, dp, gp = check_pair(n1, n2, [1, 1], [1, 1])
        specials[f"E{n1}xE{n2}"] = {
            "ok": okA and okB, "dim": rk,
            "gen_deg": pdeg(gp),
            "gen": "".join(map(str, reversed(gp))),
        }
    print("pairs checked:", results["pairs"], " pass:", results["pass"],
          " dim_formula_pass(old e-form):", results["dim_formula_pass"],
          " dim_kernel_formula_pass:", results["dim_kernel_formula_pass"])
    print("new_only count:", len(results["new_only"]), " old_only count:", len(results["old_only"]))
    results["new_only"] = results["new_only"][:20]
    print("parity:", parity_stat)
    print("failures:", len(results["fail"]))
    for f in results["fail"][:10]:
        print("  FAIL", f)
    sp93 = special_93_check()
    results["special_93"] = sp93
    print("E3xR31 special (N=93):", sp93["match"], "deg", sp93["deg_pred"], "vs pub", sp93["deg_pub"])
    print("K3225 specials:")
    for k, v in specials.items():
        print(" ", k, v)
    # expected K3225 generators (x+1)*Phi^k forms, verify degree:
    exp = {"E4xE3": (7, "1110000000001"[:0] or None), "E4xE5": (7, None), "E6xE5": (9, None)}
    # E4xE3: deg 7 (x+1)(x^2+x+1)^3 ; E4xE5: deg 13 (x+1)*Phi5^3 ; E6xE5: deg 21
    expdeg = {"E4xE3": 7, "E4xE5": 13, "E6xE5": 21}
    for k, d in expdeg.items():
        got = specials[k]["gen_deg"]
        print(f"  {k}: gen deg {got} (K3225 published {d}) match: {got == d}")
    results["specials"] = specials
    results["specials_expected_deg"] = expdeg
    results["parity_stat"] = parity_stat
    results["wall_s"] = round(time.time() - t0, 1)
    json.dump(results, open("census_even_grid_gcd.json", "w"), indent=1)
    print("wall %.1fs" % results["wall_s"])
    allok = results["pass"] == results["pairs"] and results["pairs"] > 0 and sp93["match"]
    print("RESULT:", "ALL PASS" if allok else "FAILURES PRESENT")
    sys.exit(0 if allok else 1)

main()

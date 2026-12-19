#!/usr/bin/env python3
"""k10bounds: exact certification of the 8 C10 failure-interval boundaries.

For each boundary of the 4 float failure intervals of C10 (K2666), the
crossing structure was identified by float exploration (k10bounds_explore):
just OUTSIDE the interval the W-winner is a pair (or window) candidate with
value Q(t); just INSIDE the W- and D-minima are both the horizontal pair of
the value rung r with value 2|x_r|.  The boundary is the crossing
Q(t) = 2|x_r(t)|, a polynomial equation with integer coefficients.

This script certifies, EXACTLY (Python int / Fraction):
  1. the crossing polynomial P (integer coefficients, from the model);
  2. Sturm: P has exactly ONE root in (t*-1e-5, t*+1e-5) and in
     (t*-1e-3, t*+1e-3);
  3. exact opposite signs of P at the two rational spots t* -/+ 2e-6,
     with the failure side matching the enter/exit flag;
  4. exact integer W/D at both spots (homogenized): INSIDE spot has
     W = D = 2|x_r| exactly (failure), OUTSIDE spot has gap = D - W > 0;
  5. an exact isolating interval of width 2e-12 for the boundary root
     (exact rational bisection on P);
  6. gcd of P with all elementary factors Re/Im((t+i)^n), n <= 30, with
     (t^2+1), and with the collapse quadratics (t^2-2), (t^2-3)
     (isolated collapse points of BOTH k=8 and k=9):
     whether the root admits an elementary (cot) / collapse form;
  7. the mixed cofactor C (P divided by all elementary+collapse factors):
     degree, Sturm count 1 in the +-1e-5 bracket, rational-root test,
     even-polynomial check (C in Q[t^2] -> u-poly), and a mod-p
     irreducibility certificate over F_p (squarefree + Frobenius test)
     which lifts to irreducibility over Q.

NOT claimed here: the universal statement "failure set = 4 intervals +
2 isolated points" (that needs the full candidate analysis over all t;
k10full).
What is certified: each of the 8 float boundaries is the unique root (in
its bracket) of the stated integer crossing polynomial, with the exact
local failure structure on both sides at exact rational spots.
"""
import json
import os
from fractions import Fraction as Fr
from k10prelim import (PXp, PYp, MP, pev, iev, WD_int, DEG,
                       _sturm_chain, sturm_count, _cipow_poly,
                       _ptrim, _rational_roots_exact)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "outputs")
K = 10


def psub(a, b):
    return [x - y for x, y in zip(a, b)]


def padd(a, b):
    return [x + y for x, y in zip(a, b)]


def pev_frac(p, t):
    """exact Fraction evaluation, p low-to-high."""
    r = Fr(0)
    for c in reversed(p):
        r = r * t + Fr(c)
    return r


def pdiv(a, b):
    """exact polynomial division over Fractions: (quotient, remainder)."""
    fa = [Fr(x) for x in _ptrim(list(a))]
    fb = [Fr(x) for x in _ptrim(list(b))]
    db = len(fb) - 1
    q = [Fr(0)] * max(0, len(fa) - db)
    rem = fa[:]
    while len(rem) - 1 >= db and any(x != 0 for x in rem):
        shift = len(rem) - 1 - db
        c = rem[-1] / fb[-1]
        q[shift] = c
        for i in range(len(fb)):
            rem[shift + i] -= c * fb[i]
        while len(rem) > 1 and rem[-1] == 0:
            rem.pop()
    return q, rem


def pgcd(a, b):
    """gcd of two integer polys over Q, returned primitive integer."""
    a = [Fr(x) for x in _ptrim(list(a))]
    b = [Fr(x) for x in _ptrim(list(b))]
    while any(x != 0 for x in b):
        _, r = pdiv(a, b)
        a, b = b, [Fr(x) for x in _ptrim(r)]
    g = _ptrim([Fr(x) for x in a])
    if not g:
        return [0]
    den = 1
    from math import lcm
    for x in g:
        den = lcm(den, x.denominator)
    g = [int(x * den) for x in g]
    from math import gcd
    c = 0
    for x in g:
        c = gcd(c, abs(x))
    if c > 1:
        g = [x // c for x in g]
    return g


def elementary_factors():
    """Re/Im((t+i)^n) for n = 1..34 (covers all cot-lemma values relevant
    to the k=10 problem, incl. cot(5pi/34) ~ Re34-half / cot(pi/19) ~
    Im19; any elementary factor of a boundary polynomial has degree
    <= 19 = deg P), plus t^2+1, the collapse quadratics, and the k=10
    QUARTIC collapse polynomials (cot(pi/5), cot(pi/10) sit INSIDE
    intervals 1 and 3, so their min polys must be in the census)."""
    out = {}
    for n in range(1, 35):
        re, im = _cipow_poly(n)
        out["Re%d" % n] = _ptrim(list(re))
        out["Im%d" % n] = _ptrim(list(im))
    out["T2P1"] = [1, 0, 1]
    out["Q2"] = [-2, 0, 1]   # t^2 - 2 (collapse 1+sqrt2)
    out["Q3"] = [-3, 0, 1]   # t^2 - 3 (collapse sqrt3)
    out["Q4A"] = [1, 0, -10, 0, 5]   # 5t^4-10t^2+1 (collapse cot(pi/5))
    out["Q4B"] = [5, 0, -10, 0, 1]   # t^4-10t^2+5 (collapse cot(pi/10))
    return out


def pgcd_selftest():
    """validate pgcd/pdiv on identities valid for the k=9 model."""
    ok = []
    efs = elementary_factors()
    # k-agnostic: Im((t+i)^10) = 2 Re5 Im5 -> gcd(Im10, Re5) = Re5 (deg 5)
    g = pgcd(efs["Im10"], efs["Re5"])
    ok.append(("gcd(Im10,Re5)=Re5", _ptrim(g) == _ptrim(efs["Re5"])))
    # k-agnostic: Re4 = (t^2+2t-1)(t^2-2t-1)
    q, r = pdiv(efs["Re4"], [-1, 2, 1])
    ok.append(("Re4/(t^2+2t-1) exact", not any(x != 0 for x in r)))
    # k=10 model: H0 = (t^2+1)^10 (z_10 = (t-i)^10(t+i)^10 is real)
    from k10prelim import _tsq_pow
    ok.append(("H0=(t^2+1)^10", _ptrim(list(MP["H0"])) == _ptrim(_tsq_pow(10))))
    # k=10 model: x0 = 0 (imaginary part of the real z_10 = (t^2+1)^10)
    ok.append(("x0=0", all(c == 0 for c in MP["x0"])))
    # k=10 model: Im((t+i)^20) = -x_10 (conjugation flips the imaginary
    # part; x_10 = Im((t-i)^20))
    ok.append(("Im20=-x10", _ptrim(list(efs["Im20"])) ==
               _ptrim([-c for c in MP["x10"]])))
    # certificate machinery: t^4 - 2 is irreducible over Q (pattern [4]
    # mod 5 kills (2,2))
    c1 = _irred_cert([-2, 0, 0, 0, 1])
    ok.append(("cert(t^4-2)=irreducible", c1["verdict"] == "irreducible"))
    # t^4 + 4 = (t^2-2t+2)(t^2+2t+2) is REDUCIBLE: the certificate must
    # NOT claim irreducibility
    c2 = _irred_cert([4, 0, 0, 0, 1])
    ok.append(("cert(t^4+4) not irreducible", c2["verdict"] != "irreducible"))
    # palindrome tower: x^2+1 = x*(x + 1/x) -> v(z) = z
    ok.append(("tower(x^2+1)=z", _palindrome_tower([1, 0, 1]) == [0, 1]))
    # exact rational roots: 2t-1 -> {1/2}; t^4-2 -> {}; t^2-t -> {0,1};
    # Re((t+i)^13) -> {0} (the k8prelim-era _rational_roots_none missed this)
    ok.append(("rr(2t-1)={1/2}",
               _rational_roots_exact([-1, 2]) == [Fr(1, 2)]))
    ok.append(("rr(t^4-2)={}",
               _rational_roots_exact([-2, 0, 0, 0, 1]) == []))
    ok.append(("rr(t^2-t)={0,1}",
               _rational_roots_exact([0, -1, 1]) == [Fr(0), Fr(1)]))
    ok.append(("rr(Re13)={0} (k8prelim-era bug, K2661)",
               _rational_roots_exact(_ptrim(list(efs["Re13"]))) == [Fr(0)]))
    # quartic-composite w-ansatz cert: synthetic REDUCIBLE case
    # B = x^4-x^3-2x^2-9x+4 = (x^2+2)^2 - x(x+3)^2, so B(S^2) =
    # w(S)w(-S) with w = S^4+S^3+3S+2; the cert must find a solution and
    # the reconstructed w must satisfy w(S)w(-S) = B(S^2) exactly
    Bsyn = [4, -9, -2, -1, 1]
    csyn = _quartic_composite_irred_cert(Bsyn)
    ok.append(("wcert(Bsyn)=reducible", csyn["verdict"] == "reducible"))
    if csyn["verdict"] == "reducible":
        s0 = csyn["solutions"][0]
        a0, a1 = Fr(s0["a0"]), Fr(s0["a1"])
        c0, c1 = Fr(s0["c0"]), Fr(s0["c1"])
        w = [Fr(0)] * 9
        for i, x in enumerate([a0, a1, Fr(1)]):
            w[2 * i] += x
        for i, x in enumerate([c0, c1]):
            w[2 * i + 1] += x
        w = _ptrim(w)
        wm = [x if i % 2 == 0 else -x for i, x in enumerate(w)]
        prod = [Fr(0)] * (len(w) + len(wm) - 1)
        for i, x in enumerate(w):
            if x == 0:
                continue
            for j, y in enumerate(wm):
                prod[i + j] += x * y
        Wt = [Fr(0)] * 9
        for i, x in enumerate(Bsyn):
            Wt[2 * i] += x
        ok.append(("wcert(Bsyn) w(S)w(-S)=B(S^2)",
                   _ptrim(prod) == _ptrim(Wt)))
    # quartic-composite w-ansatz cert: IRREDUCIBLE case x^4-x-1
    # (B0/B4 = -1 not a rational square)
    cinv = _quartic_composite_irred_cert([-1, -1, 0, 0, 1])
    ok.append(("wcert(x^4-x-1)=irreducible",
               cinv["verdict"] == "irreducible"))
    return ok


# ---------------- mod-p irreducibility certificate --------------------------

def _fp_trim(u, p):
    u = [c % p for c in u]
    while u and u[-1] == 0:
        u.pop()
    return u


def _fp_mulmod(a, b, f, p):
    """(a*b) mod f over F_p; f unit leading."""
    n = len(f) - 1
    prod = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                prod[i + j] = (prod[i + j] + x * y) % p
    prod = _fp_trim(prod, p)
    # reduce degree < n
    flc = f[-1]
    inv = pow(flc, p - 2, p)
    while len(prod) - 1 >= n and prod:
        sh = len(prod) - 1 - n
        c = prod[-1] * inv % p
        for i, fc in enumerate(f):
            prod[sh + i] = (prod[sh + i] - c * fc) % p
        prod = _fp_trim(prod, p)
    return prod if prod else []


def _fp_powmod(a, e, f, p):
    """a^e mod f over F_p (binary exponentiation)."""
    n = len(f) - 1
    r = [1] if n > 0 else [0]
    r = _fp_trim(r, p)
    if not r:
        r = []
    base = _fp_trim(list(a), p)
    while e > 0:
        if e & 1:
            r = _fp_mulmod(r, base, f, p)
        base = _fp_mulmod(base, base, f, p)
        e >>= 1
    return r


def _fp_gcd(a, b, p):
    a = _fp_trim(list(a), p)
    b = _fp_trim(list(b), p)
    while b:
        # divide a by b
        inv = pow(b[-1], p - 2, p)
        u = list(a)
        while u and len(u) - 1 >= len(b) - 1:
            sh = len(u) - len(b)
            c = u[-1] * inv % p
            for i, bc in enumerate(b):
                u[sh + i] = (u[sh + i] - c * bc) % p
            u = _fp_trim(u, p)
        a, b = b, u
    return a


def _fp_irreducible(f, p):
    """irreducibility of f over F_p by squarefree + Frobenius test.
    f: int coeffs low->high, primitive, p not dividing content/lc.
    Returns (verdict, details dict)."""
    fm = _fp_trim(list(f), p)
    if not fm:
        return False, {"error": "f vanishes mod p"}
    n = len(fm) - 1
    if n <= 0:
        return False, {"error": "constant mod p"}
    if n == 1:
        return True, {"deg": 1}
    # squarefree: gcd(f, f') = 1
    fder = [(i * c) % p for i, c in enumerate(fm)][1:]
    g = _fp_gcd(fm, fder, p)
    if len(g) - 1 != 0 or (g and g[0] % p == 0):
        if g and any(x % p for x in g):
            return False, {"error": "not squarefree mod p", "gcd_deg": len(g) - 1}
    # Frobenius: X = x mod f, then X^(p^i)
    x = [0, 1] if n > 1 else [0]
    x = _fp_trim(x, p)
    if len(x) - 1 >= len(fm):
        x = _fp_mulmod([0, 1], [1], fm, p)  # reduce x mod f
    # ensure x reduced mod f
    if len(x) > n:
        x = x[:n] if all(c == 0 for c in x[n:]) else x
        # proper reduction:
        x = _fp_mulmod([0, 1], [1], fm, p) if n == 0 else x
    # compute x^(p^i) iteratively
    def frob(g):
        return _fp_powmod(g, p, fm, p)
    # check x^(p^n) == x
    gi = x
    for _ in range(n):
        gi = frob(gi)
    if gi != x:
        return False, {"error": "x^(p^n) != x", "deg": n}
    # for each prime q | n: gcd(x^(p^(n/q)) - x, f) = 1
    qs = []
    m = n
    d = 2
    while d * d <= m:
        if m % d == 0:
            qs.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        qs.append(m)
    for q in qs:
        if n % q:
            continue
        e = n // q
        gj = x
        for _ in range(e):
            gj = frob(gj)
        diff = list(gj)
        diffp = _fp_trim([c - (x[i] if i < len(x) else 0)
                          for i, c in enumerate(diff)], p)
        if diffp and len(diffp) > n:
            diffp = _fp_mulmod(diffp, [1], fm, p)
        g2 = _fp_gcd(fm, diffp, p)
        if g2 and any(c % p for c in g2) and len(g2) - 1 >= 1:
            return False, {"error": "gcd with x^(p^(n/q))-x nontrivial",
                           "q": q, "gcd_deg": len(g2) - 1}
    return True, {"deg": n, "primes_q": qs}


def _try_irred_cert(f, primes=None):
    """find a prime p (not dividing lc) with f irreducible mod p."""
    if primes is None:
        primes = [m for m in range(2, 300)
                  if all(m % q for q in range(2, m) if q * q <= m)]
    lc = _ptrim(list(f))[-1]
    for p in primes:
        if lc % p == 0:
            continue
        ok, det = _fp_irreducible(f, p)
        if ok:
            return p, det
    return None, None


def _partitions(n, minpart=2):
    """all partitions of n into parts >= minpart, as sorted tuples."""
    out = []

    def rec2(rem, mx, acc):
        if rem == 0:
            out.append(tuple(sorted(acc)))
            return
        for v in range(minpart, min(rem, mx) + 1):
            rec2(rem - v, v, acc + [v])

    rec2(n, n, [])
    return out


def _can_group(pattern, parts):
    """can the multiset `pattern` be split into groups with sums exactly
    the multiset `parts`?  (exact bin packing, backtracking)"""
    pattern = sorted(pattern, reverse=True)
    parts = sorted(parts, reverse=True)
    if sum(pattern) != sum(parts):
        return False

    def bt(items, bins):
        if not items:
            return all(b == 0 for b in bins)
        # prune: largest item into some bin
        it = items[0]
        rest = items[1:]
        tried = set()
        for i, b in enumerate(bins):
            if b >= it and b not in tried:
                tried.add(b)
                nb = list(bins)
                nb[i] = b - it
                if bt(rest, nb):
                    return True
        return False

    return bt(pattern, list(parts))


def _irred_cert(f):
    """Irreducibility certificate for primitive integer poly f over Q.

    Method: rational-root test excludes linear factors; then for a list of
    primes p not dividing lc(f), compute the mod-p irreducible degree
    patterns (good primes only: pattern degree sum == deg f, i.e. f mod p
    squarefree).  Any factorization f = prod F_i over Q with degrees
    (n_1..n_r) forces every good-prime pattern to be a REFINEMENT of
    (n_1..n_r) (Dedekind: p !| lc(f) and f mod p squarefree => the mod-p
    factor degrees split along the Q-factors).  Enumerate all candidate
    partitions of deg f (parts >= 2, no rational roots) and keep those
    compatible with all observed patterns; if the only survivor is the
    trivial partition (deg f), f is irreducible over Q.
    """
    ft = _ptrim(list(f))
    n = len(ft) - 1
    rr = _rational_roots_exact(ft)
    base = dict(deg=n, no_rational_root=(len(rr) == 0),
               rational_roots=[str(x) for x in rr])
    if n <= 1:
        return dict(verdict="trivial", **base)
    lc = ft[-1]
    patterns = {}
    feas = None
    primes_used = []
    for p in [m for m in range(2, 300)
              if all(m % q for q in range(2, m) if q * q <= m)]:
        if lc % p == 0:
            continue
        pat = _fp_ddf_patterns(ft, p)
        if pat is None or sum(pat) != n:
            continue  # bad prime (not squarefree mod p)
        patterns[p] = pat
        primes_used.append(p)
        # candidate partitions compatible with all patterns so far
        cands = _partitions(n, 2 if base["no_rational_root"] else 1)
        alive = []
        for part in cands:
            okall = all(_can_group(patterns[q], part) for q in primes_used)
            if okall:
                alive.append(part)
        feas = alive
        if feas == [(n,)]:
            return dict(verdict="irreducible", primes=primes_used,
                        patterns={str(q): patterns[q] for q in primes_used},
                        feasible_partitions=[list(x) for x in feas], **base)
        if not feas:
            return dict(verdict="contradiction", primes=primes_used,
                        patterns={str(q): patterns[q] for q in primes_used},
                        feasible_partitions=[], **base)
    return dict(verdict="unresolved", primes=primes_used,
                patterns={str(q): patterns[q] for q in primes_used},
                feasible_partitions=[list(x) for x in (feas or [])], **base)


def _fp_ddf_patterns(f, p):
    """degree multiset of irreducible factors of the SQUAREFREE PART of
    f mod p (distinct-degree factorization with restart)."""
    fm = _fp_trim(list(f), p)
    if not fm:
        return None
    pats = []
    rem = fm
    while True:
        n = len(rem) - 1
        if n <= 0:
            break
        if n == 1:
            pats.append(1)
            break
        # squarefree part of rem
        fder = [(i * c) % p for i, c in enumerate(rem)][1:]
        g = _fp_gcd(rem, fder, p)
        sq = rem
        if g and any(c % p for c in g) and len(g) - 1 >= 1:
            q, _ = _fp_divmod(rem, g, p)
            sq = _fp_trim(q, p)
            if not sq or len(sq) - 1 == 0:
                pats.append(1)
                break
        deg_sq = len(sq) - 1
        found = False
        # Frobenius iterator: h_d = x^(p^d) mod sq
        x = _fp_trim([0, 1], p)
        if len(x) - 1 >= deg_sq:
            x = _fp_mulmod(x, [1], sq, p)
        h = x
        for d in range(1, deg_sq):
            h = _fp_powmod(h, p, sq, p)   # h = x^(p^d) mod sq
            L = max(len(h), 2)
            diff = [0] * L
            for i, c in enumerate(h):
                diff[i] = c
            diff[0] = (diff[0] - x[0]) % p
            diff[1] = (diff[1] - x[1]) % p
            diff = _fp_trim(diff, p)
            if diff and len(diff) - 1 >= deg_sq:
                diff = _fp_mulmod(diff, [1], sq, p)
            g = _fp_gcd(sq, diff, p)
            if g and any(c % p for c in g) and len(g) - 1 >= 1:
                cnt = (len(g) - 1) // d
                pats.extend([d] * cnt)
                q, _ = _fp_divmod(sq, g, p)
                rem = _fp_trim(q, p)
                found = True
                break
        if not found:
            # sq is irreducible of degree deg_sq
            pats.append(deg_sq)
            break
    return sorted(pats)


def _fp_divmod(u, v, p):
    """(q, r) = u div v over F_p, v nonzero leading."""
    u = _fp_trim(list(u), p)
    v = _fp_trim(list(v), p)
    dv = len(v) - 1
    inv = pow(v[-1], p - 2, p)
    q = [0] * max(0, len(u) - dv)
    while u and len(u) - 1 >= dv:
        sh = len(u) - 1 - dv
        c = u[-1] * inv % p
        q[sh] = c
        for i, vc in enumerate(v):
            u[sh + i] = (u[sh + i] - c * vc) % p
        u = _fp_trim(u, p)
    return q, u


def _pev_int(p, x):
    """integer/Fraction evaluation of poly p at rational x."""
    r = Fr(0)
    for c in reversed(p):
        r = r * Fr(x) + Fr(c)
    return r


def _rational_roots_exact(p):
    """ALL rational roots of integer poly p (rational-root theorem,
    complete: p/q with p | c0, q | lc, reduced).  Corrects two gaps of
    the k8prelim-era _rational_roots_none (which missed the root 0 when c0 = 0
    and misses non-integer roots p/q with q > 1)."""
    p = _ptrim(list(p))
    if not p or not any(p):
        return None
    lc = abs(p[-1]); c0 = p[0]
    if lc == 0:
        return None
    def divs(n):
        out = set()
        n = abs(n)
        for d in range(1, int(n ** 0.5) + 1):
            if n % d == 0:
                out.add(d); out.add(n // d)
        return out
    roots = []
    if c0 == 0:
        roots.append(Fr(0))
        # strip factors of t and continue on the rest
        q = list(p)
        while q and q[0] == 0:
            q.pop(0)
            q = _ptrim([0] + q) if False else q
        # recompute on the deflated poly
        idx0 = 0
        while idx0 < len(p) and p[idx0] == 0:
            idx0 += 1
        rest = _ptrim(p[idx0:])
        if rest and any(rest):
            sub = _rational_roots_exact(rest)
            if sub:
                roots.extend(sub)
        return sorted(set(roots))
    for num in divs(c0):
        for den in divs(lc):
            for s in (1, -1):
                cand = Fr(s * num, den)
                if _pev_int(p, cand) == 0:
                    roots.append(cand)
    return sorted(set(roots))


def _quartic_composite_irred_cert(Bc):
    """Exact certificate for irreducibility of W(S) = B(S^2) over Q when
    B is an irreducible quartic with B(0) != 0.

    Math: W reducible over Q <=> beta* (a root of B) is a square in
    Q(beta*) <=> W = w(S) w(-S) with w = p(S^2) + S q(S^2), deg p = 2
    (a2 != 0), deg q <= 1, q != 0, and p(x)^2 - x q(x)^2 = lambda B(x)
    for some lambda in Q*.  (q = 0 would give p^2 = lambda B, impossible
    for irreducible B; deg p = 2 is forced by deg B = 4; if beta* = c^2
    then w = min poly of c has degree 4 because Q(beta*) is contained in
    Q(c), and conversely a 4+4 split of the squarefree W must be
    w(S) w(-S) with w irreducible of degree 4.)

    The system is homogeneous: (p, q, lambda) -> (mu p, mu q, mu^2
    lambda), so normalize a2 = 1, lambda = 1/B4.  Then E5/E1 force
    a0 = +-sqrt(B0/B4) (if B0/B4 is not a rational square there is no
    solution at all), and a1 must be a rational root of the explicit
    quartic (a1^2 + 2 a0 - B2/B4)^2 - 4 (2 a1 - B3/B4)(2 a0 a1 - B1/B4)
    = 0 (from squaring E3 after substituting E2/E4); every root must
    additionally make c1^2 = 2 a1 - B3/B4 and c0^2 = 2 a0 a1 - B1/B4
    rational squares satisfying 2 c1 c0 = 2 a0 + a1^2 - B2/B4, and all
    five equations are then re-verified exactly.  The search is
    exhaustive over Q, so 'no solution' is a proof that W is
    irreducible over Q.  All arithmetic is exact (Fraction)."""
    B = [Fr(x) for x in Bc]
    if len(B) != 5 or B[4] == 0 or B[0] == 0:
        return dict(verdict="unresolved",
                    reason="not a quartic or B(0)=0")
    B0, B1, B2, B3, B4 = B
    rho = B0 / B4
    r1 = _rational_sqrt(rho)
    if r1 is None:
        return dict(verdict="irreducible",
                    method="quartic-composite w-ansatz",
                    reason="B0/B4 not a rational square => no w-ansatz "
                           "solution => W irreducible over Q",
                    B0_over_B4=str(rho))
    branches = []
    solutions = []
    for eps in (1, -1):
        a0 = eps * r1
        K = 2 * a0 - B2 / B4
        M = B3 / B4
        N = B1 / B4
        # quartic in a1: a1^4 + (2K - 16 a0) a1^2 + (8N + 8 a0 M) a1
        #                + (K^2 - 4 M N) = 0
        q4 = [K * K - 4 * M * N, 8 * N + 8 * a0 * M,
              2 * K - 16 * a0, 0, 1]
        den = 1
        from math import gcd as _gcd
        for x in q4:
            d_ = x.denominator
            den = den * d_ // _gcd(den, d_)
        qi = _ptrim([int(x * den) for x in q4])
        cand = _rational_roots_exact(qi) if len(qi) >= 2 else []
        cand = cand or []
        br = dict(eps=eps, quartic_int_coeffs=qi,
                  rational_roots=[str(x) for x in cand])
        for a1 in cand:
            c1sq = 2 * a1 - M
            c0sq = 2 * a1 * a0 - N
            c1 = _rational_sqrt(c1sq)
            c0 = _rational_sqrt(c0sq)
            if c1 is None or c0 is None:
                br.setdefault("rejected_roots", []).append(
                    dict(a1=str(a1), c1sq=str(c1sq), c0sq=str(c0sq),
                         reason="c1^2 or c0^2 not a rational square"))
                continue
            rhs = (2 * a0 + a1 * a1 - B2 / B4) / 2
            for s1 in ([c1] if c1 == 0 else [c1, -c1]):
                for s0 in ([c0] if c0 == 0 else [c0, -c0]):
                    if s1 * s0 != rhs:
                        continue
                    a2 = Fr(1)
                    lam = Fr(1) / B4
                    ok = (a2 * a2 == lam * B4
                          and 2 * a2 * a1 - s1 * s1 == lam * B3
                          and 2 * a2 * a0 + a1 * a1 - 2 * s1 * s0 == lam * B2
                          and 2 * a1 * a0 - s0 * s0 == lam * B1
                          and a0 * a0 == lam * B0)
                    if ok:
                        solutions.append(dict(a1=str(a1), a0=str(a0),
                                              c1=str(s1), c0=str(s0),
                                              lam=str(lam)))
        branches.append(br)
    if solutions:
        return dict(verdict="reducible",
                    method="quartic-composite w-ansatz",
                    reason="w-ansatz solution found: W = w(S)w(-S)",
                    solutions=solutions, branches=branches)
    return dict(verdict="irreducible",
                method="quartic-composite w-ansatz",
                reason="w-ansatz exhausted over Q (both eps branches): "
                       "no rational solution => W irreducible over Q",
                branches=branches)


def _rational_sqrt(fr):
    """positive rational square root of Fraction fr, or None."""
    from math import isqrt
    fr = Fr(fr)
    if fr < 0:
        return None
    n, d = fr.numerator, fr.denominator
    rn, rd = isqrt(n), isqrt(d)
    if rn * rn == n and rd * rd == d:
        return Fr(rn, rd)
    return None


def _is_palindromic(p):
    p = _ptrim(list(p))
    n = len(p) - 1
    return all(p[i] == p[n - i] for i in range(n + 1))


def _palindrome_tower(u):
    """For a palindromic u of even degree 2m: u(x) = x^m v(x + 1/x) with
    v of degree m (exact integer extraction by linear algebra on the
    Chebyshev-like basis).  Returns v or None."""
    u = _ptrim(list(u))
    n = len(u) - 1
    if n % 2 or n == 0 or not _is_palindromic(u):
        return None
    m = n // 2
    # basis: x^m (x + 1/x)^j = sum_{i=0..j} C(j,i) x^{m + j - 2i}
    # solve for v coefficients c_0..c_m (rational linear system)
    import itertools
    # build matrix A[k][j] = coeff of x^(n - k) in x^m (x+1/x)^j
    rows = []
    for k in range(m + 1):
        row = []
        for j in range(m + 1):
            # power x^{m+j-2i} for i in 0..j; coefficient C(j,i)
            c = 0
            for i in range(j + 1):
                if m + j - 2 * i == n - k:
                    from math import comb
                    c += comb(j, i)
            row.append(c)
        rows.append(row)
    # solve rows * c = [u[n-k] for k in 0..m] over Fractions
    A = [[Fr(x) for x in r] for r in rows]
    b = [Fr(u[n - k]) for k in range(m + 1)]
    # Gaussian elimination
    M = [row[:] + [bb] for row, bb in zip(A, b)]
    for col in range(m + 1):
        piv = None
        for r in range(col, m + 1):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [x / pv for x in M[col]]
        for r in range(m + 1):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [x - fac * y for x, y in zip(M[r], M[col])]
    c = [M[i][m + 1] for i in range(m + 1)]
    # verify exactly: reconstruct x^m v(x + 1/x) == u
    recon = [0] * (n + 1)
    for j, cj in enumerate(c):
        from math import comb
        for i in range(j + 1):
            recon[m + j - 2 * i] += cj * comb(j, i)
    if [Fr(x) for x in recon] != [Fr(x) for x in u]:
        return None
    # clear denominators to integer primitive
    from math import lcm
    den = 1
    for x in c:
        den = lcm(den, x.denominator)
    ci = [int(x * den) for x in c]
    from math import gcd
    g = 0
    for x in ci:
        g = gcd(g, abs(x))
    if g > 1:
        ci = [x // g for x in ci]
    return ci


def main():
    d = json.load(open(os.path.join(OUT, "k10map.json")))
    trans = d["transitions"]
    assert len(trans) == 8
    specs = [
        dict(tag="B1-enter", t=1.3467247467065695, enter=True,
             pair=(36, 26), window=None, vr=10),
        dict(tag="B2-exit", t=1.4115847748146244, enter=False,
             pair=(22, 32), window=None, vr=10),
        dict(tag="B3-enter", t=1.997539237567214, enter=True,
             window=(16, 31), pair=None, vr=7),
        dict(tag="B4-exit", t=2.0182345865942812, enter=False,
             window=(16, 34), pair=None, vr=10),
        dict(tag="B5-enter", t=2.9594907078292865, enter=True,
             pair=(24, 38), window=None, vr=10),
        dict(tag="B6-exit", t=3.194872343331898, enter=False,
             window=(24, 28), pair=None, vr=10),
        dict(tag="B7-enter", t=5.893032018847061, enter=True,
             pair=(30, 0), window=None, vr=10),
        dict(tag="B8-exit", t=6.098039423601929, enter=False,
             pair=(2, 38), window=None, vr=9),
    ]
    for sp, tr in zip(specs, trans):
        assert abs(sp["t"] - tr["boundary"]) < 1e-9, (sp["tag"], sp["t"], tr["boundary"])
        assert sp["enter"] == tr["enter"]

    xr_poly = {r: MP["x%d" % r] for r in range(K + 1)}
    print("selftest:", pgcd_selftest())
    results = []
    for sp in specs:
        t = sp["t"]; vr = sp["vr"]
        # Q poly: the outside W-winner candidate value.
        # window (a, b) = (low-y, high-y): Q = PY[b] - PY[a].
        # pair (a, b) = (low-x, high-x): Q = PX[b] - PX[a].
        if sp["pair"] is not None:
            a, b = sp["pair"]
            Q = psub(PXp[b], PXp[a])
            kind = "pair-xspan %d|%d" % (a, b)
        else:
            a, b = sp["window"]
            Q = psub(PYp[b], PYp[a])
            kind = "window-yspan %d|%d" % (a, b)
        # value poly: 2*x_vr (horizontal pair span); choose sign so P(t*) ~ 0
        V = [2 * c for c in xr_poly[vr]]
        cand = {}
        for s in (+1, -1):
            P = psub(Q, [s * c for c in V])
            cand[s] = pev(P, t)
        s = min(cand, key=lambda k: abs(cand[k]))
        P = psub(Q, [s * c for c in V])
        rec = dict(tag=sp["tag"], enter=sp["enter"], t_star=t, kind=kind,
                   value_rung=vr, sign=s, P_deg=len(_ptrim(P)) - 1,
                   float_P_at_tstar=cand[s], float_P_other=cand[-s])
        # exact Sturm
        lo5 = Fr(round(t * 10 ** 5) - 1, 10 ** 5)
        hi5 = Fr(round(t * 10 ** 5) + 1, 10 ** 5)
        lo3 = Fr(round(t * 10 ** 3) - 1, 10 ** 3)
        hi3 = Fr(round(t * 10 ** 3) + 1, 10 ** 3)
        c5 = sturm_count(P, lo5, hi5)
        c3 = sturm_count(P, lo3, hi3)
        rec["sturm_roots_pm1e-5"] = c5
        rec["sturm_roots_pm1e-3"] = c3
        # exact signs at spots t* -/+ 2e-6; enter: inside is t > t*
        A = round(t * 10 ** 6)
        if sp["enter"]:
            tin = Fr(A + 2, 10 ** 6)
            tout = Fr(A - 2, 10 ** 6)
        else:
            tin = Fr(A - 2, 10 ** 6)
            tout = Fr(A + 2, 10 ** 6)
        Pin = pev_frac(P, tin)
        Pout = pev_frac(P, tout)
        rec["P_inside_spot"] = str(Pin)
        rec["P_outside_spot"] = str(Pout)
        rec["signs_opposite"] = (Pin > 0) != (Pout > 0)
        # exact integer W/D at both spots
        Win, Din, _, _ = WD_int(tin.numerator, tin.denominator)
        Wout, Dout, _, _ = WD_int(tout.numerator, tout.denominator)
        xvr_in = iev(xr_poly[vr], tin.numerator, tin.denominator, DEG)
        gap_in = Din - Win
        gap_out = Dout - Wout
        rec["inside"] = dict(t=str(tin), W=Win, D=Din, gap=gap_in,
                             two_abs_x_vr=2 * abs(xvr_in),
                             failure=(Win == Din),
                             value_match=(Win == 2 * abs(xvr_in)))
        rec["outside"] = dict(t=str(tout), W=Wout, D=Dout, gap=gap_out,
                              gap_positive=(gap_out > 0))
        # exact isolating interval (width 2e-12)
        lo = Fr(A - 2, 10 ** 6)
        hi = Fr(A + 2, 10 ** 6)
        plo = pev_frac(P, lo)
        assert (plo > 0) != (pev_frac(P, hi) > 0), sp["tag"]
        target = Fr(1, 10 ** 12)
        while hi - lo > target:
            mid = (lo + hi) / 2
            if (pev_frac(P, mid) > 0) == (plo > 0):
                lo = mid
            else:
                hi = mid
        rec["isolating_interval"] = [str(lo), str(hi)]
        # elementary/collapse gcd census + mixed cofactor extraction
        efs = elementary_factors()
        hits = []
        C = _ptrim(list(P))
        for nm, ef in efs.items():
            ef_t = _ptrim(list(ef))
            if len(ef_t) <= 1:
                continue
            while True:
                g = pgcd(C, ef_t)
                if len(_ptrim(g)) <= 1:
                    break
                q, r = pdiv(C, g)
                assert not any(x != 0 for x in r), (sp["tag"], nm)
                hits.append((nm, len(_ptrim(g)) - 1))
                C = _ptrim([Fr(x) for x in q])
        # normalize C to integer primitive
        if C and any(isinstance(x, Fr) for x in C):
            from math import lcm
            den = 1
            for x in C:
                if isinstance(x, Fr):
                    den = lcm(den, x.denominator)
            C = [int(x * den) for x in C]
        cc = 0
        from math import gcd as _g
        for x in C:
            cc = _g(cc, abs(int(x)))
        if cc > 1:
            C = [int(x) // cc for x in C]
        C = _ptrim(C)
        cC5 = sturm_count(C, lo5, hi5)
        rec["elementary_gcd"] = hits
        rec["cofactor_deg"] = len(C) - 1
        rec["cofactor_sturm_pm1e-5"] = cC5
        rec["cofactor_coeffs"] = C
        rr_exact = _rational_roots_exact(C)
        rec["cofactor_rational_roots"] = [str(x) for x in rr_exact]
        rec["cofactor_no_rational_root"] = len(rr_exact) == 0
        # even-polynomial check: C in Q[t^2]?
        even = all(c == 0 for i, c in enumerate(C) if i % 2 == 1)
        rec["cofactor_even"] = even
        if even:
            upoly = C[0::2]
            rec["u_poly_coeffs"] = upoly
            rec["u_poly_deg"] = len(upoly) - 1
            target_poly = upoly
            tname = "u"
        else:
            target_poly = C
            tname = "t"
        # mod-p irreducibility certificate (over Q by Gauss / Dedekind
        # pattern refinement; supersedes the single-prime test)
        cert = _irred_cert(target_poly)
        rec["irred_cert_var"] = tname
        rec["irred_cert"] = cert
        pcert = cert.get("verdict")
        if even:
            # full cofactor C(t) = u(t^2): certify C itself to pin down
            # the algebraic degree of t* (deg u only bounds t*^2)
            cert_full = _irred_cert(C)
            rec["irred_cert_full_C"] = cert_full
            # palindromic tower: u palindromic => u(x) = x^m v(x+1/x),
            # C(t) = t^m h(t+1/t) with h(y) = v(y^2 - 2) = H(y^2)
            v = _palindrome_tower(upoly)
            rec["u_palindromic"] = v is not None
            if v is not None:
                rec["v_coeffs"] = v
                # H(s) = v(s - 2) by exact integer Horner composition
                from k10prelim import pmul, padd
                comp = [v[-1]]
                for ci in reversed(v[:-1]):
                    comp = pmul(comp, [-2, 1])   # *(s-2)
                    comp = padd(comp, [ci])      # + ci
                comp = _ptrim(comp)
                rec["H_coeffs"] = comp
                rec["H_cert"] = _irred_cert(comp)
                rec["v_cert"] = _irred_cert(v)
                # h(y) = H(y^2)
                h = [0] * (2 * (len(comp) - 1) + 1)
                for i, c in enumerate(comp):
                    h[2 * i] = c
                h = _ptrim(h)
                rec["h_coeffs"] = h
                rec["h_cert"] = _irred_cert(h)
                # ---- tower+norm degree certificate for t* ----
                # Structure (u palindromic irreducible deg 2m, m=3 here):
                #   z* = r* + 1/r*  (r* = t*^2),  v(z) irreducible deg m
                #   y* = t* + 1/t*, y*^2 = z* + 2, h(y) = H(y^2) irreducible
                #   t* satisfies X^4 - z* X^2 + 1 over Q(z*)
                # deg(t*) in {2m, 4m}; deg(t*) = 2m iff r* is a square in
                # Q(r*) iff Q(y*) = Q(r*) iff (z*^2-4)(z*+2) is a square in
                # Q(z*).  Norm test: if N_Q(z*)/Q((z*^2-4)(z*+2)) is not a
                # rational square then not a square in Q(z*) => deg 4m
                # => C irreducible over Q.
                m = len(v) - 1
                lc = v[-1]
                # N(z - alpha) = (-1)^m v(alpha) / lc
                def nrm(alpha):
                    return Fr((-1) ** m * _pev_int(v, alpha), lc)
                n_z_p2 = nrm(-2)          # N(z+2)
                n_z_m2 = nrm(2)           # N(z-2)
                n_z2_m4 = n_z_p2 * n_z_m2  # N(z^2-4)
                nab = n_z2_m4 * n_z_p2    # N((z^2-4)(z+2))
                def is_rational_square(fr):
                    fr = Fr(fr)
                    num, den = abs(fr.numerator), fr.denominator
                    from math import isqrt
                    return fr > 0 and isqrt(num) ** 2 == num \
                        and isqrt(den) ** 2 == den
                sq = is_rational_square(nab)
                tower = dict(
                    N_z_plus2=str(n_z_p2), N_z_minus2=str(n_z_m2),
                    N_z2_minus4=str(n_z2_m4), N_ab=str(nab),
                    N_ab_is_square=sq,
                    deg_t_star=(2 * m if sq else 4 * m),
                    C_irreducible=(not sq),
                    argument=("N((z*^2-4)(z*+2)) not a rational square "
                              "=> (z*^2-4)(z*+2) not a square in Q(z*) "
                              "=> Q(y*) != Q(r*) => t* not in Q(r*) "
                              "=> deg(t*)=%d => C irreducible over Q "
                              "(given: u, v, h irreducible)" % (4 * m)))
                rec["tower_degree_cert"] = tower
                if not sq and cert_full.get("verdict") == "unresolved":
                    cert_full = dict(
                        verdict="irreducible",
                        method="palindrome-tower + norm certificate",
                        feasible_partitions=[[len(C) - 1]],
                        tower=tower,
                        deg=cert_full.get("deg"),
                        no_rational_root=cert_full.get("no_rational_root"),
                        patterns=cert_full.get("patterns"),
                        primes=cert_full.get("primes"))
                    rec["irred_cert_full_C"] = cert_full
                if sq and cert_full.get("verdict") == "unresolved":
                    # z-side norm test inconclusive (N_ab a rational
                    # square).  FALLBACK: s-side certificate via
                    # s* = t* - 1/t*, s*^2 = y*^2 - 4 = beta*.
                    #   beta* = y*^2 - 4 has min poly B(S) = H(S+4)
                    #   (translate of the irreducible H, deg m);
                    #   y*^2 = beta* + 4, s*^2 = beta*.
                    # (a) N(beta*+4) = B(-4)/lc(B) = H(0)/lc(H) not a
                    #     rational square => beta*+4 not a square in
                    #     Q(beta*) => Q(y*) quadratic over Q(beta*);
                    # (b) W(S) = B(S^2) = H(S^2+4) irreducible deg 2m
                    #     => deg s* = 2m => beta* not a square in
                    #     Q(beta*) (else s* in Q(beta*), deg <= m);
                    # (c) N(beta*(beta*+4)) = B(0)B(-4)/lc^2 not a
                    #     rational square => beta*(beta*+4) not a square
                    #     in Q(beta*) => Q(s*) = Q(beta*)(sqrt beta*) !=
                    #     Q(y*) = Q(beta*)(sqrt(beta*+4));
                    # (a,b,c) => s* = sqrt(y*^2-4) not in Q(y*) =>
                    # disc of T^2 - y*T + 1 non-square in Q(y*) =>
                    # deg t* = 2*2m = 4m => C (deg 4m) = min poly of t*
                    # => C irreducible over Q.
                    Hc = rec["H_coeffs"]
                    lcH = Hc[-1]
                    # B(S) = H(S+4) by exact integer Horner composition
                    Bc = [Hc[-1]]
                    for ci in reversed(Hc[:-1]):
                        nb = [0] * (len(Bc) + 1)
                        for i, cc in enumerate(Bc):
                            nb[i + 1] += cc
                            nb[i] += 4 * cc
                        nb[0] += ci
                        Bc = _ptrim(nb)
                    Wc = [0] * (2 * (len(Bc) - 1) + 1)
                    for i, c in enumerate(Bc):
                        Wc[2 * i] += c
                    Wc = _ptrim(Wc)
                    n_bp4 = Fr(_pev_int(Bc, -4), lcH)   # N(beta*+4)
                    n_b = Fr(_pev_int(Bc, 0), lcH)      # N(beta*)
                    n_g = n_b * n_bp4                   # N(beta*(beta*+4))
                    wcert = _irred_cert(Wc)
                    # 1-prime/pattern certificates are structurally
                    # unavailable when Gal(W) sits inside C2 wr G4
                    # without full-width cycles (all mod-p patterns have
                    # even degrees only).  FALLBACK: exact quartic-
                    # composite w-ansatz certificate (exhaustive over Q).
                    wcomp = None
                    if wcert.get("verdict") != "irreducible":
                        wcomp = _quartic_composite_irred_cert(Bc)
                    bcert = _irred_cert(Bc)
                    conds = dict(
                        B_coeffs=Bc, B_cert=bcert, W_coeffs=Wc,
                        W_cert=wcert,
                        N_beta_plus4=str(n_bp4),
                        N_beta_plus4_square=is_rational_square(n_bp4),
                        N_beta=str(n_b),
                        N_beta_square=is_rational_square(n_b),
                        N_gamma=str(n_g),
                        N_gamma_square=is_rational_square(n_g))
                    ok_a = (bcert.get("verdict") == "irreducible"
                            and not conds["N_beta_plus4_square"])
                    ok_b = (wcert.get("verdict") == "irreducible"
                            or (wcomp is not None
                                and wcomp.get("verdict") == "irreducible"))
                    ok_c = (not conds["N_gamma_square"])
                    conds["W_cert_composite"] = wcomp
                    conds["a_beta_plus4_nonsquare"] = ok_a
                    conds["b_W_irreducible_deg_s_2m"] = ok_b
                    conds["b_method"] = ("mod-p pattern cert" if wcert.get(
                        "verdict") == "irreducible" else
                        "quartic-composite w-ansatz cert")
                    conds["c_gamma_nonsquare"] = ok_c
                    conds["all_ok"] = (ok_a and ok_b and ok_c)
                    conds["deg_t_star"] = 4 * m
                    conds["argument"] = (
                        "s-side: beta* = y*^2-4 root of B = H(S+4) "
                        "(irreducible, translate of H); N(beta*+4) "
                        "non-square => Q(y*) quadratic over Q(beta*; "
                        "W = H(S^2+4) irreducible (mod-p pattern cert or "
                        "quartic-composite w-ansatz: W reducible iff "
                        "beta* is a square in Q(beta*) iff W = w(S)w(-S), "
                        "w = p(S^2)+S q(S^2), p deg 2, q deg 1, and the "
                        "homogeneous system p(x)^2 - x q(x)^2 = lambda B "
                        "has no rational solution - exhaustive) => deg s* "
                        "= 2m => beta* not square in Q(beta*); "
                        "N(beta*(beta*+4)) non-square => Q(s*) != Q(y*) "
                        "=> s* not in Q(y*) => T^2-y*T+1 irreducible over "
                        "Q(y*) => deg t* = 4m => C irreducible over Q")
                    rec["s_side_degree_cert"] = conds
                    if conds["all_ok"]:
                        cert_full = dict(
                            verdict="irreducible",
                            method="palindrome-tower + s-side norm "
                                   "certificate",
                            feasible_partitions=[[len(C) - 1]],
                            tower=tower,
                            s_side=conds,
                            deg=cert_full.get("deg"),
                            no_rational_root=cert_full.get(
                                "no_rational_root"),
                            patterns=cert_full.get("patterns"),
                            primes=cert_full.get("primes"))
                    rec["irred_cert_full_C"] = cert_full
        else:
            rec["irred_cert_full_C"] = cert
        # mod-p degree patterns of the squarefree part (structure evidence)
        pats = {}
        lc_t = _ptrim(list(target_poly))[-1]
        for pp in (3, 5, 7, 11, 13, 17, 19):
            if lc_t % pp == 0:
                continue
            pats[pp] = _fp_ddf_patterns(target_poly, pp)
        rec["ddf_patterns"] = pats
        results.append(rec)
        print(rec["tag"], "sturm5=%d sturm3=%d opp=%s fail_in=%s val=%s gap_out>0=%s" % (
            c5, c3, rec["signs_opposite"], rec["inside"]["failure"],
            rec["inside"]["value_match"], rec["outside"]["gap_positive"]))
        print("   gcd=%s cofactor_deg=%d cof_sturm=%d even=%s no_rr=%s irred=%s" % (
            hits, rec["cofactor_deg"], rec["cofactor_sturm_pm1e-5"],
            even, rec["cofactor_no_rational_root"],
            pcert if pcert != "irreducible" else
            "IRREDUCIBLE(primes=%s)" % cert.get("primes")))
    json.dump(results, open(os.path.join(OUT, "k10bounds.json"), "w"), indent=1)
    print("wrote outputs/k10bounds.json")


if __name__ == "__main__":
    main()

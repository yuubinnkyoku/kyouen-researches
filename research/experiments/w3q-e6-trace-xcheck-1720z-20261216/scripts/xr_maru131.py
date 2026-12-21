"""XR for maru-131 (K2536/K2537): fully independent implementation.

Usage: python3 xr_maru131.py <path-to-w3q-e6-trace-set-20261217>

Two independent constructions, neither of which uses the kit's code:

  (A) W(E6) from the Bourbaki Cartan matrix (the kit builds it from a bounded
      search in Z^7 for the 27 lines of a cubic surface).  We generate all
      51840 elements as 6x6 integer matrices in the simple-root basis, get
      the 6-dimensional reflection trace t6, tr_NS = 1 + t6, and the 27-line
      permutation character from the action on the cosets G/W(D5).
  (B) Finite-field point counts with our own GF(p^k) (own moduli, own label
      convention), own projective-point enumeration, own line enumeration of
      PG(3,q), and the canonical subfield embedding F_4 -> F_16 / F_64.

Checks against the published model.json / README claims.
"""
import json
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product

import os as _os
import sys as _sys
KIT = _sys.argv[1] if len(_sys.argv) > 1 else "."
PUB = json.load(open(_os.path.join(KIT, "output", "model.json")))
RESULTS = []


def chk(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS " if ok else "FAIL ") + name + ("  " + detail if detail else ""), flush=True)


# ================================================================ (A) W(E6)
# Bourbaki E6 (Planche V): chain 1-3-4-5-6 with 2 attached to 4.
# Cartan matrix det must be 3; the diagram automorphism swaps 1<->6, 3<->5.
EDGES = [(1, 3), (2, 4), (3, 4), (4, 5), (5, 6)]
A = [[2 if i == j else (-1 if (min(i, j), max(i, j)) in [(a, b) for a, b in EDGES] else 0)
      for j in range(1, 7)] for i in range(1, 7)]
# determinant of the E6 Cartan matrix must be 3 (Fraction-elimination)
from fractions import Fraction as _Fr


def det(m):
    m = [[_Fr(x) for x in r] for r in m]
    n = len(m)
    d = _Fr(1)
    for c in range(n):
        p = next((r for r in range(c, n) if m[r][c] != 0), None)
        if p is None:
            return 0
        if p != c:
            m[c], m[p] = m[p], m[c]
            d = -d
        d *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            for k in range(c, n):
                m[r][k] -= f * m[c][k]
    return d


chk("A: det(Cartan) == 3", det(A) == 3, str(det(A)))


def mat_mul(X, Y):
    return tuple(tuple(sum(X[i][k] * Y[k][j] for k in range(6)) for j in range(6))
                for i in range(6))


IDENT = tuple(tuple(1 if i == j else 0 for j in range(6)) for i in range(6))


def simple_reflection(i):
    # s_i(alpha_j) = alpha_j - A[i][j] alpha_i ; columns are images of alpha_j
    cols = []
    for j in range(6):
        col = [0] * 6
        col[j] += 1
        col[i] -= A[i][j]
        cols.append(col)
    return tuple(tuple(cols[j][i] for j in range(6)) for i in range(6))


S = [simple_reflection(i) for i in range(6)]
# sanity: each simple reflection is an involution; trace in the 6-dim
# reflection representation is 5 - 1 = 4 (eigenvalues -1,1,1,1,1,1)
chk("A: simple reflections involutive",
    all(mat_mul(s, s) == IDENT for s in S))
chk("A: simple reflection trace 4", all(sum(s[i][i] for i in range(6)) == 4 for s in S))

# ---- W(D5) parabolic: drop node 1 (Bourbaki alpha_1) -> nodes 2..6 form D5
SD = [simple_reflection(i) for i in range(1, 6)]
WD = {IDENT: True}
frontier = [IDENT]
while frontier:
    new = []
    for x in frontier:
        for s in SD:
            y = mat_mul(x, s)
            if y not in WD:
                WD[y] = True
                new.append(y)
    frontier = new
chk("A: |W(D5)| == 1920", len(WD) == 1920, str(len(WD)))

# ---- 27 coset reps of W/W(D5) by left-multiplication BFS
reps = [IDENT]
seen_cosets = {IDENT: 0}
frontier = [IDENT]
while frontier:
    new = []
    for x in frontier:
        for s in S:
            y = mat_mul(s, x)
            if any(mat_mul(y, w) in seen_cosets for w in WD):
                continue
            seen_cosets[y] = len(reps)
            reps.append(y)
            new.append(y)
    frontier = new
chk("A: 27 cosets W/W(D5)", len(reps) == 27, str(len(reps)))


def coset_index(mat):
    for w in WD:
        c = mat_mul(mat, w)
        if c in seen_cosets:
            return seen_cosets[c]
    return None


# action of each simple reflection on the 27 cosets (left multiplication)
gen_perm = []
for s in S:
    perm = []
    for rep in reps:
        perm.append(coset_index(mat_mul(s, rep)))
    assert all(p is not None for p in perm)
    gen_perm.append(tuple(perm))

# ---- dual D5 parabolic (drop node 6): the other minuscule quotient, for a
# bonus check that both 27 and 27* give the same fixed-point distribution.
SD2 = [simple_reflection(i) for i in range(5)]
WD2 = {IDENT: True}
frontier = [IDENT]
while frontier:
    new = []
    for x in frontier:
        for s in SD2:
            y = mat_mul(x, s)
            if y not in WD2:
                WD2[y] = True
                new.append(y)
    frontier = new
chk("A: |W(D5) dual| == 1920", len(WD2) == 1920, str(len(WD2)))
reps2 = [IDENT]
seen2 = {IDENT: 0}
frontier = [IDENT]
while frontier:
    new = []
    for x in frontier:
        for s in S:
            y = mat_mul(s, x)
            if any(mat_mul(y, w) in seen2 for w in WD2):
                continue
            seen2[y] = len(reps2)
            reps2.append(y)
            new.append(y)
    frontier = new
chk("A: 27 cosets W/W(D5) dual", len(reps2) == 27, str(len(reps2)))


def coset_index2(mat):
    for w in WD2:
        c = mat_mul(mat, w)
        if c in seen2:
            return seen2[c]
    return None


gen_perm2 = []
for s in S:
    perm = []
    for rep in reps2:
        perm.append(coset_index2(mat_mul(s, rep)))
    assert all(p is not None for p in perm)
    gen_perm2.append(tuple(perm))

# ---- BFS the whole group with (matrix, perm, perm2) states; dedup on matrix.
group = {}  # matrix -> (perm, perm2)
group[IDENT] = (tuple(range(27)), tuple(range(27)))
frontier = [IDENT]
while frontier:
    new = []
    for E in frontier:
        P, P2 = group[E]
        for i in range(6):
            M = mat_mul(E, S[i])
            if M not in group:
                # L_{E s_i} = L_E o L_{s_i}
                group[M] = (tuple(P[gen_perm[i][k]] for k in range(27)),
                            tuple(P2[gen_perm2[i][k]] for k in range(27)))
                new.append(M)
    frontier = new
chk("A: |W(E6)| == 51840", len(group) == 51840, str(len(group)))

# trace distribution on the 6-dim reflection representation
t6 = Counter()
fix27 = Counter()
fix27_dual = Counter()
cls = Counter()  # (order, fixes, trNS)
for M, (P, P2) in group.items():
    tr = sum(M[i][i] for i in range(6))
    t6[tr] += 1
    fx = sum(1 for k in range(27) if P[k] == k)
    fx2 = sum(1 for k in range(27) if P2[k] == k)
    fix27[fx] += 1
    fix27_dual[fx2] += 1
    # element order
    o = 1
    X = M
    while X != IDENT:
        X = mat_mul(X, M)
        o += 1
    cls[(o, fx, tr + 1)] += 1

expect_e6 = {-3: 80, -2: 3465, -1: 11664, 0: 20820, 1: 13104, 2: 2430, 3: 240, 4: 36, 6: 1}
chk("A: E6 6-dim trace distribution", dict(t6) == expect_e6,
    "mine=%s" % sorted(t6.items()))
chk("A: sum of E6 traces == 0", sum(k * v for k, v in t6.items()) == 0)
chk("A: t6 = 6 only for identity", t6[6] == 1 and group[IDENT][0] == tuple(range(27)))

# NS trace = 1 + t6 -> published trace_multiplicities
ns = Counter()
for tr, c in t6.items():
    ns[tr + 1] += c
pub_tm = {int(k): v for k, v in PUB["trace_multiplicities"].items()}
chk("A: tr_NS distribution == published", dict(ns) == pub_tm,
    "mine=%s pub=%s" % (sorted(ns.items()), sorted(pub_tm.items())))
chk("A: t=6 never occurs in NS", 6 not in ns)

expect_fix = {0: 23744, 1: 16740, 2: 5184, 3: 4005, 5: 1620, 7: 270, 9: 240, 15: 36, 27: 1}
chk("A: fixed-line distribution == published", dict(fix27) == expect_fix,
    "mine=%s" % sorted(fix27.items()))
chk("A: dual 27* fixed distribution identical",
    dict(fix27_dual) == expect_fix, "dual=%s" % sorted(fix27_dual.items()))

# class table (order, fixes, trNS) vs published classes aggregated
pub_cls = Counter()
for r in PUB["classes"]:
    pub_cls[(r["order"], r["cycle_type"].count(1), r["trace"])] += r["size"]
chk("A: (order, fixes, tr_NS) class counts == published 25-class aggregate",
    dict(cls) == dict(pub_cls),
    "diff mine-pub=%s pub-mine=%s" % (
        sorted(set(cls.items()) - set(pub_cls.items()))[:4],
        sorted(set(pub_cls.items()) - set(cls.items()))[:4]))
chk("A: class aggregate key count == published aggregate (cycle type refines it to 25)",
    len(cls) == len(pub_cls), "mine=%d pub=%d" % (len(cls), len(pub_cls)))

# exact 25-class table: (order, cycle_type, trace) -> size, row for row
from math import gcd as _gcd


def _cycle_type(p):
    seen = set()
    out = []
    for i in range(len(p)):
        if i in seen:
            continue
        j, length = i, 0
        while j not in seen:
            seen.add(j)
            j = p[j]
            length += 1
        out.append(length)
    return tuple(sorted(out, reverse=True))


cls_exact = Counter()
cls_exact_dual = Counter()
for M, (P, P2) in group.items():
    for (perm, acc) in ((P, cls_exact), (P2, cls_exact_dual)):
        ct = _cycle_type(perm)
        o = 1
        for x in ct:
            o = o * x // _gcd(o, x)
        acc[(o, ct, sum(M[i][i] for i in range(6)) + 1)] += 1
pub_exact = {(r["order"], tuple(r["cycle_type"]), r["trace"]): r["size"]
              for r in PUB["classes"]}
chk("A: exact 25-class table (order, cycle_type, trace) == published row for row",
    dict(cls_exact) == pub_exact,
    "mine=%d rows pub=%d rows" % (len(cls_exact), len(pub_exact)))
chk("A: dual 27* coset space gives the identical 25-class table",
    dict(cls_exact_dual) == pub_exact)

# character inner products from our own data
n = len(group)


def ip(f, g):
    return Fraction(sum(f[M] * g[M] for M in group), n)


chi27 = {M: sum(1 for k in range(27) if group[M][0][k] == k) for M in group}
chins = {M: sum(M[i][i] for i in range(6)) + 1 for M in group}
one = {M: 1 for M in group}
chk("A: <chi27,chi27> == 3", ip(chi27, chi27) == 3, str(ip(chi27, chi27)))
chk("A: <chiNS,chiNS> == 2", ip(chins, chins) == 2, str(ip(chins, chins)))
chk("A: <chi27,chiNS> == 2", ip(chi27, chins) == 2, str(ip(chi27, chins)))
diff = {M: chi27[M] - chins[M] for M in group}
rel = {M: chins[M] - 1 for M in group}
chk("A: <chi27-chiNS> == 1 (irrep 20)", ip(diff, diff) == 1, str(ip(diff, diff)))
chk("A: <chiNS-1> == 1 (irrep 6)", ip(rel, rel) == 1, str(ip(rel, rel)))
chk("A: <chiNS,1> == 1", ip(chins, one) == 1, str(ip(chins, one)))
chk("A: <chi27,1> == 1", ip(chi27, one) == 1, str(ip(chi27, one)))

# order-3 claim: tr_NS = -2 forces order 3 and square trace -2
eights = [M for M in group if chins[M] == -2]
ords = set()
sq = set()
for M in eights:
    o = 1
    X = M
    while X != IDENT:
        X = mat_mul(X, M)
        o += 1
    ords.add(o)
    sq.add(sum(mat_mul(M, M)[i][i] for i in range(6)) + 1)
chk("A: tr=-2 -> 80 elements, all order 3, square trace -2",
    len(eights) == 80 and ords == {3} and sq == {-2},
    "n=%d orders=%s sq=%s" % (len(eights), ords, sq))
# trace 7 only identity
sevens = [M for M in group if chins[M] == 7]
chk("A: tr=7 only identity", len(sevens) == 1 and sevens[0] == IDENT)
# all-27-fixed only identity
chk("A: fixes 27 only identity",
    sum(1 for M in group if chi27[M] == 27) == 1)

# ================================================================ (B) fields


class GF2k:
    """GF(2^k) = F_2[x]/(mod), elements are int bitmasks of coefficients."""

    def __init__(self, k, mod):
        self.k = k
        self.mod = mod  # bitmask, e.g. 0b10011 for x^4+x+1
        self.q = 1 << k
        assert mod >> k == 1 and k >= 1

    def mul(self, a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a >> self.k:
                a ^= self.mod
        return r

    def inv(self, a):
        # a^(q-2)
        r = 1
        e = self.q - 2
        while e:
            if e & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            e >>= 1
        return r

    def elements(self):
        return range(self.q)


def irreducible2(k, mod):
    """Check x^k + ... (mod) irreducible over F_2 by enumerating GF(2^k)? No:
    test that x^(2^k) == x and gcd(x^.. ) -- simplest: brute force divisibility."""
    # A degree-k poly over F_2 is irreducible iff it has no factor of degree <= k/2.
    def polymul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
        return r

    def polymod(a, m):
        while a.bit_length() >= m.bit_length() and a:
            a ^= m << (a.bit_length() - m.bit_length())
        return a

    def polydivmod(a, b):
        # a mod b over F2
        while a.bit_length() >= b.bit_length() and a:
            a ^= b << (a.bit_length() - b.bit_length())
        return a

    # enumerate all irreducible polys of degree 1..k//2 and test divisibility
    def divides(d, f):
        return polydivmod(f, d) == 0

    for deg in range(1, k // 2 + 1):
        for d in range(1 << deg, 1 << (deg + 1)):
            if d & 1 and (d >> deg) == 1:
                if polydivmod(mod, d) == 0:
                    return False
    if k > 1 and polydivmod(mod, 1 << 1) == 0:  # x factor
        return False
    return True


# our own moduli, deliberately different from the kit's (x^4+x+1 / their search)
MOD4 = 0b111  # x^2+x+1 (forced)
MOD16 = 0b11111  # x^4+x^3+x^2+x+1 (5th cyclotomic, irreducible over F2)
MOD64 = None
for cand in range(1 << 6, 1 << 7):
    if cand & 1 and irreducible2(6, cand):
        MOD64 = cand
        break
chk("B: F_16 modulus x^4+x^3+x^2+x+1 irreducible", irreducible2(4, MOD16))
chk("B: F_64 modulus 0b%x irreducible" % MOD64, irreducible2(6, MOD64))

F4 = GF2k(2, MOD4)
F16 = GF2k(4, MOD16)
F64 = GF2k(6, MOD64)


def embed2k(small, big):
    """Find beta in big with beta^2+beta+1 = 0 (root of the F_4 modulus),
    map x in small (basis 1, alpha) to big via alpha -> beta."""
    for b in big.elements():
        if big.mul(b, b) ^ b ^ 1 == 0:
            beta = b
            break
    m = []
    for c in small.elements():
        acc = 0
        pw = 1
        d = c
        i = 0
        while d:
            if d & 1:
                if i == 0:
                    acc ^= 1
                else:
                    p = beta
                    for _ in range(i - 1):
                        p = big.mul(p, beta)
                    acc ^= p
            d >>= 1
            i += 1
        m.append(acc)
    return m


def check_embed(small, big, m):
    ok = len(set(m)) == small.q and m[0] == 0 and m[1] == 1
    for a in small.elements():
        for b in small.elements():
            if big.mul(m[a], m[b]) != m[small.mul(a, b)] or (m[a] ^ m[b]) != m[a ^ b]:
                ok = False
    return ok


M4_16 = embed2k(F4, F16)
M4_64 = embed2k(F4, F64)
chk("B: embedding F4->F16 ring map", check_embed(F4, F16, M4_16))
chk("B: embedding F4->F64 ring map", check_embed(F4, F64, M4_64))


def pg_points(F):
    """Canonical projective points of P^3: first nonzero coordinate == 1."""
    out = []
    for v in product(F.elements(), repeat=4):
        first = None
        for x in v:
            if x:
                first = x
                break
        if first is None:
            continue
        if first == 1:  # already canonical; product() yields lex order -> sorted+unique
            out.append(v)
    return out


def evalcubic2(F, coeffs, p):
    """coeffs: dict (e0..e3) -> field element (int label); char 2."""
    tot = 0
    for e, c in coeffs.items():
        if c == 0:
            continue
        t = c
        for xi, ei in zip(p, e):
            if ei:
                for _ in range(ei):
                    t = F.mul(t, xi)
        tot ^= t
    return tot


def count2(F, coeffs):
    return sum(1 for p in pg_points(F) if evalcubic2(F, coeffs, p) == 0)


FERMAT = {(3, 0, 0, 0): 1, (0, 3, 0, 0): 1, (0, 0, 3, 0): 1, (0, 0, 0, 3): 1}
for Q, F in ((4, F4), (16, F16), (64, F64)):
    n = count2(F, FERMAT)
    chk("B: Fermat #X(F_%d) == 1+q^2+7q" % Q, n == 1 + Q * Q + 7 * Q,
        "mine=%d expect=%d" % (n, 1 + Q * Q + 7 * Q))

# min4 surface: 20 coefficients over F_4 in MONOMIALS_4 order (labels 0..3)
MON4 = [(a, b, c, d) for a in range(4) for b in range(4) for c in range(4)
        for d in range(4) if a + b + c + d == 3]
MIN4 = [1, 3, 1, 2, 2, 2, 2, 0, 3, 1, 2, 1, 3, 2, 2, 0, 1, 2, 1, 1]
assert len(MON4) == 20
min4_F4 = {e: c for e, c in zip(MON4, MIN4) if c}
n4 = count2(F4, min4_F4)
chk("B: min4 #X(F_4) == 9", n4 == 9, "mine=%d" % n4)
min4_F16 = {e: M4_16[c] for e, c in zip(MON4, MIN4) if c}
n16 = count2(F16, min4_F16)
chk("B: min4 base change #X(F_16) == 225", n16 == 225, "mine=%d" % n16)
min4_F64 = {e: M4_64[c] for e, c in zip(MON4, MIN4) if c}
n64 = count2(F64, min4_F64)
chk("B: min4 base change #X(F_64) == 4545", n64 == 4545, "mine=%d" % n64)

# embedding trap: same integer labels read in F_16 directly (no embedding)
n_naive = count2(F16, {e: c for e, c in zip(MON4, MIN4) if c})
chk("B: naive integer embedding gives a different surface (273)",
    n_naive == 273 and n_naive != n16, "mine=%d" % n_naive)


# ---- characteristic 5: GF(5) and GF(25) with our own modulus x^2+2
class GFp:
    def __init__(self, p):
        self.p = p

    def add(self, a, b):
        return (a + b) % self.p

    def mul(self, a, b):
        return (a * b) % self.p

    def inv(self, a):
        return pow(a, self.p - 2, self.p)

    def elements(self):
        return range(self.p)


class GF25:
    """GF(25) = F_5[x]/(x^2+2); element = (c0, c1) meaning c0 + c1*x."""

    def __init__(self):
        self.p = 5

    def mul(self, a, b):
        c0 = (a[0] * b[0] + 2 * a[1] * b[1]) % 5
        c1 = (a[0] * b[1] + a[1] * b[0]) % 5
        return (c0, c1)

    def add(self, a, b):
        return ((a[0] + b[0]) % 5, (a[1] + b[1]) % 5)

    def elements(self):
        return [(i, j) for i in range(5) for j in range(5)]


F5 = GFp(5)
F25 = GF25()
WITNESS5 = {(0, 0, 0, 3): 4, (0, 0, 1, 2): 2, (0, 0, 2, 1): 2, (0, 0, 3, 0): 4,
            (0, 1, 0, 2): 3, (0, 1, 1, 1): 4, (0, 2, 0, 1): 2, (0, 3, 0, 0): 1,
            (1, 0, 0, 2): 3, (1, 0, 1, 1): 2, (1, 0, 2, 0): 4, (1, 1, 1, 0): 1,
            (1, 2, 0, 0): 1, (2, 0, 1, 0): 3, (2, 1, 0, 0): 2, (3, 0, 0, 0): 2}


def pg_points_p(F, mul, add, zero, one, q):
    """Canonical points of P^3 over GF(5): first nonzero coordinate == 1."""
    out = []
    for v in product(range(q), repeat=4):
        first = None
        for x in v:
            if x != zero:
                first = x
                break
        if first is None:
            continue
        if first == one:  # already canonical
            out.append(v)
    return out


def evalcubic_p(mul, add, coeffs, p, zero=0):
    tot = zero
    for e, c in coeffs.items():
        if c == zero:
            continue
        t = c
        for xi, ei in zip(p, e):
            for _ in range(ei):
                t = mul(t, xi)
        tot = add(tot, t)
    return tot


# F5 count
pts5 = pg_points_p(F5, F5.mul, F5.add, 0, 1, 5)
n5 = sum(1 for p in pts5 if evalcubic_p(F5.mul, F5.add, WITNESS5, p) == 0)
chk("B: witness5 #X(F_5) == 16", n5 == 16, "mine=%d" % n5)

# F25 count: embed F_5 labels as (c, 0); coefficients are in F_5
W25 = {e: (c, 0) for e, c in WITNESS5.items()}


def count25():
    n = 0
    for v in product(F25.elements(), repeat=4):
        first = None
        for x in v:
            if x != (0, 0):
                first = x
                break
        if first is None:
            continue
        if first != (1, 0):  # keep only the canonical representative
            continue
        if evalcubic_p(F25.mul, F25.add, W25, v, zero=(0, 0)) == (0, 0):
            n += 1
    return n


n25 = count25()
chk("B: witness5 #X(F_25) == 576", n25 == 576, "mine=%d" % n25)


# ---- rational lines on the surfaces (own PG(3,q) line enumeration)
def lines_pg3_2(F):
    """All lines of PG(3,F) as frozensets of q+1 canonical points; char 2."""
    pts = pg_points(F)
    pset = set(pts)
    lines = set()
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            a, b = pts[i], pts[j]
            line = set()
            for lam in F.elements():
                v = tuple(F.mul(lam, y) ^ a[k] for k, y in enumerate(b))
                # canonicalise
                first = None
                for x in v:
                    if x:
                        first = x
                        break
                if first is None:
                    continue
                iv = F.inv(first)
                line.add(tuple(F.mul(x, iv) for x in v))
            line.add(a)
            line.add(b)
            if len(line) != F.q + 1:
                raise ValueError("bad line")
            lines.add(frozenset(line))
    return lines, len(lines)


L4, nl4 = lines_pg3_2(F4)
chk("B: PG(3,4) has 357 lines", nl4 == 357, str(nl4))
hits_fermat = sum(1 for L in L4
                  if all(evalcubic2(F4, FERMAT, p) == 0 for p in L))
chk("B: Fermat over F_4 has 27 rational lines", hits_fermat == 27, str(hits_fermat))
hits_min4 = sum(1 for L in L4 if all(evalcubic2(F4, min4_F4, p) == 0 for p in L))
chk("B: min4 over F_4 has 0 rational lines", hits_min4 == 0, str(hits_min4))


def lines_pg3_p5():
    pts = pts5
    lines = set()
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            a, b = pts[i], pts[j]
            line = set()
            for lam in range(5):
                v = tuple((lam * b[k] + a[k]) % 5 for k in range(4))
                first = None
                for x in v:
                    if x:
                        first = x
                        break
                if first is None:
                    continue
                iv = pow(first, 3, 5)
                line.add(tuple((x * iv) % 5 for x in v))
            line.add(a)
            line.add(b)
            if len(line) != 6:
                raise ValueError("bad line")
            lines.add(frozenset(line))
    return lines, len(lines)


L5, nl5 = lines_pg3_p5()
chk("B: PG(3,5) has 806 lines", nl5 == 806, str(nl5))
hits_w5 = sum(1 for L in L5 if all(evalcubic_p(F5.mul, F5.add, WITNESS5, p) == 0 for p in L))
chk("B: witness5 over F_5 has 0 rational lines", hits_w5 == 0, str(hits_w5))

# ---- spectrum table: 1 + q^2 + q*t over the 9 traces, for q in the README list
traces = [-2, -1, 0, 1, 2, 3, 4, 5, 7]
for q in (4, 5, 7, 8, 9, 11, 13, 16):
    mine = sorted(1 + q * q + q * t for t in traces)
    chk("B: spectrum q=%d == published" % q, mine == PUB["spectrum_by_q"][str(q)])
    chk("B: q=%d fully split q^2+6q+1 absent" % q, (q * q + 6 * q + 1) not in mine)

print("\n%d checks, %d failed" % (len(RESULTS), sum(1 for r in RESULTS if not r[1])))
fails = [r for r in RESULTS if not r[1]]
for f in fails:
    print("FAIL:", f[0], f[2])

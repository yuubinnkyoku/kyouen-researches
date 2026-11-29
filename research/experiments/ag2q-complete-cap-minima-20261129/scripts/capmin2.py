#!/usr/bin/env python3
"""Complete-cap minimum search for AG(2,q), q in {4,5,8,9,16}.

Parts:
  A. field/plane construction with self-tests (field axioms, line structure)
  B. counting lower bound machinery:
       basic incidence bound  C(k,2)(q-2) >= q^2 - k
       secant-pair/concurrency bound (PROOF.md Lemma C):
         (M*(q-2) - (q*q-k)) * h >= 2*P2   with M=C(k,2), h=k//2,
         P2 = C(M,2) - k*C(k-1,2) - maxsum C(s_c,2)
         (direction classes of secants are matchings on S: s_c <= h)
       direction capacity (Lemma B2): C(k,2) <= (q+1)*h, else no k-cap.
  C. deterministic seeded SA/local search for a witness of size k
  D. exact verification of any witness (cap + complete)

Energy(S) = 1000*(#lines with >=3 S points) + (#points neither in S nor on a
secant of S); energy 0 <=> complete cap.
"""
import sys, json, random, itertools
from functools import lru_cache

def make_field(q):
    if q == 5:
        return list(range(5)), (lambda a, b: (a + b) % 5), (lambda a, b: (a * b) % 5), (lambda a: pow(a, 3, 5))
    if q == 7:
        return list(range(7)), (lambda a, b: (a + b) % 7), (lambda a, b: (a * b) % 7), (lambda a: pow(a, 5, 7))
    if q in (4, 8, 16, 32):
        d = {4: 2, 8: 3, 16: 4, 32: 5}[q]
        modulus = {4: 0b111, 8: 0b1011, 16: 0b10011, 32: 0b100101}[q]
        def mul(a, b):
            r = 0
            while b:
                if b & 1: r ^= a
                a <<= 1
                if a & (1 << d): a ^= modulus
                b >>= 1
            return r
        def inv(a):
            r, e, b = 1, (1 << d) - 2, a
            while e:
                if e & 1: r = mul(r, b)
                b = mul(b, b); e >>= 1
            return r
        return list(range(1 << d)), (lambda a, b: a ^ b), mul, inv
    if q == 9:
        def add(a, b):
            return (a % 3 + b % 3) % 3 + 3 * ((a // 3 + b // 3) % 3)
        def mul(a, b):
            a0, a1 = a % 3, a // 3
            b0, b1 = b % 3, b // 3
            c0 = (a0 * b0 + 2 * a1 * b1) % 3
            c1 = (a0 * b1 + a1 * b0) % 3
            return c0 + 3 * c1
        def inv(a):
            for x in range(9):
                if mul(a, x) == 1: return x
            raise ValueError('no inverse of %d' % a)
        return list(range(9)), add, mul, inv
    raise ValueError(q)

def field_selftest(q):
    elems, add, mul, inv = make_field(q)
    n = len(elems)
    assert n == q
    for a in elems:
        assert mul(a, 0) == 0
        if a != 0:
            assert mul(a, inv(a)) == 1
    rng = random.Random(99)
    trials = 200 if q >= 16 else q * q * q
    for _ in range(trials):
        a = rng.choice(elems); b = rng.choice(elems); c = rng.choice(elems)
        assert mul(a, add(b, c)) == add(mul(a, b), mul(a, c))
        assert mul(a, b) == mul(b, a)

class Plane:
    def __init__(self, q):
        elems, add, mul, inv = make_field(q)
        self.q, self.elems = q, elems
        self.mt = [[mul(a, b) for b in elems] for a in elems]
        self.at = [[add(a, b) for b in elems] for a in elems]
        self.pts = [(x, y) for x in elems for y in elems]
        self.n = q * q
        self.idx = {pt: i for i, pt in enumerate(self.pts)}
        lines = []
        for m in elems:
            for b in elems:
                lines.append(tuple((x, self.at[self.mt[m][x]][b]) for x in elems))
        for c in elems:
            lines.append(tuple((c, y) for y in elems))
        assert len(lines) == q * (q + 1)
        for ln in lines:
            assert len(set(ln)) == q
        self.lines = lines
        self.linemasks = []
        for ln in lines:
            m = 0
            for pt in ln: m |= 1 << self.idx[pt]
            self.linemasks.append(m)
        self.line_of_pair = {}
        for li, ln in enumerate(lines):
            ids = sorted(self.idx[p] for p in ln)
            for i in range(q):
                for j in range(i + 1, q):
                    self.line_of_pair[(ids[i], ids[j])] = li
        for a in range(self.n):
            for b in range(a + 1, self.n):
                assert (a, b) in self.line_of_pair

    def energy(self, ids):
        tally = {}
        cov = 0
        lop, lm = self.line_of_pair, self.linemasks
        k = len(ids)
        for i in range(k):
            a = ids[i]
            for j in range(i + 1, k):
                b = ids[j]
                key = (a, b) if a < b else (b, a)
                li = lop[key]
                tally[li] = tally.get(li, 0) + 1
                cov |= lm[li]
        bad = sum(1 for c in tally.values() if c >= 3)
        sm = 0
        for a in ids: sm |= 1 << a
        unc = bin(((1 << self.n) - 1) ^ (cov | sm)).count('1')
        return 1000 * bad + unc

    def verify(self, ids):
        S = set(ids)
        assert len(S) == len(ids)
        for li, ln in enumerate(self.lines):
            c = sum(1 for p in ln if self.idx[p] in S)
            if c >= 3: return False, 'cap violation line %d (%d pts)' % (li, c)
        cov = 0
        sl = sorted(S)
        for i in range(len(sl)):
            for j in range(i + 1, len(sl)):
                cov |= self.linemasks[self.line_of_pair[(sl[i], sl[j])]]
        sm = 0
        for a in sl: sm |= 1 << a
        if (cov | sm) != (1 << self.n) - 1:
            return False, 'incomplete, %d uncovered' % bin(((1 << self.n) - 1) ^ (cov | sm)).count('1')
        return True, 'complete cap verified'

def basic_bound_min_k(q):
    k = 2
    while (k * (k - 1) // 2) * (q - 2) < q * q - k:
        k += 1
    return k

def maxsum_pairs(M, smax, classes):
    @lru_cache(maxsize=None)
    def f(rem, cls):
        if rem == 0: return 0
        if cls == 0: return -10**9
        best = -10**9
        for s in range(min(rem, smax), 0, -1):
            best = max(best, s * (s - 1) // 2 + f(rem - s, cls - 1))
        return best
    return f(M, classes)

def pair_bound(q, k):
    """Exact secant-pair concurrency bound (PROOF.md Lemma C).
    Necessary: (M*(q-2) - (q*q-k)) * h >= 2*P2.
    Returns (M, s_max, P2, lhs, rhs) with rhs = ceil(2*P2/h); lhs<rhs => infeasible.
    Returns None if Lemma B2 capacity is violated (no such cap exists)."""
    M = k * (k - 1) // 2
    h = k // 2
    if M > (q + 1) * h:
        return None
    s_max = maxsum_pairs(M, h, q + 1)
    assert s_max >= 0
    P2 = M * (M - 1) // 2 - k * ((k - 1) * (k - 2) // 2) - s_max
    if P2 < 0: P2 = 0
    lhs = M * (q - 2) - (q * q - k)
    rhs = (2 * P2 + h - 1) // h
    return M, s_max, P2, lhs, rhs

def sa(P, k, seed, iters, restarts):
    rng = random.Random(seed)
    n = P.n
    for r in range(restarts):
        ids = rng.sample(range(n), k)
        cur = P.energy(ids)
        step = 0
        while step < iters and cur > 0:
            step += 1
            T = 30.0 * (0.001) ** (step / iters) + 0.02
            i = rng.randrange(k)
            cand = rng.randrange(n)
            if cand in ids: continue
            old = ids[i]
            ids[i] = cand
            e = P.energy(ids)
            if e <= cur:
                cur = e
                if cur == 0: return ids, r, step
            elif rng.random() < 2.718 ** (-(e - cur) / T):
                cur = e
            else:
                ids[i] = old
    return None, None, None

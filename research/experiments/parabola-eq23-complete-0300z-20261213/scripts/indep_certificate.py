#!/usr/bin/env python3
"""INDEPENDENT VERIFIER for the complete solution of x^2+7 = 23*2^c.
Second implementation, deliberately different from certificate.mjs:
 - states computed by fast matrix exponentiation (not forward loops)
 - Python native ints (not JS BigInt)
 - pass sets by explicit cycle enumeration
 - Z[omega] arithmetic done symbolically to re-verify the UFD-reduction identities
All checks are finite and rigorous.
"""
import math

RESULTS = []
def check(name, cond, detail=""):
    RESULTS.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name + ((" | " + str(detail)) if detail else ""))

# ---------- Z[omega] symbolic arithmetic: omega^2 = omega - 2 ----------
def omul(a, b):
    a0, a1 = a; b0, b1 = b
    # (a0+a1*w)(b0+b1*w) = a0b0 + (a0b1+a1b0)w + a1b1*w^2, w^2 = w-2
    return (a0*b0 - 2*a1*b1, a0*b1 + a1*b0 + a1*b1)
def opow(a, n):
    r = (1, 0)
    while n:
        if n & 1: r = omul(r, a)
        a = omul(a, a); n >>= 1
    return r
RHO  = (3, 2)   # 4+sqrt(-7) = 3+2w         (sqrt(-7) = 2w-1)
RHOB = (5, -2)  # 4-sqrt(-7) = 5-2w
W    = (0, 1)   # omega
WB   = (1, -1)  # omega-bar = 1-omega

check("Z[w]: w^2 == w-2", omul(W, W) == (-2, 1))
check("Z[w]: w*wbar == 2", omul(W, WB) == (2, 0))
check("Z[w]: rho*rhobar == 23", omul(RHO, RHOB) == (23, 0))
check("Z[w]: (2w-1)^2 == -7", omul((-1, 2), (-1, 2)) == (-7, 0))  # 2w-1 = (-1,2)
check("Z[w]: norm(u+v w) = u^2+uv+2v^2; rho has norm 23",
      3*3 + 3*2 + 2*2*2 == 23)

# ---------- scalar sequences (exact, native ints) ----------
def seq(fam, d):
    """exact fam_d: q: init 2,5 ; t: init 2,-3 ; rec next = b - 2a"""
    a, b = (2, 5) if fam == 'q' else (2, -3)
    for _ in range(d): a, b = b, b - 2*a
    return a
def seq_pair(fam, d):
    a, b = (2, 5) if fam == 'q' else (2, -3)
    for _ in range(d): a, b = b, b - 2*a
    return a, b

# ---------- 1) exact scans d<=20000 ----------
def exact_hits(fam, dmax):
    a, b = (2, 5) if fam == 'q' else (2, -3)
    out = []
    for d in range(dmax+1):
        if abs(a) == 1: out.append((d, a))
        a, b = b, b - 2*a
    return out
hq = exact_hits('q', 20000); ht = exact_hits('t', 20000)
check("exact: |q_d|=1 only at d=2 (q_2=+1), d<=20000", hq == [(2, 1)], str(hq))
check("exact: |t_d|=1 only at d=3 (t_3=-1), d<=20000", ht == [(3, -1)], str(ht))

# ---------- 2) direct solution scan c<=600 + reduction bijection ----------
direct = []
for c in range(0, 601):
    rhs = 23 * 2**c - 7
    r = math.isqrt(rhs)
    if r*r == rhs: direct.append((r, c))
check("direct scan c<=600 == {(4,0),(19,4),(27,5)}", direct == [(4,0),(19,4),(27,5)], str(direct))
hits_c = [c for c in range(3, 601)
         if abs(seq('q', c-2)) == 1 or abs(seq('t', c-2)) == 1]
check("bijection: family hits in c=[3,600] are exactly c={4,5}", hits_c == [4,5], str(hits_c))
covered = all(c in hits_c for (x, c) in direct if c >= 3)
check("bijection: every direct solution c>=3 is a family hit", covered)

# ---------- 3) closed forms and x-recovery (exact Z[omega]) ----------
def q_elem(d): return omul(RHO, opow(W, d))   # rho*w^d  = p_d + q_d w
def t_elem(d): return omul(RHO, opow(WB, d)) # rho*wbar^d = s_d + t_d w
okq = all(q_elem(d)[1] == seq('q', d) for d in range(301))
okt = all(t_elem(d)[1] == seq('t', d) for d in range(301))
check("closed form rho*w^d has omega-coeff q_d exactly (d<=300)", okq)
check("closed form rho*wbar^d has omega-coeff t_d exactly (d<=300)", okt)
p2, q2 = q_elem(2); s3, t3 = t_elem(3)
check("recovery: 2*p_2+q_2 == -19", 2*p2+q2 == -19, str((p2,q2)))
check("recovery: 2*s_3+t_3 == -27", 2*s3+t3 == -27, str((s3,t3)))
check("recovery: 19^2+7 == 23*16 and 27^2+7 == 23*32",
      19**2+7 == 23*16 and 27**2+7 == 23*32)
# even x forces c=0: x even => x^2 = 0 mod 4 => 23*2^c = x^2+7 = 3 mod 4 => c=0
check("x even => c=0: 23*2^c == 3 (mod 4) iff c=0 (c in 0..5)",
      all((((23*2**c) % 4) == 3) == (c == 0) for c in range(6)))

# ---------- 4) 2-adic structure at K=26 (matrix power; independent of JS loops) ----------
def mat_mul(A, B, m):
    return ((A[0][0]*B[0][0]+A[0][1]*B[1][0]) % m, (A[0][0]*B[0][1]+A[0][1]*B[1][1]) % m), \
           ((A[1][0]*B[0][0]+A[1][1]*B[1][0]) % m, (A[1][0]*B[0][1]+A[1][1]*B[1][1]) % m)
def mat_pow(A, n, m):
    R = ((1,0),(0,1))
    while n:
        if n & 1: R = mat_mul(R, A, m)
        A = mat_mul(A, A, m); n >>= 1
    return R
AMAT = ((0,1),(-2,1))
def state_at(fam, m, d):
    v0 = (2 % m, 5 % m) if fam == 'q' else (2 % m, (-3) % m)
    A = mat_pow(AMAT, d, m)
    return ((A[0][0]*v0[0]+A[0][1]*v0[1]) % m, (A[1][0]*v0[0]+A[1][1]*v0[1]) % m)
def window_pass(fam, m, lo, length):
    a, b = state_at(fam, m, lo)
    out = []
    for d in range(lo, lo+length):
        if a == 1 or a == m-1: out.append(d)
        a, b = b, (b - 2*a) % m
    return out
def direct_pass(fam, m, lo, hi):
    return [d for d in range(lo, hi) if state_at(fam, m, d)[0] in (1, m-1)]

K = 26; M2K = 2**K; P = 2**(K-2)
check("q: A^(K+P)v0 == A^K v0 mod 2^K", state_at('q', M2K, K) == state_at('q', M2K, K+P),
      str(state_at('q', M2K, K)))
check("t: A^(K+P)v0 == A^K v0 mod 2^K", state_at('t', M2K, K) == state_at('t', M2K, K+P),
      str(state_at('t', M2K, K)))
check("q: pass mod 2^K in [0,K) == {2} (per-d matrix power)", direct_pass('q', M2K, 0, K) == [2])
check("t: pass mod 2^K in [0,K) == {3} (per-d matrix power)", direct_pass('t', M2K, 0, K) == [3])
win_q = window_pass('q', M2K, K, P); win_t = window_pass('t', M2K, K, P)
check("q: exactly one pass in [K,K+2^(K-2))", len(win_q) == 1, str(win_q))
check("t: exactly one pass in [K,K+2^(K-2))", len(win_t) == 1, str(win_t))
delta, eta = win_q[0], win_t[0]
check("q: delta odd", delta % 2 == 1, str(delta))
check("t: eta == 1 (mod 4)", eta % 4 == 1, str(eta))
check("q: q_delta == +-1 mod 2^K (independent matrix power)", state_at('q', M2K, delta)[0] in (1, M2K-1))
check("t: t_eta == +-1 mod 2^K (independent matrix power)", state_at('t', M2K, eta)[0] in (1, M2K-1))

# ---------- 5) odd-prime kill by brute cycle enumeration ----------
def period_and_pass(fam, m):
    seen = {}; a, b = (2 % m, 5 % m) if fam == 'q' else (2 % m, (-3) % m)
    d = 0; passes = []
    while (a, b) not in seen:
        seen[(a, b)] = d
        if a == 1 or a == m-1: passes.append(d)
        a, b = b, (b - 2*a) % m; d += 1
    return seen[(a, b)], d - seen[(a, b)], passes
pre_q, per_q, pass11 = period_and_pass('q', 11)
check("q mod 11: pure period 10, pass set {2,8} all even",
      per_q == 10 and pre_q == 0 and pass11 == [2,8] and all(r % 2 == 0 for r in pass11),
      str((pre_q, per_q, pass11)))
pre_t, per_t, pass29 = period_and_pass('t', 29)
check("t mod 29: pure period 28, pass set {3} all 3 mod 4",
      per_t == 28 and pre_t == 0 and pass29 == [3] and all(r % 4 == 3 for r in pass29),
      str((pre_t, per_t, pass29)))
# class arithmetic: q_d=+-1 => d in {2} or d=delta mod 2^(K-2) (all odd).
# but q_d=+-1 => d mod 10 in pass11 (all even) => d even. Only d=2 survives.
g = math.gcd(P, per_q)
cls = sorted(set((delta + j*g) % per_q for j in range(per_q // g)))
check("q: delta class covers all odd residues mod 10, disjoint from pass {2,8}",
      cls == [1,3,5,7,9] and not (set(cls) & set(pass11)), str(cls))
g2 = math.gcd(P, per_t)
cls2 = sorted(set((eta + j*g2) % per_t for j in range(per_t // g2)))
check("t: eta class covers all 1-mod-4 residues mod 28, disjoint from pass {3}",
      cls2 == [1,5,9,13,17,21,25] and not (set(cls2) & set(pass29)), str(cls2))

fails = [n for n, ok in RESULTS if not ok]
print("PY-VERDICT: " + ("ALL CHECKS PASSED" if not fails else "FAILURES: " + str(fails)))

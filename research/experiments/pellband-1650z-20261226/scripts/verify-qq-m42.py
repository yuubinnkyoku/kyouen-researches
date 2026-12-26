#!/usr/bin/env python3
# verify-qq-m42.py — independent verification of the {q,q'} danger candidates
# found by bandgcd4-census.js on band member 42
# (h = 2096425627751569850983773176133729634382949991742476812634833239,
#  p = 2964793555272799671946653940160950323792169332712780937764687561).
#
# Independent of the Node.js enumeration: re-derives everything from (h, p, c),
# re-checks every window condition, re-checks every BAND-FORCE identity,
# and re-tests primality with a different implementation:
#   - Miller-Rabin with the first 40 primes as bases (JS used 12 fixed bases)
#   - strong Lucas probable prime test (BPSW combination; no known
#     counterexample; the strong-Lucas implementation is self-tested below
#     against trial division below 200000, where only the known strong
#     Lucas pseudoprimes 5459, 5777, 10877, 16109, ... pass wrongly)
# A number passing MR(40 prime bases) + strong Lucas is reported as PRP-BPSW.
# Composite MR / Lucas verdicts are certain; a "no danger" conclusion is sound.
#
# Also verifies the structural facts of the danger form:
#   q0 < q1 (BAND-NEQ), q0 > p, gcd(q0,q1) = 1 (BAND-GCD-COMPOSITE cor. 15),
#   p, q0, q1 pairwise coprime (BAND-NOP), q1 != q0^2 (BAND-KILL),
#   M = uv = p^2 q0 q1 exactly, hence R(M) = 3*2*2 = 12 = 4R(Q) exactly
#   GIVEN primality of p, q0, q1 (PRP level here).
import json, math, sys

H = 2096425627751569850983773176133729634382949991742476812634833239
P = 2964793555272799671946653940160950323792169332712780937764687561
K = H + 1
Q = P * P
N = K * Q

def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n
    result = 1
    while a != 0:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): result = -result
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: result = -result
        a %= n
    return result if n == 1 else 0

def mr_base(n, a):
    d = n - 1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    x = pow(a, d, n)
    if x in (1, n - 1): return True
    for _ in range(r - 1):
        x = x * x % n
        if x == n - 1: return True
    return False

def is_perfect_square(n):
    r = math.isqrt(n)
    return r * r == n

def strong_lucas(n):
    # n odd, > 3, not a perfect square (checked by caller).
    D = 5
    while True:
        if D % n == 0: return abs(D) == n  # n divides D
        j = jacobi(D, n)
        if j == 0: return False  # gcd(D, n) > 1 => composite (D < n)
        if j == -1: break
        D = -(abs(D) + 2) if D > 0 else (abs(D) + 2)
    P = 1
    Qc = (1 - D) // 4
    d = n + 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    inv2 = (n + 1) // 2
    U, V, Qk = 0, 2, 1
    for b in bin(d)[2:]:
        U, V = (U * V) % n, (V * V - 2 * Qk) % n
        Qk = Qk * Qk % n
        if b == '1':
            U, V = ((P * U + V) * inv2) % n, ((D * U + P * V) * inv2) % n
            Qk = Qk * Qc % n
    if U % n == 0: return True
    for _ in range(s):          # V_{d*2^r} for r = 0..s-1
        if V % n == 0: return True
        V = (V * V - 2 * Qk) % n
        Qk = Qk * Qk % n
    return False

BASES = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173]

def prp(n):
    """Return (verdict, detail). verdict in {'prime-small', 'PRP-BPSW', 'composite'}."""
    if n < 2: return ('composite', 'n<2')
    if is_perfect_square(n): return ('composite', 'square')
    for a in BASES:
        if a >= n: break
        if math.gcd(a, n) != 1: return ('composite', 'gcd base')
        if not mr_base(n, a): return ('composite', 'MR base %d' % a)
    if not strong_lucas(n): return ('composite', 'strong Lucas')
    if n < 341550071728321: return ('prime-small', 'deterministic MR')
    return ('PRP-BPSW', 'MR 40 prime bases + strong Lucas')

def v2(x):
    v = 0
    while x % 2 == 0: x //= 2; v += 1
    return v

def selftest():
    """Strong-Lucas self-test: only known strong-Lucas PSPs below 200000 mismatch."""
    def trial_prime(n):
        if n < 2: return False
        i = 2
        while i * i <= n:
            if n % i == 0: return False
            i += 1
        return True
    bad = []
    for n in range(3, 200000, 2):
        if is_perfect_square(n): continue
        if strong_lucas(n) != trial_prime(n): bad.append(n)
    known_psp = {5459, 5777, 10877, 16109, 18971, 22499, 24569, 25199, 40309, 58519, 75077, 97439, 100127, 113573, 115639, 130139, 155819, 158399, 161027, 162133, 176399, 176471, 189419, 192509, 197801}
    unexpected = [n for n in bad if n not in known_psp]
    return (not unexpected), bad[:8]

report = {'p_verdict': None, 'selftest': None, 'cases': [], 'all_ok': True}

ok_self, sample = selftest()
report['selftest'] = {'ok': ok_self, 'unexpected_mismatches': sample}
print('strong-Lucas self-test (<=200000):', 'OK (only known PSPs)' if ok_self else 'FAIL ' + str(sample))

pv, pdet = prp(P)
report['p_verdict'] = [pv, pdet]
print('p verdict:', pv, pdet)
if pv == 'composite':
    report['all_ok'] = False
    print('FATAL: p composite — R(Q) >= 5, no counterexample. STOP.')
    json.dump(report, open(sys.argv[1] if len(sys.argv) > 1 else 'verify-qq-m42.json', 'w'), indent=1)
    sys.exit(1)

data = json.load(open(sys.argv[2] if len(sys.argv) > 2 else '/home/user/work/pellband/kit/outputs/bandgcd4-m42.json'))
cases = data['qqprimeCases']
print('cases to verify:', len(cases))

for case in cases:
    c = int(case['c'])
    m = K // c
    ok = {}
    ok['c_divides_k'] = (K % c == 0)
    ok['c_ge_2'] = c >= 2
    ok['c_lt_m'] = c < m
    ok['v2c_window'] = 1 <= v2(c) <= v2(K) - 1
    F = c * P
    G = m * P
    ok['gcd_F_minus_1_h'] = math.gcd(F - 1, H) == 1
    ok['F_ge_2k'] = F >= 2 * K
    ok['F2_lt_N'] = F * F < N
    ok['F_times_G_is_N'] = F * G == N
    ok['gcd_c_p'] = math.gcd(c, P) == 1
    t = F - K
    b = G - K
    ok['t_identity'] = t == c * (P - m)
    ok['b_identity'] = b == m * (P - c)
    u = t * t + H * H
    v = b * b + H * H
    q0 = c * c * (P - 2 * m) + P
    q1 = m * m * (P - 2 * c) + P
    ok['u_is_p_q0'] = u == P * q0
    ok['v_is_p_q1'] = v == P * q1
    ok['q0_matches_json'] = q0 == int(case['q0'])
    ok['q1_matches_json'] = q1 == int(case['q1'])
    ok['q0_ne_q1'] = q0 != q1
    ok['q0_lt_q1'] = q0 < q1
    ok['q0_gt_p'] = q0 > P
    ok['gcd_q0_q1'] = math.gcd(q0, q1) == 1
    ok['gcd_q0_p'] = math.gcd(q0, P) == 1
    ok['gcd_q1_p'] = math.gcd(q1, P) == 1
    ok['q1_ne_q0sq'] = q1 != q0 * q0
    v0, d0 = prp(q0)
    v1, d1 = prp(q1)
    ok['q0_prp'] = v0 in ('prime-small', 'PRP-BPSW')
    ok['q1_prp'] = v1 in ('prime-small', 'PRP-BPSW')
    M = u * v
    ok['M_is_p2_q0_q1'] = M == P * P * q0 * q1
    R = 3 * 2 * 2  # R(p^2)*R(q0)*R(q1) given p, q0, q1 prime and pairwise coprime
    case_ok = all(ok.values())
    if not case_ok: report['all_ok'] = False
    report['cases'].append({'c': str(c), 'm': str(m), 'q0': str(q0), 'q1': str(q1),
                           'q0_verdict': [v0, d0], 'q1_verdict': [v1, d1],
                           'R_M': R, 'ok': ok, 'all_ok': case_ok})
    print('c=%s ok=%s q0=%s(%s) q1=%s(%s) R(M)=%d' % (c, case_ok, len(str(q0)), v0, len(str(q1)), v1, R))

print('ALL OK:', report['all_ok'])
json.dump(report, open(sys.argv[1] if len(sys.argv) > 1 else 'verify-qq-m42.json', 'w'), indent=1)

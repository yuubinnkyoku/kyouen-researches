import json, math

# pocklington-m42.py — 1820Z addendum: PROOF of primality of member 42's p
# (64 digits, beyond deterministic MR range) via Pocklington-Lehmer.
#
# Theorem (Pocklington): if n-1 = F*R with F fully factored into primes,
# F > sqrt(n), and some base a satisfies a^(n-1) = 1 (mod n) and
# gcd(a^((n-1)/q) - 1, n) = 1 for every prime q | F, then n is PRIME.
# The cofactor R (30 digits here) needs no factorization.
#
# The certificate (F's prime factorization with multiplicity + the base)
# is written to the output JSON and can be re-verified in seconds
# independently of this script's Pollard-rho search.

def rho(n, cap=400_000):
    if n % 2 == 0: return 2
    if n % 3 == 0: return 3
    for c in range(1, 8):
        y = 2; x = ys = 2; g = q = 1; m = 128; it = 0
        while g == 1 and it < cap:
            x = y
            for _ in range(m):
                y = (y*y + c) % n
                q = q * abs(x-y) % n
                it += 1
            g = math.gcd(q, n)
            if g == 1: ys = y
        if 1 < g < n: return g
        if g == n:
            y2 = ys
            for _ in range(m):
                y2 = (y2*y2 + c) % n
                g = math.gcd(abs(y2 - ys), n)
                if 1 < g < n: return g
                if g == n: break
    return None

def small_primes(bound):
    sv = bytearray([1]) * (bound + 1)
    sv[0:2] = b'\x00\x00'
    for i in range(2, int(bound ** 0.5) + 1):
        if sv[i]:
            sv[2*i::i] = b'\x00' * len(sv[2*i::i])
    return [i for i in range(2, bound + 1) if sv[i]]

SP = small_primes(100000)
SPSET = set(SP)

def factored_part(n, cap=400_000):
    """Fully-factored part of n: (F, prime list WITH multiplicity).
    TD to 1e5, then rho. A cofactor < 1e10 with no factor < 1e5 is prime.
    Pieces rho cannot split are left unfactored (excluded from F)."""
    primes = []
    for p in SP:
        while n % p == 0:
            primes.append(p); n //= p
    stack = [n]
    while stack:
        v = stack.pop()
        if v == 1: continue
        if v in SPSET or v < 100000 * 100000:
            primes.append(v); continue
        f = rho(v, cap)
        if f is None: continue
        stack.append(f); stack.append(v // f)
    return math.prod(primes), primes

def pocklington(n, F, primes, bases=(2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)):
    if F <= math.isqrt(n): return False, 'F <= sqrt(n)', None
    for a in bases:
        if math.gcd(a, n) != 1: continue
        if pow(a, n - 1, n) != 1: continue
        if all(math.gcd(pow(a, (n - 1) // q, n) - 1, n) == 1 for q in set(primes)):
            return True, 'PROVEN PRIME (Pocklington, base %d)' % a, a
    return False, 'no working base', None

P = 2964793555272799671946653940160950323792169332712780937764687561
F, primes = factored_part(P - 1)
ok, msg, a = pocklington(P, F, primes)
print('p (64 digits): F =', len(str(F)), 'digits, sqrt(p) =', len(str(math.isqrt(P))), 'digits ->', msg)
out = {'p': str(P), 'F': str(F), 'F_digits': len(str(F)), 'sqrt_p_digits': len(str(math.isqrt(P))),
       'primes_of_F': sorted(set(primes)), 'primes_of_F_with_multiplicity': sorted(primes),
       'proven': bool(ok), 'msg': msg, 'base': a}
# self-check the certificate
assert math.prod(primes) == F and (P - 1) % F == 0 and F > math.isqrt(P)
assert pow(a, P - 1, P) == 1
assert all(math.gcd(pow(a, (P - 1) // q, P) - 1, P) == 1 for q in set(primes))
json.dump(out, open('outputs/pocklington-m42.json', 'w'), indent=1)
print('certificate saved + self-checked; F =', '*'.join(str(q) for q in sorted(primes)))

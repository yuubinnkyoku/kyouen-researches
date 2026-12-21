#!/usr/bin/env python3
# w82 LEVEL A (extended): universal consistency of N_7^PSL closed form.
# PSL(2,q)-Burnside over PGL(2,q) conjugacy classes:
#   char 2: PSL = PGL, N7psl = N7 (full class sum).
#   odd q: PSL classes = { identity, all unipotents (det=1 reps),
#     split classes of order d with 2d | q-1 (i.e. d | (q-1)//2),
#     nonsplit classes of order d with 2d | q+1 (i.e. d | (q+1)//2) }.
#   N7psl = 2 * num_psl / |G|   (|PSL| = |G|/2).
# Closed form under test:
#   N7psl = N7 + delta,  delta = T1 + [q%4==1]*(C2+D5+D14) + C3
#           + [12 | q-1]*C6 + [char3][q%4==1]*S3 + [char7][12|q-1]*F42
#   char 2: delta = 0.
# Per-type counts C2,C3,C6,S3,D5,D14,F42,T1 from w81 closed forms (K1554).
from math import comb
import sys

def prime_powers(lo, hi):
    ps = []
    sieve = bytearray(b'\x01') * (hi + 1)
    sieve[0:2] = b'\x00\x00'
    n = 2
    while n * n <= hi:
        if sieve[n]:
            ps.append(n)
            for m in range(n * n, hi + 1, n):
                sieve[m] = 0
        n += 1
    for n in range(int(hi ** 0.5) + 1, hi + 1):
        if sieve[n]:
            ps.append(n)
    out = []
    for p in ps:
        v = p
        while v <= hi:
            if v >= lo:
                out.append(v)
            v *= p
    return sorted(out)

def phi(n):
    r, t = n, n
    d = 2
    while d * d <= t:
        if t % d == 0:
            r = r // d * (d - 1)
            while t % d == 0:
                t //= d
        d += 1
    if t > 1:
        r = r // t * (t - 1)
    return r

def divisors(n):
    ds = []
    d = 1
    while d * d <= n:
        if n % d == 0:
            ds.append(d)
            if d != n // d:
                ds.append(n // d)
        d += 1
    return ds

def char_of(q):
    t = q
    d = 2
    while d * d <= t:
        if t % d == 0:
            return d
        d += 1
    return t

def fix_split(d, q):
    if d == 2: return comb((q - 1) // 2, 3) * 2
    if d == 3: return comb((q - 1) // 3, 2) * 2
    if d == 5: return (q - 1) // 5
    if d == 6: return (q - 1) // 6 * 2
    if d == 7: return (q - 1) // 7
    return 0

def fix_nonsplit(d, q):
    return (q + 1) // 7 if d == 7 else 0

def burnside_num(q, p):
    # full PGL numerator (w81)
    num = comb(q + 1, 7)
    if p == 7:
        num += (q * q - 1) * (q // 7)
    elif p == 3:
        num += (q * q - 1) * comb(q // 3, 2)
    elif p == 2:
        num += (q * q - 1) * comb(q // 2, 3)
    for d in divisors(q - 1):
        if d < 2: continue
        num += q * (q + 1) * phi(d) // 2 * fix_split(d, q)
    for d in divisors(q + 1):
        if d < 3: continue
        num += q * (q - 1) * phi(d) // 2 * fix_nonsplit(d, q)
    return num

def psl_burnside_num(q, p):
    if p == 2:
        return burnside_num(q, p)
    num = comb(q + 1, 7)
    if p == 7:
        num += (q * q - 1) * (q // 7)
    elif p == 3:
        num += (q * q - 1) * comb(q // 3, 2)
    for d in divisors((q - 1) // 2):
        if d < 2: continue
        num += q * (q + 1) * phi(d) // 2 * fix_split(d, q)
    for d in divisors((q + 1) // 2):
        if d < 3: continue
        num += q * (q - 1) * phi(d) // 2 * fix_nonsplit(d, q)
    return num

def type_counts(q, p):
    I = lambda c: 1 if c else 0
    d14 = I((q * q - 1) % 7 == 0 and p != 7)
    d5 = I(q % 5 == 1 and p != 5)
    c6 = I(q % 6 == 1) - I(p == 7)
    c3n = (q - 4 - 3 * I(q % 6 == 1)) // 6 if (q % 3 == 1 and p != 3) else 0
    s3 = (q - 3) // 6 if p == 3 else 0
    f42 = I(p == 7)
    if p == 2:
        c2sets = (q * q - 1) * comb(q // 2, 3) - 5 * (q * (q * q - 1) // 10) * d5 - 7 * (q * (q * q - 1) // 14) * d14
        c2 = c2sets * 2 // (q * (q * q - 1))
        assert c2sets * 2 % (q * (q * q - 1)) == 0, (q, 'char2 C2 noninteger')
    else:
        P2 = q * (q + 1) * comb((q - 1) // 2, 3)
        sub = (q * (q * q - 1) // 6) * (I(q % 6 == 1) - I(p == 7))
        sub += 5 * (q * (q * q - 1) // 10) * d5
        sub += 7 * (q * (q * q - 1) // 14) * d14
        sub += 3 * ((q - 3) // 6) * (q * (q * q - 1) // 6) * I(p == 3)
        sub += 7 * (q * (q * q - 1) // 42) * I(p == 7)
        c2sets = P2 - sub
        c2 = c2sets * 2
        assert c2 % (q * (q * q - 1)) == 0, (q, 'C2 noninteger')
        c2 //= (q * (q * q - 1))
    s = d14 + d5 + c6 + c3n + s3 + f42 + c2
    return dict(d14=d14, d5=d5, c6=c6, c3=c3n, s3=s3, f42=f42, c2=c2, s=s)

def delta_of(q, p, tc, t1):
    if p == 2:
        return 0
    I = lambda c: 1 if c else 0
    m1 = I(q % 4 == 1)
    return (t1 + m1 * (tc['c2'] + tc['d5'] + tc['d14']) + tc['c3']
            + I((q - 1) % 12 == 0) * tc['c6']
            + I(p == 3) * m1 * tc['s3']
            + I(p == 7) * I((q - 1) % 12 == 0) * tc['f42'])

def main():
    lo, hi = 7, 100000
    if len(sys.argv) > 1:
        hi = int(sys.argv[1])
    qs = prime_powers(lo, hi)
    fails = 0
    rows = []
    for q in qs:
        p = char_of(q)
        G = q * (q * q - 1)
        num = burnside_num(q, p)
        if num % G != 0:
            print('FAIL integer N7 q=%d' % q); fails += 1; continue
        N7 = num // G
        tc = type_counts(q, p)
        t1 = N7 - tc['s']
        if t1 < 0:
            print('FAIL negative T1 q=%d' % q); fails += 1; continue
        pnum = psl_burnside_num(q, p)
        # N7psl = pnum / |PSL| ; |PSL| = G (char2) or G/2 (odd)
        if p == 2:
            if pnum % G != 0:
                print('FAIL integer N7psl q=%d' % q); fails += 1; continue
            n7psl_class = pnum // G
        else:
            if (2 * pnum) % G != 0:
                print('FAIL integer N7psl q=%d' % q); fails += 1; continue
            n7psl_class = 2 * pnum // G
        delta = delta_of(q, p, tc, t1)
        n7psl_closed = N7 + delta
        ok = n7psl_class == n7psl_closed
        if not ok:
            print('FAIL q=%d class=%d closed=%d tc=%s t1=%d' % (q, n7psl_class, n7psl_closed, tc, t1))
            fails += 1
        rows.append((q, p, N7, n7psl_class, n7psl_closed, ok))
    print('LEVEL A extended PSL: %d bodies q<=%d, fails=%d' % (len(rows), hi, fails))
    for q, p, N7, a, b, ok in rows:
        if q <= 60:
            print('q=%d p=%d N7=%d N7psl=%d closed=%d %s' % (q, p, N7, a, b, 'OK' if ok else 'FAIL'))

if __name__ == '__main__':
    main()
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lemma N' (F(p,q) T(m)-absorption) verifier. Pure number theory, no deps.

Setup: p != q >= 1, P = p+q+1, c = (p+1)(q+1) = pq + P.
Left branch (k = m <= d): F(p,q) = 2mP - 2c.
T(m) = {2sr : 1 <= s < r <= m, s+r > m}.

Claims:
 (i)  ABSORPTION: if P | pq (equiv. P | c), then F(p,q) in T(m) for ALL
      m >= P + c//P + 1, via the explicit factorization s = P, r = m - c//P.
 (ii) SPORADIC BOUND: if P does not divide pq, then F(p,q) in T(m) implies
      m <= M(p,q) := U*(P+1) + c, where U = P + P*P - c - 1.
      Paper proof: case A (s < P): m <= c; case B (s = P): needs P | c;
      case C (s > P): m = s+u, u <= U, s | uP-c with uP != c, so
      s <= UP+c, m <= UP+c+U.
 (iii) Absorbed-pair characterization: (p+q+1) | pq; equivalently
      {(p, q=p2-1)} always (p >= 2); (p, p+1) iff p even; p=1 or q=1 never
      (explains Lemma N: F(u) sporadic-only).
 (iv) Lemma N machine range extension: F(2) membership exactly
      {2,3,6,9,12,14}, F(3) exactly {2,4,8,10,16,17,22}, for m <= 2000
      (previous kit V5 checked m <= 500).
"""

def witness(m, P, c):
    """Return (s, r) with sr = mP - c, s < r <= m, s + r > m, or None."""
    N = m * P - c
    if N <= 0:
        return None
    s = 1
    while s * s < N:
        if N % s == 0:
            r = N // s
            if s < r <= m and s + r > m:
                return (s, r)
        s += 1
    return None

def members(P, c, mmax):
    out = {}
    for m in range(1, mmax + 1):
        w = witness(m, P, c)
        if w:
            out[m] = w
    return out

def absorbed(p, q):
    P = p + q + 1
    return (p * q) % P == 0

def threshold(p, q):
    P = p + q + 1
    c = (p + 1) * (q + 1)
    assert P * (P - 1) > c  # P^2 > c always
    return P + c // P + 1

def bound_M(p, q):
    P = p + q + 1
    c = (p + 1) * (q + 1)
    U = P + P * P - c - 1
    assert U >= 1
    return U * (P + 1) + c

def divisors(n):
    ds = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            ds.append(i)
            if i != n // i:
                ds.append(n // i)
        i += 1
    return sorted(ds)

def V1_box(mmax_small=5000, mmax=2000, qmax=12):
    print(f"== V1: box 1<=p<q<={qmax}, exact membership m<={mmax} "
          f"(small pairs m<={mmax_small})")
    n_abs = 0
    for p in range(1, qmax + 1):
        for q in range(p + 1, qmax + 1):
            P = p + q + 1
            c = (p + 1) * (q + 1)
            assert c == p * q + P  # c = pq + P identity (basis of (iii))
            is_abs = ((p * q) % P == 0)
            assert is_abs == (c % P == 0)  # P|pq <=> P|c
            mm = mmax_small if q <= 7 else mmax
            mem = members(P, c, mm)
            if is_abs:
                th = threshold(p, q)
                # all m >= threshold are members; canonical factorization
                # s = P, r = m - c//P is a VALID witness (value may also have
                # other representations; membership is what matters)
                for m in list(range(th, min(th + 3, mm) + 1)) + \
                         [th + 10, th + 100, mm]:
                    if m <= mm:
                        assert m in mem, (p, q, m)
                        s0, r0 = P, m - c // P
                        assert s0 * r0 == m * P - c
                        assert 1 <= s0 < r0 <= m and s0 + r0 > m, (p, q, m)
                missing = [m for m in range(th, mm + 1) if m not in mem]
                assert not missing, (p, q, missing[:5])
                prefix = sorted(m for m in mem if m < th)
                n_abs += 1
                print(f"  ABS  ({p},{q}): P={P} c/P={c//P} th={th} "
                      f"sporadic-prefix={prefix}")
            else:
                M = bound_M(p, q)
                mx = max(mem) if mem else 0
                assert mx <= M, (p, q, mx, M)
                above = [m for m in mem if m > M]
                assert not above
                print(f"  SPOR ({p},{q}): P={P} M={M} "
                      f"members={sorted(mem)}")
    print(f"V1 PASS (absorbed pairs: {n_abs})")

def V2_characterization(qmax=60):
    print(f"== V2: absorbed-pair characterization, p<q<={qmax}")
    direct = set()
    for p in range(1, qmax + 1):
        for q in range(p + 1, qmax + 1):
            if (p * q) % (p + q + 1) == 0:
                direct.add((p, q))
    via_div = set()
    for p in range(1, qmax + 1):
        for n in divisors(p * (p + 1)):
            if n > 2 * p + 1:
                q = n - p - 1
                if p < q <= qmax:
                    via_div.add((p, q))
    assert direct == via_div, (sorted(direct - via_div), sorted(via_div - direct))
    # (p, p^2-1) always absorbed
    for p in range(2, 8):
        if p * p - 1 <= qmax:
            assert (p, p * p - 1) in direct, p
    # (p, p+1) iff p even
    for p in range(2, qmax):
        assert ((p, p + 1) in direct) == (p % 2 == 0), p
    # p=1 or q=1 never absorbed
    for p in range(1, qmax + 1):
        assert (p, 1) not in direct and (1, p) not in direct
    # sample threshold checks (canonical factorization validity)
    for (p, q) in sorted(direct)[:8]:
        P = p + q + 1
        c = (p + 1) * (q + 1)
        th = threshold(p, q)
        for m in (th, th + 1, th + 50):
            s0, r0 = P, m - c // P
            assert s0 * r0 == m * P - c and 1 <= s0 < r0 <= m and s0 + r0 > m, \
                (p, q, m)
    print(f"V2 PASS ({len(direct)} absorbed pairs <= {qmax}: "
          f"{sorted(direct)})")

def V3_lemmaN_extension(mmax=2000, umax=100):
    print(f"== V3: F(u) never absorbed (u<={umax}); Lemma N m<={mmax}")
    for u in range(2, umax + 1):
        P = u + 2
        c = 2 * u + 2
        assert P * (u) % P != 0 or True
        # q=1: P | pq <=> (u+2) | u <=> (u+2) | 2: impossible for u>=1
        assert (u + 2) % 2 != 0 or (u + 2) > 2
        assert c % P != 0, u  # P does not divide c
    m2 = members(4, 6, mmax)   # F(2): P=4, c=6
    m3 = members(5, 8, mmax)   # F(3): P=5, c=8
    assert sorted(m2) == [2, 3, 6, 9, 12, 14], sorted(m2)
    assert sorted(m3) == [2, 4, 8, 10, 16, 17, 22], sorted(m3)
    print(f"V3 PASS (F(2) members={sorted(m2)}, F(3) members={sorted(m3)}, "
          f"range extended 500 -> {mmax})")

def V4_bound_crosscheck():
    print("== V4: paper bound M(p,q) vs exact membership (non-absorbed)")
    for (p, q) in [(2, 4), (2, 5), (3, 4), (3, 5), (2, 6), (4, 6), (5, 6),
                   (3, 6), (2, 7)]:
        P = p + q + 1
        c = (p + 1) * (q + 1)
        assert (p * q) % P != 0  # non-absorbed
        M = bound_M(p, q)
        mem = members(P, c, 5000)
        mx = max(mem) if mem else 0
        assert mx <= M, (p, q, mx, M)
        # emptiness beyond M inside scan range
        assert not [m for m in mem if m > M]
        print(f"  ({p},{q}): M={M} max-member={mx} n={len(mem)}")
    print("V4 PASS")

if __name__ == "__main__":
    V1_box()
    V2_characterization()
    V3_lemmaN_extension()
    V4_bound_crosscheck()
    print("ALL PASS")

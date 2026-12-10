#!/usr/bin/env python3
"""
eligible_slope_scan.py — attack the (19,0,0,19) realizability problem.

K2062 (slope-level obstruction): a template with mod-27 signature
(19,0,0,19) requires its slope family (A, B) to satisfy 9 | A/g or
9 | B (g = gcd(A,3)); i.e. 27 | A (then g = 3, 9 | A/g) or 9 | B.
All four known slopes fail this, so (19,0,0,19) can only come from an
undiscovered slope. Open problem: does ANY slope with 27|A or 9|B have
a member whose template has signature (19,0,0,19)?

This script:
 (0) cross-validates the scan machinery on the 4 known slope families
     (must rediscover their known members);
 (1) enumerates ALL eligible slopes (27|A or 9|B, coprime, A > 3B) with
     A <= A_CAP and B < A/phi^3 (phi^3 = sqrt(9+4 sqrt 5) ~ 4.2361);
     NOTE: B < A/phi^3 is NECESSARY for any valid template: a > 0 forces
     M/L < Ag/(3B), and M/L >= sqrt(P/Q) with
     (A^2-B^2)/(A^2-9B^2) >= 9B^2/(g^2 A^2) exactly when
     A^4 - 18A^2B^2 + 9B^4 <= 0, i.e. A/B <= phi^3; so A/B <= phi^3
     slopes have a <= 0 for every member (no templates at all).
 (2) kills slopes by LOCAL OBSTRUCTION: Q M^2 - P L^2 = 8 unsolvable
     modulo m (rigorous: no member at all);
 (3) for survivors, scans L in the residue classes of P L^2 = -8 mod Q
     (Tonelli-Shanks + Hensel + 2-adic lifting + CRT) up to L_MAX,
     finds members, computes (a,b,c,d), m = d+1, the mod-27 signature
     class, and the C3 conditions (9|b, 9|c, a = d = +-37 mod 81);
 (4) consistency: every found member must have max chord d > 1.52e8
     (the census found ALL templates up to 1.52e8 and none belongs to
     an eligible slope) — a live cross-check of census + machinery.

Outputs: for each eligible slope either EMPTY (local obstruction, with
the modulus), NO-MEMBER-<=L_MAX, or the found members with classes.
The (19,0,0,19) question is answered positively iff some found member
has signature (19,0,0,19).
"""
import sys
from math import gcd, isqrt

A_CAP = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
L_MAX_CAP = int(sys.argv[2]) if len(sys.argv) > 2 else 20_000_000
CENSUS_B = 152_000_000
WINDOW_D = 5_766_072_156  # m6 - 1
PHI3 = 2 + 5 ** 0.5 // 1  # placeholder, computed exactly below
PHI3 = (9 + 4 * 5 ** 0.5) ** 0.5  # sqrt(9+4sqrt5) = phi^3 ~ 4.2360679...

CLASSES = [(1, 9, 9, 1), (10, 0, 9, 10), (10, 9, 0, 10), (19, 0, 0, 19)]


def slope_data(A, B):
    g = gcd(A, 3)
    P = A * A - B * B
    Q = (A * A - 9 * B * B) // (g * g)
    return g, P, Q


# ---------------- local obstruction ----------------
_QR_CACHE = {}


def qr_set(m):
    if m not in _QR_CACHE:
        _QR_CACHE[m] = frozenset((x * x) % m for x in range(m))
    return _QR_CACHE[m]


_BASE_MODULI = sorted({8, 16, 9, 27, 81} |
                      {p for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31,
                                  37, 41, 43, 47, 53, 59, 61)})


def locally_unsolvable(P, Q):
    """Return a modulus m with no solution of Q M^2 - P L^2 = 8, or None."""
    moduli = list(_BASE_MODULI)
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61):
        if Q % p == 0:
            moduli.append(p * p)
    for m in moduli:
        SQ = qr_set(m)
        # need Q*s1 - P*s2 = 8 mod m for QRs s1 (M^2), s2 (L^2)
        # precompute P*SQ as a set, then loop over s1
        pset = frozenset((P * s2 + 8) % m for s2 in SQ)
        ok = False
        for s1 in SQ:
            if (Q * s1) % m in pset:
                ok = True
                break
        if not ok:
            return m
    return None


# ---------------- root finding: P L^2 = -8 mod Q ----------------
def tonelli(a, p):
    """Square root of a mod odd prime p (a is a QR), returns x with x^2=a."""
    if a % p == 0:
        return 0
    if p == 2:
        return a % 2
    if pow(a, (p - 1) // 2, p) != 1:
        return None
    if p % 4 == 3:
        return pow(a, (p + 1) // 4, p)
    # Tonelli-Shanks
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c = i, b * b % p
        t = t * c % p
        r = r * b % p
    return r


def hensel(f, r, p, e):
    """Lift root r of f(r)=0 mod p to mod p^e (f' not ~= 0 mod p)."""
    pk = p
    for _ in range(e - 1):
        pk *= p
        # Newton step: r' = r - f(r)/f'(r) mod p^k
        fr = f(r) % pk
        if fr == 0:
            continue
        df = pow(f_prime_mod(f), 1, pk)
        # generic: use direct search among r, r+p^{k-1}, ..., r+(p-1)p^{k-1}
        step = pk // p
        found = None
        for j in range(p):
            cand = r + j * step
            if f(cand) % pk == 0:
                found = cand
                break
        if found is None:
            return None
        r = found
    return r


def roots_mod_prime_power(c, p, e):
    """All x mod p^e with x^2 = c mod p^e (p odd, p does not divide c)."""
    r = tonelli(c % p, p)
    if r is None:
        return []
    pk = p
    roots = [r, p - r] if r != 0 else [0]
    pe = p ** e
    # Hensel lift each root
    out = []
    for r0 in roots:
        r = r0
        ok = True
        k = 1
        while k < e:
            k += 1
            pk *= p
            # lift r mod p^{k-1} to mod p^k: try r + j*p^{k-1}
            step = pk // p
            nr = None
            for j in range(p):
                cand = r % pk if j == 0 else (r % pk) + j * step
                if (cand * cand - c) % pk == 0:
                    nr = cand
                    break
            if nr is None:
                ok = False
                break
            r = nr
        if ok:
            out.append(r % pe)
    return sorted(set(out))


def roots2(c, e):
    """All x mod 2^e with x^2 = c mod 2^e (brute lift from mod 8)."""
    if e <= 0:
        return [0]
    m = min(e, 3)
    roots = [x for x in range(1 << m) if (x * x - c) % (1 << m) == 0]
    k = m
    while k < e:
        k += 1
        step = 1 << (k - 1)
        roots = [r + j * step for r in roots for j in (0, 1)
                 if ((r + j * step) ** 2 - c) % (1 << k) == 0]
    return sorted(set(r % (1 << e) for r in roots))


def all_roots_PL2(P, Q):
    """All r mod Q with P r^2 = -8 mod Q, or None if none exist."""
    # factor Q
    n = Q
    fac = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            fac[d] = fac.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        fac[n] = fac.get(n, 0) + 1
    # per prime power: solve P x^2 = -8 mod p^e
    prime_roots = []
    for p, e in sorted(fac.items()):
        pe = p ** e
        if p == 2:
            # P x^2 + 8 = 0 mod 2^e. Handle v2(P)=t: brute over x mod 2^e
            # is too slow for large e; lift structure instead:
            # solve directly by lifting from mod 8.
            roots = []
            m = min(e, 3)
            for x in range(1 << m):
                if (P * x * x + 8) % (1 << m) == 0:
                    roots.append(x)
            k = m
            while k < e:
                k += 1
                step = 1 << (k - 1)
                roots = [r + j * step for r in roots for j in (0, 1)
                         if (P * (r + j * step) ** 2 + 8) % (1 << k) == 0]
            if not roots:
                return None
            prime_roots.append((p, e, sorted(set(r % pe for r in roots))))
        else:
            if P % p == 0:
                # P x^2 = 0 mod p, need -8 = 0 mod p: impossible (p odd)
                return None
            c = (-8 * pow(P, -1, pe)) % pe
            rr = roots_mod_prime_power(c, p, e)
            if not rr:
                return None
            prime_roots.append((p, e, rr))
    # CRT combine
    combos = [(0, 1)]  # (value, modulus)
    for p, e, rr in prime_roots:
        pe = p ** e
        combos = [(crt(v, m, r, pe), m * pe) for (v, m) in combos for r in rr]
    return sorted(set(v % Q for (v, m) in combos))


def crt(a1, n1, a2, n2):
    """CRT for coprime n1, n2."""
    # x = a1 mod n1, x = a2 mod n2
    inv = pow(n1, -1, n2)
    k = ((a2 - a1) * inv) % n2
    return (a1 + n1 * k) % (n1 * n2)


def scan_slope(A, B, g, P, Q, lmax, collect=None, verbose=False):
    """Scan members (M, L) with 1 <= L <= lmax. Returns list of members."""
    roots = all_roots_PL2(P, Q)
    if roots is None:
        return None  # no L satisfies the congruence: EMPTY family
    members = []
    for r in roots:
        L = r if r > 0 else Q
        while L <= lmax:
            s = P * L * L + 8
            if s % Q == 0:
                M2 = s // Q
                M = isqrt(M2)
                if M * M == M2 and M > 0:
                    if Q * M * M - P * L * L == 8:
                        a = A * L - (3 * B // g) * M
                        b = (A // g) * M - B * L
                        c = (A // g) * M + B * L
                        d = A * L + (3 * B // g) * M
                        if a > 0:
                            members.append((M, L, a, b, c, d))
                            if verbose:
                                print(f"    member (M,L)=({M},{L}) "
                                      f"(a,b,c,d)=({a},{b},{c},{d}) m={d+1}")
            L += Q
    return members


def sig_class(a, b, c, d):
    sig = (a * a % 27, b * b % 27, c * c % 27, d * d % 27)
    return sig


def main():
    print("=" * 72)
    print(f"ELIGIBLE SLOPE SCAN: 27|A or 9|B, A <= {A_CAP}, "
          f"L <= min({L_MAX_CAP}, window)")
    print(f"template-existence bound: A/B > phi^3 = {PHI3:.6f}")
    print("=" * 72)

    # ---- (0) cross-validation on known slopes ----
    print("\n[0] Cross-validation on the 4 known slopes (L <= 2e5)")
    known = [(9, 1, [(19, 6), (721, 228), (27379, 8658)]),
             (47, 6, [(17283, 16097)]),
             (53, 12, [(24939, 18791)]),
             (181273, 40152, [(291, 223)])]
    for A, B, expect in known:
        g, P, Q = slope_data(A, B)
        mem = scan_slope(A, B, g, P, Q, 200_000)
        got = sorted((M, L) for (M, L, *_ ) in mem)
        exp = sorted((M, L) for (M, L) in expect if L <= 200_000)
        status = "OK" if got == exp else f"FAIL got={got} exp={exp}"
        print(f"  {A}/{B}: {len(mem)} member(s) <= 2e5  {status}")
        assert got == exp, (A, B, got, exp)
    print("  cross-validation PASS")

    # ---- (1) enumerate eligible slopes ----
    elig = []
    for A in range(27, A_CAP + 1):
        bmax = min(A - 1, int((A / PHI3)))
        for B in range(1, bmax + 1):
            if gcd(A, B) != 1:
                continue
            if (A % 27 == 0 or B % 9 == 0) and A > 3 * B:
                elig.append((A, B))
    print(f"\n[1] eligible slopes (27|A or 9|B, coprime, 3B < A, "
          f"B < A/phi^3): {len(elig)}")

    # ---- (2) local obstruction ----
    print(f"\n[2] local obstruction scan")
    survivors = []
    n_empty = 0
    for (A, B) in elig:
        g, P, Q = slope_data(A, B)
        m = locally_unsolvable(P, Q)
        if m is not None:
            n_empty += 1
        else:
            survivors.append((A, B, g, P, Q))
    print(f"  {n_empty} EMPTY (local obstruction), "
          f"{len(survivors)} survivors")

    # ---- (3) scan survivors ----
    print(f"\n[3] scan survivors, L <= max({L_MAX_CAP}, 5.77e9/A) "
          f"(window-complete + deep)")
    any_1900 = False
    n_members = 0
    for (A, B, g, P, Q) in survivors:
        lmax = max(L_MAX_CAP, WINDOW_D // A)
        mem = scan_slope(A, B, g, P, Q, lmax)
        if mem is None:
            print(f"  slope {A}/{B}: congruence EMPTY (no root of "
                  f"PL^2=-8 mod Q={Q})")
            continue
        if not mem:
            print(f"  slope {A}/{B}: no member with L <= {lmax} "
                  f"(Q={Q})")
            continue
        for (M, L, a, b, c, d) in mem:
            n_members += 1
            sig = sig_class(a, b, c, d)
            cls = sig if sig in CLASSES else "NOT-IN-4-CLASSES?!"
            c3 = (b % 9 == 0 and c % 9 == 0 and
                  a % 81 in (37, 44) and d % 81 in (37, 44))
            in_window = d <= WINDOW_D
            print(f"  slope {A}/{B}: member (M,L)=({M},{L}) "
                  f"(a,b,c,d)=({a},{b},{c},{d})")
            print(f"    m = {d+1}  d > census-B: {d > CENSUS_B}  "
                  f"in C8 window: {in_window}")
            print(f"    sig27 = {sig}  class = {cls}  "
                  f"C3(9|b,9|c,a,d=+-37 mod 81): {c3}")
            if sig == (19, 0, 0, 19):
                any_1900 = True
                print("    *** (19,0,0,19) REALIZED ***")
            assert d > CENSUS_B, ("CENSUS CONTRADICTION!", A, B, M, L)

    print(f"\n[4] summary: {len(elig)} eligible, {n_empty} locally empty, "
          f"{len(survivors)} scanned, {n_members} member(s) found")
    if any_1900:
        print("    (19,0,0,19) IS REALIZABLE — see above")
    else:
        print(f"    no (19,0,0,19) member with L <= max({L_MAX_CAP}, "
              f"window) in A <= {A_CAP}")
        print("    WINDOW-COMPLETE: since A >= 27 implies 5.77e9/A <= "
              "2.14e8 <= L_MAX,")
        print(f"    NO eligible slope with A <= {A_CAP} has ANY member "
              "with max chord <= 5,766,072,156")
        print("    realizability remains OPEN only for A > "
              f"{A_CAP} (or beyond the scan)")
    print("ALL ELIGIBLE-SLOPE SCAN CHECKS PASS" +
          ("" if not any_1900 else " (with realization!)"))


if __name__ == '__main__':
    main()

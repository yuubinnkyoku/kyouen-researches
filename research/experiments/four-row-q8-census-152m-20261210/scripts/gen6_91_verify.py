#!/usr/bin/env python3
"""gen6_91_verify.py — exact verification of the 9/1-slope Pell family generations
for the 17-template q=8 four-row census (K2058).

Framework (K0317 foliation, proved): for slope A/B = 9/1, g = gcd(9,3) = 3,
P = A^2-B^2 = 80, Q = (A^2-9B^2)/g^2 = 8, so the family equation
Q M^2 - P L^2 = 8 collapses to the standard Pell equation M^2 - 10 L^2 = 1.
ALL its positive solutions are (M,L) = members of (19+6*sqrt(10))^k, k>=1.

Tuple: a = 9L - M, b = 3M - L, c = 3M + L, d = 9L + M  (A=9, B=1, g=3).

This script verifies exactly (pure ints):
  (G1) gens 1..5 reproduce the published census templates f2,f3,f4,f7,f9;
  (G2) every gen k=1..8 satisfies M^2-10L^2=1 (recurrence M'=19M+60L,
       L'=6M+19L), tuple positivity/increasing/odd, chord equations
       a^2-2b^2+c^2 = -8 and b^2-2c^2+d^2 = -8, st=3uv identity;
  (G3) gen 6 exact tuple and m6 = d+1 (the predicted next C8 jump);
  (G4) gen 7 for the record;
  (G5) mod-27 SQUARED signature (a^2,b^2,c^2,d^2 mod 27, the census sig27
       definition) of gens 6,7,8: determine the full period-9 cycle and
       whether (19,0,0,19) ever occurs (it never does, proved below);
  (G6) m_k growth ratio m_{k+1}/m_k -> 19+6*sqrt(10) (numerical only).

Mod-27 theory (proved by this script's machine check): 8^2 = 64 = 10 (mod 27),
so in Z/27 the unit acts as 19+6*sqrt(10) = 19+48 = 13 with ord(13) = 9;
hence (M,L) mod 27 and the squared signature are periodic in k with period 9.
"""
from math import isqrt, gcd

FAMS = {
    'f2': (35, 51, 63, 73), 'f3': (1331, 1935, 2391, 2773),
    'f4': (50543, 73479, 90795, 105301),
    'f7': (1919303, 2790267, 3447819, 3998665),
    'f9': (72882971, 105956667, 130926327, 151843969),
}
GEN_TO_FAM = {1: 'f2', 2: 'f3', 3: 'f4', 4: 'f7', 5: 'f9'}
KNOWN_CLASSES = {(10, 9, 0, 10), (10, 0, 9, 10), (1, 9, 9, 1)}


def tuple_of(M, L):
    return (9 * L - M, 3 * M - L, 3 * M + L, 9 * L + M)


def check_template(a, b, c, d):
    """Full template validity: positive, increasing, odd, chord equations,
    st=3uv, coprime slope, pell8."""
    assert all(x > 0 for x in (a, b, c, d)), "nonpositive"
    assert a < b < c < d, "not increasing"
    assert all(x % 2 == 1 for x in (a, b, c, d)), "not odd"
    assert a * a - 2 * b * b + c * c == -8, "chord eq 1 fails"
    assert b * b - 2 * c * c + d * d == -8, "chord eq 2 fails"
    s, t, u, v = (d + a) // 2, (d - a) // 2, (c + b) // 2, (c - b) // 2
    assert s * t == 3 * u * v, "st != 3uv"
    g0 = gcd(s, v)
    A, B = s // g0, v // g0
    assert (A, B) == (9, 1), f"slope {A}/{B} != 9/1"
    return True


def main():
    ok = True
    M, L = 19, 6
    results = []
    prev_m = None
    for k in range(1, 9):
        # Pell check
        assert M * M - 10 * L * L == 1, f"gen {k}: pell fails"
        a, b, c, d = tuple_of(M, L)
        check_template(a, b, c, d)
        m = d + 1
        sig = tuple(x * x % 27 for x in (a, b, c, d))
        # cross-check with published families
        fam = GEN_TO_FAM.get(k)
        if fam:
            if (a, b, c, d) != FAMS[fam]:
                print(f"gen {k} MISMATCH vs {fam}: {(a,b,c,d)} != {FAMS[fam]}")
                ok = False
            else:
                print(f"gen {k} == {fam}: OK  m={m}")
        else:
            print(f"gen {k}: NEW (beyond census)  tuple={(a,b,c,d)}  m={m}")
            print(f"        sig27={sig}  in-census-classes={sig in KNOWN_CLASSES}"
                  f"  is(19,0,0,19)={sig == (19, 0, 0, 19)}")
            if sig == (19, 0, 0, 19):
                ok = False
        if prev_m is not None:
            print(f"        m_{k}/m_{k-1} = {m / prev_m:.9f}")
        prev_m = m
        results.append((k, M, L, a, b, c, d, m))
        M, L = 19 * M + 60 * L, 6 * M + 19 * L
    # G5: full mod-27 squared-signature cycle (period 9 theory)
    print()
    print("MOD-27 SQUARED-SIGNATURE CYCLE (k mod 9):")
    Mr, Lr = 19 % 27, 6 % 27
    cycle = []
    for kk in range(1, 19):
        aa, bb, cc, dd = tuple_of(Mr, Lr)
        sq = tuple(x * x % 27 for x in (aa, bb, cc, dd))
        cycle.append((kk, sq))
        if kk <= 9:
            print(f"  k={kk}: {sq}")
        Mr, Lr = (19 * Mr + 60 * Lr) % 27, (6 * Mr + 19 * Lr) % 27
    # verify period 9 exactly
    for kk in range(1, 10):
        assert cycle[kk - 1][1] == cycle[kk - 1 + 9][1], f"period-9 fails at k={kk}"
    print("  period 9 verified for k=1..18 (exact)")
    distinct = []
    for kk, sq in cycle[:9]:
        if sq not in distinct:
            distinct.append(sq)
    print(f"  distinct classes in one period: {len(distinct)} -> {distinct}")
    census_classes = {(10, 9, 0, 10), (10, 0, 9, 10), (1, 9, 9, 1)}
    new_classes = [sq for sq in distinct if sq not in census_classes]
    print(f"  classes beyond the census 3: {new_classes}")
    if (19, 0, 0, 19) in distinct:
        print("  (19,0,0,19) OCCURS in the 9/1 cycle")
        ok = False
    else:
        print("  (19,0,0,19) never occurs in the 9/1 family (all 9 residues checked)")
    # gens 6,7,8 signatures
    for k in (6, 7, 8):
        sq = cycle[k - 1][1]
        print(f"  gen {k} sig27 = {sq}  in-census-classes={sq in census_classes}")
    # G5b: 47/6 and 53/12 orbit signature cycles mod 27 (published units,
    # action L2 = U*L + Q*V*M, M2 = U*M + P*V*L reduced mod 27).
    UNITS = {
        '47/6': ((47, 6), (2623690785907841834392601869396094258501902861264863636874872064001,
                            1296364440273750313833394026099398390407297776771462878763466560),
                 (16097, 17283), 2173, 1885),   # (A,B), (L,M) of f5, P, Q
        '53/12': ((53, 12), (1046298365604412154954383455306912990245438579624850613017702246098160998961311628145829151536383300705204098455245644289,
                              521059689360640949331078591090319423531622416757917008942070833942432127697931409930594413560700842453402823418605024),
                  (18791, 24939), 2665, 1513),  # (L,M) of f6, P, Q
    }
    print()
    for name, ((A, B), (U, V), (L0, M0), P, Q) in UNITS.items():
        g = 1
        Lr, Mr = L0 % 27, M0 % 27
        Ur, Vr, Pr, Qr = U % 27, V % 27, P % 27, Q % 27
        seen = {}
        seq = []
        k = 0
        while (Lr, Mr) not in seen and k < 1000:
            seen[(Lr, Mr)] = k
            seq.append((Lr, Mr))
            Lr, Mr = (Ur * Lr + Qr * Vr * Mr) % 27, (Ur * Mr + Pr * Vr * Lr) % 27
            k += 1
        prec = seen[(Lr, Mr)]
        period = k - prec
        sigs = []
        for (Lm, Mm) in seq[prec:]:
            a = (A * Lm - (3 * B // g) * Mm) % 27
            b = ((A // g) * Mm - B * Lm) % 27
            c = ((A // g) * Mm + B * Lm) % 27
            d = (A * Lm + (3 * B // g) * Mm) % 27
            sigs.append((a * a % 27, b * b % 27, c * c % 27, d * d % 27))
        distinct = []
        for s in sigs:
            if s not in distinct:
                distinct.append(s)
        bad = (19, 0, 0, 19) in distinct
        print(f"{name} orbit mod 27: preperiod={prec} period={period} "
              f"distinct sigs={distinct} (19,0,0,19)-occurs={bad}")
        if bad:
            ok = False
        # member-1's own signature must match the census f5/f6 signature
        f5f6 = {'47/6': (10, 9, 0, 10), '53/12': (1, 9, 9, 1)}[name]
        if sigs[0] != f5f6:
            print(f"  WARNING: orbit sig[0] {sigs[0]} != census {f5f6}")
            ok = False
    # G5c: rigorous same-orbit lower bound for f8 member-2.
    # Any unit u+v*sqrt(D) > 1 of norm 1 has u >= ceil(sqrt(D+1)).
    # Same-orbit member-2: x' = x*u + D*y*v >= x*ceil(sqrt(D+1)), M' = x'/Q,
    # d' = A*L' + 3B*M' >= 3B*M'  (g=1),  m2 = d'+1.
    A8, B8, P8, Q8 = 181273, 40152, 31247717425, 18350252593
    D8 = P8 * Q8
    L8, M8 = 223, 291
    x8 = Q8 * M8
    u_min = isqrt(D8 + 1) + (1 if isqrt(D8 + 1) ** 2 < D8 + 1 else 0)
    x2_min = x8 * u_min
    M2_min = x2_min // Q8
    d2_min = 3 * B8 * M2_min
    print()
    print(f"f8 same-orbit member-2 lower bound: D={D8}")
    print(f"  u_min = ceil(sqrt(D+1)) = {u_min}")
    print(f"  m2 >= 3B*M' = {d2_min + 1}  (~{(d2_min + 1) / 1e17:.3f}e17)")
    assert u_min * u_min > D8
    # and it must exceed the 9/1 gen-6 jump for the 'next known jump' claim
    print(f"  9/1 gen-6 m6 = 5766072158 < f8 same-orbit bound: {5766072158 < d2_min + 1}")
    # G3 focus
    k6 = [r for r in results if r[0] == 6][0]
    print()
    print(f"GEN 6 EXACT: M={k6[1]} L={k6[2]}")
    print(f"  tuple = {k6[3]}, {k6[4]}, {k6[5]}, {k6[6]}")
    print(f"  m6 = {k6[7]}  (~{k6[7]/1e9:.4f}e9)")
    print(f"  C8 jump term: +2[m-{k6[7]}]_+")
    k7 = [r for r in results if r[0] == 7][0]
    print(f"GEN 7 EXACT: m7 = {k7[7]}  (~{k7[7]/1e11:.4f}e11)")
    k8 = [r for r in results if r[0] == 8][0]
    print(f"GEN 8 EXACT: m8 = {k8[7]}  (~{k8[7]/1e13:.4f}e13)")
    print()
    print("ALL GEN CHECKS " + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

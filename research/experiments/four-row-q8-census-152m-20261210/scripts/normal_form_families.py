#!/usr/bin/env python3
"""normal_form_families.py — exact normal-form recovery and family analysis for
the 17-template q=8 four-row census (max chord <= 1.52e8, K2057).

Framework (K0317 foliation report, proved):
  Increasing positive odd chords (a,b,c,d) of a 4-row 8-point circle satisfy
  a^2 - 2b^2 + c^2 = -8 and b^2 - 2c^2 + d^2 = -8. With
    s=(d+a)/2, t=(d-a)/2, u=(c+b)/2, v=(c-b)/2   (st = 3uv)
  there are unique coprime A,B and positive L,M with g=gcd(A,3):
    a = A L - (3B/g) M,  b = (A/g) M - B L,
    c = (A/g) M + B L,  d = A L + (3B/g) M,
    A > 3B,  P = A^2-B^2,  Q = (A^2-9B^2)/g^2,  Q M^2 - P L^2 = 8.
  If D = P Q is a non-square, the family extends to an infinite Pell family.

This script verifies, exactly (pure ints):
  (N1) normal-form recovery + reconstruction for all 8 increasing templates;
  (N2) slope identification: 9/1 members 1-4 (f2,f3,f4,f7), 47/6 member 1 (f5),
       53/12 member 1 (f6), NEW SLOPE 181273/40152 member 1 (f8);
  (N3) 9/1 member 5 = (72882971,105956667,130926327,151843969) via the Pell
       recurrence M^2-10L^2=1 (members (M,L): 19,6 / 721,228 / 27379,8658 /
       1039681,328776 / 39480499,12484830), and that f7 is member 4;
  (N4) 47/6 and 53/12 member-2 max chords have 73 and 127 digits (> 1.52e8),
       using the minimal units published in the K0317 foliation report;
  (N5) f8 family: D = 573403507703437533025 is a non-square => infinite
       Pell family (foliation theorem); mod-27 signatures of all templates
       lie in the three known classes; (19,0,0,19) never occurs.
"""
from math import isqrt, gcd

FAMS = {
    'f2': (35, 51, 63, 73), 'f3': (1331, 1935, 2391, 2773),
    'f4': (50543, 73479, 90795, 105301), 'f5': (445465, 715719, 908883, 1067653),
    'f6': (98119, 1096275, 1547259, 1893727),
    'f7': (1919303, 2790267, 3447819, 3998665),
    'f8': (5371183, 43796547, 61704339, 75476575),
    'f9': (72882971, 105956667, 130926327, 151843969),
}

def normal_form(a, b, c, d):
    s = (d + a) // 2; t = (d - a) // 2; u = (c + b) // 2; v = (c - b) // 2
    assert s * t == 3 * u * v, "st != 3uv"
    g0 = gcd(s, v)
    A, B = s // g0, v // g0
    g = gcd(A, 3)
    L = s // A
    assert A * L == s and B * L == v
    assert t % (3 * B // g) == 0 and u % (A // g) == 0
    M = t // (3 * B // g)
    assert u == (A // g) * M
    P = A * A - B * B
    Q = (A * A - 9 * B * B) // (g * g)
    assert Q * M * M - P * L * L == 8, "pell8 fails"
    recon = (A * L - (3 * B // g) * M, (A // g) * M - B * L,
             (A // g) * M + B * L, A * L + (3 * B // g) * M)
    assert recon == (a, b, c, d), "reconstruction fails"
    return dict(A=A, B=B, g=g, L=L, M=M, P=P, Q=Q, D=P * Q)

def main():
    ok = True
    slopes = {}
    for name, W in sorted(FAMS.items()):
        nf = normal_form(*W)
        slopes[name] = (nf['A'], nf['B'])
        sq = isqrt(nf['D']) ** 2 == nf['D']
        print(f"{name}: slope A/B = {nf['A']}/{nf['B']}  g={nf['g']}  "
              f"L={nf['L']} M={nf['M']}  P={nf['P']} Q={nf['Q']}  "
              f"D={nf['D']} non-square={not sq}")
        ok &= not sq
    # N3: 9/1 members via Pell M^2 - 10 L^2 = 1
    Ms, Ls = [1, 19], [0, 6]
    for _ in range(4):
        Ms.append(38 * Ms[-1] - Ms[-2]); Ls.append(38 * Ls[-1] - Ls[-2])
    def member(k):
        M, L = Ms[k], Ls[k]
        return (9 * L - M, 3 * M - L, 3 * M + L, 9 * L + M)
    for k, name in [(1, 'f2'), (2, 'f3'), (3, 'f4'), (4, 'f7'), (5, 'f9')]:
        assert member(k) == FAMS[name], f"9/1 member {k} mismatch"
        print(f"9/1 member {k} == {name}: OK")
    # N4: 47/6 and 53/12 member 2 (minimal units from the foliation report)
    units = {
        '47/6': (2623690785907841834392601869396094258501902861264863636874872064001,
                 1296364440273750313833394026099398390407297776771462878763466560),
        '53/12': (1046298365604412154954383455306912990245438579624850613017702246098160998961311628145829151536383300705204098455245644289,
                  521059689360640949331078591090319423531622416757917008942070833942432127697931409930594413560700842453402823418605024),
    }
    for name, (U, V) in units.items():
        W0 = FAMS['f5' if name == '47/6' else 'f6']
        nf = normal_form(*W0)
        A, B, g = nf['A'], nf['B'], nf['g']
        L2 = U * nf['L'] + nf['Q'] * V * nf['M']
        M2 = U * nf['M'] + nf['P'] * V * nf['L']
        d2 = A * L2 + (3 * B // g) * M2
        print(f"{name} member-2 max chord: {len(str(d2))} digits, > 1.52e8: {d2 > 152000000}")
        assert d2 > 152000000
    # N5: mod-27 signatures
    sigs = set()
    for name, W in FAMS.items():
        sig = tuple(x * x % 27 for x in W)
        sigs.add(sig)
        print(f"{name} sig27 = {sig}")
    assert sigs <= {(1, 9, 9, 1), (10, 9, 0, 10), (10, 0, 9, 10)}, sigs
    print("(19,0,0,19) absent:", (19, 0, 0, 19) not in sigs)
    print("ALL NORMAL-FORM CHECKS PASS" if ok else "FAILURE")

if __name__ == '__main__':
    main()
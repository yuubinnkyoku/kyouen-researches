#!/usr/bin/env python3
"""verify_cm5law.py - consolidated verification of the empirical c=j-5 law.

Law under test (ALL EMPIRICAL, engine pin 447f639d, NOT proved):
  Cell: C_b(m,j,z) = H(m+b+2j+z-5, (m,b,1^j), z), sigma = (m+b+j)%2.
  z0 = (b+5)-|m-5|, P = (b+1)-|m-5|   [corners: (1,2)->(5,3), (1,3)->(4,2), (2,2)->(4,2)]
  w(j) = max(P, z0 - 2*floor((j+1)/2))
  P < 0                -> PURE (all sigma)                 [dead]
  else per (z0,P,j) behavior table (see NOTES):
    (10,6),(9,5),(8,4),(7,3): FIT at w(j) for all j
    (6,2):  FIT/ECHO at w(j), echo iff j in {1,3}
    (5,1):  ECHO at w(j) for j<=3, FIT for j>=4
    (5,3):  ECHO at w(j) for j<=2, FIT for j>=3
    (4,2):  j=0 ECHO, j=1 PURE, j=2,3 ECHO, j>=4 FIT   [all at w(j)]
    (4,0):  j=0 ECHO, j=1 PURE, j=2 ECHO, j=3 PURE, j>=4 FIT at 0
  FIT(w):  2@w, 1^sigma below, sigma above.
  ECHO(w): 2 at all p<=w with p==w (mod 2), 0 at other p<w, sigma above.
Slices:
  A7: H(2k+z-7, (1,)^k, z): k>=4 sandwich@4 (sig k%2); k=3: 2@{2,4},0@{1,3},1@>=5;
      k=2: 2@4 rest 0; k=1: 0@5,2@6,1@>=7; k=0: 0.
  S6: H(m+z-6, (m,), z): m>=7 pure m%2; 1<=m<=6: 2 at {7-m,9-m,...} cap <=6,
      0 below/between, sig above; m=0: 0@6,2@7,1@>=8.
Also checks: (z0,P)-universality (rows with equal (z0,P) behave identically)
and d-uniformity for d=m-b>=4.
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def law_params(b, m):
    z0 = (b + 5) - abs(m - 5)
    P = (b + 1) - abs(m - 5)
    if (b, m) == (1, 2): z0, P = 5, 3
    if (b, m) == (1, 3): P = 2
    if (b, m) == (2, 2): P = 2
    return z0, P

def w_of(z0, P, j):
    return max(P, z0 - 2 * ((j + 1) // 2))

def behavior(z0, P, j):
    """returns (tag, w) where tag in {FIT, ECHO, PURE}"""
    if P < 0:
        return ('PURE', None)
    w = w_of(z0, P, j)
    if (z0, P) in [(10, 6), (9, 5), (8, 4), (7, 3)]:
        return ('FIT', w)
    if (z0, P) == (6, 2):
        return ('ECHO', w) if j in (1, 3) else ('FIT', w)
    if (z0, P) == (5, 1):
        return ('ECHO', w) if j <= 3 else ('FIT', w)
    if (z0, P) == (5, 3):
        return ('ECHO', w) if j <= 2 else ('FIT', w)
    if (z0, P) == (4, 2):
        if j == 1: return ('PURE', None)
        return ('ECHO', w) if j <= 3 else ('FIT', w)
    if (z0, P) == (4, 0):
        if j in (1, 3): return ('PURE', None)
        return ('ECHO', w) if j <= 2 else ('FIT', w)
    return ('UNSPECIFIED', w)

def predict(b, m, j, z, sg):
    z0, P = law_params(b, m)
    tag, w = behavior(z0, P, j)
    if tag == 'PURE':
        return sg
    if tag == 'FIT':
        return 2 if z == w else ((1 ^ sg) if z < w else sg)
    if tag == 'ECHO':
        return 2 if (z <= w and (w - z) % 2 == 0) else (0 if z < w else sg)
    return None

def main():
    bmax, mmax, jmax, zmax = 8, 40, 24, 40
    bad = 0; cells = 0
    uni = {}   # (z0,P,j) -> (tag,w) seen
    uni_bad = []
    dmap = {}  # (d,j) -> (tag,w) for d>=4
    d_bad = []
    for b in range(1, bmax + 1):
        for m in range(max(b, 2), mmax + 1):
            for j in range(0, jmax + 1):
                sg = (m + b + j) % 2
                z0, P = law_params(b, m)
                tag, w = behavior(z0, P, j)
                key = (z0, P, j)
                if key in uni and uni[key] != (tag, w):
                    uni_bad.append((key, uni[key], (tag, w), (b, m)))
                uni[key] = (tag, w)
                d = m - b
                if d >= 4:
                    if (d, j) in dmap and dmap[(d, j)] != (tag, w):
                        d_bad.append(((d, j), dmap[(d, j)], (tag, w), (b, m)))
                    dmap[(d, j)] = (tag, w)
                for z in range(0, zmax + 1):
                    R = m + b + 2*j + z - 5
                    if R < 0:
                        continue
                    v = H(R, tuple(sorted((m, b) + (1,)*j, reverse=True)), z)
                    want = predict(b, m, j, z, sg)
                    cells += 1
                    if want is None or v != want:
                        bad += 1
                        if bad <= 20:
                            print(f"  MISMATCH b={b} m={m} j={j} z={z}: got {v} want {want} (z0,P)=({z0},{P}) tag={tag}")
    print(f"family law: cells={cells} mismatches={bad}")
    print(f"(z0,P,j)-universality: violations={len(uni_bad)}")
    for u in uni_bad[:10]: print("   ", u)
    print(f"d>=4 uniformity: violations={len(d_bad)}")
    for u in d_bad[:10]: print("   ", u)

    # slices
    sbad = 0; scells = 0
    for k in range(0, 41):
        sg = k % 2
        for z in range(0, 61):
            R = 2*k + z - 7
            if R < 0: continue
            v = H(R, (1,)*k, z)
            if k >= 4: want = 2 if z == 4 else ((1 ^ sg) if z < 4 else sg)
            elif k == 3: want = 2 if z in (2, 4) else (0 if z < 5 else 1)
            elif k == 2: want = 2 if z == 4 else 0
            elif k == 1: want = 0 if z == 5 else (2 if z == 6 else 1)
            else: want = 0
            scells += 1
            if v != want:
                sbad += 1
                if sbad <= 10: print(f"  A7 MISMATCH k={k} z={z}: got {v} want {want}")
    for m in range(0, 41):
        sg = m % 2
        for z in range(0, 61):
            R = m + z - 6
            if R < 0: continue
            v = H(R, (m,), z)
            if m >= 7: want = sg
            elif m >= 1:
                spikes = set(range(7 - m, 7, 2))
                hi = max(spikes)
                want = 2 if z in spikes else (0 if z < hi else sg)
            else: want = 0 if z == 6 else (2 if z == 7 else 1)
            scells += 1
            if v != want:
                sbad += 1
                if sbad <= 20: print(f"  S6 MISMATCH m={m} z={z}: got {v} want {want}")
    print(f"slices A7+S6: cells={scells} mismatches={sbad}")
    ok = (bad == 0 and sbad == 0 and not uni_bad and not d_bad)
    print("RESULT:", "ALL PASS" if ok else "FAIL")

if __name__ == "__main__":
    main()

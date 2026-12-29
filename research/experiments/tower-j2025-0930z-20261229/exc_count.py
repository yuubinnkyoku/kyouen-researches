#!/usr/bin/env python3
"""exc_count.py - closed-form exception count for the reference-row tower
(n,1^{j+1}) from the K3749 unified law regions (engine-free).

count(j) = FAM(j) + CROWvis(j) + SATB(j) + STEP0(j)

  FAM(j):  #{(n,w): n>=1, n<=j+1, w ≡ n+2[j odd] (mod 4),
            max(2n+[j even],1) <= w <= min(2j+3, s(n,j)),
            s(n,j) = 2j+4+[n odd]-2[n=0,3 mod 4]}
           (k = (s-w)/2 >= 0 is equivalent to w <= s; integrality is
            automatic: s ≡ [n odd] ≡ w (mod 2) on the FAM residue)
  CROWvis(j): rows w ≡ n+2[j even] (mod 4), w >= 2n+[j odd], where the
            generic value differs from C(c), c = [n = j mod 2]:
            (a) SAT-band rows (w in {2,3,4} u ({6..2j+3} minus 1 mod 4)):
                visible iff w < B(n) = n+j+1+[n = j mod 2]
            (b) special rows (w = 1 mod 4, w <= 2j+3): only j even
                (n = 3 mod 4 forced by the residue), visible iff
                k = n+j+1-4i = n+j+2-w >= 0 (i = (w-1)/4), i.e. w <= n+j+2
            (plateau/stair rows never collide with the family residues:
            both family residues have w = n mod 2, plateau/stair rows sit
            at w != n mod 2)
  SATB(j): #{n = 3 mod 4, n >= 3, 2n-1 < B(n)} = #{n = 3 mod 4, n <= j+1+[j odd]}
  STEP0(j): j odd only: #{n ≡ -j-1 (mod 4), 1 <= n <= j+1}
            (n even automatic; w = n+j+2 is 1 mod 4 with special k = 0)

Cross-checked against the published engine-verified exception counts
(j=10..15: 52, 55, 66, 76, 93, 95) and the K3749-regenerated tables
(j=2,4..9). j=1,3,5 differ for documented reasons (law-only rows /
I-map redundant rows, K3749).
"""
import math


def fam_count(j):
    total = 0
    for n in range(1, j + 2):
        ind = 1 if n % 4 in (0, 3) else 0
        s = 2 * j + 4 + n % 2 - 2 * ind
        lo = 2 * n + (1 - j % 2)  # 2n+[j even]
        hi = min(2 * j + 3, s)
        if hi < lo:
            continue
        # w ≡ n+2[j odd] (mod 4), lo <= w <= hi
        r = (n + 2 * (j % 2)) % 4
        w0 = lo + ((r - lo) % 4)
        if w0 > hi:
            continue
        total += (hi - w0) // 4 + 1
    return total


def crow_count(j):
    total = 0
    je = 1 - j % 2  # [j even]
    jo = j % 2       # [j odd]
    for n in range(1, j + 8):  # n unbounded in principle; w<=2j+3 & w>=2n+jo bounds it
        c = 1 if n % 2 == j % 2 else 0
        B = n + j + 1 + c
        r = (n + 2 * je) % 4  # CROW residue
        lo = 2 * n + jo
        if lo > 2 * j + 3:
            break
        # (a) band rows: w in {2,3,4} u {6..2j+3} \ {1 mod 4}, w < B
        hi_band = min(2 * j + 3, B - 1)
        if hi_band >= lo:
            # count w ≡ r (4), lo<=w<=hi_band, w not ≡1(4) (auto since r≠1?
            # no: r can be 1) - exclude w≡1(4)
            w0 = lo + ((r - lo) % 4)
            cnt = 0
            w = w0
            while w <= hi_band:
                if w % 4 != 1 and (w >= 6 or w in (2, 3, 4)) and w >= 2:
                    cnt += 1
                w += 4
            total += cnt
        # (b) special rows: w ≡ 1 (4), w <= 2j+3, only j even (n≡3(4))
        if je and n % 4 == 3:
            hi_sp = min(2 * j + 3, n + j + 2)  # k = n+j+2-w >= 0 <=> w <= n+j+2
            if hi_sp >= lo:
                w0 = lo + ((1 - lo) % 4)
                w = w0
                while w <= hi_sp:
                    total += 1
                    w += 4
    return total


def satb_count(j):
    # n ≡ 3 (4), n >= 3, 2n-1 < B(n) = n+j+1+[n≡j(2)]
    # n odd: [n≡j(2)] = [j odd]  -> condition n <= j+1+[j odd]
    total = 0
    n = 3
    while n <= j + 1 + j % 2:
        total += 1
        n += 4
    return total


def step0_count(j):
    if j % 2 == 0:
        return 0
    r = (-j - 1) % 4
    total = 0
    for n in range(1, j + 2):
        if n % 4 == r:
            total += 1
    return total


def count(j):
    return fam_count(j) + crow_count(j) + satb_count(j) + step0_count(j)


PUBLISHED = {  # engine-verified exception-table sizes (F..W = j=1..15)
    1: 3, 2: 6, 3: 13, 4: 10, 5: 16, 6: 23, 7: 26, 8: 32, 9: 41,
    10: 52, 11: 55, 12: 66, 13: 76, 14: 93, 15: 95,
}
# K3749 exact-regeneration set (published table == law regeneration):
REGEN_OK = {2, 4, 6, 7, 8, 9, 10, 11, 12, 13}
# plus j=14 (K3750/K3751) and j=15 (K3752/K3753) engine-verified here.

if __name__ == "__main__":
    print("j : FAM CROW SATB STEP0 | law-count | published | match")
    for j in range(1, 21):
        f, c, s, t0 = fam_count(j), crow_count(j), satb_count(j), step0_count(j)
        tot = f + c + s + t0
        pub = PUBLISHED.get(j)
        m = "" if pub is None else ("OK" if tot == pub else "DIFF")
        print(f"{j:2d} : {f:3d} {c:4d} {s:4d} {t0:5d} | {tot:9d} | "
              f"{str(pub):>9s} | {m}")

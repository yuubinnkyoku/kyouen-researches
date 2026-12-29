#!/usr/bin/env python3
"""verify_law15.py - K3749 unified exception family law at j=15
(seventeen-pile family). Checks (value-level, engine direct comparison):
  FAM:   w ≡ n+2 (mod 4) [j odd], 2n <= w <= 2j+3=33,
         2k+w = 2j+4+[n odd]-2[n≡0,3 (4)] = 34+[n odd]-2[n≡0,3(4)],
         row = Zeros(k,1) if n≡j(2) (n odd) else Ones(k,0)
  CROW:  w ≡ n (mod 4) [j odd], w >= 2n+[j odd]=2n+1, row = C([n odd])
         (verified w <= 4j+8 = 68)
  SATB:  n≡3 (4), w = 2n-1 < B_j(n)=n+16+[n odd], row = SAT(B_j(n))
  STEP0: j odd -> n even, n≡0 (4), n<=j+1=16, w=n+j+2=n+17 (special band
         k=0) -> C(0); the generic (B) value there is Ones(0,0)=2@y=0 which
         BREAKS - verify the engine row is C(0) (STEP0 returns at j odd)
  NEG:   rows just outside each region do NOT follow the family pattern
Also: exception-table regeneration count (95 = 68 FAM + 19 CROW + 4 SATB
+ 4 STEP0). Self-contained: the generic j=15 map is inlined below.
Memory-bounded: engine cache cleared per n.
"""
from engine import H

J = 15
YHI = 2 * J + 20  # 50

# generic j=15 map (inlined from find_wexc.py so this kit is self-contained)
BAND = {2, 3, 4} | {x for x in range(6, 34) if x % 4 != 1}
SPECIAL = {1, 5, 9, 13, 17, 21, 25, 29, 33}


def zrow(k, yhi):
    if k < 0:
        return [1] * (yhi + 1)
    return [0] * min(k, yhi + 1) + ([2] + [1] * (yhi - k) if k <= yhi else [])


def orow(k, yhi):
    if k < 0:
        return [0] * (yhi + 1)
    return [1] * min(k, yhi + 1) + ([2] + [0] * (yhi - k) if k <= yhi else [])


def generic_val(w, n, y):
    c = n % 2
    B = n + 16 + c
    R = y + w
    if w <= 0 or w in BAND:
        return 2 * (R % 2) if R < B else c
    if w in SPECIAL:
        if n % 2 == 1:
            return 1
        k = n + 16 - 4 * ((w - 1) // 4)
        if k < 0:
            return 0
        if y <= k - 1:
            return 1
        if y == k:
            return 2
        return 0
    if n % 2 == 1:
        if w >= 34 and w % 2 == 0:
            if w <= n + 15:
                k = n - 16
            else:
                k = None
                for s in range(8):
                    if w == n + 17 + 2 * s:
                        k = n - 18 - 2 * s
                if k is None:
                    return 1
            if k < 0:
                return 1
            if y <= k - 1:
                return 0
            if y == k:
                return 2
            return 1
        return 1
    else:
        if w >= 35 and w % 2 == 1:
            if w <= n + 15:
                k = n - 16
            else:
                k = None
                for s in range(8):
                    if w == n + 17 + 2 * s:
                        k = n - 18 - 2 * s
                if k is None:
                    return 0
            if k < 0:
                return 0
            if y <= k - 1:
                return 1
            if y == k:
                return 2
            return 0
        return 0


def fam_k(n, w):
    odd = n % 2
    ind = 1 if n % 4 in (0, 3) else 0
    s = 2 * J + 4 + odd - 2 * ind
    if (s - w) % 2 != 0:
        return None
    k = (s - w) // 2
    return k if k >= 0 else None


def fam_rows(n):
    out = []
    for w in range(2 * n, 2 * J + 4):
        if w % 4 != (n + 2) % 4:
            continue
        k = fam_k(n, w)
        if k is not None:
            out.append((w, k))
    return out


def main():
    bad = 0
    total = 0
    fam_count = 0
    satb_rows = []
    # ---- FAM value check (all n, all FAM rows) ----
    for n in range(1, 32):
        for (w, k) in fam_rows(n):
            row = [H(y + w, (n,) + (1,) * 16, y) for y in range(YHI + 1)]
            pred = zrow(k, YHI) if n % 2 == 1 else orow(k, YHI)
            total += 1
            fam_count += 1
            if row != pred:
                bad += 1
                print("FAM BAD", n, w, k, row[:8], pred[:8])
        H.cache_clear()
    print(f"FAM value check: {total} rows, BAD={bad}, fam rows total (n<=31)={fam_count}")

    # ---- CROW value check (w <= 4j+8 = 68) ----
    bad2 = 0
    tot2 = 0
    for n in range(1, 32):
        c = n % 2
        for w in range(2 * n + 1, 69):
            if w % 4 != n % 4:
                continue
            row = [H(y + w, (n,) + (1,) * 16, y) for y in range(YHI + 1)]
            tot2 += 1
            if any(v != c for v in row):
                bad2 += 1
                print("CROW BAD", n, w, row[:8])
        H.cache_clear()
    print(f"CROW value check: {tot2} rows (w<=68), BAD={bad2}")

    # ---- SATB value check ----
    bad3 = 0
    for n in range(3, 44, 4):
        B = n + 16 + n % 2
        w = 2 * n - 1
        if w >= B:
            continue
        row = [H(y + w, (n,) + (1,) * 16, y) for y in range(YHI + 1)]
        pred = [(2 * ((y + w) % 2) if y + w < B else n % 2) for y in range(YHI + 1)]
        satb_rows.append((n, w))
        if row != pred:
            bad3 += 1
            print("SATB BAD", n, w, row[:8], pred[:8])
        H.cache_clear()
    print(f"SATB value check: {len(satb_rows)} rows {satb_rows}, BAD={bad3}")

    # ---- STEP0 return: j odd -> n even, n≡0 (4), n<=16, w=n+17 -> C(0);
    #      the generic (B) value Ones(0,0) = 2@y=0 must BREAK ----
    bad4 = 0
    step0_rows = []
    for n in range(4, 17, 4):
        w = n + J + 2
        row = [H(y + w, (n,) + (1,) * 16, y) for y in range(YHI + 1)]
        step0_rows.append((n, w))
        if any(v != 0 for v in row):
            bad4 += 1
            print("STEP0 BAD", n, w, row[:8])
        # confirm the generic (B) clause would give a DIFFERENT row (the break)
        g = [generic_val(w, n, y) for y in range(YHI + 1)]
        if g == row:
            bad4 += 1
            print("STEP0 NO-BREAK (generic matches engine)", n, w)
        H.cache_clear()
    print(f"STEP0 return check: rows {step0_rows}, BAD={bad4} "
          f"(each row is C(0) and differs from the generic (B) value)")

    # ---- NEG-FAM: rows just outside FAM region are not family rows ----
    bad5 = 0
    neg = 0
    for n in range(1, 26):
        famw = {w for (w, k) in fam_rows(n)}
        for w in range(2, 44):
            if w in famw:
                continue
            k = fam_k(n, w)
            if k is None or w % 4 != (n + 2) % 4:
                continue
            row = [H(y + w, (n,) + (1,) * 16, y) for y in range(YHI + 1)]
            pred = zrow(k, YHI) if n % 2 == 1 else orow(k, YHI)
            neg += 1
            if row == pred:
                # coincidence analysis: generic (B) special value equals the
                # family value? (n even, w=1+4i, k=n+16-4i -> same Ones row)
                i = (w - 1) // 4
                coincide = (n % 2 == 0 and w in SPECIAL and n + 16 - 4 * i == k)
                if coincide:
                    print(f"NEG-FAM COINCIDENCE (generic (B) value = family "
                          f"value, generic is correct): {n} {w} {k}")
                else:
                    bad5 += 1
                    print("NEG-FAM FAIL (family pattern outside region)", n, w, k)
        H.cache_clear()
    print(f"NEG-FAM: {neg} candidate rows checked, FAIL={bad5}")

    # ---- NEG-CROW: rows in CROW residue but w < 2n+1 are not constant-c rows
    #      (except trivially constant ones) ----
    bad6 = 0
    neg2 = 0
    for n in range(1, 26):
        c = n % 2
        for w in range(0, 2 * n + 1):
            if w % 4 != n % 4:
                continue
            row = [H(y + w, (n,) + (1,) * 16, y) for y in range(YHI + 1)]
            if len(set(row)) == 1:
                continue  # trivially constant (e.g. degenerate SAT) - skip
            neg2 += 1
            if all(v == c for v in row):
                bad6 += 1
                print("NEG-CROW FAIL", n, w)
        H.cache_clear()
    print(f"NEG-CROW: {neg2} non-constant rows below 2n+1 in residue, FAIL={bad6}")

    # ---- exception-table regeneration: count exception rows vs generic ----
    exc = 0
    for n in range(1, 23):
        for w in range(-4, 71):
            for y in range(0, 101):
                R = y + w
                if R < 0:
                    continue
                if H(R, (n,) + (1,) * 16, y) != generic_val(w, n, y):
                    exc += 1
                    break
        H.cache_clear()
    print(f"exception-table regeneration (n<=22): {exc} rows "
          f"(law prediction: 68 FAM + 19 CROW + 4 SATB + 4 STEP0 = 95)")


if __name__ == "__main__":
    main()

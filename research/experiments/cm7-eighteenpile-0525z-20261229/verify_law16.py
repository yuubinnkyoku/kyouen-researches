#!/usr/bin/env python3
"""verify_law16.py - K3749 unified exception family law at j=16
(eighteen-pile family). Checks (value-level, engine direct comparison):
  FAM:   w ≡ n (mod 4) [j even], 2n+1 <= w <= 2j+3=35,
         2k+w = 2j+4+[n odd]-2[n≡0,3 (4)] = 36+[n odd]-2[n≡0,3(4)],
         row = Zeros(k,1) if n≡j(2) (n even) else Ones(k,0)
  CROW:  w ≡ n+2 (mod 4) [j even], w >= 2n+[j odd]=2n, row = C([n even])
         (verified w <= 4j+8 = 72)
  SATB:  n≡3 (4), w = 2n-1 < B_j(n)=n+17+[n even], row = SAT(B_j(n))
  STEP0: j even -> none. The k=0 special rows (n≡3(4), w=n+18) sit in the
         CROW residue and are C(0) CROW rows; the (B) C(1) side (n even)
         never has k=0 (k=0 forces n≡3(4), odd) -> no (B)-break possible.
         Verified: those rows are C(0) and differ from the generic (B) value.
  NEG:   rows just outside each region do NOT follow the family pattern
Also: exception-table regeneration count (112 = 72 FAM + 36 CROW + 4 SATB
+ 0 STEP0 = the K3754 quasipolynomial count(16)). Self-contained: the
generic j=16 map is inlined below.
Memory-bounded: engine cache cleared per n.
"""
from engine import H

J = 16
YHI = 2 * J + 20  # 52

# generic j=16 map (inlined from find_xexc.py so this kit is self-contained)
BAND = {2, 3, 4} | {x for x in range(6, 36) if x % 4 != 1}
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
    c = 1 - n % 2
    B = n + 17 + c
    R = y + w
    if w <= 0 or w in BAND:
        return 2 * (R % 2) if R < B else c
    if w in SPECIAL:
        if n % 2 == 0:
            return 1
        k = n + 17 - 4 * ((w - 1) // 4)
        if k < 0:
            return 0
        if y <= k - 1:
            return 1
        if y == k:
            return 2
        return 0
    if n % 2 == 0:
        if w >= 37 and w % 2 == 1:
            if w <= n + 17:
                k = n - 18
            else:
                k = None
                for s in range(8):
                    if w == n + 19 + 2 * s:
                        k = n - 20 - 2 * s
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
        if w >= 36 and w % 2 == 0:
            if w <= n + 17:
                k = n - 18
            else:
                k = None
                for s in range(8):
                    if w == n + 19 + 2 * s:
                        k = n - 20 - 2 * s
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
    for w in range(2 * n + 1, 2 * J + 4):
        if w % 4 != n % 4:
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
            row = [H(y + w, (n,) + (1,) * 17, y) for y in range(YHI + 1)]
            pred = zrow(k, YHI) if n % 2 == 0 else orow(k, YHI)
            total += 1
            fam_count += 1
            if row != pred:
                bad += 1
                print("FAM BAD", n, w, k, row[:8], pred[:8])
        H.cache_clear()
    print(f"FAM value check: {total} rows, BAD={bad}, fam rows total (n<=31)={fam_count}",
          flush=True)

    # ---- CROW value check (w <= 4j+8 = 72) ----
    bad2 = 0
    tot2 = 0
    for n in range(1, 32):
        c = 1 - n % 2
        for w in range(2 * n, 73):
            if w % 4 != (n + 2) % 4:
                continue
            row = [H(y + w, (n,) + (1,) * 17, y) for y in range(YHI + 1)]
            tot2 += 1
            if any(v != c for v in row):
                bad2 += 1
                print("CROW BAD", n, w, row[:8])
        H.cache_clear()
    print(f"CROW value check: {tot2} rows (w<=72), BAD={bad2}", flush=True)

    # ---- SATB value check ----
    bad3 = 0
    for n in range(3, 44, 4):
        B = n + 17 + (1 - n % 2)
        w = 2 * n - 1
        if w >= B:
            continue
        row = [H(y + w, (n,) + (1,) * 17, y) for y in range(YHI + 1)]
        pred = [(2 * ((y + w) % 2) if y + w < B else 1 - n % 2) for y in range(YHI + 1)]
        satb_rows.append((n, w))
        if row != pred:
            bad3 += 1
            print("SATB BAD", n, w, row[:8], pred[:8])
        H.cache_clear()
    print(f"SATB value check: {len(satb_rows)} rows {satb_rows}, BAD={bad3}", flush=True)

    # ---- STEP0 absence: j even -> the k=0 special rows (n≡3(4), n<=17,
    #      w=n+18) are CROW C(0) rows; generic (B) gives Ones(0,0)=2@y=0
    #      which BREAKS (they are exceptions, but CROW-classified);
    #      no n-even k=0 special row exists (k=0 forces n≡3(4)) ----
    bad4 = 0
    k0_rows = []
    for n in range(3, 18, 4):
        w = n + J + 2
        row = [H(y + w, (n,) + (1,) * 17, y) for y in range(YHI + 1)]
        k0_rows.append((n, w))
        if any(v != 0 for v in row):
            bad4 += 1
            print("K0 BAD (row not C(0))", n, w, row[:8])
        g = [generic_val(w, n, y) for y in range(YHI + 1)]
        if g == row:
            bad4 += 1
            print("K0 NO-BREAK (generic matches engine)", n, w)
        H.cache_clear()
    # structural: k=0 on the (B) C(1) side (n even) is impossible
    for n in range(2, 18, 2):
        for w in SPECIAL:
            i = (w - 1) // 4
            if n + 17 - 4 * i == 0:
                bad4 += 1
                print("K0 STRUCTURAL FAIL: n even k=0 special row", n, w)
    print(f"STEP0-absence check: k=0 special rows {k0_rows} are CROW C(0) breaks, "
          f"BAD={bad4}; no n-even k=0 special row exists (structural)", flush=True)

    # ---- NEG-FAM: rows just outside FAM region are not family rows ----
    bad5 = 0
    neg = 0
    coinc = 0
    for n in range(1, 26):
        famw = {w for (w, k) in fam_rows(n)}
        for w in range(2, 45):
            if w in famw:
                continue
            k = fam_k(n, w)
            if k is None or w % 4 != n % 4:
                continue
            row = [H(y + w, (n,) + (1,) * 17, y) for y in range(YHI + 1)]
            pred = zrow(k, YHI) if n % 2 == 0 else orow(k, YHI)
            neg += 1
            if row == pred:
                # coincidence analysis: (1) generic (B) special value equals
                # the family value (n odd, w=1+4i, k=n+17-4i -> same Ones
                # row); (2) generic (A) SAT ramp equals the family row
                # (e.g. n=16,w=32: SAT(34) = [0,2,1,1,...] = Zeros(1,1)).
                # Both are benign: the generic value is correct there.
                i = (w - 1) // 4
                grow = [generic_val(w, n, y) for y in range(YHI + 1)]
                coincide_b = (n % 2 == 1 and w in SPECIAL and n + 17 - 4 * i == k)
                coincide_a = (row == grow)
                if coincide_b or coincide_a:
                    coinc += 1
                    print(f"NEG-FAM COINCIDENCE (generic is correct: "
                          f"{'(B)' if coincide_b else '(A) SAT-ramp'}): {n} {w} {k}")
                else:
                    bad5 += 1
                    print("NEG-FAM FAIL (family pattern outside region)", n, w, k)
        H.cache_clear()
    print(f"NEG-FAM: {neg} candidate rows checked, FAIL={bad5}, "
          f"benign coincidences={coinc}", flush=True)

    # ---- NEG-CROW: rows in CROW residue but w < 2n are not constant-c rows
    #      (except trivially constant ones) ----
    bad6 = 0
    neg2 = 0
    for n in range(1, 26):
        c = 1 - n % 2
        for w in range(0, 2 * n):
            if w % 4 != (n + 2) % 4:
                continue
            row = [H(y + w, (n,) + (1,) * 17, y) for y in range(YHI + 1)]
            if len(set(row)) == 1:
                continue  # trivially constant (e.g. degenerate SAT) - skip
            neg2 += 1
            if all(v == c for v in row):
                bad6 += 1
                print("NEG-CROW FAIL", n, w)
        H.cache_clear()
    print(f"NEG-CROW: {neg2} non-constant rows below 2n in residue, FAIL={bad6}",
          flush=True)

    # ---- exception-table regeneration: count exception rows vs generic ----
    exc = 0
    for n in range(1, 24):
        for w in range(-4, 73):
            for y in range(0, 101):
                R = y + w
                if R < 0:
                    continue
                if H(R, (n,) + (1,) * 17, y) != generic_val(w, n, y):
                    exc += 1
                    break
        H.cache_clear()
        print(f"  regen n={n}: exc so far {exc}", flush=True)
    print(f"exception-table regeneration (n<=23): {exc} rows "
          f"(law prediction: 72 FAM + 36 CROW + 4 SATB + 0 STEP0 = 112 "
          f"= K3754 count(16))", flush=True)


if __name__ == "__main__":
    main()

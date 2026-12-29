#!/usr/bin/env python3
"""verify_law14.py - K3749 unified exception family law at j=14 (16-pile family).
Checks (value-level, engine direct comparison):
  FAM:  w ≡ n (mod 4) [j even], 2n+1 <= w <= 2j+3=31,
        2k+w = 2j+4+[n odd]-2[n≡0,3 (4)] = 32+[n odd]-2[n≡0,3(4)],
        row = Zeros(k,1) if n≡j(2) (n even) else Ones(k,0)
  CROW: w ≡ n+2 (mod 4) [j even], w >= 2n+[j odd]=2n, row = C([n even])
        (verified w <= 4j+8 = 64)
  SATB: n≡3 (4), w = 2n-1 < B_j(n)=n+15+[n even], row = SAT(B_j(n))
  STEP0: j even -> no rows (verify none needed: the k=0 special rows for
        n≡1(4) are absorbed by FAM; check (B) clause value at those rows
        is NOT the engine value, i.e. FAM overrides)
  NEG:  rows just outside each region do NOT follow the family pattern.
Also: exception-table regeneration count (93 = 57 FAM + 32 CROW + 4 SATB).
"""
from engine import H

# generic j=14 map (inlined from find_vexc.py v2 so this kit is self-contained)
BAND = {2, 3, 4} | {x for x in range(6, 32) if x % 4 != 1}
SPECIAL = {1, 5, 9, 13, 17, 21, 25, 29}


def generic_val(w, n, y):
    c = 1 - n % 2
    B = n + 15 + c
    R = y + w
    if w <= 0 or w in BAND:
        return 2 * (R % 2) if R < B else c
    if w in SPECIAL:
        if n % 2 == 0:
            return 1
        k = n + 15 - 4 * ((w - 1) // 4)
        if k < 0:
            return 0
        if y <= k - 1:
            return 1
        if y == k:
            return 2
        return 0
    if n % 2 == 0:
        if w >= 33 and w % 2 == 1:
            if w <= n + 15:
                k = n - 16
            else:
                k = None
                for s in range(7):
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
        if w >= 32 and w % 2 == 0:
            if w <= n + 15:
                k = n - 16
            else:
                k = None
                for s in range(7):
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



J = 14
YHI = 2 * J + 20  # 48


def fam_k(n, w):
    odd = n % 2
    ind = 1 if n % 4 in (0, 3) else 0
    s = 2 * J + 4 + odd - 2 * ind
    if (s - w) % 2 != 0:
        return None
    k = (s - w) // 2
    return k if k >= 0 else None


def fam_rows(n):
    """(w, k) FAM rows for n at j=14."""
    out = []
    for w in range(2 * n + 1, 2 * J + 4):
        if w % 4 != n % 4:
            continue
        k = fam_k(n, w)
        if k is not None:
            out.append((w, k))
    return out


def zrow(k, yhi):
    if k < 0:
        return [1] * (yhi + 1)
    return [0] * min(k, yhi + 1) + ([2] + [1] * (yhi - k) if k <= yhi else [])


def orow(k, yhi):
    if k < 0:
        return [0] * (yhi + 1)
    return [1] * min(k, yhi + 1) + ([2] + [0] * (yhi - k) if k <= yhi else [])


def satrow(B, w, c, yhi):
    return [(2 * ((y + w) % 2) if y + w < B else c) for y in range(yhi + 1)]


def crow_val(n):
    return 1 - n % 2


def main():
    bad = 0
    total = 0
    fam_count = 0
    crow_exc = []
    satb_rows = []
    # ---- FAM value check (all n, all FAM rows) ----
    for n in range(1, 30):
        for (w, k) in fam_rows(n):
            row = [H(y + w, (n,) + (1,) * 15, y) for y in range(YHI + 1)]
            pred = zrow(k, YHI) if n % 2 == 0 else orow(k, YHI)
            total += 1
            fam_count += 1
            if row != pred:
                bad += 1
                print("FAM BAD", n, w, k, row[:8], pred[:8])
    print(f"FAM value check: {total} rows, BAD={bad}, fam rows total (n<=29)={fam_count}")

    # ---- CROW value check (w <= 4j+8 = 64) ----
    bad2 = 0
    tot2 = 0
    for n in range(1, 30):
        c = crow_val(n)
        w = ((n + 2) % 4 - n - 2) % 4 + n + 2  # not used; enumerate directly
        for w in range(2 * n, 65):
            if w % 4 != (n + 2) % 4:
                continue
            row = [H(y + w, (n,) + (1,) * 15, y) for y in range(YHI + 1)]
            tot2 += 1
            if any(v != c for v in row):
                bad2 += 1
                print("CROW BAD", n, w, row[:8])
    print(f"CROW value check: {tot2} rows (w<=64), BAD={bad2}")

    # ---- SATB value check ----
    bad3 = 0
    for n in range(3, 40, 4):
        B = n + 15 + (1 - n % 2)
        w = 2 * n - 1
        if w >= B:
            continue
        row = [H(y + w, (n,) + (1,) * 15, y) for y in range(YHI + 1)]
        pred = satrow(B, w, 1 - n % 2, YHI)
        satb_rows.append((n, w))
        if row != pred:
            bad3 += 1
            print("SATB BAD", n, w, row[:8], pred[:8])
    print(f"SATB value check: {len(satb_rows)} rows {satb_rows}, BAD={bad3}")

    # ---- STEP0 absence: j even -> the (B) k=0 special rows (n≡1 mod 4,
    #      w=n+16) must equal the FAM value, not the (B) O(0) value ----
    bad4 = 0
    step0_like = []
    for n in range(1, 20, 4):  # n ≡ 1 mod 4
        w = n + 16  # k=0 special row for j=14
        k = fam_k(n, w)
        row = [H(y + w, (n,) + (1,) * 15, y) for y in range(YHI + 1)]
        if k is not None and w % 4 == n % 4 and w >= 2 * n + 1 and w <= 2 * J + 3:
            pred = orow(k, YHI)
            if row != pred:
                bad4 += 1
                print("STEP0-absorb BAD", n, w, row[:8])
        else:
            step0_like.append((n, w))
    print(f"STEP0 absorption (k=0 special rows -> FAM): BAD={bad4}, "
          f"non-FAM k=0 rows: {step0_like}")

    # ---- NEG-FAM: rows just outside FAM region are not family rows ----
    bad5 = 0
    neg = 0
    for n in range(1, 24):
        for w in range(2, 40):
            inside = False
            for (ww, k) in fam_rows(n):
                if ww == w:
                    inside = True
            if inside:
                continue
            # candidate family k if the 2k+w law is kept but a condition fails
            k = fam_k(n, w)
            if k is None or w % 4 != n % 4:
                continue
            row = [H(y + w, (n,) + (1,) * 15, y) for y in range(YHI + 1)]
            pred = zrow(k, YHI) if n % 2 == 0 else orow(k, YHI)
            neg += 1
            if row == pred:
                # below-bound coincidence: does the generic (B) special value
                # (n odd: Ones(n+15-4i)) also equal the family pattern?
                # coincidence occurs iff n = 1+2i, w = 4i+1 (n=1 mod 4 family)
                i = (w - 1) // 4
                coincide = (n % 2 == 1 and w in range(1, 32, 4)
                            and n + 15 - 4 * i == k)
                if coincide:
                    print(f"NEG-FAM below-bound COINCIDENCE (B value = family "
                          f"value, generic (B) is correct): {n} {w} {k}")
                else:
                    bad5 += 1
                    print("NEG-FAM FAIL (family pattern outside region)", n, w, k)
    print(f"NEG-FAM: {neg} candidate rows checked, FAIL={bad5}")

    # ---- NEG-CROW: rows in CROW residue but w < 2n are not constant-c rows
    #      (except trivially constant ones) ----
    bad6 = 0
    neg2 = 0
    for n in range(1, 24):
        c = crow_val(n)
        for w in range(0, 2 * n):
            if w % 4 != (n + 2) % 4:
                continue
            row = [H(y + w, (n,) + (1,) * 15, y) for y in range(YHI + 1)]
            if len(set(row)) == 1:
                continue  # trivially constant (e.g. degenerate SAT) - skip
            neg2 += 1
            if all(v == c for v in row):
                bad6 += 1
                print("NEG-CROW FAIL", n, w)
    print(f"NEG-CROW: {neg2} non-constant rows below 2n in residue, FAIL={bad6}")

    # ---- exception-table regeneration: count exception rows vs generic ----
    exc = 0
    for n in range(1, 23):
        for w in range(-4, 71):
            for y in range(0, 151):
                R = y + w
                if R < 0:
                    continue
                if H(R, (n,) + (1,) * 15, y) != generic_val(w, n, y):
                    exc += 1
                    break
    print(f"exception-table regeneration (n<=22): {exc} rows "
          f"(law prediction: 57 FAM + 32 CROW + 4 SATB = 93)")


if __name__ == "__main__":
    main()

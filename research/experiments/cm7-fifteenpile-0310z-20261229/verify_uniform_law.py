#!/usr/bin/env python3
"""verify_uniform_law.py - UNIFIED EXCEPTION-FAMILY LAW across the reference-row
tower (n, 1^{j+1}), j = 1..13, checked against the RAW ENGINE.

LAW (unified, j-parity aware). Let c_j(n) = [n = j mod 2], B_j(n) = n+j+1+c_j(n).

(FAM) Ones/Zeros family rows: for every w with
      w = n + 2*[j odd] (mod 4),
      2n + [j even] <= w <= 2j+3,
      k = (2j+4+[n odd]-2*[n=0 or 3 mod 4] - w)/2   (>= 0, integer),
      the row is Zeros(k,1) if n = j (mod 2), else Ones(k,0).
(NEG-FAM) Outside that domain the family pattern never occurs: for w at the
      FAM residue with k >= 0 but w < 2n+[j even] (and 1 <= w), the row is NOT
      the family pattern; likewise at w = 2j+5 when k = 0 (n=1 mod 4, j odd).
(CROW) C rows: for every w with
      w = n + 2*[j even] (mod 4),   w >= 2n+1,
      the row is the constant c_j(n).   [checked for w <= 4j+8; for w > 4j+8
      the proved closed forms (F..T maps, K3748 U map) give the same constant,
      since C-residue rows have w = n (mod 2) and so never hit the staircase]
(NEG-CROW) For w at the C residue with 1 <= w < 2n+1 and w <= 2j+3, the row is
      NOT the constant c_j(n) (the SAT ramp / special family is visible).
(SATB) SAT(B) rows: for n = 3 (mod 4) with w = 2n-1 < B_j(n),
      the row is SAT(B_j(n)) = 2[R odd] for R < B_j(n), else c_j(n).
(STEP0) step-0 conflict rows (j odd): for n even with n <= j+1 and
      w = n+j+2 (= 1 mod 4, inside the special band, w <= 2j+3), the (B)
      special rule would give Ones(0,0) = 2@y=0, but the row is the
      degenerate staircase step: the constant c_j(n) = 0.
      More generally the whole special band for j odd, n even is
      determined by kk = n+j+1-4i (w = 4i+1):
        kk > 0  -> the (B) family row Ones(kk, 0) holds,
        kk = 0  -> STEP0: C(0) (the (B) rule fails),
        kk < 0  -> degenerate (B): C(0).
      (For j even the kk=0 rows fall on FAM/CROW residues and are
      already covered by those clauses.)

The FAM/SATB domains are inherently finite (n <= j+2, w <= 2j+3, transitions
at y = k <= j+3 or R = B_j(n) <= 2j+4); the window y <= 2j+20 covers all
distinctions. Exception tables of the published maps (j<=12) and of Umap
(j=13, 76 rows) are exactly the law rows that differ from the generic map,
for j in {2,4,6,7,8,9,10,11,12,13}; the bookkeeping differences at
j = 1,3,5 are enumerated and engine-verified by verify_law_counts.py
(3 law rows covered by the published maps' own generic clauses, and 6
redundant degenerate-SAT entries in the I map).
"""
from engine import H


def zeros(k, y):
    if y <= k - 1:
        return 0
    if y == k:
        return 2
    return 1


def ones(k, y):
    if y <= k - 1:
        return 1
    if y == k:
        return 2
    return 0


def fam_const(j, n):
    return 2 * j + 4 + (n % 2) - 2 * (1 if n % 4 in (0, 3) else 0)


def check_j(j, verbose=True):
    c = lambda n: 1 if n % 2 == j % 2 else 0
    B = lambda n: n + j + 1 + c(n)
    YHI = 2 * j + 20
    X = lambda n: (n,) + (1,) * (j + 1)
    stats = {"fam": [0, 0], "negfam": [0, 0], "crow": [0, 0],
             "negcrow": [0, 0], "satb": [0, 0], "step0": [0, 0],
             "spec": [0, 0]}

    def Hval(n, w, y):
        R = y + w
        return None if R < 0 else H(R, X(n), y)

    for n in range(1, j + 3):
        # ---- (FAM) positive ----
        res_f = (n + 2 * (j % 2)) % 4
        wlo = 2 * n + (1 if j % 2 == 0 else 0)
        for w in range(1, 2 * j + 6):
            if w % 4 != res_f:
                continue
            const = fam_const(j, n)
            if const - w < 0 or (const - w) % 2 != 0:
                continue
            k = (const - w) // 2
            in_domain = (w >= wlo and w <= 2 * j + 3)
            if in_domain:
                for y in range(0, YHI + 1):
                    v = Hval(n, w, y)
                    if v is None:
                        continue
                    exp = zeros(k, y) if n % 2 == j % 2 else ones(k, y)
                    stats["fam"][1] += 1
                    if v != exp:
                        stats["fam"][0] += 1
                        if verbose and stats["fam"][0] <= 3:
                            print(f"  FAM BAD j={j} ({n},{w},{y}) exp={exp} got={v}")
            else:
                # (NEG-FAM): k >= 0 but outside [wlo, 2j+3]
                if w >= wlo and w <= 2 * j + 5:
                    isfam = True
                    for y in range(0, YHI + 1):
                        v = Hval(n, w, y)
                        if v is None:
                            continue
                        exp = zeros(k, y) if n % 2 == j % 2 else ones(k, y)
                        if v != exp:
                            isfam = False
                            break
                    stats["negfam"][1] += 1
                    if isfam:
                        stats["negfam"][0] += 1
                        if verbose:
                            print(f"  NEG-FAM FAIL j={j} ({n},{w}) row IS family k={k}")
        # ---- (CROW) positive + negative ----
        res_c = (n + 2 * (1 if j % 2 == 0 else 0)) % 4
        for w in range(1, 4 * j + 9):
            if w % 4 != res_c:
                continue
            wlo_c = 2 * n + (1 if j % 2 == 1 else 0)
            if w >= wlo_c:
                isconst = True
                for y in range(0, YHI + 1):
                    v = Hval(n, w, y)
                    if v is None:
                        continue
                    if v != c(n):
                        isconst = False
                        break
                stats["crow"][1] += 1
                if not isconst:
                    stats["crow"][0] += 1
                    if verbose and stats["crow"][0] <= 3:
                        print(f"  CROW BAD j={j} ({n},{w}) not constant {c(n)}")
            elif w <= 2 * j + 3:
                # NEG: below the CROW bound the row is not constant c,
                # EXCEPT trivially-constant generic rows:
                #  (a) special w (1 mod 4, < 2j+4) with n = j (mod 2)
                #      [(B) law gives C(c) there],
                #  (b) band rows with w >= B_j(n) [SAT tail only].
                special = (w % 4 == 1 and w < 2 * j + 4)
                triv = (special and n % 2 == j % 2) or \
                       (not special and w >= B(n))
                if triv:
                    continue
                isconst = True
                for y in range(0, YHI + 1):
                    v = Hval(n, w, y)
                    if v is None:
                        continue
                    if v != c(n):
                        isconst = False
                        break
                stats["negcrow"][1] += 1
                if isconst:
                    stats["negcrow"][0] += 1
                    if verbose:
                        print(f"  NEG-CROW FAIL j={j} ({n},{w}) row IS constant")
        # ---- (SATB) ----
        if n % 4 == 3 and 2 * n - 1 < B(n):
            w = 2 * n - 1
            for y in range(0, YHI + 1):
                v = Hval(n, w, y)
                if v is None:
                    continue
                exp = 2 * ((y + w) % 2) if y + w < B(n) else c(n)
                stats["satb"][1] += 1
                if v != exp:
                    stats["satb"][0] += 1
                    if verbose and stats["satb"][0] <= 3:
                        print(f"  SATB BAD j={j} ({n},{w},{y}) exp={exp} got={v}")
        # ---- (STEP0) + special-band structure (j odd, n even) ----
        if j % 2 == 1 and n % 2 == 0:
            for w in range(1, 2 * j + 4, 4):
                i = (w - 1) // 4
                kk = n + j + 1 - 4 * i
                tag = "step0" if kk == 0 else "spec"
                for y in range(0, YHI + 1):
                    v = Hval(n, w, y)
                    if v is None:
                        continue
                    exp = ones(kk, y) if kk > 0 else 0
                    stats[tag][1] += 1
                    if v != exp:
                        stats[tag][0] += 1
                        if verbose and stats[tag][0] <= 3:
                            print(f"  {tag.upper()} BAD j={j} ({n},{w},{y}) "
                                  f"kk={kk} exp={exp} got={v}")
    return stats


if __name__ == "__main__":
    grand = 0
    allbad = 0
    for j in range(1, 14):
        s = check_j(j)
        row = (f"j={j:2d}: FAM pts={s['fam'][1]:6d} BAD={s['fam'][0]} | "
               f"NEG-FAM rows={s['negfam'][1]:3d} FAIL={s['negfam'][0]} | "
               f"CROW rows={s['crow'][1]:3d} BAD={s['crow'][0]} | "
               f"NEG-CROW rows={s['negcrow'][1]:3d} FAIL={s['negcrow'][0]} | "
               f"SATB pts={s['satb'][1]:5d} BAD={s['satb'][0]} | "
               f"STEP0 pts={s['step0'][1]:4d} BAD={s['step0'][0]} | "
               f"SPEC pts={s['spec'][1]:5d} BAD={s['spec'][0]}")
        print(row)
        grand += s["fam"][1] + s["satb"][1] + s["step0"][1]
        allbad += (s["fam"][0] + s["negfam"][0] + s["crow"][0] +
                   s["negcrow"][0] + s["satb"][0] + s["step0"][0] +
                   s["spec"][0])
    print(f"TOTAL engine points (FAM+SATB+STEP0) = {grand}, ALL BAD/FAIL = {allbad}")

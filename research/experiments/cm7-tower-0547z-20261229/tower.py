#!/usr/bin/env python3
"""tower.py - UNIFIED GENERIC STRUCTURE of the reference-row tower
(n,1^{j+1}): a single j-parametrized closed form for
T_w(n,y,j) = H(y+w, (n,)+(1,)*j, y), diagonal coords w = R - z.

Conjecture (K3757): for each j >= 1, T is given by the generic clauses
(A)/(B)/(E)/(F) below plus the K3749 unified exception law
(FAM/CROW/SATB/STEP0). Derived from the proved complete maps
U (j=13, K3748), V (j=14, K3750), W (j=15, K3752), X (j=16, K3755);
cross-checked against those maps and against the raw engine.

Notation: c = [n = j mod 2] (stable value), B(n) = n+j+1+c, R = y+w.
zrow(k,y) = Zeros(k,1), orow(k,y) = Ones(k,0) (k<0 degenerates to the
constant tail c = 1 resp. 0).

Generic clauses:
(A) w <= 0 or w in BAND(j) = {2,3,4} u ({6..2j+3} minus 1 mod 4):
      SAT(B(n)) = 2[R odd] if R < B else c
(B) w in SPECIAL(j) = {w = 1 mod 4, 1 <= w <= 2j+3}:
      n = j mod 2 -> C(1);  else Ones(n+j+1-4i, 0), i = (w-1)//4
(E) n = j mod 2 (Zeros type), w >= 2j+4 with w = j+1 (mod 2):
      w <= n+2*floor(j/2)+1          -> Zeros(n-2*ceil((j+1)/2), 1)
      w = plateau_end+2+2s, s<floor((j+1)/2) -> Zeros(plateau_k-2-2s, 1)
      otherwise                      -> c
(F) n != j mod 2 (Ones type), w >= 2j+4 with w = j (mod 2):
      same bounds, Ones instead of Zeros; otherwise -> c
Stabilization w >= n+2j+2 -> c is the "otherwise" tail.

Exception law (K3749, engine-verified j=1..16):
  FAM:   w = n+2[j odd] (mod 4), 2n+[j even] <= w <= min(2j+3, s),
         s = 2j+4+[n odd]-2[n=0,3 mod 4], k = (s-w)/2 >= 0,
         Zeros(k,1) if n = j mod 2 else Ones(k,0)
  CROW:  w = n+2[j even] (mod 4), w >= 2n+[j odd] -> C(c)
         (constant on the whole residue ray; equals the generic value
         wherever the row is invisible, so the override is total)
  SATB:  n = 3 mod 4, w = 2n-1 < B(n) -> SAT(B(n))   [before CROW: for
         j even the SATB rows sit in the CROW residue]
  STEP0: j odd, n = -j-1 (mod 4) (n even automatic), n <= j+1,
         w = n+j+2 (special band k=0) -> C(0)
"""
import math


def zrow(k, y):
    if k < 0:
        return 1
    if y < k:
        return 0
    if y == k:
        return 2
    return 1


def orow(k, y):
    if k < 0:
        return 0
    if y < k:
        return 1
    if y == k:
        return 2
    return 0


def fam_k(n, w, j):
    odd = n % 2
    ind = 1 if n % 4 in (0, 3) else 0
    s = 2 * j + 4 + odd - 2 * ind
    if (s - w) % 2 != 0:
        return None
    k = (s - w) // 2
    return k if k >= 0 else None


def tower_pred(w, n, y, j):
    """Unified closed form for H(y+w, (n,)+(1,)*j, y). None if R<0."""
    R = y + w
    if R < 0:
        return None
    c = 1 if n % 2 == j % 2 else 0
    B = n + j + 1 + c
    # ---- exception law (K3749) ----
    # SATB (before CROW: at j even the SATB rows are in the CROW residue)
    if n % 4 == 3 and w == 2 * n - 1 and w < B:
        return 2 * (R % 2) if R < B else c
    # STEP0 (j odd only; n even is automatic from n = -j-1 mod 4)
    if j % 2 == 1 and n <= j + 1 and n % 4 == (-j - 1) % 4 and w == n + j + 2:
        return 0
    # FAM
    if w % 4 == (n + 2 * (j % 2)) % 4 and 2 * n + (1 - j % 2) <= w <= 2 * j + 3:
        k = fam_k(n, w, j)
        if k is not None:
            return zrow(k, y) if n % 2 == j % 2 else orow(k, y)
    # CROW (total override: constant on the whole residue ray)
    if w % 4 == (n + 2 * (1 - j % 2)) % 4 and w >= 2 * n + (j % 2):
        return c
    # ---- generic clauses ----
    # (A) SAT law
    if w <= 0 or (2 <= w <= 4) or (6 <= w <= 2 * j + 3 and w % 4 != 1):
        return 2 * (R % 2) if R < B else c
    # (B) special 1 mod 4 (w <= 2j+3 here, since w > 2j+3 fails the band
    # test only through the range condition)
    if w % 4 == 1 and w <= 2 * j + 3:
        if n % 2 == j % 2:
            return 1
        k = n + j + 1 - 4 * ((w - 1) // 4)
        return orow(k, y)
    # (E)/(F) plateau + stairs
    zw = (j + 1) % 2            # Zeros-type w parity
    stairs = (j + 1) // 2       # floor((j+1)/2)
    pk = n - 2 * math.ceil((j + 1) / 2)   # plateau k
    pend = n + 2 * (j // 2) + 1            # plateau upper w
    if w >= 2 * j + 4 and w % 2 == (zw if n % 2 == j % 2 else 1 - zw):
        if w <= pend:
            return (zrow if n % 2 == j % 2 else orow)(pk, y)
        for s in range(stairs):
            if w == pend + 2 + 2 * s:
                return (zrow if n % 2 == j % 2 else orow)(pk - 2 - 2 * s, y)
    return c

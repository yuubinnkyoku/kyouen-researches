#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_joint.py — K3727: unified two-law map + joint R-induction verification
(with the K3721 corrigendum).

Position: T_s(m, j, z) := H(R, (m, 1^j), z), R = m + 2j + z - s,
         rho = 2j + z + 1 - s.  s odd.  Engine pin 447f639d.
Engine moves, all children at radius R-1:
  A-child (m >= 2): shrink the large token  -> (m-1, j, z)
  C-child (j >= 1): remove a 1-token        -> (m, j-1, z+1)
  Z-child (z >= 1): consume one z           -> 1 ^ value(m, j, z-1)

UNIFIED LAW MAP (both bands, j >= 0, m in [1, s+1], R >= 1):
  R = 0                 -> 0                                [engine base]
  m even (2..s+1)      -> formula_A2  (K3721 waterfall + CORRIGENDUM)
  m odd <= s, rho >= 0 or j = 0
                        -> formula_Q  (K3717 oracle row A_{s+1}(j+1, z);
                           the ODD-ROW COLLAPSE: every odd row m <= s
                           collapses to the oracle row; at j = 0 this is
                           identically the K3716 base row S_base)
  m odd <= s, j >= 1, rho < 0
                        -> LB(rho) = 2[rho odd] / 0         (K3726 left band)

CORRIGENDUM to K3721: the exception-column family Exc(e) must be intersected
with [0, infinity), not [1, infinity).  For the E/F class (e ≡ s+1 mod 4)
with e <= s-3 the column j = 0 is an exception column with value ECHO(s-1, 0);
the published formula extrapolated j = 0 as FIT(s+1, 0) and is wrong there on
both bands.  The misfire class never has j = 0 in Exc ((s-3-e)/2 is odd) and
the top row e = s+1 has no exception; both keep the published behaviour.
All K3721 results at j >= 1 are unaffected.

CHECKS on the full grid s in {3..29 odd} core, {31, 33} pure holdout,
m in [1, s+1], j in [0, min(s, 9)], z in [0, s+40], R >= 1 (both bands):
  (V) law == engine at every grid point (per-region tallies).
  (I) mex of the children's LAW values == law at every grid point
      (the joint induction step; all children sit at R-1 inside the map).
  (X) corrigendum tally: published formula_A vs engine at j = 0, even rows.
"""
import sys
sys.setrecursionlimit(3_000_000)
from engine import H

ZCAP = 40
JCAP = 9


def T(s, m, j, z):
    return H(m + 2*j + z - s, tuple([m] + [1]*j), z)


def formula_Q(s, j, z):
    """K3717 A-law, t = s+1 even, k = j+1 >= 1 (staircase; k = t-1 gives
    ECHO(1, 1) = FIT@1, matching verify_auxiliary's special case)."""
    t = s + 1
    k = j + 1
    if k >= t:
        return k % 2
    w = t - 1 - 2*(k // 2)
    if z > w:
        return k % 2
    return 2 if (z - w) % 2 == 0 else 0


def exc_set2(e, s):
    # CORRIGENDUM: extends to j = 0 (K3721 used >= 1).
    out = set()
    j = (s - 3 - e) // 2
    while j >= 0:
        out.add(j)
        j -= 2
    return out


def formula_A2(s, e, j, z):
    """Even-row law (K3721 + corrigendum), both bands, e in [2, s+1]."""
    sg = (e + j) % 2
    if j in exc_set2(e, s):
        h = s - 1 - j + (1 if j % 2 == 1 else 0)
        if z > h:
            return sg
        return 2 if (z - h) % 2 == 0 else 0
    ef = (e % 4 == (s + 1) % 4)
    if ef:
        if j > s:
            return sg
        h = (s - 1) - 2*((j - 1) // 2)
        if j % 2 == 1:
            if z > h:
                return sg
            return 2 if (z - h) % 2 == 0 else 0
        else:
            return 2 if z == h else (1 if z < h else 0)
    else:
        if j > s - 1:
            return sg
        if j % 2 == 1:
            return 1
        h = (s - 1) - 2*((j + 1) // 2)
        if z > h:
            return sg
        return 2 if (z - h) % 2 == 0 else 0


def formula_A_old(s, e, j, z):
    """K3721 as published (Exc ∩ [1,∞)) — corrigendum tally only."""
    sg = (e + j) % 2
    jx = (s - 3 - e) // 2
    exc = set()
    while jx >= 1:
        exc.add(jx)
        jx -= 2
    if j in exc:
        h = s - 1 - j + (1 if j % 2 == 1 else 0)
        if z > h:
            return sg
        return 2 if (z - h) % 2 == 0 else 0
    ef = (e % 4 == (s + 1) % 4)
    if ef:
        if j > s:
            return sg
        h = (s - 1) - 2*((j - 1) // 2)
        if j % 2 == 1:
            if z > h:
                return sg
            return 2 if (z - h) % 2 == 0 else 0
        else:
            return 2 if z == h else (1 if z < h else 0)
    else:
        if j > s - 1:
            return sg
        if j % 2 == 1:
            return 1
        h = (s - 1) - 2*((j + 1) // 2)
        if z > h:
            return sg
        return 2 if (z - h) % 2 == 0 else 0


def law(s, m, j, z):
    R = m + 2*j + z - s
    if R == 0:
        return 0
    if m % 2 == 0:
        return formula_A2(s, m, j, z)
    rho = 2*j + z + 1 - s
    if j == 0 or rho >= 0:
        return formula_Q(s, j, z)
    return 2 if rho % 2 == 1 else 0


def region(s, m, j, z):
    R = m + 2*j + z - s
    if R == 0:
        return "base"
    if m % 2 == 0:
        return "even"
    if j == 0 or 2*j + z + 1 - s >= 0:
        return "collapse"
    return "leftband"


def mex(S):
    g = 0
    while g in S:
        g += 1
    return g


def main():
    core = list(range(3, 30, 2))
    hold = [31, 33]
    print("K3727 unified two-law map + joint R-induction (engine blob 447f639d)")
    print(f"grid: core s=3..29 odd, holdout 31,33; m in [1,s+1], "
          f"j in [0,min(s,{JCAP})], z in [0,s+{ZCAP}], R >= 1, both bands")
    print("law: even -> A2 (corrected waterfall); odd -> oracle row "
          "(collapse) or LB(rho) in the left band")
    print()
    nv = ni = nx = 0
    badv = badi = 0
    tal_v, tal_i = {}, {}
    fails = []
    for s in core + hold:
        tag = "core" if s in core else "HOLDOUT"
        sv = si = 0
        for m in range(1, s + 2):
            for j in range(0, min(s, JCAP) + 1):
                for z in range(0, s + ZCAP + 1):
                    R = m + 2*j + z - s
                    if R < 1:
                        continue
                    v = law(s, m, j, z)
                    eng = T(s, m, j, z)
                    reg = region(s, m, j, z)
                    tal_v.setdefault(reg, [0, 0])
                    tal_v[reg][0] += 1
                    sv += 1
                    if v != eng:
                        badv += 1
                        tal_v[reg][1] += 1
                        if len(fails) < 10:
                            fails.append(("V", s, m, j, z, v, eng))
                    opts = set()
                    if m >= 2:
                        opts.add(law(s, m - 1, j, z))
                    elif j == 0:
                        # m = 1, j = 0: the single 1-token's removal child is
                        # the EMPTY position (no tokens), whose value is
                        # always 0 (machine-checked: H(R, (), z) = 0).
                        opts.add(0)
                    if j >= 1:
                        opts.add(law(s, m, j - 1, z + 1))
                    if z >= 1:
                        opts.add(1 ^ law(s, m, j, z - 1))
                    rec = mex(opts)
                    tal_i.setdefault(reg, [0, 0])
                    tal_i[reg][0] += 1
                    si += 1
                    if rec != v:
                        badi += 1
                        tal_i[reg][1] += 1
                        if len(fails) < 10:
                            fails.append(("I", s, m, j, z, v, rec))
                    if j == 0 and m % 2 == 0 and m >= 2:
                        if formula_A_old(s, m, 0, z) != eng:
                            nx += 1
        nv += sv
        ni += si
        print(f"s={s:2d} [{tag}] {sv} points checked (V+I)")
    print()
    print("per-region (V): " + ", ".join(
        f"{k} n={v[0]} bad={v[1]}" for k, v in sorted(tal_v.items())))
    print("per-region (I): " + ", ".join(
        f"{k} n={v[0]} bad={v[1]}" for k, v in sorted(tal_i.items())))
    print()
    print(f"TOTALS: (V) law-vs-engine {nv} points BAD={badv} | "
          f"(I) induction step {ni} points BAD={badi} | "
          f"(X) published-K3721 j=0 mismatches {nx}")
    for f in fails:
        print(f"    FAIL {f}")
    print()
    if badv == 0 and badi == 0:
        print("RESULT: ALL PASS")
        print("Unified law map engine-exact on the full grid and jointly")
        print("closed under the R-induction (children at R-1 inside the map,")
        print("base R=0 -> 0). Joint closure: proved oracle (K3717) + R=0 base")
        print("determine the corrected waterfall, the odd-row collapse to the")
        print("oracle row, and the left band, mutually, by one induction.")


if __name__ == "__main__":
    main()

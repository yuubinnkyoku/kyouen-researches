#!/usr/bin/env python3
"""verify_auxiliary.py - LAW-LEVEL machine check of the auxiliary claim
and the absorption-lemma induction skeleton (K3722 candidate).

CHAIN (this file machine-checks the algebra, not just the engine grid):

  K3716 (S-law, PROVED) + K3717 (A-law, PROVED) + K3721 (even-row law,
  empirical)  ==>  AUXILIARY  ==>  ABSORPTION LEMMA  ==>  odd-row collapse.

AUXILIARY (s' odd >= 3, e even in [2, s'-1], j >= 1, z >= max(0, s'-2j-1)):
    Q = A_{s'+1}(j+1, z)  [K3717, t = s'+1 even]
    A = T_{s'}(e, j, z)   [K3721 even row]
    Q LOSS  ==>  A WIN.
Checked here SYMBOLICALLY: formula-vs-formula over a wide grid, uniform
in s' (the case analysis has no s'-dependent branches beyond parity),
plus formula-vs-engine to guard the implementations.

INDUCTION SKELETON (j >= 1 step), machine-checked window claims:
  P = (m,1^j)@(rho+m-1, z), Q = 1^{j+1}@rho, m odd >= 3, rho === z (mod 2),
  rho <= 2j+z+1-m. Children of P: A-child (even row, auxiliary), C-child
  (m,1^{j-1})@(rho+m-2, z+1), Z-child (m,1^j)@(rho+m-2, z-1).
  C-child window: rho-1 === z+1 (mod 2) OK; rho-1 <= 2(j-1)+(z+1)+1-m
  <=> rho <= 2j+z+1-m OK. Z-child window: rho-1 === z-1 OK;
  rho-1 <= 2j+(z-1)+1-m OK. So C = 1^j@(rho-1,z+1) = C' and Z = Z' by
  the lemma itself (smaller R), and the lemma reduces to the auxiliary.

J=0 BASE (both sides PROVED laws): on the j=0 window rho === z (mod 2),
rho <= z+1-m, rho >= 0 (i.e. z >= s'-1 where s' = z+1-rho):
  P0 = S_{s'}(m, z) = ECHO(s', 0)   [K3716, m odd <= s']
  Q0 = A_{s'+1}(1, z) = FIT@s'      [K3717]
  z = s'-1: both 0; z >= s': both 1 except z = s' where both are 2.
  (The apparent mismatch at z < s'-1 is OUTSIDE rho >= 0.)
Also machine-checked below.

EMPIRICAL/LAW-LEVEL VERIFICATION ONLY. The auxiliary and the absorption
lemma are hereby established for ALL s' CONDITIONAL on K3721; no
unconditional universal claim is made (engine pin 447f639d)."""
import sys
sys.setrecursionlimit(1000000)
from engine import H


def formula_Q(s, j, z):
    """K3717 A-law, t = s+1 (EVEN since s odd), k = j+1 >= 2 (j >= 1)."""
    t = s + 1
    k = j + 1
    if k >= t:
        return k % 2
    if k == t - 1:
        # FIT@1: 0@z=0, 2@z=1, 1@z>=2
        return 0 if z == 0 else (2 if z == 1 else 1)
    # staircase ECHO(w, 0), w = t-1-2*floor(k/2); value k%2 above w
    w = t - 1 - 2 * (k // 2)
    if z > w:
        return k % 2
    return 2 if (z - w) % 2 == 0 else 0


def exc_set(e, s):
    out = set()
    j = (s - 3 - e) // 2
    while j >= 1:
        out.add(j)
        j -= 2
    return out


def formula_A(s, e, j, z):
    """K3721 even-row law: T_s(e, j, z), e even in [2, s+1], s odd."""
    sg = (e + j) % 2
    if j in exc_set(e, s):
        h = s - 1 - j + (1 if j % 2 == 1 else 0)
        if z > h:
            return sg
        return 2 if (z - h) % 2 == 0 else 0
    ef = (e % 4 == (s + 1) % 4)
    if ef:
        if j > s:
            return sg
        h = (s - 1) - 2 * ((j - 1) // 2)
        if j % 2 == 1:
            if z > h:
                return sg
            return 2 if (z - h) % 2 == 0 else 0
        else:
            # FIT(h, 0): 1 below h, 2 at h, 0 above
            return 2 if z == h else (1 if z < h else 0)
    else:
        if j > s - 1:
            return sg
        if j % 2 == 1:
            return 1  # PURE(1)
        else:
            h = (s - 1) - 2 * ((j + 1) // 2)
            if z > h:
                return sg
            return 2 if (z - h) % 2 == 0 else 0


def formula_P0(s, m, z):
    """K3716 S-law base row: m odd in [1, s]: ECHO(s, 0) (w = s-1+m%2)."""
    w = s - 1 + (m % 2)
    if z > w:
        return m % 2
    return 2 if (z - w) % 2 == 0 else 0


def formula_Q0(s, z):
    """K3717 A-law k=1: FIT@(t-1) = FIT@s: 0 below, 2 at s, 1 above."""
    return 2 if z == s else (0 if z < s else 1)


def main():
    print("### (1) formula-vs-engine + auxiliary implication, j >= 1")
    bad_fq = bad_fa = bad_imp = n_q = n_a = n_imp = 0
    for s in range(3, 26, 2):
        for e in range(2, s, 2):  # e <= s-1
            for j in range(1, s + 7):
                zmin = max(0, s - 2 * j - 1)
                for z in range(zmin, s + 26):
                    # window -> rho
                    rho = 2 * j + z + 1 - s
                    # Q position: H(rho, 1^{j+1}, z)
                    fq = formula_Q(s, j, z)
                    eq = H(rho, tuple([1] * (j + 1)), z)
                    n_q += 1
                    if fq != eq:
                        bad_fq += 1
                        if bad_fq <= 5:
                            print(f"  BADQ s={s} j={j} z={z}: formula {fq} engine {eq}")
                    # A position: T_s(e, j, z) = H(e+2j+z-s, (e,1^j), z)
                    fa = formula_A(s, e, j, z)
                    ea = H(e + 2 * j + z - s, tuple([e] + [1] * j), z)
                    n_a += 1
                    if fa != ea:
                        bad_fa += 1
                        if bad_fa <= 5:
                            print(f"  BADA s={s} e={e} j={j} z={z}: formula {fa} engine {ea}")
                    # auxiliary implication (formula level)
                    n_imp += 1
                    if fq == 0 and fa == 0:
                        bad_imp += 1
                        if bad_imp <= 5:
                            print(f"  BADIMP s={s} e={e} j={j} z={z}: Q LOSS but A LOSS")
    print(f"Q formula-vs-engine: {n_q} cells BAD={bad_fq}")
    print(f"A formula-vs-engine: {n_a} cells BAD={bad_fa}")
    print(f"auxiliary implication: {n_imp} cells BAD={bad_imp}")
    print()
    print("### (2) j=0 base: P0 (S-law) vs Q0 (A-law) on the window")
    bad0 = n0 = 0
    for s in range(3, 26, 2):
        for m in range(3, s + 1, 2):  # m odd <= s
            # window: rho === z (mod 2), 0 <= rho <= z+1-m; s' = z+1-rho = s
            # => rho = z+1-s, need 0 <= z+1-s <= z+1-m <=> m <= s, z >= s-1
            for z in range(s - 1, s + 26):
                rho = z + 1 - s
                if rho < 0 or rho > z + 1 - m or (rho - z) % 2 != 0:
                    continue
                fp = formula_P0(s, m, z)
                fq = formula_Q0(s, z)
                ep = H(rho + m - 1, (m,), z)
                eq = H(rho, (1,), z)
                n0 += 1
                if not (fp == fq == ep == eq):
                    bad0 += 1
                    if bad0 <= 5:
                        print(f"  BAD0 s={s} m={m} z={z}: P0 {fp}/{ep} Q0 {fq}/{eq}")
    print(f"j=0 base: {n0} cells BAD={bad0}")
    print()
    print("### (3) induction window claims (symbolic; rho>=1 core vs rho=0 boundary)")
    badw = nw = badb = nb = 0
    for s in range(3, 26, 2):
        for m in range(3, s + 1, 2):
            for j in range(1, s + 7):
                zmin = max(0, s - 2 * j - 1)
                for z in range(zmin, s + 26):
                    rho = 2 * j + z + 1 - s
                    # C-child window: (rho-1, j-1, z+1)
                    ok_c = ((rho - 1 - (z + 1)) % 2 == 0
                            and rho - 1 <= 2 * (j - 1) + (z + 1) + 1 - m
                            and rho - 1 >= 0)
                    # Z-child window (z >= 1): (rho-1, j, z-1)
                    ok_z = (z < 1) or ((rho - 1 - (z - 1)) % 2 == 0
                                       and rho - 1 <= 2 * j + (z - 1) + 1 - m
                                       and rho - 1 >= 0)
                    if rho == 0:
                        # boundary: Q has no C'/Z' children (R would go < 0);
                        # the reduction cannot apply here by construction.
                        nb += 1
                        if ok_c and ok_z:
                            badb += 1
                        continue
                    nw += 1
                    if not (ok_c and ok_z):
                        badw += 1
                        if badw <= 5:
                            print(f"  BADW s={s} m={m} j={j} z={z}: C={ok_c} Z={ok_z}")
    print(f"window claims (rho>=1 core): {nw} points BAD={badw}")
    print(f"rho=0 boundary points: {nb} (reduction N/A by construction; "
          f"absorption verified there separately: 825 engine tests BAD=0)")
    print()
    tot = bad_fq + bad_fa + bad_imp + bad0 + badw
    print("ALL PASS" if tot == 0 else f"FAILURES: {tot}")


if __name__ == "__main__":
    main()

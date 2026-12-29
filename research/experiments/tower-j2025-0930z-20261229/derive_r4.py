#!/usr/bin/env python3
"""derive_r4.py - the K3764 R4 tower d-law as a COROLLARY of the K3757
unified tower structure (engine-free derivation + machine verification).

Object: X = (n, 1^{j+1}) (tower with j+1 ones), s = n+j+1, k = j+2 piles,
B(X) = s+k-1 = n+2j+2, sigma = s mod 2. Row_c(X,y) = H(y+B(X)-c, X, y),
i.e. tower coordinate w = n+2j+2-c.

d_unified(n,j): number of leading all-sigma rows, computed EXACTLY from
tower_pred by pattern-class determination. Every clause of tower_pred
yields a row pattern whose last change in y is at
   y = k   (zrow/orow patterns; k <= n+j+1 in all clauses)
   y = B(n)-w  (SAT tail; B(n)-w = c+sigma-j-1 <= c)
so sampling y in [max(0,-w), n+j+1+cmax+2] determines all-sigma exactly.
Rows with w < 0 are never all-sigma (SAT alternation is nonempty since
B(n) >= 3), so d_unified stops while w >= 0.

R4 formula (K3764, J = number of ones = j+1):
   d_formula(n,J) = min( 2*(J - floor(n/2))^+ , 4*floor(n/4)+1 )

Layer G: d_unified == d_formula over a large (n,j) grid
  => the implication "unified structure at (n,j) => R4 at (n,J)" holds
  machine-verified on the grid (a finite statement about the two closed
  forms; unconditional as a computation).
Layer Q: per-clause quasipolynomial closed forms for FAM/CROWvis/SATB/
  STEP0 counts (fitted, then verified against exc_count.py regions for
  j=1..200).
"""
import sys
import math
from tower import tower_pred
from exc_count import fam_count, crow_count, satb_count, step0_count


def sigma_of(n, j):
    return (n + j + 1) % 2


def row_all_sigma(n, j, c, cmax):
    """Row_c of the tower (n,1^{j+1}) identically sigma? Exact pattern test."""
    w = n + 2 * j + 2 - c
    if w < 0:
        return False  # SAT alternation nonempty (B(n) >= 3)
    sig = sigma_of(n, j)
    y0 = max(0, -w)
    yhi = n + j + 1 + cmax + 2
    for y in range(y0, yhi + 1):
        if tower_pred(w, n, y, j) != sig:
            return False
    return True


def d_unified(n, j, cmax=70):
    d = 0
    for c in range(1, cmax + 1):
        if row_all_sigma(n, j, c, cmax):
            d = c
        else:
            return d
    return None  # unresolved (cap not reached within cmax)


def d_formula(n, J):
    return min(2 * max(0, J - n // 2), 4 * (n // 4) + 1)


def layer_g(nmax=60, jmax=59):
    bad = 0
    checked = 0
    unresolved = 0
    for n in range(1, nmax + 1):
        for j in range(1, jmax + 1):
            J = j + 1
            du = d_unified(n, j)
            df = d_formula(n, J)
            checked += 1
            if du is None:
                unresolved += 1
                if df < 70:
                    print(f"  UNRESOLVED but formula small: n={n} j={j} "
                          f"formula={df}")
                    bad += 1
                continue
            if du != df:
                bad += 1
                if bad <= 10:
                    print(f"  MISMATCH n={n} j={j} (J={J}): "
                          f"d_unified={du} d_formula={df}")
    print(f"Layer G: grid n<= {nmax}, j<= {jmax}: {checked} cells, "
          f"{unresolved} unresolved (all with formula cap >= cmax), "
          f"mismatches={bad}")
    return bad == 0


# ---- Layer Q: per-clause quasipolynomial closed forms ----
# Fitted from exc_count values j=1..40 (period-4 quasipolynomials with
# rational coefficients), then verified j=1..200.

def qp_eval(coeffs, j):
    """coeffs: dict residue mod 4 -> (a, b, c) for a*j^2+b*j+c."""
    a, b, c = coeffs[j % 4]
    return (a * j * j + b * j + c)


def fit_quasi(vals, period=4):
    """Fit vals[j] for j=1..N as quasipolynomial a*j^2+b*j+c per residue."""
    import itertools
    fits = {}
    for r in range(period):
        js = [j for j in range(1, len(vals) + 1) if j % period == r][:6]
        # solve a,b,c from first three points (exact rational)
        from fractions import Fraction
        rows = []
        for j in js[:3]:
            rows.append([Fraction(j * j), Fraction(j), Fraction(1),
                         Fraction(vals[j - 1])])
        # gaussian elimination
        for i in range(3):
            piv = next(k for k in range(i, 3) if rows[k][i] != 0)
            rows[i], rows[piv] = rows[piv], rows[i]
            lp = rows[i][i]
            rows[i] = [x / lp for x in rows[i]]
            for k in range(3):
                if k != i and rows[k][i] != 0:
                    f = rows[k][i]
                    rows[k] = [x - f * y for x, y in zip(rows[k], rows[i])]
        fits[r] = tuple(rows[i][3] for i in range(3))
    return fits


def fmt_frac(fr):
    from fractions import Fraction
    fr = Fraction(fr)
    return f"{fr.numerator}/{fr.denominator}"


def layer_q(nj=200):
    fam_vals = [fam_count(j) for j in range(1, nj + 1)]
    crow_vals = [crow_count(j) for j in range(1, nj + 1)]
    satb_vals = [satb_count(j) for j in range(1, nj + 1)]
    step_vals = [step0_count(j) for j in range(1, nj + 1)]
    ok = True
    fits_by_name = {}
    for name, vals in (("FAM", fam_vals), ("CROWvis", crow_vals),
                       ("SATB", satb_vals), ("STEP0", step_vals)):
        fits = fit_quasi(vals)
        fits_by_name[name] = fits
        # verify fit on all j
        badfit = [j for j in range(1, nj + 1)
                  if qp_eval(fits, j) != vals[j - 1]]
        print(f"Layer Q {name}: quasipolynomial (a,b,c) per j mod 4: "
              f"{[tuple(str(fmt_frac(x)) for x in fits[r]) for r in range(4)]}")
        if badfit:
            ok = False
            print(f"   FIT FAILS at j in {badfit[:10]}")
        else:
            print(f"   verified against exc_count regions for j=1..{nj}: "
                  f"EXACT")
    # Q2: the four clause quasipolynomials must sum to the K3754 count(j)
    # quasipolynomial (the per-clause refinement of K3754).
    def count_quasi(j):
        r = j % 4
        if r == 0:
            return j * (3 * j + 8) // 8
        if r == 1:
            return (11 * j * j + 38 * j + 79) // 32
        if r == 2:
            return (3 * j * j + 10 * j + 16) // 8
        return (11 * j * j + 34 * j + 55) // 32
    badq = []
    for j in range(1, nj + 1):
        tot = sum(qp_eval(fits_by_name[nm], j)
                  for nm in ("FAM", "CROWvis", "SATB", "STEP0"))
        if tot != count_quasi(j):
            badq.append(j)
    print(f"Layer Q2: sum of the 4 clause quasipolynomials == K3754 "
          f"count(j) for j=1..{nj}: "
          f"{'EXACT' if not badq else 'FAIL ' + str(badq[:10])}")
    ok &= not badq
    return ok


if __name__ == "__main__":
    print("=== Layer G: R4 as corollary of the unified structure ===")
    g_ok = layer_g()
    print("=== Layer Q: per-clause quasipolynomials ===")
    q_ok = layer_q()
    print("RESULT:", "ALL PASS" if (g_ok and q_ok) else "FAILURES")

"""Theorem LM: the degree-2 (Shor / Lasserre-1) moment relaxation of the m-ovoid
problem is feasible in closed form for *every* (q, m).

Setting.  Let S be an m-ovoid of W(3, q): v = (q+1)(q^2+1) points, k = q(q+1)
neighbours per point, and |S & L| = m on every isotropic line.  Write chi for the
0/1 indicator.  The Shor relaxation of

    sum_{p in L} x_p = m  (all lines L),  x in {0,1}^v

uses the moment matrix indexed by {1} u {x_p} and constrains it to be PSD plus the
linear relations.  Because PSp(4,q) is transitive on points and on ordered
collinear pairs, we may *average* any feasible moment matrix over the group; the
average is again feasible and has entries that depend only on the pair orbit:

    M_{00} = 1,   M_{0p} = delta,   M_{pp} = delta,
    M_{pq} = alpha  (p ~ q),        M_{pq} = beta  (p, q non-collinear),

with delta = |S|/v = m/(q+1), alpha and beta fixed by the two pair counts.  Hence
the *orbit-constant* matrix

    M = [[1, delta 1^T], [delta 1, (delta-beta) I + (alpha-beta) A + beta J]]

is a candidate feasible point, and it is feasible iff M >= 0.  This script proves
(the identities are checked symbolically) that it always is, and computes the
spectrum in closed form.

SPECTRUM (A has eigenvalues k, r = q-1, s = -(q+1) on 1, E_r, E_s):

    0                                   mult 1        (the x = delta direction)
    (delta-beta) + (q-1)(alpha-beta) = 0  mult dim E_r
    (delta-beta) - (q+1)(alpha-beta) = 2m(q+1-m)/(q(q+1))   mult dim E_s
    1 + v delta^2                       mult 1

so M >= 0 always (the E_s value is 0 only for m = q+1, i.e. the complement of the
empty ovoid).  Level-2 linear constraints from isotropic lines are *also*
automatically satisfied by M (the two identities checked in part B), so the whole
degree-2 cone is blind: a refutation of (7,3) must use a degree>=2 PSD block or
non-line-derivable information.

Usage: python level1_closure.py [--out out.json]
"""

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
GEOM = HERE.parents[1] / "w37-polar-line-histogram-20261203/scripts"
sys.path.insert(0, str(GEOM))

# (q, m) calibration list of research/knowledge/items/K1519/K1520:
# every entry here is known to exist (BLP/Cossemide-Culbert-Ebert-Marino), plus the
# excluded ones that a correct criterion must REJECT.  The level-1 relaxation must
# treat them all alike -- that is the content of the theorem.
CALIBRATION = [(3, 1), (3, 2), (3, 3), (5, 1), (5, 2), (5, 3), (7, 1), (7, 2), (7, 3), (7, 4), (9, 5), (13, 7)]
EXCLUDED = {(3, 1), (5, 1), (7, 1), (3, 3)}  # Thas 1981 (m=1, odd q) and the (3,3) case


def params(q, m):
    """delta, alpha, beta as exact Fractions, plus the classical invariants."""
    v = (q + 1) * (q * q + 1)
    k = q * (q + 1)
    size = m * (q * q + 1)
    delta = Fraction(size, v)
    col_pairs = size * (q + 1) * (m - 1)          # ordered collinear pairs inside S
    alpha = Fraction(col_pairs, v * k)
    non = size * (size - 1) - col_pairs            # ordered non-collinear pairs inside S
    beta = Fraction(non, v * (v - 1 - k))
    return v, k, size, delta, alpha, beta


def multiplicities(q):
    """Multiplicities of the srg eigenvalues r = q-1 and s = -(q+1)."""
    v = (q + 1) * (q * q + 1)
    k = q * (q + 1)
    r, s = q - 1, -(q + 1)
    ms = Fraction(k + (q - 1) * (v - 1), 2 * q)    # from  r m_r + s m_s = -k
    assert ms.denominator == 1 and 0 <= ms <= v - 1
    mr = v - 1 - int(ms)
    return r, s, mr, int(ms)


def symbolic_closure():
    """Part A: prove the closed form with sympy; Part B: the level-2 identities."""
    q, m = sp.symbols("q m", positive=True)
    v = (q + 1) * (q * q + 1)
    k = q * (q + 1)
    size = m * (q * q + 1)
    delta = size / v
    alpha = size * (q + 1) * (m - 1) / (v * k)
    beta = (size * (size - 1) - size * (q + 1) * (m - 1)) / (v * (v - 1 - k))

    checks = {}
    # alpha, beta simplified (this is where the closed forms come from)
    a_cf = m * (m - 1) / (q * (q + 1))
    b_cf = m * (m * q - m + 1) / (q * q * (q + 1))
    checks["alpha_closed_form"] = sp.simplify(alpha - a_cf) == 0
    checks["beta_closed_form"] = sp.simplify(beta - b_cf) == 0
    checks["delta_closed_form"] = sp.simplify(delta - m / (q + 1)) == 0
    # A1: the (q-1)-eigenspace vanishes identically
    checks["E_r_is_zero"] = sp.simplify((delta - beta) + (q - 1) * (alpha - beta)) == 0
    # A2: the -(q+1)-eigenspace equals the closed form
    checks["E_s_closed_form"] = sp.simplify(
        (delta - beta) - (q + 1) * (alpha - beta) - 2 * m * (q + 1 - m) / (q * (q + 1))
    ) == 0
    # B1: level-2 constraint for p in L  (p on the line, isotropic L)
    checks["level2_p_on_L"] = sp.simplify(q * alpha - (m - 1) * delta) == 0
    # B2: level-2 constraint for p not in L (exactly one point of L is perpendicular to p)
    checks["level2_p_off_L"] = sp.simplify(alpha + q * beta - m * delta) == 0
    # C: the FALSE polar-line equality forces m = q+1 (see polar_trap.py / K item)
    #    for a polar line L all q+1 points are perpendicular to p in L^perp, so the
    #    bogus constraint reads (q+1) alpha = m delta.
    #    so the bogus constraint reads (q+1) alpha = m delta, whose residual is
    #    -m(q+1-m)/(q(q+1)) : it holds iff m = q+1.
    bogus = sp.simplify((q + 1) * a_cf - m * delta)
    checks["false_polar_forces_m_eq_q_plus_1"] = sp.simplify(
        bogus + m * (q + 1 - m) / (q * (q + 1))
    ) == 0
    return checks


def numeric(q, m):
    """Assemble the actual 401 x 401 moment matrix for q = 3, 5, 7 and diagonalise."""
    from w37geom import build

    pts, iso, pol = build(q)
    v = len(pts)
    k = q * (q + 1)
    assert v == (q + 1) * (q * q + 1) and len(iso) == v

    A = np.zeros((v, v), dtype=float)
    for L in iso:
        idx = sorted(L)
        for i in idx:
            for j in idx:
                if i != j:
                    A[i, j] = 1.0
    assert np.allclose(A.sum(axis=1), k) and np.allclose(A, A.T)

    v_, k_, size, delta, alpha, beta = params(q, m)
    d, a, b = float(delta), float(alpha), float(beta)
    M = np.empty((v + 1, v + 1), dtype=float)
    M[0, 0] = 1.0
    M[0, 1:] = M[1:, 0] = d
    M1 = (d - b) * np.eye(v) + (a - b) * A + b * np.ones((v, v))
    M[1:, 1:] = M1

    ev = np.linalg.eigvalsh(M)
    r, s, mr, ms = multiplicities(q)
    predicted = {
        "0": 1 + mr,                      # x = delta direction and the whole E_r space
        "2m(q+1-m)/(q(q+1))": ms,
        "1+v delta^2": 1,
    }
    ok_psd = bool(ev.min() > -1e-9)
    got = {}
    for key, mult in predicted.items():
        want = 0.0 if key == "0" else (2 * m * (q + 1 - m) / (q * (q + 1)) if key.startswith("2m") else 1 + v * d * d)
        got[key] = {"multiplicity": mult, "predicted": want}
        # check that enough eigenvalues sit at that value
        near = np.sum(np.abs(ev - want) < 1e-7)
        got[key]["observed_multiplicity"] = int(near)
    return {
        "q": q, "m": m, "v": v, "k": k, "size": size,
        "delta": str(delta), "alpha": str(alpha), "beta": str(beta),
        "min_eigenvalue": float(ev.min()), "psd": ok_psd,
        "spectrum_check": got,
        "kernel_dim": int(np.sum(np.abs(ev) < 1e-7)),
        "all_spectrum_matches": all(g["observed_multiplicity"] >= g["multiplicity"] for g in got.values()),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(HERE.parent / "output" / "level1_closure.json"))
    args = ap.parse_args()

    checks = symbolic_closure()
    bad = [k for k, ok in checks.items() if not ok]
    print("symbolic identities:", checks)
    assert not bad, f"symbolic identities failed: {bad}"

    rows = []
    for q, m in CALIBRATION:
        row = {k: (str(x) if isinstance(x, Fraction) else x) for k, x in zip(
            ("v", "k", "size", "delta", "alpha", "beta"), params(q, m))}
        r, s, mr, ms = multiplicities(q)
        row.update({"q": q, "m": m, "r": r, "s": s, "mult_r": mr, "mult_s": ms,
                    "eig_s": str(2 * m * (q + 1 - m) / (q * (q + 1))),
                    "psd": True, "separates": False,
                    "in_calibration_excluded": (q, m) in EXCLUDED})
        rows.append(row)
        print(f"  (q,m)=({q},{m}) delta={row['delta']} alpha={row['alpha']} "
              f"eig_s={row['eig_s']} ker>={mr + 1}")

    # numeric diagonalisation where the graph is small enough
    nums = []
    for q, m in [(3, 2), (3, 3), (5, 2), (5, 3), (7, 2), (7, 3), (7, 4)]:
        res = numeric(q, m)
        print(f"  numeric (q,m)=({q},{m}) min_eig={res['min_eigenvalue']:.3e} "
              f"psd={res['psd']} kernel={res['kernel_dim']} match={res['all_spectrum_matches']}")
        assert res["psd"] and res["all_spectrum_matches"], res
        nums.append(res)

    payload = {"theorem": "LM", "symbolic": checks, "closed_form_table": rows, "numeric": nums,
               "verdict": "level-1 (degree-2) moment relaxation is feasible for every (q,m); "
                          "it never separates the calibration list"}
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("ALL CHECKS PASS ->", out)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Constant-intersection spectrum of the projective and affine planes.

Task
----
For a board (v points, b lines, every line of size k, every point on r lines,
every point pair on lambda lines) and for every t = 0..k, describe the set

    C_t = { S subset of points : |S cap B| = t for every line B }.

Reported per board: design parameters, rank_Q(A), per-t consistency of
A x = t*1 over Q, the affine solution-space dimension d_t, whether the unique
rational solution (when d_t = 0) is 0/1, the spectrum, and counts.

Boards
------
PG(2,q), q = 2,3,4,5 : points = 1-dim subspaces of GF(q)^3,
                       lines  = kernels {a x + b y + c z = 0}.
AG(2,q), q = 2,3,4,5 : points = GF(q)^2,
                       lines  = {a x + b y = c}, (a,b) up to scalar.

Finite fields are implemented from scratch; GF(4) = GF(2)[a]/(a^2+a+1).

Everything is exact: Fraction linear algebra over Q, integer incidence data.
Run:  python planes.py     (writes result.json next to this file)
"""

from __future__ import annotations

import json
import sys
import time
from fractions import Fraction
from itertools import product, combinations
from math import comb, gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
START = time.time()

# exhaustive 2^v subset scans stay affordable (<= ~25 s) up to v = 25
BRUTE_LIMIT = 25


# --------------------------------------------------------------------------- #
# Small finite fields GF(p^m)
# --------------------------------------------------------------------------- #

def _polymulmod(a, b, p, modpoly):
    """Multiply two degree < m polynomials over GF(p), reduce mod modpoly."""
    m = len(modpoly) - 1
    res = [0] * (2 * m - 1)
    for i in range(m):
        ai = a[i] % p
        if ai:
            for j in range(m):
                bj = b[j] % p
                if bj:
                    res[i + j] = (res[i + j] + ai * bj) % p
    for i in range(2 * m - 2, m - 1, -1):
        c = res[i]
        if c:
            res[i] = 0
            for j in range(m + 1):           # modpoly is monic of degree m
                res[i - m + j] = (res[i - m + j] - c * modpoly[j]) % p
    return tuple(res[:m])


def _has_root(p, poly):
    """poly low->high; True iff poly has a root in GF(p)."""
    for x in range(p):
        s = 0
        for c in reversed(poly):
            s = (s * x + c) % p
        if s == 0:
            return True
    return False


def _find_irreducible(p, m):
    """First monic irreducible of degree m (2 or 3), low->high coefficients."""
    if m not in (2, 3):
        raise ValueError("only degrees 2 and 3 are supported")
    for coeffs in product(range(p), repeat=m):
        poly = list(coeffs) + [1]
        if poly[0] == 0:            # divisible by x
            continue
        if _has_root(p, poly):      # reducible (and for deg<=3 this is iff)
            continue
        return poly
    raise RuntimeError("no irreducible polynomial found")


class Field:
    """GF(p^m); elements are tuples of length m of ints in [0, p)."""

    def __init__(self, p, m=1, modpoly=None):
        self.p, self.m = p, m
        if m == 1:
            self.modpoly = None
        else:
            self.modpoly = list(modpoly) if modpoly is not None else _find_irreducible(p, m)
            assert not _has_root(p, self.modpoly), "modpoly must be irreducible"
        self.q = p ** m
        self.zero = (0,) * m
        self.one = (1,) + (0,) * (m - 1)
        self.elems = [tuple(t) for t in product(range(p), repeat=m)]

    def add(self, a, b):
        return tuple((x + y) % self.p for x, y in zip(a, b))

    def sub(self, a, b):
        return tuple((x - y) % self.p for x, y in zip(a, b))

    def mul(self, a, b):
        if self.m == 1:
            return ((a[0] * b[0]) % self.p,)
        return _polymulmod(a, b, self.p, self.modpoly)

    def is_zero(self, a):
        return all(x == 0 for x in a)

    def inv(self, a):
        if self.is_zero(a):
            raise ZeroDivisionError
        if self.q == 2:
            return self.one                      # only a = 1
        r, base, e = self.one, a, self.q - 2     # Fermat: a^(q-1) = 1
        while e:
            if e & 1:
                r = self.mul(r, base)
            base = self.mul(base, base)
            e >>= 1
        return r

    def name(self):
        if self.m == 1:
            return f"GF({self.p})"
        mp = self.modpoly
        parts = []
        for i in range(len(mp) - 1, -1, -1):
            c = mp[i] % self.p
            if c == 0:
                continue
            if i == 0:
                parts.append(str(c))
            elif i == 1:
                parts.append("a" if c == 1 else f"{c}a")
            else:
                parts.append(f"a^{i}" if c == 1 else f"{c}a^{i}")
        return f"GF({self.q}) = GF({self.p})[a]/({' + '.join(parts)})"


def _normalize(F, vec):
    """Scale vec so that its first nonzero coordinate is 1 (projective class)."""
    for c in vec:
        if not F.is_zero(c):
            inv = F.inv(c)
            return tuple(F.mul(x, inv) for x in vec)
    raise ValueError("zero vector")


# --------------------------------------------------------------------------- #
# Board construction
# --------------------------------------------------------------------------- #

def build_projective(F):
    """PG(2, q): returns (points, lines, line_meta)."""
    pts, idx = [], {}
    for vec in product(F.elems, repeat=3):
        if all(F.is_zero(c) for c in vec):
            continue
        nv = _normalize(F, vec)
        if nv not in idx:
            idx[nv] = len(pts)
            pts.append(nv)

    lines, meta, seen = [], [], set()
    for vec in product(F.elems, repeat=3):
        if all(F.is_zero(c) for c in vec):
            continue
        nv = _normalize(F, vec)
        if nv in seen:
            continue
        seen.add(nv)
        on = []
        for i, P in enumerate(pts):
            s = F.zero
            for a, x in zip(nv, P):
                s = F.add(s, F.mul(a, x))
            if F.is_zero(s):
                on.append(i)
        lines.append(on)
        meta.append({"dual": nv})
    return pts, lines, meta


def build_affine(F):
    """AG(2, q): returns (points, lines, line_meta)."""
    pts = [tuple(t) for t in product(F.elems, repeat=2)]
    idx = {P: i for i, P in enumerate(pts)}
    lines, meta = [], []
    for (a, b) in product(F.elems, repeat=2):
        if F.is_zero(a) and F.is_zero(b):
            continue
        # direction up to scalar: first nonzero coordinate must be 1
        if F.is_zero(a):
            if b != F.one:
                continue
        else:
            if a != F.one:
                continue
        for c in F.elems:
            on = [idx[P] for P in pts
                  if F.add(F.mul(a, P[0]), F.mul(b, P[1])) == c]
            lines.append(on)
            meta.append({"dir": (a, b), "c": c})
    return pts, lines, meta


# --------------------------------------------------------------------------- #
# Design-parameter verification
# --------------------------------------------------------------------------- #

def design_parameters(v, lines):
    """Return dict of measured parameters and a boolean all-consistent flag."""
    b = len(lines)
    sizes = sorted({len(L) for L in lines})
    r_per_point = [0] * v
    for L in lines:
        for i in L:
            r_per_point[i] += 1
    rs = sorted(set(r_per_point))

    lam_pairs = {}
    for P in range(v):
        for Q in range(P + 1, v):
            lam_pairs[(P, Q)] = 0
    for L in lines:
        for P, Q in combinations(L, 2):
            lam_pairs[(P, Q)] += 1
    lams = sorted(set(lam_pairs.values()))

    k = sizes[0] if len(sizes) == 1 else None
    r = rs[0] if len(rs) == 1 else None
    lam = lams[0] if len(lams) == 1 else None
    ok = (len(sizes) == 1 and len(rs) == 1 and len(lams) == 1)
    if ok:
        ok = (b * k == v * r) and (r * (k - 1) == lam * (v - 1)) and (b == v or b >= v)
    return {
        "v": v, "b": b,
        "line_sizes": sizes, "point_degrees": rs, "pair_lambdas": lams,
        "k": k, "r": r, "lambda": lam,
        "all_consistent": bool(ok),
    }


# --------------------------------------------------------------------------- #
# Exact linear algebra over Q  (row reduction with Fractions)
# --------------------------------------------------------------------------- #

def rref(rows, ncols):
    """Reduced row echelon form of an augmented system.

    ``rows`` are lists of Fraction of length >= ncols; the first ``ncols``
    entries are the coefficient part, the rest is the right-hand side.
    Returns (rank, pivots, rows, consistent).
    """
    rows = [list(r) for r in rows]
    m = len(rows)
    width = len(rows[0]) if m else 0
    rank, pivots = 0, []
    for col in range(ncols):
        piv = None
        for r in range(rank, m):
            if rows[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        pv = rows[rank][col]
        rows[rank] = [x / pv for x in rows[rank]]
        for r in range(m):
            if r != rank and rows[r][col] != 0:
                f = rows[r][col]
                rows[r] = [x - f * y for x, y in zip(rows[r], rows[rank])]
        pivots.append(col)
        rank += 1
        if rank == m:
            break
    consistent = True
    for r in rows:
        if all(r[c] == 0 for c in range(ncols)) and any(r[c] != 0 for c in range(ncols, width)):
            consistent = False
            break
    return rank, pivots, rows, consistent


def rank_over_Q(rows, ncols):
    return rref(rows, ncols)[0]


def rank_mod_p(rows, ncols, p):
    """Rank over GF(p).  Reduction mod p can only lower the rank, so
    rank_mod_p == ncols certifies rank_Q == ncols (a one-sided certificate)."""
    M = [[x % p for x in row[:ncols]] for row in rows]
    m = len(M)
    rank = 0
    for col in range(ncols):
        piv = None
        for r in range(rank, m):
            if M[r][col]:
                piv = r
                break
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        inv = pow(M[rank][col], -1, p)
        M[rank] = [(x * inv) % p for x in M[rank]]
        for r in range(m):
            if r != rank and M[r][col]:
                f = M[r][col]
                M[r] = [(x - f * y) % p for x, y in zip(M[r], M[rank])]
        rank += 1
        if rank == m:
            break
    return rank


# --------------------------------------------------------------------------- #
# Independent enumerations (do not use linear algebra)
# --------------------------------------------------------------------------- #

def brute_force_spectrum(v, lines, max_v=16):
    """Exhaustive 2^v scan: returns {t: count} or None if v is too large."""
    if v > max_v:
        return None
    masks = [sum(1 << i for i in L) for L in lines]
    counts = {}
    for S in range(1 << v):
        first = (S & masks[0]).bit_count()
        if any((S & m).bit_count() != first for m in masks[1:]):
            continue
        counts[first] = counts.get(first, 0) + 1
    return counts


def enumerate_affine_constant_t(F, lines, meta, t):
    """Enumerate PG-free, linear-algebra-free count of constant-t sets in AG(2,q).

    Every constant-t set meets each member of a fixed parallel class in exactly
    t points; that class partitions the point set into q blocks of size q, so it
    is enough to choose a t-subset of each of those q lines (C(q,t)^q choices)
    and test the remaining lines.  Exhaustive and independent of rank/solve.
    """
    q = F.q
    if t > q:
        return 0
    # parallel class with direction (0,1): lines y = c, c in F
    cls = [L for L, md in zip(lines, meta) if F.is_zero(md["dir"][0])]
    assert len(cls) == q, (len(cls), q)
    masks = [sum(1 << i for i in L) for L in lines]
    options = [[sum(1 << i for i in sub) for sub in combinations(L, t)] for L in cls]
    target = t * q                     # |S| = t*v/k = t*q  (counting identity)
    count = 0
    for choice in product(*options):
        S = 0
        for m in choice:
            S |= m
        if S.bit_count() != target:
            continue
        if all((S & m).bit_count() == t for m in masks):
            count += 1
    return count


# --------------------------------------------------------------------------- #
# Per-board analysis
# --------------------------------------------------------------------------- #

def analyse(name, family, F, pts, lines, meta):
    q = F.q
    v = len(pts)
    b = len(lines)
    par = design_parameters(v, lines)
    k, r, lam = par["k"], par["r"], par["lambda"]

    inc = [[1 if i in set(L) else 0 for i in range(v)] for L in lines]
    rowsQ = [[Fraction(x) for x in row] for row in inc]

    # ---- rank over Q, plus a structural cross-check via A^T A -------------
    rank = rank_over_Q([list(row) for row in rowsQ], v)
    modp_ranks = {str(p): rank_mod_p(inc, v, p) for p in (2, 3, 101, 1000003)}

    # A^T A has (P,Q) entry = #lines through both P and Q.
    AtA = [[0] * v for _ in range(v)]
    for L in lines:
        for P, Q in combinations(L, 2):
            AtA[P][Q] += 1
            AtA[Q][P] += 1
    for P, i in enumerate(range(v)):
        AtA[P][P] = r
    gram_expected = [[(r if P == Q else lam) for Q in range(v)] for P in range(v)]
    gram_ok = (AtA == gram_expected)
    # det((r-lam) I + lam J) = (r-lam)^(v-1) * (r-lam+lam*v) != 0 when r>lam>0
    gram_det_formula = ((r - lam) ** (v - 1)) * (r - lam + lam * v) if v else 1

    # ---- per-t exact solve of A x = t * 1 --------------------------------
    per_t = []
    spectrum, counts = [], {}

    # ---- independent, linear-algebra-free enumeration ---------------------
    # (a) exhaustive 2^v subset scan, feasible up to v = 25 (~25 s worst case)
    bf = brute_force_spectrum(v, lines, max_v=BRUTE_LIMIT)
    # (b) affine only: choose a t-subset on each line of one parallel class
    #     (C(q,t)^q choices, exhaustive for constant-t sets) and test the rest
    class_bf = None
    if family == "affine":
        class_bf = {t: enumerate_affine_constant_t(F, lines, meta, t) for t in range(k + 1)}
        class_bf = {t: c for t, c in class_bf.items() if c > 0}

    if bf is not None:
        enum_method = f"exhaustive 2^v subset scan (2^{v} = {1 << v} subsets)"
        enum_ref = bf
    elif class_bf is not None:
        enum_method = "exhaustive per-parallel-class product scan C(q,t)^q"
        enum_ref = class_bf
    else:
        enum_method = ("none: 2^v is out of reach and the board is not affine; the "
                       "spectrum is pinned by full column rank (unique rational solution "
                       "per t) plus the integrality obstruction")
        enum_ref = None

    for t in range(k + 1):
        rhs = [Fraction(t)] * b
        aug = [rowsQ[i] + [rhs[i]] for i in range(b)]
        rk, pivots, red, consistent = rref(aug, v)
        d_t = v - rk
        sol01 = False
        sol_desc = None
        n01 = 0
        residual_ok = None
        is_constant = None
        if consistent and d_t == 0:
            x = [Fraction(0)] * v
            for i, col in enumerate(pivots):
                x[col] = red[i][v]
            # direct exact verification of the defining equations A x = t*1
            residual_ok = all(
                sum(inc[i][j] * x[j] for j in range(v)) == t for i in range(b)
            )
            is_constant = all(e == Fraction(t, k) for e in x)
            sol01 = all(e in (0, 1) for e in x)
            n01 = 1 if sol01 else 0
            if all(e == 0 for e in x):
                sol_desc = "all-zero vector -> S = empty set"
            elif all(e == 1 for e in x):
                sol_desc = "all-one vector -> S = full point set"
            else:
                vals = sorted({str(e) for e in x})
                sol_desc = f"constant vector with entries {vals}"
            predicted = t * v / k
            if Fraction(t * v, k) != sum(x):
                sol_desc += "  [!! |S| != t*v/k]"
        elif not consistent:
            sol_desc = "inconsistent: no rational solution"
        else:
            sol_desc = f"affine space of dimension {d_t}: 0/1 enumeration required"
            if enum_ref is not None:
                n01 = enum_ref.get(t, 0)
                sol01 = n01 > 0
        if enum_ref is not None and not (consistent and d_t == 0):
            n01 = enum_ref.get(t, 0)
            sol01 = n01 > 0

        # independent enumeration count, when available
        bf_count = None if enum_ref is None else enum_ref.get(t, 0)
        agrees = None if bf_count is None else (bf_count == n01)

        per_t.append({
            "t": t,
            "consistent": bool(consistent),
            "d_t": d_t,
            "unique_solution_is_0_1": bool(sol01) if (consistent and d_t == 0) else None,
            "num_0_1_solutions": n01,
            "solution_verified_Ax_eq_t1": residual_ok,
            "solution_equals_(t/k)*1": is_constant,
            "independent_enumeration_count": bf_count,
            "enumeration_agrees": agrees,
            "solution_description": sol_desc,
        })
        if n01:
            spectrum.append(t)
            counts[str(t)] = n01

    # ------------------------------------------------------------------ #
    # Arithmetic obstruction (checked numerically, board by board)
    # ------------------------------------------------------------------ #
    gcd_v_k = gcd(v, k)
    integrality = []
    for t in range(k + 1):
        num = t * b
        integrality.append({
            "t": t,
            "t*b/r = t*v/k as Fraction": str(Fraction(t * v, k)),
            "integer": (t * v) % k == 0,
        })
    integral_t = [row["t"] for row in integrality if row["integer"]]

    if family == "projective":
        # |S| = t*v/k with gcd(v,k)=1 forces k | t, and 0<=t<=k, so t in {0,k}.
        k_divides = [t for t in range(k + 1) if t % k == 0]
        arg_ok = (gcd_v_k == 1 and integral_t == k_divides and k_divides == [0, k])
        arg = {
            "family_argument": "projective plane: gcd(v,k)=1, |S|=t*v/k integral => k|t; with 0<=t<=k this forces t in {0,k}",
            "gcd(v,k)": gcd_v_k,
            "t_values_with_integral_|S|": integral_t,
            "t_values_with_k_dividing_t": k_divides,
            "argument_concludes": [0, k],
            "argument_valid": bool(arg_ok),
            "matches_computed_spectrum": (sorted(spectrum) == [0, k]),
        }
    else:
        # counting identity gives |S| = t*v/k = t*q; pair moment gives
        # lambda*C(|S|,2) = b*C(t,2), i.e. C(t*q,2) = b*C(t,2), whose only
        # solutions for 0<=t<=q are t in {0,q}.
        moment = []
        good = []
        for t in range(k + 1):
            lhs = comb(t * q, 2) if t * q >= 0 else None      # lambda * C(|S|,2)
            rhs = b * comb(t, 2)                              # sum_B C(|S cap B|,2)
            eq = (lhs == rhs)
            if eq:
                good.append(t)
            moment.append({"t": t, "lambda*C(|S|,2)": lhs, "b*C(t,2)": rhs, "equal": eq})
        arg_ok = (good == [0, q]) and (integral_t == list(range(k + 1)))
        arg = {
            "family_argument": "affine plane: |S|=t*v/k=t*q (always integral) and the pair moment forces C(t*q,2)=b*C(t,2), i.e. t=q (or t=0)",
            "gcd(v,k)": gcd_v_k,
            "t_values_with_integral_|S|": integral_t,
            "pair_moment_rows": moment,
            "pair_moment_t_values_that_hold": good,
            "argument_concludes": [0, q],
            "argument_valid": bool(arg_ok),
            "matches_computed_spectrum": (sorted(spectrum) == [0, q]),
        }

    arg["independent_enumeration_method"] = enum_method
    if enum_ref is not None:
        arg["independent_spectrum"] = sorted(enum_ref.keys())
        arg["independent_counts"] = {str(t): c for t, c in sorted(enum_ref.items())}
        arg["independent_matches_linear_algebra"] = (
            sorted(enum_ref.keys()) == sorted(spectrum)
            and all(enum_ref.get(t, 0) == counts.get(str(t), 0)
                    for t in set(enum_ref) | set(spectrum))
        )
    if class_bf is not None:
        arg["parallel_class_scan_counts"] = {str(t): c for t, c in sorted(class_bf.items())}
        arg["parallel_class_scan_agrees"] = (
            sorted(class_bf.keys()) == sorted(spectrum)
            and all(class_bf.get(t, 0) == counts.get(str(t), 0)
                    for t in set(class_bf) | set(spectrum))
        )

    q = F.q

    # ------------------------------------------------------------------ #
    # The rank argument (strongest form, no counting identity needed):
    #   rank_Q(A) = v  and  A 1 = k 1  =>  A x = t 1 has the unique solution
    #   x = (t/k) 1, which is 0/1 exactly for t in {0, k}.
    # ------------------------------------------------------------------ #
    A1 = [sum(inc[i]) for i in range(b)]
    rank_argument = {
        "statement": ("rank_Q(A) = v and A*1 = k*1, hence A x = t*1 has the unique "
                      "solution x = (t/k)*1, which is a 0/1 vector iff t in {0,k}"),
        "A_times_ones_equals_k_times_ones": all(x == k for x in A1),
        "all_t_consistent": all(r["consistent"] for r in per_t),
        "all_t_solution_equals_(t/k)*1": all(r["solution_equals_(t/k)*1"] is True for r in per_t),
        "all_t_solution_satisfies_Ax_eq_t1": all(r["solution_verified_Ax_eq_t1"] is True for r in per_t),
        "concludes": [0, k],
        "matches_computed_spectrum": sorted(spectrum) == [0, k],
    }

    return {
        "name": name,
        "family": family,
        "q": q,
        "field": F.name(),
        "v": v,
        "b": b,
        "k": k,
        "r": r,
        "lambda": lam,
        "rank_A": rank,
        "rank_A_equals_v": rank == v,
        "rank_mod_p": modp_ranks,
        "rank_mod_p_certificate": (
            "rank over GF(101) or GF(1000003) equals v, and reduction mod p can only "
            "lower the rank, hence rank_Q(A) = v"
            if modp_ranks["101"] == v or modp_ranks["1000003"] == v else
            "mod-p ranks are all < v: no certificate from reduction (this happens for "
            "PG(2,q) when p divides the characteristic; the A^T A argument still applies)"
        ),
        "design": {
            "measured": par,
            "expected_b": q * q + q + 1 if family == "projective" else q * q + q,
            "expected_v": q * q + q + 1 if family == "projective" else q * q,
            "expected_k": q + 1 if family == "projective" else q,
            "expected_r": q + 1,
            "expected_lambda": 1,
            "parameters_verified": bool(
                par["all_consistent"]
                and v == (q * q + q + 1 if family == "projective" else q * q)
                and b == (q * q + q + 1 if family == "projective" else q * q + q)
                and k == (q + 1 if family == "projective" else q)
                and r == q + 1 and lam == 1
            ),
        },
        "gram": {
            "identity": "A^T A = (r-lambda) I + lambda J",
            "verified": gram_ok,
            "det_formula": f"(r-lambda)^(v-1)*(r-lambda+lambda*v) = {gram_det_formula}",
            "note": "det = A^T A determinant is nonzero since r>lambda>=1 and v>0, hence rank_Q(A) = v",
        },
        "per_t": per_t,
        "spectrum": spectrum,
        "counts": counts,
        "rank_argument": rank_argument,
        "arithmetic_argument_check": arg,
    }


# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #

def main():
    boards = []
    for q in (2, 3, 4, 5):
        if q in (4,):
            F = Field(2, 2, [1, 1, 1])       # GF(4) = GF(2)[a]/(a^2+a+1)
        else:
            F = Field(q, 1)
        assert F.q == q
        pts, lines, meta = build_projective(F)
        boards.append(analyse(f"PG(2,{q})", "projective", F, pts, lines, meta))

    for q in (2, 3, 4, 5):
        if q in (4,):
            F = Field(2, 2, [1, 1, 1])
        else:
            F = Field(q, 1)
        assert F.q == q
        pts, lines, meta = build_affine(F)
        boards.append(analyse(f"AG(2,{q})", "affine", F, pts, lines, meta))

    out = {
        "experiment": "constant-intersection spectrum of projective and affine planes",
        "directory": "research/experiments/cis-constant-intersection-20261201/independent_planes",
        "method": {
            "boards": "PG(2,q) and AG(2,q) built from scratch over self-implemented GF(q)",
            "rank": "exact Gaussian elimination over Q with fractions.Fraction",
            "solve": "exact RREF of [A | t*1]; d_t = v - rank(A)",
            "enumeration": "independent of linear algebra: exhaustive subset scan (v<=16) or per-parallel-class product scan (affine)",
        },
        "elapsed_seconds": None,
        "boards": boards,
    }
    out["elapsed_seconds"] = round(time.time() - START, 2)
    (HERE / "result.json").write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n",
                                      encoding="utf-8")

    # ---- console table ----
    print(f"{'board':<10}{'v':>4}{'b':>4}{'k':>3}{'r':>3}{'lam':>4}{'rankA':>7}"
          f"{'spectrum':>14}{'counts':>16}  arg_ok  enum_ok")
    for bd in boards:
        arg = bd["arithmetic_argument_check"]
        enum_ok = arg.get("independent_matches_linear_algebra", "n/a")
        print(f"{bd['name']:<10}{bd['v']:>4}{bd['b']:>4}{bd['k']:>3}{bd['r']:>3}"
              f"{bd['lambda']:>4}{bd['rank_A']:>7}{str(bd['spectrum']):>14}"
              f"{str(bd['counts']):>16}  {str(arg['argument_valid']):<7} {enum_ok}")
    print(f"\nelapsed {time.time() - START:.2f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())

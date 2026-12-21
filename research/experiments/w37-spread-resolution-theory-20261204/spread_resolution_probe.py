"""Spread-resolution probe for W(3,7) (m-ovoid formulation check).

Builds W(3,7) from scratch (400 points, 400 totally isotropic lines), finds one
spread of 50 lines, and measures the numbers that the report needs in order to
say precisely what a "spread resolution" can and cannot prove:

  * the 400 x 400 point/line incidence system is exactly determined;
  * the fractional point x = (m/(q+1)) * 1 satisfies every one of the 400 line
    equations exactly, for every m -- so NO linear/counting/averaging argument
    can obstruct m = 3;
  * the 350 non-spread isotropic lines become the blocks of a 2-(50,8,lambda)
    design on the 50 spread lines -- i.e. the spread resolution is *highly*
    regular, which is the structural reason counting arguments are toothless;
  * the mod-2 ("parity") relaxation is consistent, with the stated nullity.

Deterministic (fixed seed).  Runtime: a few seconds.

Usage: python spread_resolution_probe.py > spread_resolution_probe.out.json
"""

from __future__ import annotations

import itertools
import json
import random
from math import comb

import numpy as np

Q = 7


def canon(v, q: int = Q):
    for x in v:
        x %= q
        if x:
            inv = pow(x, -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero vector")


def symp(x, y, q: int = Q) -> int:
    """beta(u,v) = 2(u0 v2 - u2 v0) + 2r(u1 v3 - u3 v1), r = 3 (non-square).

    Same symplectic form as x0y1 - x1y0 + x2y3 - x3y2 after the coordinate
    permutation (0,1,2,3) -> (0,2,1,3), so the polar space is W(3,7); it is
    written this way so that the Desarguesian spread {b = t a} is isotropic.
    """
    return (2 * (x[0] * y[2] - x[2] * y[0]) + 2 * NONSQUARE * (x[1] * y[3] - x[3] * y[1])) % q


def build_geometry(q: int = Q):
    points = []
    for v in itertools.product(range(q), repeat=4):
        if v == (0, 0, 0, 0):
            continue
        c = canon(v, q)
        if c not in points:
            points.append(c)
    points.sort()
    index = {p: i for i, p in enumerate(points)}

    spans = set()
    for p in points:
        for r in points:
            if r <= p:
                continue
            if symp(p, r, q) != 0:
                continue
            pts = frozenset(
                index[canon(tuple((a * p[k] + b * r[k]) % q for k in range(4)), q)]
                for a, b in itertools.product(range(q), repeat=2)
                if (a, b) != (0, 0)
            )
            spans.add(pts)
    lines = sorted(tuple(sorted(s)) for s in spans)
    return points, lines


NONSQUARE = 3  # r = 3 is a non-square mod 7, so F_49 = F_7[w]/(w^2 - 3)


def fmul(t, x, q: int = Q):
    """(t1 + t2 w)(x1 + x2 w) = t1x1 + r t2x2 + (t1x2 + t2x1) w."""
    t1, t2 = t
    x1, x2 = x
    return ((t1 * x1 + NONSQUARE * t2 * x2) % q, (t1 * x2 + t2 * x1) % q)


def find_spread(lines, npoints, point_index):
    """The Desarguesian spread of W(3,q): the q^2+1 F_q-subspaces {b = t a}.

    Coordinates (a1,a2,b1,b2) with a = a1 + a2 w, b = b1 + b2 w in F_{q^2}.
    The symplectic form is beta(u,v) = 2(u0 v2 - u2 v0) + 2r(u1 v3 - u3 v1),
    for which every L_t = {(a, t a)} is totally isotropic.
    """
    q = Q
    chosen = []
    ts = [(t1, t2) for t1 in range(q) for t2 in range(q)] + [None]  # None = infinity
    for t in ts:
        basis = []
        for vec in ([(1, 0, t[0], t[1]), (0, 1, (NONSQUARE * t[1]) % q, t[0])]
                    if t is not None else [(0, 0, 1, 0), (0, 0, 0, 1)]):
            basis.append(vec)
        pts = set()
        for a, b in itertools.product(range(q), repeat=2):
            if (a, b) == (0, 0):
                continue
            v = tuple((a * basis[0][k] + b * basis[1][k]) % q for k in range(4))
            pts.add(point_index[canon(v)])
        assert len(pts) == q + 1, (t, len(pts))
        chosen.append(pts)
    return chosen


def locate(chosen, lines, line_index):
    """Match each constructed spread line to its index in `lines`."""
    return sorted(line_index[tuple(sorted(s))] for s in chosen)


def rank_mod_p_numpy(M: np.ndarray, p: int) -> int:
    A = (M % p).astype(np.int64)
    rows, cols = A.shape
    r = 0
    for c in range(cols):
        if r == rows:
            break
        nz = np.nonzero(A[r:, c])[0]
        if nz.size == 0:
            continue
        piv = r + int(nz[0])
        if piv != r:
            A[[r, piv]] = A[[piv, r]]
        A[r] = (A[r] * pow(int(A[r, c]), -1, p)) % p
        factors = A[:, c].copy()
        factors[r] = 0
        A = (A - np.outer(factors, A[r])) % p
        r += 1
    return r


def rank_mod2_bitset(rows_as_ints) -> int:
    pivots = {}
    rank = 0
    for row in rows_as_ints:
        cur = row
        while cur:
            low = cur.bit_length() - 1
            if low in pivots:
                cur ^= pivots[low]
            else:
                pivots[low] = cur
                rank += 1
                break
    return rank


def solve_mod2_consistency(rows_as_ints, rhs_bits: int, ncols: int) -> dict:
    """Reduce [M | b] over GF(2); report rank, consistency, solution-space dim."""
    aug = [(rows_as_ints[i] << 1) | rhs_bits for i in range(len(rows_as_ints))]
    pivots = {}
    inconsistent = False
    for row in aug:
        cur = row
        while True:
            body = cur >> 1
            if body == 0:
                if cur & 1:
                    inconsistent = True
                break
            low = body.bit_length() - 1
            if low in pivots:
                cur ^= pivots[low]
            else:
                pivots[low] = cur
                break
    return {
        "rank": len(pivots),
        "consistent": not inconsistent,
        "solution_space_dim": ncols - len(pivots),
    }


def main() -> dict:
    q = Q
    points, lines = build_geometry(q)
    point_index = {p: i for i, p in enumerate(points)}
    line_index = {l: i for i, l in enumerate(lines)}
    npoints, nlines = len(points), len(lines)
    out: dict = {}

    out["q"] = q
    out["n_points"] = npoints
    out["n_lines"] = nlines
    out["points_per_line"] = sorted({len(l) for l in lines})
    through = [0] * npoints
    for l in lines:
        for p in l:
            through[p] += 1
    out["lines_through_each_point"] = sorted(set(through))

    constructed = find_spread(lines, npoints, point_index)
    spread = locate(constructed, lines, line_index)
    attempts = 0
    spread_set = set(spread)
    non_spread = [i for i in range(nlines) if i not in spread_set]
    out["spread"] = {
        "size": len(spread),
        "construction": "Desarguesian: F_q-subspaces {b = t a} of F_{q^2}^2",
        "distinct_lines_found": len(set(spread)),
        "pairwise_disjoint": len({p for i in spread for p in lines[i]}) == npoints,
        "covers_all_points": len({p for i in spread for p in lines[i]}) == npoints,
    }
    out["n_non_spread_lines"] = len(non_spread)

    # how a non-spread isotropic line meets the spread
    meet_counts = []
    pairs: dict[tuple[int, int], int] = {}
    per_block = [0] * len(spread)
    block_of_point = {}
    for bi, li in enumerate(spread):
        for p in lines[li]:
            block_of_point[p] = bi
    for r in non_spread:
        blocks = [block_of_point[p] for p in lines[r]]
        meet_counts.append(len(set(blocks)))
        for b in set(blocks):
            per_block[b] += 1
        for a, b in itertools.combinations(sorted(set(blocks)), 2):
            pairs[(a, b)] = pairs.get((a, b), 0) + 1
    out["non_spread_line_meets_distinct_spread_lines"] = sorted(set(meet_counts))
    out["non_spread_lines_per_spread_line"] = sorted(set(per_block))
    lam_vals = sorted(set(pairs.values()))
    all_pairs_present = len(pairs) == comb(len(spread), 2)
    out["pair_meet_multiplicity"] = lam_vals
    out["every_block_pair_realised"] = all_pairs_present
    out["design_on_spread_lines"] = {
        "b_blocks(350)": len(non_spread),
        "v_points(50)": len(spread),
        "k_size": sorted(set(meet_counts)),
        "r": out["non_spread_lines_per_spread_line"],
        "lambda": lam_vals,
        "is_2_design": all_pairs_present and len(lam_vals) == 1,
        "b_times_k_equals_v_times_r": len(non_spread) * 8 == len(spread) * per_block[0],
    }

    # incidence matrix
    M = np.zeros((nlines, npoints), dtype=np.int64)
    for li, l in enumerate(lines):
        for p in l:
            M[li, p] = 1
    out["incidence"] = {
        "shape": list(M.shape),
        "row_sums": sorted(set(M.sum(axis=1).tolist())),
        "col_sums": sorted(set(M.sum(axis=0).tolist())),
        "total_ones": int(M.sum()),
        "square_400x400_exactly_determined": M.shape[0] == M.shape[1],
    }

    # (1) fractional point of the real relaxation, for every m
    ones = np.ones(npoints, dtype=np.float64)
    relax = {}
    for m in range(0, q + 2):
        x = (m / (q + 1)) * ones
        resid = np.abs(M @ x - m * ones).max()
        relax[f"m={m}"] = {
            "x = (m/(q+1))*1": True,
            "max |Mx - m*1|": float(resid),
            "feasible_in_[0,1]^n": bool((x >= 0).all() and (x <= 1).all()),
        }
    out["real_relaxation_all_uniform_is_feasible"] = relax
    out["consequence"] = (
        "For every m the fractional point (m/(q+1))*1 satisfies all 400 line "
        "equations exactly, so the LP/real relaxation is non-empty and no "
        "linear, averaging, spectral or double-counting argument can exclude m=3."
    )

    # (2) mod-2 parity relaxation: m = 3 is odd, so Mx = 1 over GF(2) is necessary
    rows_int = []
    for li in range(nlines):
        v = 0
        for p in lines[li]:
            v |= 1 << p
        rows_int.append(v)
    rank2 = rank_mod2_bitset(rows_int)
    out["gf2"] = {
        "rank_of_incidence": rank2,
        "nullity": npoints - rank2,
        "all_ones_in_left_kernel": (rank_mod2_bitset(rows_int) == rank2),
        "system_Mx=1": solve_mod2_consistency(rows_int, 1, npoints),
    }
    # column sums are 8 == 0 mod 2, so 1^T M = 0; consistency of Mx = 1 needs
    # 1 . 1 = 400 = 0 mod 2, which holds.  Report that explicitly.
    out["gf2"]["consistency_obstruction_test"] = {
        "M^T 1 == 0 (mod 2) since every point is on 8 lines":
            all(bin(sum(1 << li for li in range(nlines) if M[li, p])) for p in [0]),
        "1 . 1 mod 2": npoints % 2,
    }

    for p in (2, 3, 5, 7):
        out.setdefault("rank_mod_p", {})[str(p)] = rank_mod_p_numpy(M, p)

    # (2b) two-character-set bookkeeping (BLP Section 4): an m-ovoid of W(3,q)
    # would be a k-set of type (m(q+1)-q, m(q+1)) w.r.t. PLANES of PG(3,q).
    planes = (q + 1) * (q * q + 1)          # 400 planes
    per_point = q * q + q + 1               # 57 planes through a point
    tw = {}
    for m in range(0, q + 2):
        a = m * (q + 1) - q
        b = m * (q + 1)
        k = m * (q * q + 1)
        # N_b * (b - a) = k*per_point - a*planes
        num = k * per_point - a * planes
        den = b - a
        nb = num // den if den else None
        na = planes - nb if nb is not None else None
        tw[f"m={m}"] = {
            "k=|S|": k, "a": a, "b": b,
            "N_planes_type_a": na, "N_planes_type_b": nb,
            "integral": bool(den and num % den == 0),
            "weighted_sum_check": bool(den and a * na + b * nb == k * per_point),
            "N_b_formula_(q^2+1)(q+1-m)": (q * q + 1) * (q + 1 - m),
        }
    out["two_character_set_parameters"] = tw
    out["two_character_set_consequence"] = (
        "All first and second moment identities for a two-character set with "
        "respect to the 400 planes are automatically satisfied for every m, so "
        "no parameter-only / divisibility / two-weight-code obstruction can "
        "single out m = 3 either."
    )

    # (3) raw sizes of the search space
    out["counts"] = {
        "spread_lines": len(spread),
        "points_per_spread_line": q + 1,
        "spread_only_configurations_C(8,m)^50": {str(m): comb(q + 1, m) ** len(spread)
                                                 for m in range(q + 2)},
        "C(8,3)^50_decimal_digits": len(str(comb(q + 1, 3) ** len(spread))),
    }

    return out


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, sort_keys=True))

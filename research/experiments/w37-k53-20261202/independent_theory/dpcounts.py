"""Double-plane incidence counts in W(3,q) and the resulting double-counting
constraints on a hypothetical 53-point blocking set of W(3,7).

Computed exactly:

  N1(P)   = # of double planes D(x,y) containing the point P
          = q(q+1)(2q^2+q+1)/2                (PROVED, formula verified here)
  Nline(l)= # of double planes containing the line l
          = q(q+1)(2q+1)/2                    (PROVED, formula verified here)
  N2      = # of double planes containing a given collinear / non-collinear
            pair of points (two values, by 2-transitivity of Sp(4,q) on each
            class of pairs -- checked on samples)
  N3      = same for a few representative triples (3 collinear, 2+1, general)

and the moment constraints

  sum_D |C n D| = |C| * N1 ,
  sum_D C(|C n D|,2) = sum_{pairs in C} N2 <= (#pairs in C) * max N2 ,
  sum_D C(|C n D|,3) = sum_{triples in C} N3 .

Usage: python dpcounts.py
"""
from __future__ import annotations

import itertools
import json
import time


def build(q):
    from gq import Board
    B = Board(q)
    perp = [0] * B.np
    for p in range(B.np):
        m, pl = 0, []
        pp = B.pts[p]
        for i in range(B.np):
            if B.B(pp, B.pts[i]) == 0:
                m |= 1 << i
                pl.append(i)
        perp[p] = m
    # all double planes, keyed by collinear pair
    dps, seen = [], set()
    for L in B.lines:
        for a, b in itertools.combinations(L, 2):
            if (a, b) in seen:
                continue
            seen.add((a, b))
            dps.append(((a, b), perp[a] | perp[b]))
    return B, perp, dps


def counts(q, verbose=True):
    t0 = time.time()
    B, perp, dps = build(q)
    t_build = time.time() - t0
    nD = len(dps)
    R = {"q": q, "n_points": B.np, "n_lines": B.nl, "n_double_planes": nD,
         "expected_pairs": B.nl * q * (q + 1) // 2,
         "size_of_D": q * q + 2 * q + 1, "build_seconds": round(t_build, 2)}
    R["n_double_planes_formula"] = B.nl * q * (q + 1) // 2
    assert nD == R["n_double_planes_formula"]

    # ---- N1: double planes through a point
    cnt1 = [0] * B.np
    for _, m in dps:
        x = m
        while x:
            low = x & -x
            cnt1[low.bit_length() - 1] += 1
            x ^= low
    R["N1_point_values"] = sorted(set(cnt1))
    R["N1_point_formula"] = q * (q + 1) * (2 * q * q + q + 1) // 2
    R["N1_point_ok"] = (R["N1_point_values"] == [R["N1_point_formula"]])
    R["sum_over_points_N1"] = sum(cnt1)
    R["nD_times_D"] = nD * (2 * q * q + q + 1)
    R["identity_point"] = (sum(cnt1) == R["nD_times_D"])

    # ---- Nline: double planes through a (GQ) line
    Lmask = [0] * B.nl
    for li, L in enumerate(B.lines):
        m = 0
        for p in L:
            m |= 1 << p
        Lmask[li] = m
    # lines contained in a double plane D(a,b) are exactly those through a or b
    cntl = [0] * B.nl
    for (a, b), _m in dps:
        for li in set(B.through[a]) | set(B.through[b]):
            cntl[li] += 1
    R["Nline_values"] = sorted(set(cntl))
    R["Nline_formula"] = q * (q + 1) * (2 * q + 1) // 2
    R["Nline_ok"] = (R["Nline_values"] == [R["Nline_formula"]])
    R["sum_over_lines_Nline"] = sum(cntl)
    R["nD_times_lines_in_D"] = nD * (2 * q + 1)
    R["identity_line"] = (sum(cntl) == R["nD_times_lines_in_D"])

    # ---- N2 for a collinear and a non-collinear pair
    def n2(p, r):
        m = (1 << p) | (1 << r)
        return sum(1 for _, dm in dps if dm & m == m)

    col_pair = tuple(B.lines[0][:2])
    ncol_pair = None
    for p in range(B.np):
        for r in range(p + 1, B.np):
            if B.B(B.pts[p], B.pts[r]) != 0:
                ncol_pair = (p, r)
                break
        if ncol_pair:
            break
    n2c = n2(*col_pair)
    n2n = n2(*ncol_pair)
    # sample check: constancy within each class
    samp = []
    for i in range(0, B.nl, max(1, B.nl // 7)):
        samp.append(n2(*tuple(B.lines[i][:2])))
    R["N2_collinear"] = n2c
    R["N2_noncollinear"] = n2n
    R["N2_collinear_sample"] = sorted(set(samp))
    R["N2_classes_well_defined"] = (len(set(samp)) == 1)
    R["N2_repr"] = {"collinear": list(col_pair), "noncollinear": list(ncol_pair)}
    n_pairs = B.np * (B.np - 1) // 2
    n_col = nD
    n_ncol = n_pairs - n_col
    R["n_collinear_pairs"] = n_col
    R["n_noncollinear_pairs"] = n_ncol
    R["identity_pairs"] = {
        "lhs": n_col * n2c + n_ncol * n2n,
        "rhs": nD * ((2 * q * q + q + 1) * (2 * q * q + q)) // 2,
    }
    R["identity_pairs"]["ok"] = (R["identity_pairs"]["lhs"] ==
                                 R["identity_pairs"]["rhs"])
    R["N2_average_over_all_pairs"] = round(
        R["identity_pairs"]["rhs"] / n_pairs, 4)

    # ---- N3 for representative triples
    L0 = B.lines[0]
    trip_col = tuple(L0[:3])
    trip_2p1 = tuple(L0[:2]) + (ncol_pair[0] if ncol_pair[0] not in L0
                                else ncol_pair[1],)
    # general position: no three collinear
    trip_gen = None
    for p, r, s in itertools.combinations(range(min(B.np, 40)), 3):
        if (B.B(B.pts[p], B.pts[r]) != 0 and B.B(B.pts[p], B.pts[s]) != 0
                and B.B(B.pts[r], B.pts[s]) != 0):
            trip_gen = (p, r, s)
            break

    def n3(t):
        m = 0
        for p in t:
            m |= 1 << p
        return sum(1 for _, dm in dps if dm & m == m)

    R["N3"] = {}
    for name, t in (("three_collinear", trip_col), ("two_plus_one", trip_2p1),
                    ("general_position", trip_gen)):
        if t is None:
            R["N3"][name] = None
            continue
        R["N3"][name] = {"triple": list(t), "value": n3(t)}

    # ---- the 53-set moment constraints (q = 7 only)
    if q == 7:
        T = 53
        n_D = nD
        S = T * R["N1_point_formula"]
        R["k53"] = {
            "sum_cD": S,
            "mean_cD": round(S / n_D, 4),
            "n_pairs_in_C": T * (T - 1) // 2,
            "N2_collinear": n2c, "N2_noncollinear": n2n,
            "N2_average_all_pairs": R["N2_average_over_all_pairs"],
            "mean_floor": S // n_D,
            "remainder": S - (S // n_D) * n_D,
        }
        # convexity lower bound on sum_D C(c_D,2) with a cap theta
        def lb_moment2(theta, r=2):
            lo = 0
            # as equal as possible, then raise the smallest entries
            base = S // n_D
            rem = S - base * n_D
            # feasible only if base+1 <= theta
            if base + (1 if rem else 0) > theta:
                # cap binding: put theta on as many as possible
                hi = theta
                cnt_hi = S // hi
                rest = S - cnt_hi * hi
                vals = [hi] * cnt_hi + ([rest] if rest else [])
                vals += [0] * (n_D - len(vals))
            else:
                vals = [base + 1] * rem + [base] * (n_D - rem)
            return sum(v * (v - 1) // 2 for v in vals)

        def ub_moment2(a):
            return a * n2c + (T * (T - 1) // 2 - a) * n2n

        R["k53"]["lb_moment2"] = {str(th): lb_moment2(th)
                                  for th in (15, 20, 23, 30, 39, 45, 46, 53)}
        amin = 24   # sum_L C(j_L,2) >= sum_L (j_L - 1) = 53*8 - 400
        R["k53"]["ub_moment2"] = {
            "at_a_min_24": ub_moment2(amin),
            "at_a_max_1378": ub_moment2(T * (T - 1) // 2),
            "min_over_a": min(ub_moment2(a) for a in range(amin, T * (T - 1) // 2 + 1)),
            "argmin_a": min(range(amin, T * (T - 1) // 2 + 1), key=ub_moment2),
        }
        R["k53"]["verdict_moment2"] = (
            "contradiction" if R["k53"]["ub_moment2"]["min_over_a"]
            < R["k53"]["lb_moment2"]["46"] else "no contradiction")
        # which cap would be needed
        need = R["k53"]["ub_moment2"]["min_over_a"]
        th = 53
        while th > 0 and lb_moment2(th) > need:
            th -= 1
        R["k53"]["cap_needed_for_contradiction"] = th + 1
    R["seconds"] = round(time.time() - t0, 2)
    return R


def main():
    OUT = {}
    for q in (3, 5, 7):
        R = counts(q)
        OUT[f"q{q}"] = R
        print(f"=== q = {q} ===")
        for k in ("n_double_planes", "N1_point_values", "N1_point_formula",
                  "N1_point_ok", "identity_point", "Nline_values",
                  "Nline_formula", "Nline_ok", "identity_line",
                  "N2_collinear", "N2_noncollinear", "N2_classes_well_defined",
                  "identity_pairs", "N2_average_over_all_pairs", "N3",
                  "k53", "seconds"):
            if k in R:
                print(f"  {k}: {json.dumps(R[k], default=str)[:400]}")
        print(flush=True)
    with open("dpcounts.json", "w", encoding="utf-8") as fh:
        json.dump(OUT, fh, indent=1)
    print("wrote dpcounts.json")


if __name__ == "__main__":
    main()

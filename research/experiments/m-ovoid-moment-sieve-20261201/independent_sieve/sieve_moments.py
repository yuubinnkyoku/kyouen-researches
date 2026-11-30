#!/usr/bin/env python3
"""General necessary-condition sieve for m-ovoids of W(3,q), from plane-intersection moments.

Everything is exact: integers via math.comb, quotients via fractions.Fraction.

Derivation (see SUMMARY.md for the prose version):

  W(3,q) is the polar space of a symplectic polarity of PG(3,q) (q odd here).
  |P| = (q+1)(q^2+1) = q^3+q^2+q+1 ; #generators = (q+1)(q^2+1) ;
  #planes of PG(3,q) = Pi = (q^4-1)/(q-1) = (q+1)(q^2+1).
  The polarity is a correlation, so the Pi planes are exactly {p^perp : p a point},
  each plane having a unique pole; hence the *multiset* of plane intersections is
  determined as soon as the values for p in S and p not in S are known.

  For p in S: p^perp = union of the q+1 generators through p (they partition p^perp\{p}),
    each generator holding exactly m points of S  =>  |S cap p^perp| = 1+(q+1)(m-1) =: k1.
  For p not in S: same partition, p itself not in S  =>  |S cap p^perp| = m(q+1) =: k2.

  So with a = |S| = m(q^2+1), the plane-intersection multiset is
      { k1  (a times),  k2  (Pi-a times) }.

  Moments: M_j = a*C(k1,j) + (Pi-a)*C(k2,j)  (j = 1..4).
  Independent evaluation of M_j by counting (j-subset, plane) incidences:
      j=1: M_1 = |S| (q^2+q+1)                    -- planes through a point
      j=2: M_2 = C(|S|,2) (q+1)                   -- planes through a line
      j=3: M_3 = C(|S|,3) + q*t3                  -- collinear triples get q+1 planes
      j=4: M_4 = #coplanar 4-subsets (counted with multiplicity) =: C4
  Hence t3 = (M_3 - C(|S|,3))/q must be a non-negative integer, and it must be at
  least the number of collinear triples forced by the generators, Pi*C(m,3).
"""

from fractions import Fraction
from math import comb
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
Q_GRID = [3, 5, 7, 9, 11, 13, 17]


# ---------------------------------------------------------------- basic counts
def pi_planes(q):
    """#planes of PG(3,q) = (q^4-1)/(q-1)."""
    assert (q ** 4 - 1) % (q - 1) == 0
    return (q ** 4 - 1) // (q - 1)


def check_counts(q):
    """The plane count has three forms that must agree; also the line count."""
    N = pi_planes(q)
    assert N == q ** 3 + q ** 2 + q + 1, q
    assert N == (q + 1) * (q ** 2 + 1), q
    return {
        "q": q,
        "Pi": N,
        "Pi_from_q4": (q ** 4 - 1) // (q - 1),
        "Pi_cubic": q ** 3 + q ** 2 + q + 1,
        "Pi_prod": (q + 1) * (q ** 2 + 1),
        "points_W3q": (q + 1) * (q ** 2 + 1),
        "generators": (q + 1) * (q ** 2 + 1),
        "all_lines_PG": (q ** 2 + 1) * (q ** 2 + q + 1),
        "planes_through_point": q ** 2 + q + 1,
        "planes_through_line": q + 1,
        "plane_size": q ** 2 + q + 1,
    }


# --------------------------------------------------------------------- the sieve
def sieve_record(q, m):
    """All sieve quantities for a single (q, m), exact."""
    N = pi_planes(q)                       # Pi
    n = m * (q ** 2 + 1)                   # |S|
    a = n                                  # planes of the "heavy" type
    k1 = 1 + (q + 1) * (m - 1)             # p in S
    k2 = m * (q + 1)                       # p not in S
    plane_size = q ** 2 + q + 1

    # Structural feasibility of the multiset itself.  NB: the k2 type is empty when
    # a = N (m = q+1, i.e. S = all points, the trivial m-ovoid), so k2 only has to
    # be a legal plane-intersection size when at least one such plane exists.
    struct_ok = (
        0 <= a <= N
        and k1 >= 0
        and k1 <= plane_size
        and (N == a or k2 <= plane_size)
    )

    M1 = a * comb(k1, 1) + (N - a) * comb(k2, 1)
    M2 = a * comb(k1, 2) + (N - a) * comb(k2, 2)
    M3 = a * comb(k1, 3) + (N - a) * comb(k2, 3)
    M4 = a * comb(k1, 4) + (N - a) * comb(k2, 4)

    # ---- j = 1, 2 : the two identities that must hold identically
    e1 = M1 - n * (q ** 2 + q + 1)
    e2 = M2 - comb(n, 2) * (q + 1)

    # ---- j = 3
    t3 = Fraction(M3 - comb(n, 3), q)              # exact rational
    forced3 = N * comb(m, 3)                       # collinear triples forced by generators
    # rigorous *upper* bound on t3 : generators contribute Pi*C(m,3) exactly, the
    # remaining collinear triples live on the q^2(q^2+1) non-isotropic lines, whose
    # point counts x_L satisfy sum x_L = m*q^2*(q^2+1) and 0 <= x_L <= q+1.
    n_noniso = (q ** 2) * (q ** 2 + 1)
    sum_noniso = m * (q ** 2) * (q ** 2 + 1)
    assert n * (q ** 2 + q + 1) - m * N == sum_noniso
    full, rem = divmod(sum_noniso, q + 1)
    ub_noniso = full * comb(q + 1, 3) + comb(rem, 3)
    ub3 = forced3 + ub_noniso
    # crude combinatorial ceiling
    t3_ceiling = comb(n, 3)

    # ---- j = 4
    C4 = M4
    forced4 = N * (comb(m, 4) + comb(m, 3) * (n - m))   # >= coplanar 4-subsets forced
    upper4 = comb(n, 4)

    t3_int = t3.denominator == 1
    lb3_ok = (t3 >= forced3)
    ub3_ok = (t3 <= ub3)
    lb4_ok = (C4 >= forced4)
    ub4_ok = (C4 <= upper4)

    flags = []
    if not struct_ok:
        flags.append("plane_intersection_multiset_infeasible")
    if e1 != 0:
        flags.append("M1_identity_failed")
    if e2 != 0:
        flags.append("M2_identity_failed")
    if not t3_int:
        flags.append("t3_not_integer")
    if t3 < 0:
        flags.append("t3_negative")
    if not lb3_ok:
        flags.append("t3_below_forced_generator_triples")
    if not ub3_ok:
        flags.append("t3_above_rigorous_upper_bound")
    if not lb4_ok:
        flags.append("C4_below_forced_coplanar_lower_bound")
    if not ub4_ok:
        flags.append("C4_above_trivial_upper_bound")

    return {
        "q": q,
        "m": m,
        "n_S": n,
        "Pi": N,
        "a_heavy_planes": a,
        "k1": k1,
        "k2": k2,
        "plane_size": plane_size,
        "M1": M1,
        "M2": M2,
        "M3": M3,
        "M1_identity_residual": e1,
        "M2_identity_residual": e2,
        "t3": f"{t3.numerator}/{t3.denominator}" if not t3_int else str(t3.numerator),
        "t3_exact": [t3.numerator, t3.denominator],
        "t3_int": t3.numerator if t3_int else None,
        "t3_integral": bool(t3_int),
        "t3_forced_lower": forced3,
        "t3_upper_bound": ub3,
        "t3_lower_bound_ok": bool(lb3_ok),
        "t3_upper_bound_ok": bool(ub3_ok),
        "C4": C4,
        "C4_forced_lower": forced4,
        "C4_upper_trivial": upper4,
        "C4_lower_bound_ok": bool(lb4_ok),
        "C4_upper_bound_ok": bool(ub4_ok),
        "flags": flags,
    }


def run_grid():
    records = []
    keyed = {}
    for q in Q_GRID:
        for m in range(1, q + 2):
            rec = sieve_record(q, m)
            records.append(rec)
            keyed[f"q={q},m={m}"] = {
                "q": q,
                "m": m,
                "t3": rec["t3"],
                "t3_integral": rec["t3_integral"],
                "t3_lower_bound_ok": rec["t3_lower_bound_ok"],
                "C4": rec["C4"],
                "C4_lower_bound_ok": rec["C4_lower_bound_ok"],
                "flags": rec["flags"],
                "details": {
                    "n_S": rec["n_S"],
                    "Pi": rec["Pi"],
                    "a_heavy_planes": rec["a_heavy_planes"],
                    "k1": rec["k1"],
                    "k2": rec["k2"],
                    "M1": rec["M1"],
                    "M2": rec["M2"],
                    "M3": rec["M3"],
                    "M1_identity_residual": rec["M1_identity_residual"],
                    "M2_identity_residual": rec["M2_identity_residual"],
                    "t3_exact_num_den": rec["t3_exact"],
                    "t3_int": rec["t3_int"],
                    "t3_forced_lower": rec["t3_forced_lower"],
                    "t3_upper_bound": rec["t3_upper_bound"],
                    "t3_upper_bound_ok": rec["t3_upper_bound_ok"],
                    "C4_forced_lower": rec["C4_forced_lower"],
                    "C4_upper_trivial": rec["C4_upper_trivial"],
                    "C4_upper_bound_ok": rec["C4_upper_bound_ok"],
                },
            }
    flagged = sorted(
        (r["q"], r["m"]) for r in records if r["flags"]
    )
    return records, keyed, flagged


def rationale_for(q, m, flags):
    """Which flag classes are logically sufficient for a genuine non-existence proof?"""
    proof_flags = {
        "plane_intersection_multiset_infeasible": "k1/k2/a out of range for the plane multiset",
        "M1_identity_failed": "moment identity j=1 fails (would refute the derivation itself)",
        "M2_identity_failed": "moment identity j=2 fails (would refute the derivation itself)",
        "t3_not_integer": "t3 counts collinear triples but is not an integer",
        "t3_negative": "a count is negative",
        "t3_below_forced_generator_triples": "fewer collinear triples than the generators force",
        "t3_above_rigorous_upper_bound": "more collinear triples than any point-line count allows",
        "C4_below_forced_coplanar_lower_bound": "fewer coplanar 4-subsets than are forced",
        "C4_above_trivial_upper_bound": "more coplanar 4-subsets than 4-subsets exist",
    }
    return [proof_flags[f] for f in flags if f in proof_flags]


def main():
    records, keyed, flagged = run_grid()

    proved = []
    for fq, fm in flagged:
        rec = next(r for r in records if r["q"] == fq and r["m"] == fm)
        proved.append(
            {
                "q": fq,
                "m": fm,
                "flags": rec["flags"],
                "reason": rationale_for(fq, fm, rec["flags"]),
            }
        )

    integrality_failures = [(r["q"], r["m"]) for r in records if not r["t3_integral"]]
    lb3_failures = [(r["q"], r["m"]) for r in records if not r["t3_lower_bound_ok"]]
    ub3_failures = [(r["q"], r["m"]) for r in records if not r["t3_upper_bound_ok"]]
    lb4_failures = [(r["q"], r["m"]) for r in records if not r["C4_lower_bound_ok"]]
    identity_failures = [
        (r["q"], r["m"])
        for r in records
        if r["M1_identity_residual"] != 0 or r["M2_identity_residual"] != 0
    ]

    out = {
        "meta": {
            "experiment": "m-ovoid-moment-sieve-20261201/independent_sieve",
            "generated_by": "sieve_moments.py",
            "arith": "exact (math.comb + fractions.Fraction)",
            "grid": {"q": Q_GRID, "m": "1..q+1"},
            "definitions": {
                "Pi": "#planes of PG(3,q) = (q^4-1)/(q-1) = (q+1)(q^2+1) = #points of W(3,q) = #generators",
                "n_S": "|S| = m(q^2+1)",
                "a": "#planes of type k1 = |S| (every point of S is the pole of a distinct heavy plane)",
                "k1": "1+(q+1)(m-1)  (planes p^perp with p in S)",
                "k2": "m(q+1)        (planes p^perp with p not in S)",
                "M_j": "a*C(k1,j)+(Pi-a)*C(k2,j)",
                "t3": "(M3 - C(|S|,3))/q  = number of collinear triples of S",
                "forced3": "Pi*C(m,3) (generators force this many collinear triples)",
                "C4": "a*C(k1,4)+(Pi-a)*C(k2,4) = #coplanar 4-subsets of S counted with plane multiplicity",
                "forced4": "Pi*(C(m,4)+C(m,3)*(|S|-m)) (4-subsets containing a generator with 3 or 4 points of S)",
            },
        },
        "plane_and_line_counts": [check_counts(q) for q in Q_GRID],
        "results": keyed,
        "summary_counts": {
            "records": len(records),
            "flagged_records": len(flagged),
            "t3_integrality_failures": len(integrality_failures),
            "t3_lower_bound_failures": len(lb3_failures),
            "t3_upper_bound_failures": len(ub3_failures),
            "C4_lower_bound_failures": len(lb4_failures),
            "moment_identity_failures": len(identity_failures),
        },
        "violation_lists": {
            "t3_not_integer": integrality_failures,
            "t3_below_forced": lb3_failures,
            "t3_above_upper": ub3_failures,
            "C4_below_forced": lb4_failures,
            "moment_identity": identity_failures,
        },
        "proved_nonexistence": proved,
        "known_case_checks": {
            "W(3,5)_m=2": keyed["q=5,m=2"]["flags"],
            "W(3,5)_m=3": keyed["q=5,m=3"]["flags"],
            "W(3,3)_m=3": keyed["q=3,m=3"]["flags"],
            "W(3,3)_m=1": keyed["q=3,m=1"]["flags"],
            "W(3,3)_m=2": keyed["q=3,m=2"]["flags"],
            "W(3,3)_m=4_trivial_all_points": keyed["q=3,m=4"]["flags"],
            "note": "empty list means 'not flagged by the sieve' (not a statement of existence)",
        },
    }

    with open(os.path.join(HERE, "result.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, sort_keys=False)
        f.write("\n")

    # ---- console table
    hdr = f"{'q':>3} {'m':>3} {'|S|':>6} {'k1':>5} {'k2':>6} {'t3':>18} {'int?':>5} {'>=forced':>9} {'C4':>14} {'C4>=F':>6} flags"
    print(hdr)
    print("-" * len(hdr))
    for r in records:
        print(
            f"{r['q']:>3} {r['m']:>3} {r['n_S']:>6} {r['k1']:>5} {r['k2']:>6} "
            f"{r['t3']:>18} {str(r['t3_integral']):>5} {str(r['t3_lower_bound_ok']):>9} "
            f"{r['C4']:>14} {str(r['C4_lower_bound_ok']):>6} {','.join(r['flags'])}"
        )
    print()
    print("records:", len(records), "flagged:", len(flagged))
    print("proved_nonexistence:", proved if proved else "[]  (sieve empty on this grid)")
    return out


if __name__ == "__main__":
    main()

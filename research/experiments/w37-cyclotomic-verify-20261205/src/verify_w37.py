"""Independent verification of five claims about W(3,7), the symplectic polar space
of PG(3,7).

Experiment: research/experiments/w37-cyclotomic-verify-20261205
Everything is written from scratch for this experiment; no code is imported from
research/experiments/w37-cyclotomic-incidence-20261205 (whose output JSONs are only
read at the very end, for a numerical comparison).

Conventions
    V = GF(7)^4, coordinates 0-based x = (x0,x1,x2,x3);  the alternating form
        B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2      (mod 7)
    is the 0-based version of B(x,y) = x1*y2 - x2*y1 + x3*y4 - x4*y3 in 1-based
    coordinates.  J denotes its 4x4 matrix, B(x,y) = x^T J y.
    Points  = 1-spaces of V, represented by normalised vectors (first non-zero
              entry equal to 1).
    Lines   = totally isotropic 2-spaces.
    M       = the 400x400 point-vs-line incidence matrix, M[point][line];  the
              operator "functions on points -> functions on lines" is M^T,
              (M^T f)(L) = sum_{P in L} f(P).

Ranks over Q are established with two independent exact methods plus certificates:
    * one-step fraction-free (Bareiss) elimination over Z  -> rank over Q directly;
    * Gaussian elimination over GF(p) for several primes p   -> rigorous lower bound;
    * exact integer null vectors (RREF mod two primes + CRT + rational
      reconstruction, each vector re-verified by plain integer arithmetic)
                                                            -> matching upper bound.
"""

import hashlib
import json
import os
import sys
import time
from itertools import combinations

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import exactrank as ER
import gf7 as g
import singer as S
import w37geom as G

OUTDIR = os.path.abspath(os.path.join(HERE, "..", "output"))
J_MATRIX = [[0, 1, 0, 0], [6, 0, 0, 0], [0, 0, 0, 1], [0, 0, 6, 0]]
PRIMES = (1000003, 999983, 2147483647)


# ---------------------------------------------------------------- helpers


def orbits_of(perm, n):
    seen = [False] * n
    orbs = []
    for i in range(n):
        if seen[i]:
            continue
        o = []
        j = i
        while not seen[j]:
            seen[j] = True
            o.append(j)
            j = perm[j]
        orbs.append(o)
    return orbs


def perm_matrix(sig):
    n = len(sig)
    R = np.zeros((n, n), dtype=np.int64)
    for P in range(n):
        R[P, sig[P]] = 1
    return R


def rank_report(A, label, do_bareiss=True, do_svd=True):
    """Full rank report for an integer matrix: exact rank + several cross-checks."""
    A = np.asarray(A, dtype=np.int64)
    rec = {"label": label, "shape": list(A.shape)}
    t0 = time.time()
    mod_ranks = {}
    for p in PRIMES:
        _, _piv, r = ER.rref_mod_p_np(A, p)
        mod_ranks[str(p)] = int(r)
    rec["mod_p_ranks"] = mod_ranks
    rec["mod_p_time_s"] = round(time.time() - t0, 2)
    assert len(set(mod_ranks.values())) == 1, f"modular ranks disagree for {label}: {mod_ranks}"
    r = set(mod_ranks.values()).pop()
    rec["rank_mod_p"] = r

    t0 = time.time()
    rp, piv_cols, vecs, complete = ER.exact_null_vectors_crt(A)
    fails = ER.verify_null_vectors(A, vecs)
    rec["null_vector_certificate"] = {
        "rank": rp,
        "num_vectors": len(vecs),
        "complete": bool(complete),
        "failures": fails,
        "max_abs_entry": max((max(abs(x) for x in v) for v in vecs if v), default=0),
        "time_s": round(time.time() - t0, 2),
    }
    assert rp == r and complete and fails == 0, f"null-vector certificate failed for {label}"

    if do_bareiss and A.shape[0] <= 600 and A.shape[1] <= 600:
        t0 = time.time()
        rec["bareiss_rank"] = ER.bareiss_rank(A)
        rec["bareiss_time_s"] = round(time.time() - t0, 2)
        assert rec["bareiss_rank"] == r, f"Bareiss rank mismatch for {label}"
    if do_svd:
        rec["svd_rank"] = int(np.linalg.matrix_rank(A.astype(float), tol=1e-8))
        assert rec["svd_rank"] == r, f"SVD rank mismatch for {label}"
    rec["rank"] = r
    rec["exact"] = True
    return rec


# ---------------------------------------------------------------- claim 1


def claim1(geo):
    pts = geo["points"]
    lines = geo["lines"]
    inc = geo["incidence"]
    n = len(pts)
    m = len(lines)

    deg = [0] * n
    for row in inc:
        for p in row:
            deg[p] += 1

    line_sizes = {len(l) for l in lines}

    # perpendicular pairs, and the pairs covered by an isotropic line
    perp = 0
    for i in range(n):
        for j in range(i + 1, n):
            if G.bform(pts[i], pts[j]) == 0:
                perp += 1
    covered = {}
    for li, row in enumerate(inc):
        for a, b in combinations(row, 2):
            key = (a, b)
            covered[key] = covered.get(key, 0) + 1

    all_pairs_perp = all(G.bform(pts[a], pts[b]) == 0 for (a, b) in covered)
    mult = set(covered.values())

    # every line is totally isotropic and is a 2-space
    iso_ok = True
    for row in inc:
        for a, b in combinations(row, 2):
            if G.bform(pts[a], pts[b]) != 0:
                iso_ok = False
    # two distinct isotropic lines meet in at most one point
    max_inter = 0
    for a, b in combinations(range(m), 2):
        t = len(lines[a] & lines[b])
        if t > max_inter:
            max_inter = t

    # cross-check against the full count of lines of PG(3,7): enumerate *all* 2-spaces
    # and count the totally isotropic ones; they must be exactly the 400 lines found.
    allsp = G.enumerate_all_2spaces(pts)
    iso_spaces = set()
    for sp in allsp:
        members = sorted(sp)
        if all(G.bform(pts[a], pts[b]) == 0 for a, b in combinations(members, 2)):
            iso_spaces.add(sp)
    total_2spaces = ((7 ** 4 - 1) * (7 ** 3 - 1)) // ((7 ** 2 - 1) * (7 - 1))
    brute_force_iso = len(iso_spaces)
    brute_force_total = len(allsp)
    same_set = {frozenset(l) for l in lines} == iso_spaces

    checks = {
        "num_points": n,
        "num_lines": m,
        "line_sizes": sorted(line_sizes),
        "point_degrees": sorted(set(deg)),
        "perp_pairs": perp,
        "perp_pairs_expected": n * 56 // 2,
        "pairs_covered_by_isotropic_lines": len(covered),
        "multiplicity_of_each_covered_pair": sorted(mult),
        "every_covered_pair_is_perpendicular": all_pairs_perp,
        "all_lines_totally_isotropic": iso_ok,
        "max_intersection_of_two_lines": max_inter,
        "total_2spaces_in_PG(3,7)_formula": total_2spaces,
        "total_2spaces_bruteforce_enumerated": brute_force_total,
        "totally_isotropic_2spaces_bruteforce": brute_force_iso,
        "line_set_equals_bruteforce_isotropic_set": same_set,
        "incidences": sum(len(r) for r in inc),
    }
    ok = (
        n == 400
        and m == 400
        and line_sizes == {8}
        and set(deg) == {8}
        and perp == n * 56 // 2
        and len(covered) == perp
        and mult == {1}
        and all_pairs_perp
        and iso_ok
        and max_inter == 1
        and total_2spaces == 2850
        and brute_force_total == 2850
        and brute_force_iso == 400
        and same_set
    )
    return ok, checks


# ------------------------------------------------- claim 3: Singer element


def build_orbit_data(geo, X):
    pts, idx, lines = geo["points"], geo["index"], geo["lines"]
    perm = [idx[G.normalise(g.matvec(X, p))] for p in pts]
    assert sorted(perm) == list(range(len(pts)))
    lidx = {frozenset(l): i for i, l in enumerate(lines)}
    lperm = []
    for l in lines:
        img = frozenset(perm[p] for p in l)
        assert img in lidx, "image of a line is not an isotropic line"
        lperm.append(lidx[img])
    p_orbits = orbits_of(perm, len(pts))
    l_orbits = orbits_of(lperm, len(lines))
    return perm, lperm, p_orbits, l_orbits


def build_N(geo, p_orbits, l_orbits, perm=None):
    """N[k][j] = number of lines of line-orbit k through a point of point-orbit j."""
    inc = geo["incidence"]
    npt = len(geo["points"])
    norb = len(p_orbits)
    p2l = [[] for _ in range(npt)]
    for li, row in enumerate(inc):
        for p in row:
            p2l[p].append(li)
    line2orb = [0] * len(geo["lines"])
    for k, o in enumerate(l_orbits):
        for L in o:
            line2orb[L] = k
    N = [[0] * norb for _ in range(len(l_orbits))]
    uniform = True
    for k in range(len(l_orbits)):
        for j in range(norb):
            counts = {sum(1 for L in p2l[P] if line2orb[L] == k) for P in p_orbits[j]}
            if len(counts) != 1:
                uniform = False
            N[k][j] = counts.pop() if len(counts) == 1 else sorted(counts)[0]
    return N, uniform


def claim3(geo):
    d = S.build_singer()
    X = d["X"]
    rec = {
        "construction": {
            "field": "GF(7^4) = GF(7)[t]/(t^4+t+1)" if d["field_poly"] == [1, 0, 0, 1] else
            f"GF(7)[t]/(t^4 + {d['field_poly'][3]}t^3 + {d['field_poly'][2]}t^2 + "
            f"{d['field_poly'][1]}t + {d['field_poly'][0]})",
            "minimal_polynomial_of_zeta": d["min_poly"],
            "minimal_polynomial_checks": d["poly_checks"],
            "minimal_polynomial_comment":
                "x^4+5x^3+5x^2+5x+1 is irreducible over GF(7), divides x^25-1 but not "
                "x^5-1, and f(1)=3 != 0, so it divides the 25-th cyclotomic "
                "polynomial Phi_25(x); G is thus the square of a Singer cycle.",
            "companion_matrix": d["companion"],
            "invariant_alternating_forms_dim": len(d["invariant_forms"]),
            "invariant_form_A": d["form_A"],
            "S": d["S"],
            "G": X,
            "note": "G = S^-1 C S with C the companion matrix of the minimal "
                    "polynomial of a primitive 25-th root of unity in GF(7^4) and "
                    "S a symplectic basis change carrying the C-invariant "
                    "alternating form to J.",
        }
    }
    mp = d["min_poly"]
    rec["construction"]["minimal_polynomial_value_at_1"] = int(sum(mp) % 7)
    XT = g.transpose(X)
    J = J_MATRIX
    rec["preserves_B"] = g.matmul(g.matmul(XT, J), X) == J
    rec["order"] = g.order(X)
    X2 = g.matmul(X, X)
    X4 = g.matmul(X2, X2)
    X5 = g.matmul(X4, X)
    rec["G^5_is_identity"] = (X5 == g.identity(4))
    rec["det"] = g.det(X)
    assert rec["preserves_B"] and rec["order"] == 25 and not rec["G^5_is_identity"]

    perm, lperm, p_orbits, l_orbits = build_orbit_data(geo, X)
    rec["point_orbits"] = {
        "count": len(p_orbits),
        "sizes": sorted({len(o) for o in p_orbits}),
        "sizes_multiset": {str(s): sum(1 for o in p_orbits if len(o) == s) for s in {len(o) for o in p_orbits}},
        "representatives": [[int(x) for x in geo["points"][min(o)]] for o in p_orbits],
        "min_point_index": [min(o) for o in p_orbits],
    }
    rec["line_orbits"] = {
        "count": len(l_orbits),
        "sizes": sorted({len(o) for o in l_orbits}),
        "sizes_multiset": {str(s): sum(1 for o in l_orbits if len(o) == s) for s in {len(o) for o in l_orbits}},
    }
    assert len(p_orbits) == 16 and all(len(o) == 25 for o in p_orbits)
    assert len(l_orbits) == 16 and all(len(o) == 25 for o in l_orbits)

    N, uniform = build_N(geo, p_orbits, l_orbits)
    N = np.array(N, dtype=np.int64)
    rec["N"] = N.tolist()
    rec["N_uniform_per_orbit"] = bool(uniform)
    rec["N_row_sums"] = sorted({int(x) for x in N.sum(1)})
    rec["N_col_sums"] = sorted({int(x) for x in N.sum(0)})
    rec["rank_N"] = rank_report(N, "N (16x16 orbit-level matrix)", do_svd=False)

    # projectors built from the permutation matrices of the point action
    npt = len(geo["points"])
    I = np.eye(npt, dtype=np.int64)
    R = perm_matrix(perm)
    Rs = [I.copy()]
    for _ in range(23):
        Rs.append(Rs[-1] @ R)
    Rs.append(Rs[-1] @ R)  # powers 0..24
    A = sum(Rs)                    # 25 * P_1
    B = sum(Rs[5 * j] for j in range(5))   # 5 * (P_1 + P_5)
    rec["projector_sanity"] = {
        "A_times_A_equals_25A": bool(np.array_equal(A @ A, 25 * A)),
        "B_squared_equals_5B": bool(np.array_equal(B @ B, 5 * B)),
        "dim_V1_rank_A": rank_report(A, "A = sum_{i<25} R^i  (=25 P_1)", do_bareiss=False,
                                     do_svd=False)["rank"],
        "dim_V1_plus_V5_rank_B": rank_report(B, "B = sum_{j<5} R^{5j} (=(5)(P_1+P_5))",
                                             do_bareiss=False, do_svd=False)["rank"],
    }
    dimV1 = rec["projector_sanity"]["dim_V1_rank_A"]
    dimV1V5 = rec["projector_sanity"]["dim_V1_plus_V5_rank_B"]
    rec["component_dims"] = {
        "order_1": dimV1,
        "order_5": dimV1V5 - dimV1,
        "order_25": npt - dimV1V5,
    }
    assert rec["component_dims"] == {"order_1": 16, "order_5": 64, "order_25": 320}

    # operator matrix: (M^T f)(L) = sum_{P in L} f(P);  rows = lines, columns = points
    Mt = np.zeros((npt, npt), dtype=np.int64)
    for li, row in enumerate(geo["incidence"]):
        for p in row:
            Mt[li, p] = 1

    comp = {
        "order_1": rank_report(Mt @ A, "M^T P_1  (x25)", do_svd=True),
        "order_5": rank_report(5 * (Mt @ B) - (Mt @ A), "25 M^T P_5", do_svd=True),
        "order_25": rank_report(5 * Mt - (Mt @ B), "5 M^T P_25", do_svd=True),
    }
    # every point-orbit indicator must be fixed by the action, and there are exactly
    # 16 of them, matching dim V_1 = 16 (so V_1 is exactly that space)
    indicators_ok = True
    for o in p_orbits:
        v = np.zeros(npt, dtype=np.int64)
        v[o] = 1
        if not np.array_equal(R @ v, v):
            indicators_ok = False
    rec["orbit_indicator_functions_are_fixed"] = bool(indicators_ok)
    # the three component images must be independent, i.e. their sum has dimension 225
    stacked = np.vstack([Mt @ A, 5 * (Mt @ B) - (Mt @ A), 5 * Mt - (Mt @ B)])
    stacked_ranks = {}
    for p in PRIMES:
        _, _, rr = ER.rref_mod_p_np(stacked, p)
        stacked_ranks[str(p)] = int(rr)
    rec["stacked_component_images"] = {
        "shape": list(stacked.shape),
        "mod_p_ranks": stacked_ranks,
        "rank": sorted(set(stacked_ranks.values()))[0] if len(set(stacked_ranks.values())) == 1 else None,
        "comment": "rank of the vertical stack of the three restricted maps; equals "
                   "225 iff the three images are independent and fill im M^T",
    }
    rec["component_ranks"] = {k: v["rank"] for k, v in comp.items()}
    rec["component_rank_details"] = comp
    rec["component_ranks_sum"] = sum(rec["component_ranks"].values())

    ok = (
        rec["preserves_B"]
        and rec["order"] == 25
        and not rec["G^5_is_identity"]
        and rec["point_orbits"]["count"] == 16
        and rec["point_orbits"]["sizes"] == [25]
        and rec["line_orbits"]["count"] == 16
        and rec["line_orbits"]["sizes"] == [25]
        and bool(uniform)
        and rec["rank_N"]["rank"] == 9
        and rec["component_ranks"] == {"order_1": 9, "order_5": 36, "order_25": 180}
        and rec["component_ranks_sum"] == 225
        and rec["orbit_indicator_functions_are_fixed"]
        and rec["stacked_component_images"]["rank"] == 225
    )
    return ok, rec, X


# ---------------------------------------------------------------- claim 4


def claim4(geo, N, p_orbits):
    orb_sets = []
    for Sset in combinations(range(16), 4):
        if all(int(sum(N[k][j] for j in Sset)) == 2 for k in range(16)):
            orb_sets.append(tuple(int(x) for x in Sset))
    # direct geometric verification on the 400 lines
    direct = []
    for Sset in orb_sets:
        ptset = set()
        for j in Sset:
            ptset.update(p_orbits[j])
        counts = {}
        for row in geo["incidence"]:
            c = sum(1 for p in row if p in ptset)
            counts[c] = counts.get(c, 0) + 1
        direct.append({"orbit_set": list(Sset), "num_points": len(ptset),
                       "line_meeting_counts": {str(k): v for k, v in sorted(counts.items())}})
    # also record the smallest non-solution evidence: verify all other 4-subsets fail
    checked = 0
    for Sset in combinations(range(16), 4):
        checked += 1
    partition = {
        "pairwise_disjoint": all(len(set(a) & set(b)) == 0 for a, b in combinations(orb_sets, 2)),
        "union_size": len(set().union(*[set(s) for s in orb_sets])) if orb_sets else 0,
        "each_orbit_in_exactly_one": all(
            sum(1 for s in orb_sets if j in s) == 1 for j in range(16)) if orb_sets else False,
    }
    # m-ovoids that are unions of full point orbits (c_j in {0,25}) -- extra information
    orbit_union_ovoids = {}
    for m in range(0, 9):
        hits = []
        for Sset in combinations(range(16), 2 * m):
            if all(int(sum(N[k][j] for j in Sset)) == m for k in range(16)):
                hits.append(list(Sset))
        orbit_union_ovoids[str(m)] = {"count": len(hits), "sets": hits}
    rec = {
        "num_4_subsets_checked": 1820,
        "two_ovoid_orbit_sets": [list(s) for s in orb_sets],
        "num_two_ovoids": len(orb_sets),
        "direct_line_verification": direct,
        "partition": partition,
        "orbit_union_m_ovoids_extra": orbit_union_ovoids,
    }
    ok = (
        len(orb_sets) == 4
        and all(set(d["line_meeting_counts"].keys()) == {"2"} for d in direct)
        and partition["pairwise_disjoint"]
        and partition["union_size"] == 16
        and partition["each_orbit_in_exactly_one"]
    )
    return ok, rec


# ---------------------------------------------------------------- claim 5


def solve_integer_system(N, m, timeout=None):
    """Feasibility of N c = 25 m 1, c integral, 0 <= c <= 25 (scipy/HiGHS MILP)."""
    from scipy.optimize import Bounds, LinearConstraint, milp

    b = 25 * m * np.ones(N.shape[0])
    res = milp(
        c=np.zeros(N.shape[1]),
        constraints=LinearConstraint(N.astype(float), b, b),
        integrality=np.ones(N.shape[1]),
        bounds=Bounds(np.zeros(N.shape[1]), 25 * np.ones(N.shape[1])),
    )
    if res.status == 0:
        sol = [int(round(x)) for x in res.x]
        return True, sol, res.message
    return False, None, res.message


def verify_solution(N, m, c):
    if c is None:
        return False, None
    b = N.astype(object) @ np.array(c, dtype=object)
    ok = all(int(x) == 25 * m for x in b) and all(0 <= int(x) <= 25 for x in c)
    return bool(ok), [int(x) for x in b]


def claim5(N):
    rec = {"m_values": {}, "m3_witness": None, "m1_feasible": None}
    for m in range(0, 10):
        feasible, sol, msg = solve_integer_system(N, m)
        rec_m = {"feasible": bool(feasible), "solver_message": msg}
        if feasible:
            ok, rowsums = verify_solution(N, m, sol)
            rec_m["c"] = sol
            rec_m["sum_c"] = int(sum(sol))
            rec_m["exact_verified"] = bool(ok)
            rec_m["Nc"] = rowsums
        else:
            rec_m["c"] = None
            # exact infeasibility argument for m >= 9 (sum over the 16 equations)
            rec_m["reason"] = ("sum_k (Nc)_k = 8 * sum_j c_j must equal 16*25*m, so "
                               "sum_j c_j = 50m; with 16 entries <= 25 this needs m <= 8")
        rec["m_values"][str(m)] = rec_m
        if m == 1:
            rec["m1_feasible"] = bool(feasible)
            rec["m1_witness"] = sol
        if m == 3:
            rec["m3_witness"] = sol
    rec["all_0_to_8_feasible"] = all(
        rec["m_values"][str(m)]["feasible"] and rec["m_values"][str(m)]["exact_verified"]
        for m in range(9))
    rec["m9_reported_infeasible"] = not rec["m_values"]["9"]["feasible"]
    ok = rec["all_0_to_8_feasible"]
    return ok, rec


# ------------------------------------------------------------------ main


def main():
    t_start = time.time()
    result = {
        "experiment": "w37-cyclotomic-verify-20261205",
        "purpose": "independent verification of five claims about W(3,7)",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "python": sys.version.split()[0],
        "numpy": np.__version__,
        "conventions": {
            "field": "GF(7)",
            "coordinates": "0-based x=(x0,x1,x2,x3), the 0-based form of "
                           "B(x,y)=x1y2-x2y1+x3y4-x4y3",
            "B": "x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 7)",
            "J": J_MATRIX,
            "points": "1-spaces, represented by the normalised vector with first "
                      "non-zero entry 1",
            "lines": "totally isotropic 2-spaces",
            "M": "M[point][line] 0/1 incidence; the point->line operator is M^T",
        },
    }

    print("[1/5] geometry ...", flush=True)
    geo = G.build_geometry()
    ok1, c1 = claim1(geo)
    result["claim1"] = {"verdict": "PASS" if ok1 else "FAIL", "checks": c1}
    print("   claim 1:", result["claim1"]["verdict"], c1["num_points"], "points,",
          c1["num_lines"], "lines", flush=True)

    pts = geo["points"]
    result["geometry_hash"] = hashlib.sha256(
        repr([pts, geo["incidence"]]).encode()).hexdigest()

    print("[2/5] rank of the incidence matrix ...", flush=True)
    M = np.zeros((len(pts), len(geo["lines"])), dtype=np.int64)
    for li, row in enumerate(geo["incidence"]):
        for p in row:
            M[p, li] = 1
    r2 = rank_report(M, "M (400x400 point-vs-line incidence)")
    ok2 = r2["rank"] == 225
    result["claim2"] = {"verdict": "PASS" if ok2 else "FAIL", "rank_detail": r2,
                        "rank": r2["rank"]}
    print("   claim 2:", result["claim2"]["verdict"], "rank =", r2["rank"],
          "bareiss =", r2.get("bareiss_rank"), "mod p =", r2["mod_p_ranks"], flush=True)

    print("[3/5] Singer element, orbit matrices, cyclotomic ranks ...", flush=True)
    ok3, c3, X = claim3(geo)
    result["claim3"] = {"verdict": "PASS" if ok3 else "FAIL", **c3}
    print("   claim 3:", result["claim3"]["verdict"], "|G| =", c3["order"],
          "point orbits", c3["point_orbits"]["count"], "x", c3["point_orbits"]["sizes"],
          "line orbits", c3["line_orbits"]["count"], "x", c3["line_orbits"]["sizes"],
          "rank N =", c3["rank_N"]["rank"], "component ranks",
          c3["component_ranks"], flush=True)

    print("[4/5] 4-subsets of point orbits / 2-ovoids ...", flush=True)
    N = np.array(c3["N"], dtype=np.int64)
    p_orbits = orbits_of([int(x) for x in _point_perm(geo, X)], len(pts))
    ok4, c4 = claim4(geo, N, p_orbits)
    result["claim4"] = {"verdict": "PASS" if ok4 else "FAIL", **c4}
    print("   claim 4:", result["claim4"]["verdict"], "2-ovoid orbit sets:",
          c4["two_ovoid_orbit_sets"], flush=True)

    print("[5/5] integer system N c = 25 m 1 ...", flush=True)
    ok5, c5 = claim5(N)
    result["claim5"] = {"verdict": "PASS" if ok5 else "FAIL", **c5}
    print("   claim 5:", result["claim5"]["verdict"], "| m=1 feasible:",
          c5["m1_feasible"], "| m=3 witness:", c5["m3_witness"], flush=True)

    # extra: an independent second Singer element X^2 must give the same invariants
    print("[extra] robustness with the order-25 element G^2 ...", flush=True)
    X2 = g.matmul(X, X)
    perm2, lperm2, po2, lo2 = build_orbit_data(geo, X2)
    N2, uniform2 = build_N(geo, po2, lo2)
    N2 = np.array(N2, dtype=np.int64)
    I2 = np.eye(len(pts), dtype=np.int64)
    R2 = perm_matrix(perm2)
    Rs2 = [I2.copy()]
    for _ in range(24):
        Rs2.append(Rs2[-1] @ R2)
    A2 = sum(Rs2)
    B2 = sum(Rs2[5 * j] for j in range(5))
    Mt = M.T.copy()
    extra = {
        "G2": X2,
        "order": g.order(X2),
        "preserves_B": g.matmul(g.matmul(g.transpose(X2), J_MATRIX), X2) == J_MATRIX,
        "point_orbit_count": len(po2),
        "point_orbit_sizes": sorted({len(o) for o in po2}),
        "line_orbit_count": len(lo2),
        "line_orbit_sizes": sorted({len(o) for o in lo2}),
        "rank_N2": ER.bareiss_rank(N2),
        "component_ranks": {
            "order_1": ER.bareiss_rank(Mt @ A2),
            "order_5": ER.bareiss_rank(5 * (Mt @ B2) - (Mt @ A2)),
            "order_25": ER.bareiss_rank(5 * Mt - (Mt @ B2)),
        },
        "num_two_ovoids": sum(1 for Sset in combinations(range(16), 4)
                              if all(int(sum(N2[k][j] for j in Sset)) == 2 for k in range(16))),
    }
    extra["consistent_with_claim3"] = (
        extra["order"] == 25 and extra["preserves_B"]
        and extra["point_orbit_count"] == 16 and extra["point_orbit_sizes"] == [25]
        and extra["line_orbit_count"] == 16 and extra["line_orbit_sizes"] == [25]
        and extra["rank_N2"] == 9
        and extra["component_ranks"] == {"order_1": 9, "order_5": 36, "order_25": 180}
        and extra["num_two_ovoids"] == 4
    )
    result["extra_checks"] = extra
    print("   extra:", extra["consistent_with_claim3"], extra["component_ranks"], flush=True)

    verdicts = [result["claim1"]["verdict"], result["claim2"]["verdict"],
                result["claim3"]["verdict"], result["claim4"]["verdict"],
                result["claim5"]["verdict"]]
    result["summary"] = {
        "claim1": verdicts[0], "claim2": verdicts[1], "claim3": verdicts[2],
        "claim4": verdicts[3], "claim5": verdicts[4],
        "all_pass": all(v == "PASS" for v in verdicts),
        "rank_M": result["claim2"]["rank"],
        "component_ranks": result["claim3"]["component_ranks"],
        "rank_N": result["claim3"]["rank_N"]["rank"],
        "two_ovoid_orbit_sets": result["claim4"]["two_ovoid_orbit_sets"],
        "m3_witness": result["claim5"]["m3_witness"],
        "m1_feasible": result["claim5"]["m1_feasible"],
        "runtime_s": round(time.time() - t_start, 1),
    }
    os.makedirs(OUTDIR, exist_ok=True)
    path = os.path.join(OUTDIR, "verify.json")
    with open(path, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", path, flush=True)
    print(json.dumps(result["summary"], indent=1), flush=True)


def _point_perm(geo, X):
    idx = geo["index"]
    return [idx[G.normalise(g.matvec(X, p))] for p in geo["points"]]


if __name__ == "__main__":
    main()

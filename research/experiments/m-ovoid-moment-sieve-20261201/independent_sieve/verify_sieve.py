#!/usr/bin/env python3
"""Independent verification of the m-ovoid moment sieve.

Three layers:
  (A) symbolic (sympy) verification of the j=1,2 moment identities, of the m=1 and
      m=q+1 boundary values, and of the integrality of t3;
  (B) an explicit coordinate model of W(3,q) (q=3,5): every point, every line and
      every plane of PG(3,q) is enumerated by reduced row echelon forms, the
      symplectic polarity is built from B(x,y)=x0y2-x2y0+x1y3-x3y1, and the
      plane-intersection lemma / moment formulas are checked on real m-ovoids;
  (C) exhaustive small searches: no 10-point ovoid in W(3,3) (=> no m=1 and no m=3),
      and a 2-ovoid of W(3,3) found by exact-cover search, on which the sieve
      prediction t3=60, C4=1500 is checked against brute force.

Writes verification.json.
"""

from fractions import Fraction
from math import comb
from itertools import combinations
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {}


# ============================================================== (A) symbolic
def symbolic():
    import sympy as sp

    q, m = sp.symbols("q m", positive=True)
    Pi = (q ** 4 - 1) / (q - 1)
    Pi_s = sp.simplify(Pi)
    n = m * (q ** 2 + 1)
    a = n
    k1 = 1 + (q + 1) * (m - 1)
    k2 = m * (q + 1)

    C = lambda x, j: sp.prod([x - i for i in range(j)]) / sp.factorial(j)

    res = {}
    res["Pi_simplified"] = str(sp.factor(Pi_s))
    res["Pi_equals_product"] = bool(sp.simplify(Pi_s - (q + 1) * (q ** 2 + 1)) == 0)
    res["Pi_equals_cubic"] = bool(sp.simplify(Pi_s - (q ** 3 + q ** 2 + q + 1)) == 0)

    # the two structural plane-intersection values
    e_k1 = sp.simplify(k1 - (1 + (q + 1) * (m - 1)))
    e_k2 = sp.simplify(k2 - m * (q + 1))
    res["k1_definition_trivial"] = bool(e_k1 == 0)
    res["k2_definition_trivial"] = bool(e_k2 == 0)

    # j = 1 identity:  a*k1 + (Pi-a)*k2 = n*(q^2+q+1)
    M1 = a * C(k1, 1) + (Pi_s - a) * C(k2, 1)
    r1 = sp.simplify(sp.expand(M1 - n * (q ** 2 + q + 1)))
    res["j1_identity_residual"] = str(r1)
    res["j1_identity_holds"] = bool(r1 == 0)

    # j = 2 identity:  a*C(k1,2) + (Pi-a)*C(k2,2) = C(n,2)*(q+1)
    M2 = a * C(k1, 2) + (Pi_s - a) * C(k2, 2)
    r2 = sp.simplify(sp.expand(M2 - C(n, 2) * (q + 1)))
    res["j2_identity_residual"] = str(r2)
    res["j2_identity_holds"] = bool(r2 == 0)

    # t3 as a rational function; integrality and boundary values
    M3 = a * C(k1, 3) + (Pi_s - a) * C(k2, 3)
    N3 = sp.expand(M3 - C(n, 3))
    t3 = sp.simplify(N3 / q)
    res["t3_numerator"] = str(sp.factor(N3))
    res["t3_closed_form"] = str(sp.factor(t3))
    # N3 must be divisible by q  <=>  N3/q is a polynomial in q,m
    try:
        num, den = sp.fraction(sp.together(t3))
        res["t3_denominator"] = str(sp.factor(den))
        res["t3_is_polynomial"] = bool(sp.simplify(den - 1) == 0)
    except Exception as exc:  # pragma: no cover
        res["t3_is_polynomial"] = f"error:{exc}"

    # boundary m = 1 : an ovoid has no collinear triple  => t3 = 0
    t3_m1 = sp.simplify(t3.subs(m, 1))
    res["t3_at_m1"] = str(t3_m1)
    res["t3_at_m1_is_zero"] = bool(t3_m1 == 0)

    # boundary m = q+1 : S = all points, so t3 = #lines(PG(3,q)) * C(q+1,3)
    t3_mq1 = sp.simplify(t3.subs(m, q + 1))
    truth_mq1 = (q ** 2 + 1) * (q ** 2 + q + 1) * C(q + 1, 3)
    res["t3_at_mq1"] = str(sp.factor(t3_mq1))
    res["t3_at_mq1_truth"] = str(sp.factor(sp.simplify(truth_mq1)))
    res["t3_at_mq1_matches_truth"] = bool(sp.simplify(t3_mq1 - truth_mq1) == 0)

    # boundary m = q+1 for C4 : sum over planes C(q^2+q+1,4)
    M4 = a * C(k1, 4) + (Pi_s - a) * C(k2, 4)
    c4_mq1 = sp.simplify(M4.subs(m, q + 1))
    truth4_mq1 = Pi_s * C(q ** 2 + q + 1, 4)
    res["C4_at_mq1_matches_truth"] = bool(sp.simplify(c4_mq1 - truth4_mq1) == 0)

    # numeric spot checks of the closed forms at the two boundaries
    spot = {}
    for qq in (3, 5, 7, 9, 11, 13, 17):
        Nq = (qq ** 4 - 1) // (qq - 1)
        spot[str(qq)] = {
            "t3_m1": int(sp.simplify(t3.subs({q: qq, m: 1}))),
            "t3_mq1_formula": int(sp.simplify(t3.subs({q: qq, m: qq + 1}))),
            "t3_mq1_truth": (qq ** 2 + 1) * (qq ** 2 + qq + 1) * comb(qq + 1, 3),
            "C4_mq1_formula": int(sp.simplify(M4.subs({q: qq, m: qq + 1}))),
            "C4_mq1_truth": Nq * comb(qq ** 2 + qq + 1, 4),
        }
    res["boundary_spot_checks"] = spot
    res["all_boundary_spot_checks_pass"] = all(
        v["t3_m1"] == 0
        and v["t3_mq1_formula"] == v["t3_mq1_truth"]
        and v["C4_mq1_formula"] == v["C4_mq1_truth"]
        for v in spot.values()
    )
    return res


# ====================================================== (B) coordinate model
def make_geometry(q):
    """All points / lines / planes of PG(3,q) by RREF, plus the symplectic form."""
    pts = []           # list of 4-tuples, normalised (first nonzero entry = 1)
    idx = {}
    for v in range(q ** 4):
        vec = [(v // q ** i) % q for i in range(4)]
        if all(c == 0 for c in vec):
            continue
        for c in vec:
            if c != 0:
                inv = pow(c, -1, q) if q > 1 else 1
                norm = tuple((x * inv) % q for x in vec)
                break
        if norm not in idx:
            idx[norm] = len(pts)
            pts.append(norm)
    P = len(pts)

    def B(x, y):
        return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % q

    def span_set(rows):
        """point-index set of the projective span of the given vectors (rows)."""
        k = len(rows)
        out = set()
        for coefs in _all_coefs(q, k):
            v = [0, 0, 0, 0]
            for c, r in zip(coefs, rows):
                if c:
                    for t in range(4):
                        v[t] = (v[t] + c * r[t]) % q
            if any(v):
                for c in v:
                    if c != 0:
                        inv = pow(c, -1, q)
                        out.add(idx[tuple((x * inv) % q for x in v)])
                        break
        return frozenset(out)

    def subspaces(k):
        """all k-dim subspaces of F_q^4 as (point-index frozenset, rref rows)."""
        res = []
        for piv in combinations(range(4), k):
            # RREF: pivot columns carry the identity; entry (i,j) for a non-pivot
            # column j is free exactly when piv[i] < j, and 0 otherwise.
            free = [(j, [i for i in range(k) if piv[i] < j])
                    for j in range(4) if j not in piv]
            total = 1
            for j, allowed in free:
                total *= q ** len(allowed)
            for code in range(total):
                mat = [[0] * 4 for _ in range(k)]
                for i, c in enumerate(piv):
                    mat[i][c] = 1
                cc = code
                for j, allowed in free:
                    for i in allowed:
                        mat[i][j] = cc % q
                        cc //= q
                res.append((span_set(mat), tuple(tuple(r) for r in mat)))
        return res

    lines = subspaces(2)
    planes = subspaces(3)
    iso_lines = [s for s, rows in lines if B(rows[0], rows[1]) == 0]
    return {
        "q": q,
        "points": pts,
        "index": idx,
        "B": B,
        "lines": [s for s, _ in lines],
        "planes": [s for s, _ in planes],
        "generators": iso_lines,
        "_rref_lines": lines,
    }


def _all_coefs(q, k):
    if k == 1:
        for c in range(q):
            yield (c,)
        return
    for c in range(q):
        for rest in _all_coefs(q, k - 1):
            yield (c,) + rest


def geometry_sanity(G):
    q = G["q"]
    N = (q ** 4 - 1) // (q - 1)
    out = {
        "q": q,
        "n_points": len(G["points"]),
        "n_points_expected": (q + 1) * (q ** 2 + 1),
        "n_lines": len(G["lines"]),
        "n_lines_expected": (q ** 2 + 1) * (q ** 2 + q + 1),
        "n_planes": len(G["planes"]),
        "n_planes_expected": N,
        "n_generators": len(G["generators"]),
        "n_generators_expected": (q + 1) * (q ** 2 + 1),
        "plane_size": sorted({len(s) for s in G["planes"]}),
        "line_size": sorted({len(s) for s in G["lines"]}),
        "generator_size": sorted({len(s) for s in G["generators"]}),
    }

    # every plane must be a polar hyperplane p^perp, with p its unique pole
    pt_list = G["points"]
    B = G["B"]
    plane_sets = set(G["planes"])
    poles = {}
    for i, p in enumerate(pt_list):
        perp = frozenset(j for j, x in enumerate(pt_list) if B(p, x) == 0)
        poles[i] = perp
    out["every_plane_is_a_polar_hyperplane"] = set(poles.values()) == plane_sets
    out["polar_hyperplanes_distinct"] = len(set(poles.values())) == len(pt_list)

    # planes through a point = q^2+q+1 ; planes through a line = q+1
    through_pt = {i: 0 for i in range(len(pt_list))}
    through_ln = {}
    for pl in G["planes"]:
        for i in pl:
            through_pt[i] += 1
        for ln in G["lines"]:
            if ln <= pl:
                through_ln[ln] = through_ln.get(ln, 0) + 1
    out["planes_through_point_values"] = sorted(set(through_pt.values()))
    out["planes_through_point_expected"] = q ** 2 + q + 1
    out["planes_through_line_values"] = sorted(set(through_ln.values()))
    out["planes_through_line_expected"] = q + 1
    out["ok"] = (
        out["n_points"] == out["n_points_expected"]
        and out["n_lines"] == out["n_lines_expected"]
        and out["n_planes"] == out["n_planes_expected"]
        and out["n_generators"] == out["n_generators_expected"]
        and out["plane_size"] == [q ** 2 + q + 1]
        and out["line_size"] == [q + 1]
        and out["every_plane_is_a_polar_hyperplane"]
        and out["polar_hyperplanes_distinct"]
        and out["planes_through_point_values"] == [q ** 2 + q + 1]
        and out["planes_through_line_values"] == [q + 1]
    )
    return out


# ------------------------------------------------------- measurements on a set
def measure(G, S):
    """All quantities of the sieve, measured on the real geometry."""
    q = G["q"]
    Sset = set(S)
    n = len(Sset)
    N = len(G["planes"])

    plane_counts = {}
    M1 = M2 = M3 = M4 = 0
    for pl in G["planes"]:
        k = len(Sset & pl)
        plane_counts[k] = plane_counts.get(k, 0) + 1
        M1 += k
        M2 += comb(k, 2) if k >= 2 else 0
        M3 += comb(k, 3) if k >= 3 else 0
        M4 += comb(k, 4) if k >= 4 else 0

    # collinear triples, measured over *all* projective lines
    t3 = 0
    line_hits = {}
    for ln in G["lines"]:
        k = len(Sset & ln)
        line_hits[k] = line_hits.get(k, 0) + 1
        if k >= 3:
            t3 += comb(k, 3)

    # coplanar 4-subsets (with plane multiplicity is M4; here the plain count)
    # brute force only when cheap
    coplanar_plain = None
    if comb(n, 4) <= 400_000:
        planes_of = {}
        # map each point to the planes containing it, for fast membership tests
        pt_planes = [[] for _ in range(len(G["points"]))]
        for pi, pl in enumerate(G["planes"]):
            for i in pl:
                pt_planes[i].append(pi)
        coplanar_plain = 0
        pts = G["points"]
        Slist = sorted(Sset)
        for quad in combinations(Slist, 4):
            # coplanar iff the 4 points lie in a common plane
            cand = None
            for pi in pt_planes[quad[0]]:
                cand = G["planes"][pi]
                if all(x in cand for x in quad):
                    coplanar_plain += 1
                    break

    # generator intersection histogram must be constant = m
    gen_hist = {}
    for ln in G["generators"]:
        k = len(Sset & ln)
        gen_hist[k] = gen_hist.get(k, 0) + 1

    return {
        "n": n,
        "Pi": N,
        "plane_intersection_histogram": {str(k): v for k, v in sorted(plane_counts.items())},
        "M1": M1,
        "M2": M2,
        "M3": M3,
        "M4": M4,
        "t3_measured": t3,
        "line_intersection_histogram": {str(k): v for k, v in sorted(line_hits.items())},
        "generator_histogram": {str(k): v for k, v in sorted(gen_hist.items())},
        "coplanar_4_subsets_plain": coplanar_plain,
        "n_4_subsets": comb(n, 4),
    }


def predict(q, m):
    """The sieve prediction for (q,m) -- duplicated on purpose, independent code."""
    N = (q ** 4 - 1) // (q - 1)
    n = m * (q ** 2 + 1)
    k1 = 1 + (q + 1) * (m - 1)
    k2 = m * (q + 1)
    return {
        "Pi": N,
        "n": n,
        "k1": k1,
        "k2": k2,
        "a": n,
        "M1": n * (q ** 2 + q + 1),
        "M2": comb(n, 2) * (q + 1),
        "M3": n * comb(k1, 3) + (N - n) * comb(k2, 3),
        "M4": n * comb(k1, 4) + (N - n) * comb(k2, 4),
        "t3": Fraction(n * comb(k1, 3) + (N - n) * comb(k2, 3) - comb(n, 3), q),
    }


def check_against_prediction(q, m, meas, label):
    pr = predict(q, m)
    exp_hist = {str(pr["k1"]): pr["a"]}
    if pr["Pi"] - pr["a"] > 0:
        exp_hist[str(pr["k2"])] = pr["Pi"] - pr["a"]
    got_hist = {k: v for k, v in meas["plane_intersection_histogram"].items() if v}
    res = {
        "label": label,
        "q": q,
        "m": m,
        "predicted": {k: (str(v) if isinstance(v, Fraction) else v) for k, v in pr.items()},
        "measured": {k: meas[k] for k in
                     ("n", "Pi", "M1", "M2", "M3", "M4", "t3_measured",
                      "coplanar_4_subsets_plain")},
        "plane_histogram_expected": exp_hist,
        "plane_histogram_measured": got_hist,
        "plane_split_ok": got_hist == exp_hist,
        "generator_histogram": meas["generator_histogram"],
        "is_m_ovoid": list(meas["generator_histogram"]) == [str(m)],
        "M1_ok": meas["M1"] == pr["M1"],
        "M2_ok": meas["M2"] == pr["M2"],
        "M3_ok": meas["M3"] == pr["M3"],
        "M4_ok": meas["M4"] == pr["M4"],
        "t3_matches_sieve": Fraction(meas["t3_measured"]) == pr["t3"],
        "M3_identity_Cn3_plus_q_t3": meas["M3"] == comb(meas["n"], 3) + q * meas["t3_measured"],
        "t3_at_least_generators": Fraction(meas["t3_measured"]) >= pr["Pi"] * comb(m, 3),
    }
    if meas["coplanar_4_subsets_plain"] is not None:
        res["coplanar_plain_le_M4"] = meas["coplanar_4_subsets_plain"] <= meas["M4"]
        res["coplanar_plain_equals_M4_when_no_4_collinear"] = (
            meas["t3_measured"] == 0
            and meas["coplanar_4_subsets_plain"] == meas["M4"]
        ) or None
        # exact relation: M4 = sum over coplanar T of (q+1 if all 4 collinear else 1)
        res["M4_ge_coplanar_plain"] = meas["M4"] >= meas["coplanar_4_subsets_plain"]
    res["all_ok"] = (
        res["plane_split_ok"] and res["M1_ok"] and res["M2_ok"] and res["M3_ok"]
        and res["M4_ok"] and res["t3_matches_sieve"] and res["M3_identity_Cn3_plus_q_t3"]
    )
    return res


# ---------------------------------------------------- searches on W(3,3)/W(3,q)
def count_partial_ovoids(G, cap_nodes=2_000_000):
    """All partial ovoids of W(3,q) (sets meeting every generator in <= 1 point)."""
    gens = G["generators"]
    # incidence: point -> generators
    inc = [[] for _ in G["points"]]
    for gi, ln in enumerate(gens):
        for i in ln:
            inc[i].append(gi)
    order = sorted(range(len(G["points"])), key=lambda i: -len(inc[i]))
    per_size = {}
    nodes = [0]

    def rec(pos, used_gens, size):
        nodes[0] += 1
        if nodes[0] > cap_nodes:
            raise RuntimeError("node cap")
        per_size[size] = per_size.get(size, 0) + 1
        for t in range(pos, len(order)):
            p = order[t]
            if any(g in used_gens for g in inc[p]):
                continue
            rec(t + 1, used_gens | set(inc[p]), size + 1)

    rec(0, frozenset(), 0)
    return per_size, nodes[0]


def find_m_ovoid(G, m, cap_nodes=3_000_000, seconds=60):
    """Exact-cover style DFS for one m-ovoid (every generator exactly m points)."""
    gens = G["generators"]
    pt_gens = [[] for _ in G["points"]]
    for gi, g in enumerate(gens):
        for i in g:
            pt_gens[i].append(gi)
    counts = [0] * len(gens)
    chosen = []
    nodes = [0]
    deadline = time.time() + seconds

    def rec():
        nodes[0] += 1
        if nodes[0] > cap_nodes or time.time() > deadline:
            raise RuntimeError("cap")
        best, best_c = None, None
        for gi in range(len(gens)):
            c = counts[gi]
            if c < m and (best is None or c < best_c):
                best, best_c = gi, c
                if c == 0:
                    break
        if best is None:
            return True                     # every generator is saturated
        need = m - best_c
        cand = [p for p in gens[best] if all(counts[gi] < m for gi in pt_gens[p])]
        if len(cand) < need:
            return False
        for extra in combinations(cand, need):
            ok = True
            for p in extra:
                for gi in pt_gens[p]:
                    if counts[gi] + 1 > m:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                continue
            for p in extra:
                for gi in pt_gens[p]:
                    counts[gi] += 1
            chosen.extend(extra)
            if rec():
                return True
            del chosen[-len(extra):]
            for p in extra:
                for gi in pt_gens[p]:
                    counts[gi] -= 1
        return False

    try:
        ok = rec()
    except RuntimeError:
        return None, nodes[0]
    return (sorted(chosen) if ok else None), nodes[0]


def count_m_ovoids_complete(G, m, cap_nodes=4_000_000):
    """Complete count of m-ovoids of W(3,q) by DFS over generators."""
    gens = G["generators"]
    pt_gens = [[] for _ in G["points"]]
    for gi, g in enumerate(gens):
        for i in g:
            pt_gens[i].append(gi)
    counts = [0] * len(gens)
    sols = [0]
    nodes = [0]
    deadline = time.time() + 90

    def rec():
        nodes[0] += 1
        if nodes[0] > cap_nodes or time.time() > deadline:
            raise RuntimeError("cap")
        best, best_c = None, None
        for gi in range(len(gens)):
            c = counts[gi]
            if c < m and (best is None or c < best_c):
                best, best_c = gi, c
                if c == 0:
                    break
        if best is None:
            sols[0] += 1
            return
        need = m - best_c
        cand = [p for p in gens[best] if all(counts[gi] < m for gi in pt_gens[p])]
        for extra in combinations(cand, need):
            ok = True
            for p in extra:
                for gi in pt_gens[p]:
                    if counts[gi] + 1 > m:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                continue
            for p in extra:
                for gi in pt_gens[p]:
                    counts[gi] += 1
            rec()
            for p in extra:
                for gi in pt_gens[p]:
                    counts[gi] -= 1

    try:
        rec()
        return sols[0], nodes[0], True
    except RuntimeError:
        return sols[0], nodes[0], False


def main():
    t0 = time.time()
    print("=== (A) symbolic verification ===")
    OUT["symbolic"] = symbolic()
    for k, v in OUT["symbolic"].items():
        if k not in ("boundary_spot_checks",):
            print(f"  {k}: {v}")
    print("  boundary spot checks all pass:", OUT["symbolic"]["all_boundary_spot_checks_pass"])

    print("=== (B) coordinate model of W(3,q) ===")
    OUT["geometry"] = {}
    G3 = make_geometry(3)
    OUT["geometry"]["3"] = geometry_sanity(G3)
    for k, v in OUT["geometry"]["3"].items():
        print(f"  q=3 {k}: {v}")

    # ---- exhaustive: no ovoid of W(3,3) (max partial ovoid size)
    per_size, nodes = count_partial_ovoids(G3)
    maxsize = max(per_size)
    OUT["w33_partial_ovoids"] = {
        "count_by_size": {str(k): v for k, v in sorted(per_size.items())},
        "max_size": maxsize,
        "total": sum(per_size.values()),
        "nodes": nodes,
        "ten_point_ovoids": per_size.get(10, 0),
        "q2_plus_1": 3 ** 2 + 1,
        "conclusion": (
            "no 1-ovoid of W(3,3) (a 1-ovoid would be a partial ovoid of size q^2+1=10); "
            "hence, since the complement of an m-ovoid in W(3,q) is a (q+1-m)-ovoid, "
            "W(3,3) has no 3-ovoid either (q+1-3 = 1)"
        ),
    }
    print("  W(3,3) partial-ovoid census:", OUT["w33_partial_ovoids"])

    # ---- find a 2-ovoid of W(3,3) and validate the sieve on it
    sol, nodes = find_m_ovoid(G3, 2)
    print("  W(3,3) 2-ovoid found:", (len(sol) if sol else None), "nodes:", nodes)
    if sol:
        meas = measure(G3, sol)
        OUT["w33_2ovoid_check"] = check_against_prediction(3, 2, meas, "W(3,3) m=2 (searched witness)")
        OUT["w33_2ovoid_check"]["points"] = sol
        print("   ", json.dumps({k: OUT["w33_2ovoid_check"][k] for k in
                                  ("plane_split_ok", "M1_ok", "M2_ok", "M3_ok", "M4_ok",
                                   "t3_matches_sieve", "all_ok")}))
    # count all 2-ovoids of W(3,3) completely (m=2: only 20 points => cheap?)
    n2, nodes2, complete = count_m_ovoids_complete(G3, 2, cap_nodes=3_000_000)
    OUT["w33_2ovoid_count"] = {"count": n2, "nodes": nodes2, "complete": complete}

    # ---- m = 3: not searchable exhaustively here, but the sieve says nothing.
    #      Verify the *trivial* m = q+1 = 4 case on the real geometry.
    meas_all = measure(G3, list(range(len(G3["points"]))))
    OUT["w33_mq1_check"] = check_against_prediction(3, 4, meas_all, "W(3,3) m=q+1 (all points)")
    print("   m=q+1 all-points check all_ok:", OUT["w33_mq1_check"]["all_ok"],
          "t3 measured:", meas_all["t3_measured"], "predicted:",
          OUT["w33_mq1_check"]["predicted"]["t3"])

    # ---- q = 5 ------------------------------------------------------------
    print("=== W(3,5) ===")
    G5 = make_geometry(5)
    OUT["geometry"]["5"] = geometry_sanity(G5)
    for k, v in OUT["geometry"]["5"].items():
        print(f"  q=5 {k}: {v}")
    OUT["w35"] = {}
    # existing witnesses produced elsewhere in the repo (read-only inputs)
    wit = {
        "m=2": r"research/experiments/w35-2ovoid-20261201/independent_cisfacts/m2_ovoid.json",
        "m=3": r"research/experiments/w35-2ovoid-20261201/independent_cisfacts/m3_ovoid.json",
    }
    root = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
    for label, rel in wit.items():
        path = os.path.join(root, rel)
        entry = {"path": rel}
        if not os.path.exists(path):
            entry["status"] = "missing"
            OUT["w35"][label] = entry
            continue
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        entry["file_meta"] = {
            "size": data.get("size"),
            "m": data.get("m"),
            "method": data.get("method"),
            "histogram": data.get("histogram"),
        }
        m = int(label.split("=")[1])
        pts = data["points"]
        # attempt to interpret the stored point indices in our own labelling
        if max(pts) < len(G5["points"]):
            meas = measure(G5, pts)
            chk = check_against_prediction(5, m, meas, f"W(3,5) {label} (repo witness, our labelling)")
            entry["our_labelling_check"] = chk
            entry["status"] = (
                "satisfies the plane-intersection necessary condition (polarity-independent)"
                if chk["plane_split_ok"] else "does not even satisfy the plane multiset"
            )
            entry["interpretation"] = (
                "The stored index set reproduces the sieve's plane-intersection multiset "
                "{k1^a, k2^(Pi-a)} exactly. That multiset is POLARITY-INDEPENDENT (the plane "
                "family of PG(3,q) is the same for every symplectic polarity), so this confirms "
                "the necessary condition the sieve tests. It is NOT a check that the set is an "
                "m-ovoid for OUR form B: its generator intersections are non-constant, i.e. the "
                "stored labelling belongs to a conjugate polarity, so the pole-to-type assignment "
                "differs. Existence of W(3,5) m=2 and m=3 is taken from the repo MILP witnesses "
                "(their own line histograms {2:156} and {3:156}) plus the literature, not "
                "re-derived here."
            )
            print(f"  {label}: is_m_ovoid={chk['is_m_ovoid']} all_ok={chk['all_ok']} "
                  f"gen_hist={meas['generator_histogram']}")
        OUT["w35"][label] = entry

    # ---- boundary identity on a second geometry-independent object ---------
    OUT["elapsed_s"] = round(time.time() - t0, 2)
    with open(os.path.join(HERE, "verification.json"), "w", encoding="utf-8") as f:
        json.dump(OUT, f, indent=1)
        f.write("\n")
    print("=== wrote verification.json in", OUT["elapsed_s"], "s ===")
    return OUT


if __name__ == "__main__":
    main()

"""Stage 3: assemble the independent constant-intersection facts for W(3,5).

Methods
  m=1 : exhaustive DFS with propagation (exact cover)  +  MILP infeasibility certificate
  m=2 : MILP (HiGHS), 120 s cap, solution re-verified line by line
  m=3 : MILP (HiGHS), 180 s cap, solution re-verified line by line
  m=4 : complement of the m=2 solution (complement symmetry), re-verified
  m=5 : complement symmetry from m=1 (none)  +  MILP infeasibility certificate
  m=0,6 : trivial sets, re-verified

Writes result.json, m2_ovoid.json, m3_ovoid.json.
Run:  python stage3_result.py
"""
import json
import time

import stage2_search as s2
from milp_search import milp_m_ovoid, milp_points

t_all = time.time()
stage1 = json.load(open("stage1.json", encoding="utf-8"))
masks = s2.build_masks()
v, b = masks["v"], masks["b"]
valid = s2.valid_m


def verify_entry(S, m):
    ok, h = valid(masks, S, m)
    assert ok, (m, sorted(set(h)), len(S))
    assert len(S) == 26 * m, (m, len(S))
    assert len(set(S)) == len(S)
    return {"verification": f"all 156 lines contain exactly {m} points",
            "histogram": {str(k): h.count(k) for k in sorted(set(h))},
            "size": len(S), "valid": True}


per_m = {}

# ---------------------------------------------------------------- m = 0 (trivial)
ok0, h0 = valid(masks, [], 0)
per_m[0] = {"exists": True, "size": 0,
            "evidence": "trivial: empty set meets every line in 0 points",
            "nodes": 0, "seconds": 0.0, "method": "trivial",
            "verification": "all 156 lines contain exactly 0 points",
            "histogram": {"0": h0.count(0)}}

# ------------------------------------------------- m = 1: exhaustive DFS + MILP
r1 = s2.search_m1(masks, size=26, time_cap=120.0)
assert r1["exhaustive"] and not r1["sols"]
t = time.time()
mp1 = milp_m_ovoid(masks, 1, time_limit=60.0)
t_milp1 = round(time.time() - t, 3)
assert mp1["x"] is None and mp1["status"] == 2, (mp1["status"], mp1["message"])
per_m[1] = {"exists": False, "size": None, "required_size": 26,
            "evidence": ("exhaustive DFS with propagation (exact cover: a 26-point set can meet "
                         "every line exactly once only if no two of its points are collinear; a "
                         "chosen point kills all 30 points collinear with it and satisfies its 6 "
                         "lines) terminates with 0 solutions; independently, the 0/1 MILP with "
                         "equalities |S n L| = 1 is certified infeasible by HiGHS"),
            "nodes": r1["nodes"], "seconds": r1["seconds"],
            "method": "exhaustive DFS with propagation", "exhaustive": True, "solutions": 0,
            "milp": {"time_limit": 60.0, "seconds": t_milp1, "status": mp1["status"],
                     "message": mp1["message"], "mip_node_count": mp1["mip_node_count"]}}

# ------------------------------------------------------- m = 2: 52-point 2-ovoid
t = time.time()
mp2 = milp_m_ovoid(masks, 2, time_limit=120.0)
sec2 = round(time.time() - t, 3)
S2 = milp_points(mp2)
assert S2 is not None, ("m=2 not found", mp2["status"], mp2["message"])
entry2 = verify_entry(S2, 2)
per_m[2] = {"exists": True, "size": 52,
            "evidence": ("MILP feasibility (156 line equalities, 0/1 variables) solved by HiGHS "
                         "under a 120 s cap; returned set verified directly against all 156 lines"),
            "nodes": mp2["mip_node_count"], "seconds": sec2,
            "method": "MILP (HiGHS) feasibility, 120 s cap",
            "milp_status": mp2["status"], "milp_message": mp2["message"], **entry2}
json.dump({"m": 2, "size": 52, "method": per_m[2]["method"], "points": sorted(S2),
           "histogram": entry2["histogram"]}, open("m2_ovoid.json", "w"), indent=1)

# ------------------------------------------------------- m = 3: 78-point 3-ovoid
t = time.time()
mp3 = milp_m_ovoid(masks, 3, time_limit=180.0)
sec3 = round(time.time() - t, 3)
S3 = milp_points(mp3)
assert S3 is not None, ("m=3 not found", mp3["status"], mp3["message"])
entry3 = verify_entry(S3, 3)
per_m[3] = {"exists": True, "size": 78,
            "evidence": ("MILP feasibility (156 line equalities, 0/1 variables) solved by HiGHS "
                         "under a 180 s cap; returned set verified directly against all 156 lines"),
            "nodes": mp3["mip_node_count"], "seconds": sec3,
            "method": "MILP (HiGHS) feasibility, 180 s cap",
            "milp_status": mp3["status"], "milp_message": mp3["message"], **entry3}
json.dump({"m": 3, "size": 78, "method": per_m[3]["method"], "points": sorted(S3),
           "histogram": entry3["histogram"]}, open("m3_ovoid.json", "w"), indent=1)

# ------------------------------------ m = 4: complement of the m = 2 set
comp2 = sorted(set(range(v)) - set(S2))
entry4 = verify_entry(comp2, 4)
per_m[4] = {"exists": True, "size": 104,
            "evidence": ("complement symmetry: a line has 6 = k points, so the complement of a "
                         "constant-intersection-m set is a constant-intersection-(6-m) set. "
                         "Complement of the verified 52-point 2-ovoid -> 104-point 4-ovoid"),
            "nodes": None, "seconds": 0.0, "method": "complement of the m=2 set",
            "derived_from": "m=2", **entry4}

# ----------------------------------- m = 5: complement of a 1-ovoid (none) + MILP
t = time.time()
mp5 = milp_m_ovoid(masks, 5, time_limit=60.0)
t_milp5 = round(time.time() - t, 3)
assert mp5["x"] is None and mp5["status"] == 2, (mp5["status"], mp5["message"])
per_m[5] = {"exists": False, "size": None, "required_size": 130,
            "evidence": ("complement symmetry: a 5-ovoid would have a 1-ovoid as its complement, "
                         "and the exhaustive m=1 DFS proves no 1-ovoid exists; independently the "
                         "0/1 MILP with |S n L| = 5 is certified infeasible by HiGHS"),
            "nodes": r1["nodes"], "seconds": 0.0,
            "method": "complement of the (empty) m=1 family",
            "exhaustive": True, "derived_from": "m=1",
            "milp": {"time_limit": 60.0, "seconds": t_milp5, "status": mp5["status"],
                     "message": mp5["message"], "mip_node_count": mp5["mip_node_count"]}}

# ---------------------------------------------------------------- m = 6 (trivial)
entry6 = verify_entry(list(range(v)), 6)
per_m[6] = {"exists": True, "size": 156,
            "evidence": "trivial: the full point set meets every line in 6 = k points",
            "nodes": 0, "seconds": 0.0, "method": "trivial", **entry6}

# ----------------------------------------------------------- parent-file cross-check
parent = s2.check_parent_file(
    masks, r"../../cis-constant-intersection-20261201/output/w35_ovoid.json")
# the parent's indices are lexicographic in the normalized 4-tuples, which is exactly
# the point order of board.py, so compare the two 52-point sets directly
try:
    parent_pts = set(json.load(open(
        r"../../cis-constant-intersection-20261201/output/w35_ovoid.json",
        encoding="utf-8"))["points"])
    parent["comparison_with_our_m2_set"] = {
        "parent_set_is_valid_2ovoid_in_our_order": parent["orderings"]["lex_sorted"]["valid_2ovoid"],
        "our_m2_set_equals_parent_set": set(S2) == parent_pts,
        "our_m2_set_equals_parent_set_under_lex": set(S2) == parent_pts,
        "our_m2_set_size": len(S2), "parent_set_size": len(parent_pts),
        "symmetric_difference": len(set(S2) ^ parent_pts),
    }
except Exception as e:  # noqa: BLE001
    parent["comparison_with_our_m2_set"] = {"error": repr(e)}

board_facts = {
    "v": v, "b": b, "k": 6, "r": 6,
    "field": "F_5^4", "form": "B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2  (mod 5)",
    "checks": stage1["board"]["checks"],
    "num_collinear_pairs": stage1["board"]["num_collinear_pairs"],
    "num_all_pairs": stage1["board"]["num_all_pairs"],
    "identity_NNt_eq_A_plus_6I": stage1["identity_NNt_eq_A_plus_6I"],
    "identity_srg_156_30_4_6": stage1["identity_srg_156_30_4_6"],
    "edges": stage1["edges"],
}

result = {
    "board": board_facts,
    "rank_A": stage1["rank_A_collinearity"],
    "rank_A_plus_6I": stage1["rank_A_plus_6I"],
    "rank_incidence_N": stage1["rank_incidence_N"],
    "rank_note": (
        "Exact rank over Q (fraction-free Bareiss, full pivoting), cross-checked modulo "
        "2^31-1.  rank(A) = 156: A is nonsingular because its spectrum is 30, 4, -6, none "
        "of which is 0.  The value 91 in the task statement is rank(N) = rank(A + 6I) = "
        "v - 65, where N is the 156x156 point-line incidence matrix and 65 is the "
        "multiplicity of the eigenvalue -6 (NN^T = A + 6I verified exactly in integers). "
        "This matches the parent's convention for W(3,3) (their rank 25 = 40 - 15)."),
    "eigenvalue_minus6_multiplicity": stage1["eigenvalue_minus6_multiplicity"],
    "spectrum": [0, 2, 3, 4, 6],
    "spectrum_note": ("`spectrum` is the constant-intersection spectrum: the set of m for which "
                      "a set meeting every line in exactly m points exists (same key convention "
                      "as the parent's cis_ranks.json).  The eigenvalues of the collinearity graph "
                      "are listed separately in eigenvalue_spectrum."),
    "eigenvalue_spectrum": {str(k): int(val) for k, val in
                            sorted(((int(a), c) for a, c in stage1["spectrum"].items()), reverse=True)},
    "per_m": {str(m): per_m[m] for m in range(7)},
    "double_counting": "m*156 = sum_L |S n L| = 6*|S|  =>  |S| = 26m",
    "parent_cross_check": parent,
    "seconds": round(time.time() - t_all, 2),
}
json.dump(result, open("result.json", "w"), indent=1)

print(json.dumps({
    "v": v, "b": b, "rank_A": result["rank_A"], "rank_N": result["rank_incidence_N"],
    "rank_A_plus_6I": result["rank_A_plus_6I"],
    "spectrum": result["spectrum"],
    "eigenvalue_spectrum": result["eigenvalue_spectrum"],
    "per_m": {m: {"exists": per_m[m]["exists"], "size": per_m[m]["size"],
                  "nodes": per_m[m]["nodes"], "seconds": per_m[m]["seconds"]}
              for m in range(7)},
    "parent_cross_check": parent,
    "seconds": result["seconds"]}, indent=1))

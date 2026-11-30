"""Stage 3: assemble the independent constant-intersection facts for W(3,5).

Writes result.json + m2_ovoid.json + m3_ovoid.json in this directory.

Run:  python stage3_result.py
"""
import json
import time

import stage2_search as s2

t_all = time.time()
stage1 = json.load(open("stage1.json", encoding="utf-8"))
masks = s2.build_masks()
v, b = masks["v"], masks["b"]
hist = s2.histogram
valid = s2.valid_m


def dedupe(sets):
    seen, out = set(), []
    for S in sets:
        fs = frozenset(S)
        if fs not in seen:
            seen.add(fs)
            out.append(sorted(S))
    return out


def verify_entry(S, m):
    ok, h = valid(masks, S, m)
    assert ok, (m, sorted(set(h)), len(S))
    assert len(S) == 26 * m, (m, len(S))
    return {"verification": "all 156 lines contain exactly %d points" % m,
            "histogram": {str(k): h.count(k) for k in sorted(set(h))},
            "size": len(S), "valid": True}


per_m = {}

# ---------------------------------------------------------------- m = 0 (trivial)
S0 = []
ok0, h0 = valid(masks, S0, 0)
per_m[0] = {"exists": True, "size": 0,
            "evidence": "trivial: empty set meets every line in 0 points",
            "nodes": 0, "seconds": 0.0, "method": "trivial",
            "verification": "all 156 lines contain exactly 0 points",
            "histogram": {"0": h0.count(0)}}

# ------------------------------------------------- m = 1: exhaustive DFS (ovoids)
r1 = s2.search_m1(masks, size=26, time_cap=120.0)
assert r1["exhaustive"] and not r1["sols"], "m=1 search must be exhaustive and empty"
per_m[1] = {"exists": False, "size": None,
            "required_size": 26,
            "evidence": ("exhaustive DFS (exact cover: every line must receive exactly one of "
                         "the 26 points; a chosen point kills all points collinear with it and "
                         "satisfies its 6 lines) terminates with 0 solutions"),
            "nodes": r1["nodes"], "seconds": r1["seconds"],
            "method": "exhaustive DFS with propagation (no time-out)",
            "exhaustive": True, "solutions": 0}

# ------------------------------------------------------- m = 2: 52-point 2-ovoid
m2 = None
cp2 = s2.cp_m_ovoid(masks, 2, time_cap=120.0, seed=0, max_sols=1)
sols2 = dedupe(cp2["sets"])
if sols2:
    m2 = {"set": sols2[0], "method": "CP backtracking with unit propagation",
          "nodes": cp2["nodes"], "seconds": cp2["seconds"], "aborted": cp2["aborted"]}
else:  # fallback: simulated annealing
    sa2 = s2.sa_m_ovoid(masks, 2, time_cap=120.0, seed=11)
    if sa2:
        m2 = {"set": sorted(sa2["set"]), "method": sa2["method"],
              "nodes": None, "seconds": sa2["seconds"], "aborted": False}
assert m2 is not None, "m=2 set not found"
entry2 = verify_entry(m2["set"], 2)
per_m[2] = {"exists": True, "size": 52, "evidence": m2["method"] + "; set found and verified",
            "nodes": m2["nodes"], "seconds": m2["seconds"], "aborted": m2["aborted"],
            **entry2}
json.dump({"m": 2, "size": 52, "method": m2["method"], "points": m2["set"],
           "histogram": entry2["histogram"]}, open("m2_ovoid.json", "w"), indent=1)

# ------------------------------------------------------- m = 3: 78-point 3-ovoid
m3 = None
cp3 = s2.cp_m_ovoid(masks, 3, time_cap=180.0, seed=0, max_sols=1)
sols3 = dedupe(cp3["sets"])
if sols3:
    m3 = {"set": sols3[0], "method": "CP backtracking with unit propagation",
          "nodes": cp3["nodes"], "seconds": cp3["seconds"], "aborted": cp3["aborted"]}
else:
    sa3 = s2.sa_m_ovoid(masks, 3, time_cap=180.0, seed=11)
    if sa3:
        m3 = {"set": sorted(sa3["set"]), "method": sa3["method"],
              "nodes": None, "seconds": sa3["seconds"], "aborted": False}
assert m3 is not None, "m=3 set not found"
entry3 = verify_entry(m3["set"], 3)
per_m[3] = {"exists": True, "size": 78, "evidence": m3["method"] + "; set found and verified",
            "nodes": m3["nodes"], "seconds": m3["seconds"], "aborted": m3["aborted"],
            **entry3}
json.dump({"m": 3, "size": 78, "method": m3["method"], "points": m3["set"],
           "histogram": entry3["histogram"]}, open("m3_ovoid.json", "w"), indent=1)

# ------------------------------------ m = 4: complement of the m = 2 set (26*2 -> 26*4)
comp2 = sorted(set(range(v)) - set(m2["set"]))
entry4 = verify_entry(comp2, 4)
per_m[4] = {"exists": True, "size": 104,
            "evidence": ("complement symmetry: the complement of an m-ovoid is a (6-m)-ovoid, "
                         "so the complement of the verified 52-point 2-ovoid is a 104-point 4-ovoid"),
            "nodes": None, "seconds": 0.0, "method": "complement of the m=2 set",
            **entry4}

# ----------------------------------- m = 5: complement of a 1-ovoid, which does not exist
per_m[5] = {"exists": False, "size": None, "required_size": 130,
            "evidence": ("complement symmetry: a 5-ovoid would have a 1-ovoid as its complement; "
                         "the exhaustive m=1 DFS proves that no 1-ovoid exists"),
            "nodes": r1["nodes"], "seconds": 0.0,
            "method": "complement of the (empty) m=1 family", "exhaustive": True}

# ---------------------------------------------------------------- m = 6 (trivial)
S6 = list(range(v))
entry6 = verify_entry(S6, 6)
per_m[6] = {"exists": True, "size": 156,
            "evidence": "trivial: the full point set meets every line in 6 = k points",
            "nodes": 0, "seconds": 0.0, "method": "trivial", **entry6}

# ----------------------------------------------------------- parent-file cross-check
parent = s2.check_parent_file(
    masks, r"../../cis-constant-intersection-20261201/output/w35_ovoid.json")

board_facts = {
    "v": v, "b": b, "k": 6, "r": 6,
    "field": "F_5^4", "form": "B(x,y)=x0*y1-x1*y0+x2*y3-x3*y2 mod 5",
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
    "rank_note": ("rank over Q of the collinearity adjacency A is 156 (A is nonsingular: its "
                  "spectrum is 30,4,-6, none of which is 0).  The rank 91 in the task statement "
                  "is rank(N) = rank(A+6I) = v - 65, where N is the 156x156 point-line incidence "
                  "matrix and 65 is the multiplicity of the eigenvalue -6; this is the same "
                  "convention the parent used for W(3,3) (rank 25 = 40 - 15)."),
    "eigenvalue_minus6_multiplicity": stage1["eigenvalue_minus6_multiplicity"],
    "spectrum": {str(k): int(val) for k, val in
                 sorted(((int(a), c) for a, c in stage1["spectrum"].items()), reverse=True)},
    "cis_spectrum": [0, 2, 3, 4, 6],
    "per_m": {str(m): per_m[m] for m in range(7)},
    "double_counting": "m*156 = sum_L |S n L| = 6*|S|  =>  |S| = 26m",
    "parent_cross_check": parent,
    "seconds": round(time.time() - t_all, 2),
}
json.dump(result, open("result.json", "w"), indent=1)

print(json.dumps({"spectrum": result["spectrum"],
                  "rank_A": result["rank_A"], "rank_N": result["rank_incidence_N"],
                  "rank_A_plus_6I": result["rank_A_plus_6I"],
                  "per_m": {m: {"exists": per_m[m]["exists"], "size": per_m[m]["size"],
                                "nodes": per_m[m]["nodes"], "seconds": per_m[m]["seconds"]}
                            for m in range(7)},
                  "seconds": result["seconds"]}, indent=1))

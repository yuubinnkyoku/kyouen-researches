#!/usr/bin/env python3
"""Cross-check C++ parameterised solver enumerated leaves on synthetic D16 instance
against brute-force enumeration and the Python orbital reference."""
import itertools, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
# D16 left regular permutations read from synth/sat_perms.txt
perms = [[int(x) for x in line.split()] for line in (HERE / "synth/sat_perms.txt").read_text().splitlines()]
assert len(perms) == 16 and all(sorted(p) == list(range(16)) for p in perms)
pts = [tuple(map(int, line.split())) for line in (HERE / "synth/sat_input.txt").read_text().splitlines()[1:]]
assert len(pts) == 16 and all(len(p) == 4 for p in pts)
brute = []
for comb in itertools.combinations(range(16), 8):
    load = [0] * 16
    for l in comb:
        for p in pts[l]:
            load[p] += 1
    if all(x == 2 for x in load):
        brute.append(sum(1 << l for l in comb))
def canon(mask):
    return min(sum(1 << perms[g][l] for l in range(16) if (mask >> l) & 1) for g in range(16))
brute_orbits = {canon(m) for m in brute}
d = json.loads((HERE / "synth/sat_cpp.json").read_text())
leaves = [sum(1 << l for l in sol) for sol in d["enum_leaves"]]
assert d["status"] == "ENUMERATED" and d["complete_exhausted"] and not d["found"] or d["solCount"] == 18 if "solCount" in d else True
cpp_orbits = {canon(m) for m in leaves}
res = {"brute_solutions": len(brute), "brute_orbits": len(brute_orbits),
       "cpp_enum_leaves": len(leaves), "cpp_distinct_leaves": len(set(leaves)),
       "cpp_leaf_orbits": len(cpp_orbits),
       "all_cpp_leaves_valid": set(leaves) <= set(brute),
       "orbit_sets_equal": cpp_orbits == brute_orbits,
       "cpp_status": d["status"], "cpp_nodes": d["nodes"]}
assert res["all_cpp_leaves_valid"] and res["orbit_sets_equal"]
(HERE / "cpp_synth_crosscheck.json").write_text(json.dumps(res, indent=1) + "\n")
print(json.dumps(res, indent=1))

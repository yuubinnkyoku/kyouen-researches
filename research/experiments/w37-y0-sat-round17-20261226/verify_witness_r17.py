"""Independent geometry-level verifier for any round16 SAT witness.

Rebuilds W(3,7) from tracked wplane.py, checks Y0 (tracked dual_q7_m2.json)
is a 2-cover, and for each witnesses/*.json verifies that the union of Y0 and
the reported z_lines is a 200-line load-4 cover, equivalently Z is a 100-line
2-cover disjoint from Y0.  Does not trust solve_one.py or CNF encodings.
"""
from __future__ import annotations
import json, sys
from pathlib import Path
from collections import Counter

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane


def main():
    geo = wplane.build(7)
    lines = geo["iso_lines"]; through = geo["lines_through"]; n = geo["n"]
    assert len(lines) == 400
    y0 = sorted(json.loads((REPO / "research/experiments/w37-frame-pgl-orbit-20261225/input/dual_q7_m2.json").read_text())["solution"])
    y0set = set(y0)
    def loads(S):
        return Counter(sum(1 for L in through[p] if L in S) for p in range(n))
    y0_checks = {"size": len(y0), "distinct": len(y0set), "point_loads": dict(loads(y0set))}
    assert y0_checks == {"size": 100, "distinct": 100, "point_loads": {2: 400}}, y0_checks
    wfiles = sorted((HERE / "witnesses").glob("*.json"))
    out = {"y0": y0_checks, "witness_count": len(wfiles), "witnesses": {}}
    okany = False
    for wf in wfiles:
        rec = json.loads(wf.read_text())
        m = rec.get("model", {})
        full = m.get("full_lines", []); z = m.get("z_lines", [])
        fullset = set(full); zset = set(z)
        checks = {
            "z_size": len(z), "z_distinct": len(zset), "z_all_valid_line_ids": all(isinstance(x, int) and 0 <= x < len(lines) for x in z),
            "z_disjoint_y0": len(zset & y0set) == 0,
            "full_size": len(full), "full_distinct": len(fullset),
            "full_is_y0_union_z": fullset == (y0set | zset),
            "z_point_loads": dict(loads(zset)),
            "full_point_loads": dict(loads(fullset)),
        }
        ok = (len(z) == 100 and len(zset) == 100 and checks["z_all_valid_line_ids"] and checks["z_disjoint_y0"]
              and len(full) == 200 and len(fullset) == 200 and checks["full_is_y0_union_z"]
              and checks["z_point_loads"] == {2: 400} and checks["full_point_loads"] == {4: 400})
        checks["VALID_INDEPENDENT_GEOMETRY"] = ok
        checks["z_lines_sorted"] = sorted(z)
        out["witnesses"][wf.name] = checks
        okany = okany or ok
        print(wf.name, "VALID" if ok else "INVALID", {k: checks[k] for k in ["z_size", "z_distinct", "z_disjoint_y0", "z_point_loads", "full_size", "full_point_loads"]})
    out["any_valid_witness"] = okany
    (HERE / "witness_independent_verification.json").write_text(json.dumps(out, indent=1) + "\n")
    print("witness_count", len(wfiles), "any_valid", okany)
    return 0

if __name__ == "__main__":
    sys.exit(main())

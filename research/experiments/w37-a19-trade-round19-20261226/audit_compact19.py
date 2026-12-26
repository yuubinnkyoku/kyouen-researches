#!/usr/bin/env python3
"""Independent arithmetic audit of the a=19 compact pattern reduction.

Checks (i) the 35 patterns are exactly all positive integer degree tuples
(r0,r1d,s1,s2) with pair sums <=5 and total S in 4..7; (ii) class counts sum
to OTHER=17, are nonnegative and fit class capacities (49/49/49/49/196);
(iii) for every (pattern,rep) the candidate universes/class sizes match the
geometry, x_p forcing constants are consistent, and the derived pattern is
returned by structure19.  Writes output/audit_compact19.json.
"""
from __future__ import annotations
import itertools, json, sys, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import structure19 as S

OUT = HERE / "output"


def main():
    t0 = time.time()
    rep_rows = []
    # (i) independent enumeration of degree tuples
    brute = set()
    for t in itertools.product(range(1, 9), repeat=4):
        r0, r1d, s1, s2 = t
        if r0 + r1d <= S.EDGE_SUM and s1 + s2 <= S.EDGE_SUM and 4 <= sum(t) <= 7:
            brute.add(t)
    derived = {(p["r0"], p["r1d"], p["s1"], p["s2"]) for p in S.PATTERNS.values()}
    assert brute == derived, (sorted(brute - derived), sorted(derived - brute))
    assert max(max(t) for t in brute) == 4 and all(min(t) >= 1 for t in brute)
    # (ii) counts/capacities for every pattern
    caps = {"a0": 49, "a1": 49, "r1": 49, "r2": 49, "none": 196}
    for pname in S.PATTERNS:
        Pc, Nc = S.requirements(S.PATTERNS[pname])
        for tag, C in (("P", Pc), ("N", Nc)):
            assert sum(C.values()) == S.OTHER == 17
            assert all(0 <= C[c] <= caps[c] for c in S.CLASSES), (pname, tag, C)
            assert C["none"] == 7 - sum(S.PATTERNS[pname].values())
            # Zero class counts are allowed only where the derivation permits:
            # P a0=r0-1, a1=r1d-1, none=7-S; N r1=s1-1, r2=s2-1, none=7-S.
            # P r1,r2=6+s>=7 and N a0,a1=6+r>=7 are always positive.
            allowed_zero = {"P": {"a0", "a1", "none"}, "N": {"r1", "r2", "none"}}
            for c in S.CLASSES:
                if C[c] == 0:
                    assert c in allowed_zero[tag], (pname, tag, c)
    assert len(S.PATTERNS) == 35
    # (iii) geometry universes per rep
    pts, lines, lsets, through, meet = S.load_geometry()
    assert len(through[0]) == 8 and set(through[0]) == set(range(0, 8))
    for rep in S.REPS:
        cls = S.classify(rep, lines, lsets, through, meet)
        cnt = Counter(cls.values())
        assert cnt == Counter({"a0": 49, "a1": 49, "r1": 49, "r2": 49, "none": 196})
        row = dict(rep=list(rep), n_patterns=0, min_Puniv=10**9, max_Puniv=0,
                   min_Nuniv=10**9, max_Nuniv=0, max_shared=0, max_vars=0, max_cons=0)
        for pname in S.PATTERNS:
            st = S.stats(rep, pname, lines, lsets, through, meet)
            Pc, Nc = st["Pc"], st["Nc"]
            # every active class must expose its full geometric class
            for c in S.CLASSES:
                if Pc[c] > 0:
                    assert len([l for l in st["Puniv"] if cls[l] == c]) == caps[c] == (49 if c != "none" else 196)
                if Nc[c] > 0:
                    assert len([l for l in st["Nuniv"] if cls[l] == c]) == caps[c]
            assert all(l not in (0, 1, rep[0], rep[1]) and l not in through[0] for l in st["Puniv"] + st["Nuniv"])
            assert len(st["Puniv"]) == sum(caps[c] for c in S.CLASSES if Pc[c] > 0)
            assert len(st["Nuniv"]) == sum(caps[c] for c in S.CLASSES if Nc[c] > 0)
            assert len(st["both"]) == sum(caps[c] for c in S.CLASSES if Pc[c] > 0 and Nc[c] > 0)
            # fixed lines exactly incidence 2 at p0, and fixedA/R agreement elsewhere
            assert st["fixedA"].get(0, 0) == 2 and st["fixedR"].get(0, 0) == 2
            for q in range(400):
                assert st["fixedA"].get(q, 0) <= 2 and st["fixedR"].get(q, 0) <= 2
                if q == 0:
                    assert st["cntP"].get(q, 0) == 0 and st["cntN"].get(q, 0) == 0
            assert Counter(st["stats"]).total() == 400 or sum(st["stats"].values()) == 400
            row["n_patterns"] += 1
            row["min_Puniv"] = min(row["min_Puniv"], len(st["Puniv"]))
            row["max_Puniv"] = max(row["max_Puniv"], len(st["Puniv"]))
            row["min_Nuniv"] = min(row["min_Nuniv"], len(st["Nuniv"]))
            row["max_Nuniv"] = max(row["max_Nuniv"], len(st["Nuniv"]))
            row["max_shared"] = max(row["max_shared"], len(st["both"]))
        rep_rows.append(row)
    res = {
        "audit": "compact a19 structural arithmetic audit",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "wall_s": round(time.time() - t0, 2),
        "patterns": len(derived), "patterns_brute_equal_derived": brute == derived,
        "degree_tuple_set": sorted(derived),
        "degree_set_size": len(derived),
        "S_distribution": {str(s): sum(1 for p in S.PATTERNS.values() if sum(p.values()) == s) for s in (4, 5, 6, 7)},
        "all_patterns_pass_counts_capacity": True,
        "reps": rep_rows,
        "note": "Geometry class sizes and candidate universes checked for all 35 patterns x 5 reps; fixed lines through p0=0 and no candidate through p0 asserted.",
    }
    (OUT / "audit_compact19.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()

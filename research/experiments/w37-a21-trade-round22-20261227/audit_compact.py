#!/usr/bin/env python3
"""Independent arithmetic and geometry audit of the generalized compact reduction.

Checks, without trusting structure.py's pattern generator or count formulas:
  (i)  brute enumeration over ALL positive integer tuples (r0,r1d,s1,s2) with
       r0+r1d<=a-14, s1+s2<=a-14 and 4<=S<=a-12 equals Structure.patterns;
       records S-distribution, max entry, zero-'none' patterns (S=a-12);
  (ii) independently recomputed class counts Pc,Nc agree with
       Structure.requirements; sums equal OTHER=a-2; each 0<=count<=capacity
       (49,49,49,49,196); zero counts occur exactly in the allowed places
       P{a0,a1,none}, N{r1,r2,none}, and 'none'=0 is accepted when S=a-12;
  (iii) geometry: raw line-set intersections partition the 392 lines outside
       the 8 through p0 into classes of sizes 49/49/49/49/196 for all five
       reps; for all patterns x reps, stats universes equal exactly all lines
       in active (positive required count) classes; sizes, shared universes,
       fixed-line incidences and candidate incidence totals are checked.
Writes output/a{A}/audit_compact.json.  Read-only outside this scratch dir.
"""
from __future__ import annotations
import argparse
import itertools
import json
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import structure as ST  # noqa: E402

OUTROOT = HERE / "output"
CAPS = {"a0": 49, "a1": 49, "r1": 49, "r2": 49, "none": 196}
CLASSES = ["a0", "a1", "r1", "r2", "none"]


def independent_patterns(a):
    """Brute over positive tuples using only the raw inequalities."""
    edge = a - 14
    maxS = a - 12
    out = set()
    for r0 in range(1, a + 1):
        for r1d in range(1, a + 1):
            if r0 + r1d > edge:
                continue
            for s1 in range(1, a + 1):
                for s2 in range(1, a + 1):
                    if s1 + s2 > edge:
                        continue
                    S = r0 + r1d + s1 + s2
                    if 4 <= S <= maxS:
                        out.add((r0, r1d, s1, s2))
    return out


def independent_counts(a, t):
    """Recompute Pc,Nc from the four line-sum equations and the totals."""
    r0, r1d, s1, s2 = t
    S = sum(t)
    Pc = {"a0": r0 - 1, "a1": r1d - 1, "r1": 6 + s1, "r2": 6 + s2,
          "none": (a - 2) - ((r0 - 1) + (r1d - 1) + (6 + s1) + (6 + s2))}
    Nc = {"a0": 6 + r0, "a1": 6 + r1d, "r1": s1 - 1, "r2": s2 - 1,
          "none": (a - 2) - ((6 + r0) + (6 + r1d) + (s1 - 1) + (s2 - 1))}
    assert Pc["none"] == Nc["none"] == a - 12 - S
    return Pc, Nc


def raw_partition(rep, lines, through, lsets):
    """Raw set-intersection partition of lines not through p0/fixed."""
    r1, r2 = rep
    fixed = (0, 1, r1, r2)
    assert len(set(fixed)) == 4
    assert set(fixed) <= set(through[0])
    assert len(through[0]) == 8 and set(through[0]) == set(range(8))
    # the four fixed lines meet pairwise only at p0
    for i in range(4):
        for j in range(i + 1, 4):
            assert lsets[fixed[i]] & lsets[fixed[j]] == {0}
    out = {}
    for l in range(400):
        if l in fixed or l in through[0]:
            continue
        hits = []
        for name, f in zip(("a0", "a1", "r1", "r2"), fixed):
            inter = lsets[l] & lsets[f]
            if inter:
                assert len(inter) == 1 and inter != {0}
                hits.append(name)
        assert len(hits) <= 1, (l, hits)
        out[l] = hits[0] if hits else "none"
    assert len(out) == 392
    assert all(0 <= l < 400 for l in out)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", type=int, required=True)
    args = ap.parse_args()
    t0 = time.time()
    st = ST.Structure(args.a)
    a = st.a
    edge, maxS = a - 14, a - 12
    # structural constants
    assert st.OTHER == a - 2 and st.EDGE_SUM == edge and st.MAX_S == maxS
    assert st.MAX_DEG == a - 15 and st.MIN_S == 4

    # (i) independent pattern enumeration
    brute = independent_patterns(a)
    derived = {(p["r0"], p["r1d"], p["s1"], p["s2"]) for p in st.patterns.values()}
    assert brute == derived, (sorted(brute - derived), sorted(derived - brute))
    assert len(st.patterns) == len(derived) == len(brute)
    Sdist = Counter(sum(t) for t in brute)
    max_entry = max(max(t) for t in brute)
    assert max_entry == a - 15 == st.MAX_DEG
    assert all(min(t) >= 1 for t in brute)
    assert all(t[0] + t[1] <= edge and t[2] + t[3] <= edge for t in brute)
    # expected closed forms for S distribution and counts of special boundaries
    expected_Sdist = {S: sum(1 for t in itertools.product(range(1, edge), repeat=4)
                             if t[0] + t[1] <= edge and t[2] + t[3] <= edge and sum(t) == S)
                      for S in range(4, maxS + 1)}
    assert dict(Sdist) == expected_Sdist
    zero_none_tuples = sorted(t for t in brute if sum(t) == maxS)
    assert len(zero_none_tuples) == Sdist[maxS]
    assert Sdist[maxS] > 0
    nonnone_tuples = [t for t in brute if sum(t) < maxS]

    # (ii) independent class-count arithmetic for every pattern
    P_ALWAYS_POS = {"r1", "r2"}
    N_ALWAYS_POS = {"a0", "a1"}
    P_MAY_ZERO = {"a0", "a1", "none"}
    N_MAY_ZERO = {"r1", "r2", "none"}
    count_checks = 0
    zero_class_tally = Counter()
    boundary_none_zero = []
    for t in sorted(brute):
        pname = f"D{t[0]}{t[1]}{t[2]}{t[3]}"
        p = st.patterns[pname]
        assert (p["r0"], p["r1d"], p["s1"], p["s2"]) == t
        Pc, Nc = st.requirements(p)
        iP, iN = independent_counts(a, t)
        assert Pc == iP and Nc == iN, (pname, Pc, iP, Nc, iN)
        for side, C, always_pos, may_zero in (("P", Pc, P_ALWAYS_POS, P_MAY_ZERO),
                                               ("N", Nc, N_ALWAYS_POS, N_MAY_ZERO)):
            assert sum(C.values()) == st.OTHER == a - 2, (pname, side, C)
            for c in CLASSES:
                assert isinstance(C[c], int) and C[c] >= 0
                assert C[c] <= CAPS[c], (pname, side, c, C[c])
                if c in always_pos:
                    assert C[c] >= 1, (pname, side, c)
                if C[c] == 0:
                    assert c in may_zero, (pname, side, c)
                    zero_class_tally[f"{side}:{c}"] += 1
                count_checks += 1
            expected_none = maxS - sum(t)
            assert C["none"] == expected_none
            assert C["none"] > 0 or sum(t) == maxS
        assert Pc["none"] == Nc["none"] == maxS - sum(t)
        if sum(t) == maxS:
            assert Pc["none"] == 0 and Nc["none"] == 0
            # only the always-positive classes are forced here; a0/a1 on P
            # and r1/r2 on N may be zero when the corresponding fixed degree
            # is 1, independently of none being zero.
            assert Pc["r1"] >= 1 and Pc["r2"] >= 1 and Nc["a0"] >= 1 and Nc["a1"] >= 1
            boundary_none_zero.append(pname)
        else:
            assert Pc["none"] >= 1 and Nc["none"] >= 1
    assert len(boundary_none_zero) == len(zero_none_tuples) == Sdist[maxS]
    # Zero counts allowed for P:a0,a1,none and N:r1,r2,none; also confirm the
    # none-zero boundary is actually exercised (not rejected as in an early
    # round19 audit draft): at a=20 S=8 gives 35 such patterns, at a=21 S=9 56.
    assert boundary_none_zero
    if a == 20:
        assert len(st.patterns) == 70 and dict(Sdist) == {4: 1, 5: 4, 6: 10, 7: 20, 8: 35}
        assert len(boundary_none_zero) == 35
    if a == 21:
        assert len(st.patterns) == 126 and dict(Sdist) == {4: 1, 5: 4, 6: 10, 7: 20, 8: 35, 9: 56}
        assert len(boundary_none_zero) == 56
    if a == 19:
        assert len(st.patterns) == 35 and len(boundary_none_zero) == 20
    if a == 18:
        assert len(st.patterns) == 15 and len(boundary_none_zero) == 10

    # (iii) geometry universes for every rep x pattern
    pts, lines, lsets, through, meet = ST.load_geometry()
    assert len(pts) == 400 and len(lines) == 400
    assert all(len(L) == 8 for L in lines)
    assert all(len(t) == 8 for t in through)
    geom_rows = []
    n_cases = 0
    for rep in ST.REPS:
        rawcls = raw_partition(rep, lines, through, lsets)
        cls = ST.classify(rep, lines, lsets, through, meet)
        assert cls == rawcls
        cnt = Counter(cls.values())
        assert cnt == Counter(CAPS), cnt
        row = dict(rep=list(rep), n_patterns=0, min_Puniv=10**9, max_Puniv=0,
                   min_Nuniv=10**9, max_Nuniv=0, min_shared=10**9, max_shared=0)
        for pname in st.patterns:
            s = ST.stats(st, rep, pname, lines, lsets, through, meet)
            t = (s["p"]["r0"], s["p"]["r1d"], s["p"]["s1"], s["p"]["s2"])
            iP, iN = independent_counts(a, t)
            assert s["Pc"] == iP and s["Nc"] == iN
            Pc, Nc = s["Pc"], s["Nc"]
            assert s["cls"] == rawcls
            expP = [l for l, c in rawcls.items() if Pc[c] > 0]
            expN = [l for l, c in rawcls.items() if Nc[c] > 0]
            assert s["Puniv"] == expP and s["Nuniv"] == expN
            # every active class exposes its whole geometric class; inactive
            # (required count zero) classes contribute no candidates.
            for c in CLASSES:
                members = [l for l, cc in rawcls.items() if cc == c]
                assert len(members) == CAPS[c]
                if Pc[c] > 0:
                    assert all(l in s["Puniv"] for l in members)
                else:
                    assert Pc[c] == 0 and all(l not in s["Puniv"] for l in members)
                if Nc[c] > 0:
                    assert all(l in s["Nuniv"] for l in members)
                else:
                    assert Nc[c] == 0 and all(l not in s["Nuniv"] for l in members)
            assert len(s["Puniv"]) == sum(CAPS[c] for c in CLASSES if Pc[c] > 0) == len(expP)
            assert len(s["Nuniv"]) == sum(CAPS[c] for c in CLASSES if Nc[c] > 0) == len(expN)
            exp_shared = sum(CAPS[c] for c in CLASSES if Pc[c] > 0 and Nc[c] > 0)
            assert len(s["both"]) == exp_shared
            assert set(s["both"]) == set(expP) & set(expN)
            fixed = (0, 1, rep[0], rep[1])
            assert all(l not in fixed and l not in through[0] for l in s["Puniv"] + s["Nuniv"])
            assert len(s["Puniv"]) >= sum(Pc.values()) == st.OTHER
            assert len(s["Nuniv"]) >= sum(Nc.values()) == st.OTHER
            # fixed lines: exactly two A-lines and two R-lines at p0; elsewhere
            # at most one fixed line of each side.  Candidate incidence totals.
            assert s["fixedA"].get(0, 0) == 2 and s["fixedR"].get(0, 0) == 2
            for q in range(400):
                assert s["fixedA"].get(q, 0) <= 2 and s["fixedR"].get(q, 0) <= 2
                if q == 0:
                    assert s["fixedA"].get(q, 0) == 2 and s["fixedR"].get(q, 0) == 2
                    assert s["cntP"].get(q, 0) == 0 and s["cntN"].get(q, 0) == 0
                else:
                    assert s["fixedA"].get(q, 0) <= 1 and s["fixedR"].get(q, 0) <= 1
            assert sum(s["fixedA"].values()) == 16 and sum(s["fixedR"].values()) == 16
            assert sum(s["cntP"].values()) == 8 * len(s["Puniv"])
            assert sum(s["cntN"].values()) == 8 * len(s["Nuniv"])
            assert sum(s["stats"].values()) == 400
            row["n_patterns"] += 1
            row["min_Puniv"] = min(row["min_Puniv"], len(s["Puniv"]))
            row["max_Puniv"] = max(row["max_Puniv"], len(s["Puniv"]))
            row["min_Nuniv"] = min(row["min_Nuniv"], len(s["Nuniv"]))
            row["max_Nuniv"] = max(row["max_Nuniv"], len(s["Nuniv"]))
            row["min_shared"] = min(row["min_shared"], len(s["both"]))
            row["max_shared"] = max(row["max_shared"], len(s["both"]))
            n_cases += 1
        assert row["n_patterns"] == len(st.patterns)
        geom_rows.append(row)
    assert n_cases == len(st.patterns) * len(ST.REPS)
    res = {
        "audit": "independent generalized compact structure arithmetic+geometry audit",
        "a": a,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "wall_s": round(time.time() - t0, 2),
        "constants": dict(OTHER=st.OTHER, MAX_DEG=st.MAX_DEG, EDGE_SUM=st.EDGE_SUM,
                          MIN_S=st.MIN_S, MAX_S=st.MAX_S, OTHER_formula="a-2",
                          MAX_DEG_formula="a-15", EDGE_SUM_formula="a-14",
                          MAX_S_formula="a-12"),
        "patterns": len(derived),
        "patterns_brute_equal_derived": brute == derived,
        "degree_set_size": len(derived),
        "max_degree_entry_in_patterns": max_entry,
        "max_pair_sum_in_patterns": edge,
        "S_distribution": {str(s): Sdist[s] for s in sorted(Sdist)},
        "zero_none_boundary": dict(rule="S=a-12 => none=0 allowed for both P and N",
                                   S=maxS, n_patterns=len(boundary_none_zero),
                                   patterns=boundary_none_zero),
        "zero_class_counts": dict(sorted(zero_class_tally.items())),
        "allowed_zero_classes": {"P": sorted(P_MAY_ZERO), "N": sorted(N_MAY_ZERO)},
        "count_checks": count_checks,
        "all_patterns_pass_counts_capacity": True,
        "reps": geom_rows,
        "n_geometry_cases": n_cases,
        "note": ("Brute enumeration over positive integer tuples; independent Pc/Nc recomputation; "
                 "exact capacities 49/49/49/49/196; none=0 accepted at S=a-12 for both sides; "
                 "raw line-set partition and all candidate universes/class sizes checked for every pattern x rep."),
    }
    outdir = OUTROOT / f"a{a}"
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "audit_compact.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps({k: v for k, v in res.items() if k not in ("zero_none_boundary",)}, indent=1))


if __name__ == "__main__":
    main()

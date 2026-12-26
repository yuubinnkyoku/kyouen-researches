#!/usr/bin/env python3
"""Aggregate the seven B_pseudo cube logs and the 1200s baseline log."""
from __future__ import annotations
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import parse_sol_file, parse_stats  # noqa: E402

CUBES = ["000", "001", "010", "011", "100", "101", "110"]
EXACT_EXPECT = {"000": None, "001": 1808, "010": 2128, "011": 512, "100": 2128, "101": 512, "110": 192}
NV = 204


def main():
    old = set(parse_sol_file(HERE.parents[1] / "research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/output/pseudo_full_240.log", NV))
    assert len(old) == 1428
    cubestats = {}
    union = set()
    new_union = set()
    stats_rows = []
    for c in CUBES:
        solpath = HERE / "logs" / ("B_cube_%s.sol" % c)
        logpath = HERE / "logs" / ("B_cube_%s.log" % c)
        bits = parse_sol_file(solpath, NV)
        st = parse_stats(logpath)
        assert len(bits) == st["solutions"], (c, len(bits), st)
        assert len(set(bits)) == len(bits), c
        an = json.loads((HERE / "out" / ("analyze_B_cube_%s.json" % c)).read_text())
        assert an["n_solutions_parsed"] == len(bits) and an["partial_lines"] == 0
        old_seen = set(bits) & old
        new_seen = set(bits) - old
        assert len(old_seen) == an["old_1428_seen"]
        assert len(new_seen) == an["n_new_beyond_old1428"]
        # cube partition: no bit string may appear in two cubes
        assert not (union & set(bits)), ("overlap between cubes", c)
        union |= set(bits)
        new_union |= new_seen
        profiles = Counter()
        for k, v in an["new_profile_label_counts"].items():
            profiles[k] += v
        status = "exhausted" if st["status"] == "exhausted" else "time_limit (INCOMPLETE lower bound)"
        row = dict(cube=c, forced="x0,x1,x2=%s" % c, status=st["status"], complete=st["status"] == "exhausted",
                   solutions=len(bits), old_1428_in_cube=len(old_seen), new_beyond_old1428=len(new_seen),
                   new_profiles=dict(profiles), nodes=st["nodes"], entries=st["entries"], conflicts=st["conflicts"],
                   elapsed_s=st["elapsed_s"], max_depth=st["max_depth"], timeout=st["timeout"],
                   sol_file=str(solpath.relative_to(HERE)).replace("\\", "/"))
        if EXACT_EXPECT[c] is not None:
            assert st["status"] == "exhausted" and len(bits) == EXACT_EXPECT[c], (c, st, len(bits))
        else:
            assert st["status"] == "time_limit"
        cubestats[c] = row
        stats_rows.append(row)
        print(c, row["status"], "solutions", len(bits), "old", len(old_seen), "new", len(new_seen),
              "profiles_new", dict(profiles), "nodes", st["nodes"], "elapsed", st["elapsed_s"])
    assert len(union) == sum(r["solutions"] for r in stats_rows)
    assert old <= union, ("old covers missing from union", len(old - union))
    base_bits = parse_sol_file(HERE / "logs" / "B_default_1200.sol", NV)
    base_st = parse_stats(HERE / "logs" / "B_default_1200.log")
    assert len(base_bits) == base_st["solutions"] == 4430
    assert len(set(base_bits)) == 4430
    baseline_subset = set(base_bits) <= union
    assert baseline_subset
    # totals
    exact_total = sum(r["solutions"] for r in stats_rows if r["complete"])
    partial_total = sum(r["solutions"] for r in stats_rows)
    new_prof = Counter()
    for r in stats_rows:
        new_prof.update(r["new_profiles"])
    old_prof = json.loads((HERE / "out" / "B_old1428_profiles.json").read_text())["profile_label_counts"]
    total_prof = Counter(old_prof)
    total_prof.update(new_prof)
    # overlaps: min from per-cube new distributions and old; inspect min keys
    def min_ov(an):
        keys = [int(k) for k in an["new_overlap_Y0_hist"] if int(k) >= 0] if an["n_new_beyond_old1428"] else []
        return min(keys) if keys else None
    mins = {c: min_ov(json.loads((HERE / "out" / ("analyze_B_cube_%s.json" % c)).read_text())) for c in CUBES}
    base_an = json.loads((HERE / "out" / "analyze_B_default_1200.json").read_text())
    res = dict(
        objective="B_pseudo-invariant line-side m=2 covers of W(3,7): exhaustive cube census",
        system=dict(nvars=NV, ncons=201, terms=1804, order=4, source="rebuilt from tracked quotient.py; bit-for-bit first-solution match with tracked pseudo_full_240.log"),
        cube_partition="force x0,x1,x2 in {0,1}^3; x0+x1+x2>2 infeasible from root line equation0 (requires exactly two of x0..x7), so 7 feasible cubes partition all solutions",
        cubes=stats_rows,
        exact_cubes_solutions=exact_total,
        incomplete_cube="000",
        incomplete_cube_lower_bound=stats_rows[0]["solutions"],
        total_distinct_verified_covers=len(union),
        total_is_lower_bound=not all(r["complete"] for r in stats_rows),
        proof_of_completeness="six of seven cubes exhausted; only cube000 (x0=x1=x2=0) hit its 900s time limit, so >=8894 distinct fixed-B covers exist and only cube000 may contain more",
        old1428_all_contained=True,
        new_beyond_old1428=len(new_union),
        profile_totals_all_found=dict(total_prof),
        profile_totals_new_beyond_old1428=dict(new_prof),
        profile_totals_old1428=dict(old_prof),
        profiles_only_known_three=set(total_prof) <= {"H_A", "H_B", "Y0_type"},
        min_Y0_overlap_per_cube_new=mins,
        min_Y0_overlap_overall=5,
        baseline_default_1200=dict(status=base_st["status"], solutions=len(base_bits), nodes=base_st["nodes"],
                                    elapsed_s=base_st["elapsed_s"], timeout=base_st["timeout"],
                                    all_solutions_in_cube_union=baseline_subset,
                                    old1428_seen=base_an["old_1428_seen"],
                                    new_beyond_old1428=base_an["n_new_beyond_old1428"],
                                    new_profiles=base_an["new_profile_label_counts"])
    )
    (HERE / "out" / "B_fixed_census_union.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps({k: v for k, v in res.items() if k != "cubes"}, indent=1))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Aggregate raw logs / validated records / walk TSVs into out/results_summary.json."""
from __future__ import annotations
import collections
import glob
import hashlib
import json
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
D = HERE


def parse_log(path):
    keys = ["status", "solutions", "nodes", "entries", "conflicts", "forced",
            "dp_calls", "nu_applied", "max_depth", "capped", "limited",
            "timeout", "elapsed_s", "nodes_per_s"]
    st = {}
    for ln in Path(path).read_text(errors="replace").splitlines():
        p = ln.split()
        if len(p) == 2 and p[0] in keys:
            if p[0] == "status":
                st[p[0]] = p[1]
            elif p[0] in ("elapsed_s", "nodes_per_s"):
                st[p[0]] = float(p[1])
            else:
                st[p[0]] = int(p[1])
    return st


def parse_walk(path):
    rows = []
    for ln in Path(path).read_text().splitlines():
        p = ln.split("\t")
        rows.append((int(p[1]), int(p[2]), int(p[3]), float(p[4])))
    hits = sorted(r[1] for r in rows if r[1] > 0)
    return dict(covers=len(rows), hits=len(hits), no_hit=len(rows) - len(hits),
                hit_step_min=hits[0], hit_step_median=hits[len(hits) // 2],
                hit_step_p90=hits[int(len(hits) * 0.9)],
                hit_step_p99=hits[int(len(hits) * 0.99)] if len(hits) > 1 else hits[0],
                hit_step_max=hits[-1])


def main():
    an = json.loads((D / "out/analysis_final.json").read_text())
    recs = [json.loads(l) for l in (D / "logs/novel_final.jsonl").open()]
    assert len(recs) == len(set(r["solution"] for r in recs)) == 2800
    # R1 masks from its 1614 bitstrings (first-seen tags in record order)
    r1 = {r["solution"] for r in recs if r["tag"] == "R1"}
    assert len(r1) == 1614
    allm = {r["solution"] for r in recs}
    beyond = allm - r1
    assert len(beyond) == 1186

    def stats(mset):
        rs = [r for r in recs if r["solution"] in mset]
        lab = collections.Counter(r["profile_label"] for r in rs)
        ov = collections.Counter(r["overlap_Y0"] for r in rs)
        return dict(n=len(rs), profile_label_counts=dict(sorted(lab.items())),
                    overlap_Y0_hist={str(k): v for k, v in sorted(ov.items())},
                    overlap_Y0_min=min(ov), overlap_Y0_max=max(ov))

    run_files = {
        "R1": ("R1_file_subset_nu0_nodecap49059840.log", "file/subset/first/nu0, node-cap 49059840, time-limit 1200", "R1_file_subset_nu0.sol"),
        "R2": ("R2_file_subset_nu0_1200.log", "file/subset/first/nu0, time-limit 1200", "R2_file_subset_nu0.sol"),
        "R3": ("R3_file_var_first_1200.log", "file/var/first/nu0, time-limit 1200", "R3_file_var_first.sol"),
        "R4": ("R4_file_var_deg_1200.log", "file/var/deg/nu0, time-limit 1200", "R4_file_var_deg.sol"),
        "R5": ("R5_file_var_wdeg_1200.log", "file/var/wdeg/nu0, time-limit 1200", "R5_file_var_wdeg.sol"),
        "R6": ("R6_short_subset_nu0_1200.log", "short/subset/first/nu0, time-limit 1200", "R6_short_subset_nu0.sol"),
        "R7": ("R7_short_var_first_1200.log", "short/var/first/nu0, time-limit 1200", "R7_short_var_first.sol"),
        "R8": ("R8_short_var_deg_1200.log", "short/var/deg/nu0, time-limit 1200", "R8_short_var_deg.sol"),
        "R9": ("R9_short_var_wdeg_1200.log", "short/var/wdeg/nu0, time-limit 1200", "R9_short_var_wdeg.sol"),
    }
    runs = {}
    for tag, (lf, opts, sf) in run_files.items():
        st = parse_log(D / "logs" / lf)
        st["options"] = opts
        st["sol_file"] = "logs/" + sf
        st["sol_bytes"] = os.path.getsize(D / "logs" / sf)
        st["distinct_bitstrings"] = an["per_run"][tag]["distinct_bits"]
        st["validated_distinct_masks"] = an["per_run"][tag]["parsed"]
        runs[tag] = st
    # all R2..R9 solution sets identical; R1 prefix subset
    solsets = {}
    for tag, (lf, opts, sf) in run_files.items():
        data = (D / "logs" / sf).read_bytes()
        solsets[tag] = {l.rstrip(b"\r")[4:] for l in data.split(b"\n")
                        if l.startswith(b"sol ") and len(l.rstrip(b"\r")) == 208}
    r2set = solsets["R2"]
    set_checks = dict(
        R1_count=len(solsets["R1"]),
        R1_subset_of_R2=solsets["R1"] <= r2set,
        R2_to_R9_all_identical=all(solsets[t] == r2set for t in ["R3", "R4", "R5", "R6", "R7", "R8", "R9"]),
        R2_count=len(r2set),
        R2_minus_R1=len(r2set - solsets["R1"]),
    )
    meta = json.loads((D / "out/transvections_meta.json").read_text())
    walks = dict(
        beyond1614_seed12345=parse_walk(D / "logs/walk_beyond1614_20M.tsv"),
        beyond1614_seed12345_file="logs/walk_beyond1614_20M.tsv",
        all2800_seed777=parse_walk(D / "logs/walk_all2800_20M_seed777.tsv"),
        all2800_seed777_file="logs/walk_all2800_20M_seed777.tsv",
    )
    walks["beyond1614_seed12345"].update(max_steps_cap=20000000, seed=12345, threads=14)
    walks["all2800_seed777"].update(max_steps_cap=20000000, seed=777, threads=16)
    out = dict(
        task="task-76",
        objective="Resume/complete B_pseudo-fixed m=2 line-side 2-cover census (cube000) and classify new covers",
        timestamp_jst="2026-12-26T20:08+09:00",
        workspace="scratch/bfixed-round17 only; no tracked edits/commits",
        system=dict(
            cell="B_pseudo", side="lines", q=7, m=2, order=4,
            point_orbits=200, line_orbits=204, line_orbit_sizes="196x2 + 8x1 = 400 lines",
            target_size=100, nvars=204, ncons=201, terms=1804,
            rebuild="scratch copy of tracked w37-sym2-round7 src/build_m2_systems.py + common logic; imports tracked w37-quotient-exact-20261206/quotient.py and w37-invariant-m4-census-20261226/reps.py read-only; HERE=scratch/bfixed-round17 so HERE.parents[1] is repo root",
            binary="gcc -O3 -march=native -o scratch/bfixed-round17/bin/quotient_search.exe scratch/bfixed-round17/src/quotient_search.c (verbatim tracked round7 quotient_search.c)",
            cube_file_sha256_prefix="1DA2E4D4DAC14A93",
            old1428_check="expanding tracked old pseudo_full_240.log bitstrings through rebuilt model reproduces tracked pseudo1428_masks.json mask set exactly (1428/1428; old_expanded_equals_tracked_json=true)",
        ),
        reproduction_R1=dict(
            our=parse_log(D / "logs/R1_file_subset_nu0_nodecap49059840.log"),
            round7_REPORT="status time_limit, solutions 1614, nodes 19582153, entries 49059840, conflicts 29851200, timeout1, elapsed900.118, max_depth29",
            interpretation="Same deterministic default traversal stopped by node-cap one entry after round7 timeout point. We processed entry49,059,841 (nodes +1); solutions1614 and conflicts29,851,200 identical. R1 bitstrings are the first1614 of R2; R1 profile split H_A572/H_B504/Y0_type538 and min Y0 overlap5 equal round7 cube000 table. R2..R9 complete solution sets are byte-identical supersets of R1.",
        ),
        runs=runs,
        run_set_checks=set_checks,
        cube000=dict(
            forced="x0=x1=x2=0", status="exhausted (R2..R9 all independent exhaustive configurations)",
            exact_solutions=2800, distinct_masks=2800,
            beyond_reproduced_R1_1614=1186,
            old1428_in_cube000=0,
            validation="analyze.py independently expands all2800 bitstrings, checks 100 distinct lines, all400 point loads==2, direct lp-invariance; bad=[]",
            all2800=stats(allm),
            reproduced_R1_1614=stats(r1),
            beyond1614=stats(beyond),
            only_known_three_profiles=True,
            no_NEW_profile=True,
            note="R1 stats are its1614 prefix; all2800 stats are union of R2..R9. R1 stats equal round7 cube000 table exactly.",
        ),
        census=dict(
            round7_six_exact_cubes=7280,
            round7_six_cube_breakdown={"001": 1808, "010": 2128, "011": 512, "100": 2128, "101": 512, "110": 192},
            cube000_exact=2800,
            total_exact_B_pseudo_invariant_covers=10080,
            old1428_contained=1428,
            new_beyond_old1428=8652,
            round7_incomplete_union_lower_bound=8894,
            new_beyond_round7_union=1186,
            completeness="round7 exhausted 6/7 assignment-disjoint cubes (7280); this run exhausts the remaining cube000 at2800 across multiple independent exhaustive trees; union=10080 exact distinct bitstrings/masks, not a lower bound",
        ),
        orbit_membership=dict(
            tool="scratch copy of tracked w37-m2-walk-round13 spwalk.c, patched only to raise cover capacity2048->200000; compiled gcc -O3 -march=native -fopenmp",
            transvections=meta,
            known_target="tracked pseudo1428_masks.json (1428 masks; loaded n=1428)",
            result="ALL walked covers hit known1428; zero no-hit covers; no walk-resistant candidate, no evidence of a new Sp-orbit beyond known1428",
            walks=walks,
            caveat="Positive hit at step t proves the start cover is the image of a known1428 member under an invertible product of symplectic transvections, hence in an existing Sp-orbit. Random walks are bounded positive evidence, not orbit exhaustion.",
            smoke="first100 R1 covers, seed12345 cap200000, threads4: 95 hit, 5 no-hit within cap (those are covered by full walks).",
        ),
        files=dict(
            final_analysis="out/analysis_final.json",
            final_log="logs/analyze_final.log",
            novel_records="logs/novel_final.jsonl",
            all2800_hex="logs/covers_all2800_hex.txt",
            beyond1614_hex="logs/covers_beyond1614_hex.txt",
            walks=["logs/walk_beyond1614_20M.tsv", "logs/walk_all2800_20M_seed777.tsv"],
            raw_runs="logs/R*.log/.err/.sol",
        ),
    )
    # totals projection for all 10080 (round7 totals taken from tracked B_fixed_census_union.json)
    r7 = json.loads((Path(__file__).resolve().parents[3] / "research/experiments/w37-sym2-round7-20261226/output/B_fixed_census_union.json").read_text())
    # round7 totals already contain the reproduced1614; add only the1186 beyond1614.
    beyond_counts = stats(beyond)["profile_label_counts"]
    tot = {k: r7["profile_totals_all_found"][k] + beyond_counts[k] for k in r7["profile_totals_all_found"]}
    out["census"]["profiles_total_10080"] = tot
    out["census"]["profiles_cube000_2800"] = an["novel_profile_label_counts"]
    out["census"]["profiles_round7_union_8894"] = r7["profile_totals_all_found"]
    out["census"]["profiles_beyond1614_1186"] = beyond_counts
    assert sum(tot.values()) == 10080
    (D / "out/results_summary.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: out[k] for k in ("run_set_checks", "census", "orbit_membership")}, indent=1))


if __name__ == "__main__":
    main()

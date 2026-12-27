#!/usr/bin/env python3
"""Curate exact full-orbit BFS results; reads local scratch outputs only."""
from __future__ import annotations
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
ROOT = BASE.parents[1]
EXP = ROOT / "research" / "experiments"
OUT = BASE / "out"

orbits = [
    dict(label="O1_Y0", dir="out", log="out/bfs_run_t4.log", seed="Y0 (tracked dual_q7_m2)",
         seed_kind="Y0", raw_hash_file="out/orbit_masks_56.sha256"),
    dict(label="O2_literal_row1", dir="out_missing", log="out/bfs_run_missing_t4.log",
         seed="literal known10080 index 1", seed_kind="literal", raw_hash_file="out_missing/orbit_masks_56.sha256"),
    dict(label="O3_literal_row7", dir="out_p3", log="out/bfs_run_p3_t4.log",
         seed="literal known10080 index 7", seed_kind="literal", raw_hash_file="out_p3/orbit_masks_56.sha256"),
    dict(label="O6_literal_row34", dir="out_p6", log="out/bfs_run_p6_t4.log",
         seed="literal known10080 index 34", seed_kind="literal", raw_hash_file="out_p6/orbit_masks_56.sha256"),
    dict(label="O4_K3550_row0", dir="out_p4", log="out/bfs_run_p4_big35_t4.log",
         seed="K3550 candidate [0] (target row 49076)", seed_kind="K3550_0", raw_hash_file="out_p4/orbit_masks_56.sha256"),
    dict(label="O8_literal_row12", dir="out_p8", log="out/bfs_run_p8_big35_t4.log",
         seed="literal known10080 index 12", seed_kind="literal", raw_hash_file="out_p8/orbit_masks_56.sha256"),
]


def parse_log(p):
    t = p.read_text()
    d = {}
    m = re.search(r"BFS_START threads=(\d+) chunk=(\d+) hash_slots=(\d+) max_pool=(\d+)", t)
    if m:
        d.update(threads=int(m[1]), chunk=int(m[2]), hash_slots=int(m[3]), max_pool_cap=int(m[4]))
    m = re.search(r"BFS_END complete=(\d+) aborted=(\d+) layers=(\d+) count=(\d+) bfs_wall=([0-9.]+)", t)
    if m:
        d.update(bfs_complete=bool(int(m[1])), aborted=bool(int(m[2])), layers=int(m[3]),
                 distinct_count=int(m[4]), bfs_wall_s=float(m[5]))
    m = re.search(r"POOL_CHECKS bad_pop=(\d+) bad_hi=(\d+) bad_hash=(\d+) occupied=(\d+)", t)
    if m:
        d.update(bad_pop=int(m[1]), bad_hi=int(m[2]), bad_hash=int(m[3]), occupied_slots=int(m[4]))
    m = re.search(r"GEN_SUMMARY((?: \d+:\d+/\d+/\d+)+)", t)
    if m:
        gens = []
        for x in m[1].split():
            g, rest = x.split(":")
            total, new, existing = map(int, rest.split("/"))
            gens.append(dict(generator=int(g), transitions=total, newly_created=new, already_present=existing))
        d["per_generator"] = gens
    m = re.search(r"Y0_OVERLAP_HIST((?: \d+:\d+)+)", t)
    if m:
        d["overlap_with_seed_hist"] = {k: int(v) for k, v in (x.split(":") for x in m[1].split())}
    m = re.search(r"TARGETS rows=(\d+) found=(\d+) missing=(\d+)", t)
    if m:
        d.update(target_rows=int(m[1]), targets_found=int(m[2]), targets_missing=int(m[3]))
    m = re.search(r"TOTAL_WALL ([0-9.]+)", t)
    if m:
        d["total_wall_s"] = float(m[1])
    m = re.search(r"WROTE (\S+) masks=(\d+) bytes=(\d+)", t)
    if m:
        d.update(raw_wrote_path=m[1], raw_masks=int(m[2]), raw_bytes=int(m[3]))
    return d


def read_flags(p):
    return [int(x.split("\t")[1]) for x in p.read_text().splitlines()[1:]]


def main():
    man = json.loads((OUT / "inputs_manifest.json").read_text())
    flags = [read_flags(BASE / o["dir"] / "targets_membership.tsv") for o in orbits]
    nrows = len(flags[0])
    assert all(len(f) == nrows == 49191 for f in flags)
    groups = man["groups"]
    names = [o["label"] for o in orbits]
    for i, o in enumerate(orbits):
        m = BASE / o["log"]
        o["parsed"] = parse_log(m)
        assert o["parsed"].get("bfs_complete") and not o["parsed"].get("aborted"), o["label"]
        n = o["parsed"]["distinct_count"]
        o["size"] = n
        o["stabilizer_order_PSp"] = 138_297_600 // n
        assert 138_297_600 % n == 0
        assert n == o["parsed"]["raw_masks"]
        assert o["parsed"]["occupied_slots"] == n
        assert o["parsed"]["bad_pop"] == o["parsed"]["bad_hi"] == o["parsed"]["bad_hash"] == 0
        h = (BASE / o["raw_hash_file"]).read_text().split()[0].lower()
        assert len(h) == 64
        o["raw_sha256"] = h
        o["raw_bytes"] = n * 56
        o["raw_retained"] = False
        o["per_group_found"] = {}
        for g in groups:
            a = g["offset"]
            b = a + g["count"]
            o["per_group_found"][g["name"]] = sum(flags[i][a:b])
        # Literal profile breakdown.
        oc = json.loads((EXP / "w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json").read_text())
        if i == 0:
            an = json.loads((EXP / "w37-bfixed-normalizer-closure-round17-20261226/out/analysis_orbits.json").read_text())
            byhex = {r["hex"]: r for r in an["record"]}
            prof = [byhex[h]["profile"] for h in oc["mask_hex"]]
            old = [byhex[h]["is_old1428"] for h in oc["mask_hex"]]
        o["literal_profiles"] = dict(sorted(Counter(prof[k] for k in range(10080) if flags[i][k]).items()))
        o["literal_old1428_count"] = sum(1 for k in range(10080) if flags[i][k] and old[k])

    u = [any(f[i] for f in flags) for i in range(nrows)]
    both = [sum(1 for i in range(nrows) if sum(f[i] for f in flags) == k) for k in range(len(orbits) + 1)]
    group_summary = {}
    for g in groups:
        a, z = g["offset"], g["offset"] + g["count"]
        group_summary[g["name"]] = dict(
            rows=g["count"], unique=g["unique"],
            per_orbit={names[i]: sum(flags[i][a:z]) for i in range(len(orbits))},
            union_found=sum(u[a:z]), union_missing=g["count"] - sum(u[a:z]),
        )
    # orbit39000 occurrence accounting (distinct index mapping = first occurrence in validation TSV).
    val = EXP / "w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv"
    mapping, occ = {}, []
    with val.open() as f:
        hdr = f.readline().rstrip("\n").split("\t")
        di = hdr.index("mask_hex")
        for ln in f:
            h = ln.rstrip("\n").split("\t")[di]
            if h not in mapping:
                mapping[h] = 10080 + len(mapping)
            occ.append(mapping[h])
    assert len(occ) == 39000 and len(mapping) == 38996
    group_summary["orbit39000_occurrences"] = dict(
        rows=39000,
        per_orbit={names[i]: sum(flags[i][k] for k in occ) for i in range(len(orbits))},
        union_found=sum(u[k] for k in occ),
    )
    # K3558 profiles for the 30 candidate occurrences.
    k3558 = json.loads((EXP / "w37-orbit-exit-round34-20261227/c52_outside_candidates.json").read_text())["candidates"]
    def profile_label(p):
        return "H_A" if p.get("4") == 2 else ("Y0_type" if p.get("4") == 16 else "other")
    group_summary["K3558_by_profile"] = dict(
        H_A=dict(found=sum(1 for k, c in enumerate(k3558) if profile_label(c["profile"]) == "H_A" and u[49079 + k]),
                 total=sum(1 for c in k3558 if profile_label(c["profile"]) == "H_A")),
        Y0_type=dict(found=sum(1 for k, c in enumerate(k3558) if profile_label(c["profile"]) == "Y0_type" and u[49079 + k]),
                     total=sum(1 for c in k3558 if profile_label(c["profile"]) == "Y0_type")),
    )
    missing_rows = [i for i in range(nrows) if not u[i]]
    union_literal_missing = [i for i in range(10080) if not u[i]]
    result = dict(
        task="task-173 direct full PSp(4,7) orbit BFS baseline",
        date="2026-12-28",
        group="PSp(4,7) acting on 400 isotropic lines of W(3,7)",
        psp_order=138_297_600,
        generators=dict(vectors=man["generator_vectors"], table_sha256=man["generator_line_perm_sha256"],
                        tracked_2400_table_rows=man["generator_rows_in_tracked_2400_table"],
                        tracked_group_order_source="tracked K3554/round30 Schreier-Sims order138,297,600"),
        mask_convention=man["mask_convention"],
        target_materialization=dict(rows=49191, unique_rows=49184,
                                    all_popcount100_loads2=True,
                                    targets_bin_sha256=man["targets_bin_sha256"]),
        orbits=[{k: v for k, v in o.items() if k not in ("raw_hash_file",)} for o in orbits],
        pairwise_target_flag_intersections={f"{names[i]}&{names[j]}": sum(1 for k in range(nrows) if flags[i][k] and flags[j][k])
                                           for i in range(len(orbits)) for j in range(i + 1, len(orbits))},
        rows_found_in_k_orbits={str(k): both[k] for k in range(len(orbits) + 1) if both[k]},
        union=dict(complete_distinct_masks=sum(o["size"] for o in orbits),
                   formula="4*8,643,600 + 2*34,574,400 = 103,723,200",
                   rows_found=sum(u), rows_missing=len(missing_rows),
                   first_missing_rows=missing_rows[:20], literal_missing=len(union_literal_missing),
                   literal_missing_first20=union_literal_missing[:20],
                   literal_profiles=dict(sorted(Counter(prof[k] for k in range(10080) if u[k]).items()))),
        by_group=group_summary,
        controls_and_partial_attempts=[
            "Y0-seeded BFS reproduced independently in Python raw-byte scan: popcount100 all8,643,600; Y0-overlap histogram exactly tracked K3290 histogram_PSp/16; all C++ target flags row-identical.",
            "Accidental seed literal[0] (inside O1) reproduced same count8,643,600, same membership flags and same overlap histogram as O1 (inside-seed control); duplicate raw deleted.",
            "O4 and O6 raw binaries were hashed then deleted to respect scratch disk budget; O1/O2 hashes retained. O3/O6 raw deleted after SHA; O4 after SHA. Only O8 raw may be temporarily retained for independent scan.",
            "Nonfinal aborted attempts: K3550 seed capped9M/19M, literal row9 H_A seed capped9M; partial flags are NOT used in any union or orbit count.",
        ],
        limits=[
            "Not a census of all PSp(4,7) orbits on all 2-covers; only six explicitly enumerated orbits.",
            "Literal known10080 is not one PSp orbit; it intersects the four size8,643,600 orbits in1512 each and each size34,574,400 orbit in2016.",
            "Orbit sizes give stabilizer orders via orbit-stabilizer using tracked group order138,297,600; no new formal proof.",
            "Sizes larger than O4/O8 not explored; remaining PSp orbits not ruled out.",
            "Raw complete masks not retained for large O4/O8 in final curated scratch; SHA256 and per-orbit membership TSV retained.",
        ],
    )
    (BASE / "results.json").write_text(json.dumps(result, indent=1) + "\n")
    # Combined hashes manifest.
    lines = [
        f"{o['raw_sha256']}  {o['label']}  masks={o['size']}  bytes={o['raw_bytes']}  raw_retained=False"
        for o in orbits
    ]
    (BASE / "orbit_raw_sha256.txt").write_text("\n".join(lines) + "\n")
    # Row-level concise union membership table.
    with (OUT / "union_membership_49191.tsv").open("w") as f:
        f.write("row\tgroup\t" + "\t".join(names) + "\tunion\n")
        for g in groups:
            for i in range(g["offset"], g["offset"] + g["count"]):
                f.write(f"{i}\t{g['name']}\t" + "\t".join(str(flags[j][i]) for j in range(len(orbits))) + f"\t{int(u[i])}\n")
    print(json.dumps(dict(orbits=[dict(label=o["label"], size=o["size"], stab=o["stabilizer_order_PSp"],
                                        found=o["parsed"]["targets_found"], profiles=o["literal_profiles"]) for o in orbits],
                          union=result["union"], by_group=group_summary), indent=1))


if __name__ == "__main__":
    main()

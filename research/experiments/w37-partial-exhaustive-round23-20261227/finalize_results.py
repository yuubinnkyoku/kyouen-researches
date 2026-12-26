#!/usr/bin/env python3
"""Build the sound final round23 certificate from:
  - progress_buggy_exactcover.tsv : first binary, idx 0..9364 (exactCoverN recursion
    never entered: exactCalls==0 on every row)
  - progress_resume.tsv           : fixed exactCoverN binary, idx 9365..16806
  - progress_fixed_affected.tsv   : fully fixed binary (dmask.zero added) rerun of
    every tuple that had any leaf with k<19, i.e. every tuple that ever enters the
    D-enumeration path where the uninitialized dmask bug could act.

Rules enforced here:
  * For affected tuples the fixed-binary row is authoritative; nodes/leavesByK/
    completionsTried must be identical to the original row (only Dleaves may and
    does change).
  * For unaffected tuples the original row is kept only if it has NO leaf with
    k<19 (so D-enumeration was never invoked), Dleaves==0, exactCalls==0,
    capped==0, found==0.
"""
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def parse(path):
    rows = {}
    for line in (HERE / path).read_text().splitlines()[1:]:
        if not line.strip():
            continue
        f = line.split("\t")
        rec = {
            "idx": int(f[0]),
            "crossers": [int(x) for x in f[1].split(",") if x],
            "nodes": int(f[2]),
            "capped": int(f[3]),
            "leaves_raw": f[4],
            "completionsTried": int(f[5]),
            "Dleaves": int(f[6]),
            "exactCalls": int(f[7]),
            "exactNodes": int(f[8]),
            "found": int(f[9]),
        }
        leaves = {}
        for kv in f[4].split(","):
            if kv:
                k, v = kv.split(":")
                leaves[int(k[1:])] = int(v)
        rec["leavesByK"] = leaves
        rows[rec["idx"]] = rec
    return rows


def main():
    prefix = parse("progress_buggy_exactcover.tsv")
    resume = parse("progress_resume.tsv")
    fixed = parse("progress_fixed_affected.tsv")
    affected = set(int(x) for x in (HERE / "affected_indices.txt").read_text().split())
    assert set(prefix) == set(range(0, 9365)), (len(prefix), min(prefix), max(prefix))
    assert set(resume) == set(range(9365, 16807)), (len(resume), min(resume), max(resume))
    assert set(fixed) == affected, (len(fixed), len(affected), len(set(fixed) ^ affected))
    orig = {**prefix, **resume}
    assert set(orig) == set(range(16807))
    # independently recompute affected set from original rows
    calc_aff = {i for i, r in orig.items() if any(k < 19 for k in r["leavesByK"])}
    assert calc_aff == affected, (len(calc_aff), len(affected))
    final = {}
    invariance_bad = []
    improved = 0
    equal_d = 0
    worse = []
    d_old_sum = d_new_sum = 0
    fixed_leaves = Counter()
    for i, r in orig.items():
        if i in affected:
            f = fixed[i]
            # fixed binary authoritative
            for k in ("nodes", "leavesByK", "completionsTried", "capped", "exactCalls"):
                if f[k] != r[k]:
                    invariance_bad.append((i, k, r[k], f[k]))
            if f["found"] or f["capped"] or f["exactCalls"] != 0:
                pass
            assert f["capped"] == 0 and f["exactCalls"] == 0, (i, f)
            d_old_sum += r["Dleaves"]
            d_new_sum += f["Dleaves"]
            if f["Dleaves"] > r["Dleaves"]:
                improved += 1
            elif f["Dleaves"] == r["Dleaves"]:
                equal_d += 1
            else:
                worse.append((i, r["Dleaves"], f["Dleaves"]))
            final[i] = dict(f, source="pback_fixed.exe(dmask.zero) list rerun")
        else:
            # unaffected: D enumeration never entered
            assert not any(k < 19 for k in r["leavesByK"]), (i, r["leavesByK"])
            assert r["Dleaves"] == 0, (i, r["Dleaves"])
            assert r["exactCalls"] == 0 and r["capped"] == 0 and r["found"] == 0, (i, r)
            src = "prefix_exactCalls0_proven" if i < 9365 else "resume_fixed_exactCover"
            final[i] = dict(r, source=src)
    print("invariance_bad", invariance_bad[:20], "count", len(invariance_bad))
    print("Dleaves old_sum", d_old_sum, "new_sum", d_new_sum, "improved_rows", improved, "equal_rows", equal_d, "worse", worse[:10])
    print("affected fixed rows with found/capped/exactCalls", sum(1 for i in affected if fixed[i]["found"] or fixed[i]["capped"] or fixed[i]["exactCalls"]))
    leaves = Counter()
    for r in final.values():
        for k, v in r["leavesByK"].items():
            leaves[k] += v
    founds = [r for r in final.values() if r["found"]]
    nodes = sum(r["nodes"] for r in final.values())
    summary = {
        "tuples_expected": 16807,
        "tuples_completed": len(final),
        "missing": [i for i in range(16807) if i not in final],
        "sound_coverage": {
            "prefix_0_9364_rows": len(prefix),
            "prefix_all_exactCalls0": all(r["exactCalls"] == 0 for r in prefix.values()),
            "prefix_dmask_unaffected_rows_kept": sum(1 for i, r in final.items() if i < 9365 and r["source"] == "prefix_exactCalls0_proven"),
            "resume_fixed_exactCover_rows_kept_unaffected_by_dmask": sum(1 for i, r in final.items() if i >= 9365 and r["source"] == "resume_fixed_exactCover"),
            "affected_rows_rerun_with_fully_fixed_binary": len(affected),
            "affected_fixed_binary": "pback_fixed.exe = pback.cpp with dmask.zero() + exactCoverN rem-pointer fix",
            "invariance_checks_failed": len(invariance_bad),
            "Dleaves_old_sum_affected": d_old_sum,
            "Dleaves_new_sum_affected": d_new_sum,
            "affected_rows_Dleaves_increased": improved,
            "affected_rows_Dleaves_equal": equal_d,
            "affected_rows_Dleaves_decreased": len(worse),
        },
        "total_nodes": nodes,
        "leaves_by_k": dict(sorted(leaves.items())),
        "total_leaves": sum(leaves.values()),
        "completionsTried": sum(r["completionsTried"] for r in final.values()),
        "Dleaves_final": sum(r["Dleaves"] for r in final.values()),
        "exactCalls": sum(r["exactCalls"] for r in final.values()),
        "exactNodes": sum(r["exactNodes"] for r in final.values()),
        "tuples_capped": sum(r["capped"] for r in final.values()),
        "found_count": len(founds),
        "found": founds,
        "rows_with_leaves": sum(1 for r in final.values() if r["leavesByK"]),
        "rows_with_klt19_leaves": len(affected),
        "rows_with_Dleaves": sum(1 for r in final.values() if r["Dleaves"] > 0),
        "max_nodes_tuple": max((r["nodes"], i) for i, r in final.items()),
        "min_nodes_tuple": min((r["nodes"], i) for i, r in final.items()),
        "source_counts": dict(Counter(r["source"] for r in final.values())),
    }
    (HERE / "results_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    with open(HERE / "progress_final.tsv", "w") as fo:
        fo.write("idx\tcrossers\tnodes\tcapped\tleavesByK\tcompletionsTried\tDleaves\texactCalls\texactNodes\tfound\tsource\n")
        for i in range(16807):
            r = final[i]
            lk = ",".join(f"k{k}:{v}" for k, v in sorted(r["leavesByK"].items()))
            fo.write(f"{i}\t{','.join(map(str,r['crossers']))},\t{r['nodes']}\t{r['capped']}\t{lk},\t{r['completionsTried']}\t{r['Dleaves']}\t{r['exactCalls']}\t{r['exactNodes']}\t{r['found']}\t{r['source']}\n")
    print(json.dumps({k: v for k, v in summary.items() if k != "found"}, indent=1))
    print("wrote progress_final.tsv", (HERE / "progress_final.tsv").stat().st_size)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Compare independent enumerator sampled rows with tracked round24 and scratch a23 rows."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EXP = ROOT / "research/experiments/w37-partial-general-round24-20261227"
A23 = ROOT / "scratch/partial-a23-round25"
R23 = ROOT / "research/experiments/w37-partial-exhaustive-round23-20261227"


def parse_progress(path):
    rows = {}
    for line in Path(path).read_text().splitlines()[1:]:
        if not line.strip():
            continue
        f = line.split("\t")
        leaves = {}
        for kv in f[4].split(","):
            if kv:
                k, v = kv.split(":")
                leaves[k] = int(v)
        rows[int(f[0])] = dict(crossers=f[1], nodes=int(f[2]), capped=int(f[3]), leaves=leaves,
                               tried=int(f[5]), Dleaves=int(f[6]), exactCalls=int(f[7]),
                               exactNodes=int(f[8]), found=int(f[9]))
    return rows


def parse_indep(path):
    rows = {}
    for line in Path(path).read_text().splitlines():
        if not line.startswith("ROW\t"):
            continue
        f = line.split("\t")
        assert len(f) == 15, (path, len(f), f)
        leaves = {}
        for kv in f[5].split(","):
            if kv:
                k, v = kv.split(":")
                leaves[k] = int(v)
        rows[int(f[1])] = dict(mode=f[2], crossers=f[3] + ",", nodes=int(f[4]), capped=0, leaves=leaves,
                               tried=int(f[6]), Dleaves=int(f[7]), invocations=int(f[8]),
                               exactCalls=int(f[9]), exactNodes=int(f[10]), found=int(f[11]),
                               recCallsAll=int(f[12]), recNodesAll=int(f[13]), recSolutionsAll=int(f[14]))
    return rows


out = {"comparisons": {}, "ok": True}
specs = [
    ("a21", EXP / "progress_final.tsv", HERE / "indep_a21_rows.tsv", 21),
    ("a22", EXP / "progress_a22_final.tsv", HERE / "indep_a22_rows.tsv", 22),
    ("a23", A23 / "progress_final.tsv", HERE / "indep_a23_rows.tsv", 23),
]
for tag, tracked_path, indep_path, a in specs:
    tracked = parse_progress(tracked_path)
    indep = parse_indep(indep_path)
    mism = []
    for idx, r in sorted(indep.items()):
        t = tracked[idx]
        for key in ("crossers", "nodes", "leaves", "tried", "Dleaves", "exactCalls", "exactNodes", "found"):
            if r[key] != t[key]:
                mism.append((idx, key, r[key], t[key]))
        if r["invocations"] != r["leaves"].get(f"k{a-1}", 0) + r["Dleaves"]:
            mism.append((idx, "invocation identity"))
        if r["exactCalls"] or r["exactNodes"] or r["found"] or r["recSolutionsAll"]:
            mism.append((idx, "unexpected exact/found"))
    out["comparisons"][tag] = dict(indices=sorted(indep), count=len(indep), mismatches=mism,
                                   all_fields_equal=not mism,
                                   fields=["crossers", "nodes", "leavesByK", "completionsTried", "Dleaves", "exactCalls", "exactNodes", "found"])
    assert not mism, (tag, mism)

# a23 --noearly empirical early-check bypass may not exist; only default was run for a23.
# a21/a22 --noearly results: confirm exactCalls stays tracked-like, recSolutionsAll==0.
for tag, path in (("a21", HERE / "indep_a21_noearly.tsv"), ("a22", HERE / "indep_a22_noearly.tsv")):
    rec = parse_indep(path)
    assert all(r["recSolutionsAll"] == 0 and r["found"] == 0 for r in rec.values())
    out["comparisons"][tag + "_noearly"] = dict(
        indices=sorted(rec), rejected_invocations_passed_to_recursion=sum(r["recCallsAll"] for r in rec.values()),
        expansion_nodes_on_rejected_calls=sum(r["recNodesAll"] for r in rec.values()),
        solutions_on_rejected_calls=sum(r["recSolutionsAll"] for r in rec.values()),
        early_rejections_never_hide_solution_on_sample=True)

# a24 positive control: counts and exact P/N line lists including line0
ctrl = parse_progress(EXP / "control24_progress.tsv")
ind = parse_indep(HERE / "indep_a24_control.tsv")[7890]
assert all(ind[k] == ctrl[7890][k] for k in ("crossers", "nodes", "leaves", "tried", "Dleaves", "exactCalls", "exactNodes", "found"))
cert = json.loads((EXP / "control24_progress.tsv.FOUND.json").read_text())
lines = [l for l in (HERE / "indep_a24_control.tsv").read_text().splitlines() if l.startswith("FOUND\t")]
foundP = [int(x) for x in lines[0].split("\t")[2].split()[1:]]
foundN = [int(x) for x in lines[0].split("\t")[3].split()[1:]]
assert foundP == cert["P"] and foundN == cert["N"]
out["comparisons"]["a24_control"] = dict(idx=7890, counts_equal=True, P_lines_equal_including_line0=True,
                                        N_lines_equal=True, nodes=ind["nodes"], leaves=ind["leaves"],
                                        exactCalls=ind["exactCalls"], exactNodes=ind["exactNodes"])
# a20 regression controls vs tracked round23 final rows
r23 = parse_progress(R23 / "progress_final.tsv")
a20 = parse_indep(HERE / "indep_a20_controls.tsv")
mism = []
for idx, r in a20.items():
    for key in ("crossers", "nodes", "leaves", "tried", "Dleaves", "exactCalls", "exactNodes", "found"):
        if r[key] != r23[idx][key]:
            mism.append((idx, key, r[key], r23[idx][key]))
assert not mism, mism
out["comparisons"]["a20_controls_vs_round23_tracked"] = dict(indices=sorted(a20), mismatches=mism, all_fields_equal=True,
                                                               nodes={str(i): r["nodes"] for i, r in a20.items()},
                                                               Dleaves={str(i): r["Dleaves"] for i, r in a20.items()})
(HERE / "independent_row_comparison.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))

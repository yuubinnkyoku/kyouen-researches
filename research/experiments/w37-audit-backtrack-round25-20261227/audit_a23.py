#!/usr/bin/env python3
"""Independent audit of scratch/partial-a23-round25 (a=23, TARGET23/NN15)."""
import hashlib, json, re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
A = ROOT / "scratch/partial-a23-round25"
TRACK24 = ROOT / "research/experiments/w37-partial-general-round24-20261227"
NT = 16807


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def crossers(idx):
    r = idx
    v = []
    for _ in range(5):
        v.append(r % 7); r //= 7
    p7, p6, p5, p4, p3 = v
    return [1, 13, 19, 22 + p3, 29 + p4, 36 + p5, 43 + p6, 50 + p7]


def parse(p, source=False):
    lines = Path(p).read_text().splitlines()
    exp = ["idx", "crossers", "nodes", "capped", "leavesByK", "completionsTried", "Dleaves", "exactCalls", "exactNodes", "found"]
    if source:
        exp += ["source"]
    assert lines[0].split("\t") == exp, (p, lines[0])
    rows = {}
    for line in lines[1:]:
        if not line.strip():
            continue
        f = line.split("\t"); assert len(f) == len(exp)
        lv = {}
        for kv in f[4].split(","):
            if kv:
                k, v = kv.split(":"); assert k.startswith("k") and v.isdigit()
                kk, vv = int(k[1:]), int(v); assert kk not in lv and vv > 0; lv[kk] = vv
        rec = dict(idx=int(f[0]), crossers=[int(x) for x in f[1].split(",") if x], nodes=int(f[2]),
                   capped=int(f[3]), leaves=lv, tried=int(f[5]), Dleaves=int(f[6]), exactCalls=int(f[7]),
                   exactNodes=int(f[8]), found=int(f[9]))
        assert 0 <= rec["idx"] < NT and rec["idx"] not in rows and rec["crossers"] == crossers(rec["idx"])
        if source:
            assert f[10] == "pback_general.exe a23 TARGET=23 NN=15 homogeneous fully-fixed single binary"
        rows[rec["idx"]] = rec
    return rows, lines


out = {}
raw, raw_lines = parse(A / "progress_a23.tsv")
final, final_lines = parse(A / "progress_final.tsv", source=True)
assert raw == final and sorted(raw) == list(range(NT))
assert len(raw_lines) == len(final_lines) == NT + 1
assert [int(l.split("\t")[0]) for l in final_lines[1:]] == list(range(NT))
rawmap = {int(l.split("\t")[0]): l.split("\t") for l in raw_lines[1:]}
for l in final_lines[1:]:
    fb = l.split("\t"); fa = rawmap[int(fb[0])]
    assert fa[:4] == fb[:4] and fa[5:10] == fb[5:10] and fa[4].rstrip(",") == fb[4].rstrip(",")

leaves = Counter(); viol = []
for i in range(NT):
    r = raw[i]
    if r["capped"] or r["found"] or r["exactCalls"] or r["exactNodes"]: viol.append((i, "capped/found/exact"))
    if r["tried"] != sum(r["leaves"].values()): viol.append((i, "tried"))
    if any(k < 16 or k > 22 for k in r["leaves"]): viol.append((i, "k range"))
    d0 = r["leaves"].get(22, 0)
    if r["exactCalls"] > d0 + r["Dleaves"]: viol.append((i, "exactCalls>invocations"))
    if r["Dleaves"] and not any(k < 22 for k in r["leaves"]): viol.append((i, "D without d>0"))
    for k, v in r["leaves"].items(): leaves[k] += v
assert not viol, viol[:10]
agg = dict(
    rows=16807, missing=[i for i in range(NT) if i not in raw],
    total_nodes=sum(r["nodes"] for r in raw.values()), leaves_by_k=dict(sorted(leaves.items())),
    total_leaves=sum(leaves.values()), completionsTried=sum(r["tried"] for r in raw.values()),
    Dleaves=sum(r["Dleaves"] for r in raw.values()),
    d0_leaves=leaves.get(22, 0),
    exactCoverN_invocations=leaves.get(22, 0) + sum(r["Dleaves"] for r in raw.values()),
    exactCalls=sum(r["exactCalls"] for r in raw.values()), exactNodes=sum(r["exactNodes"] for r in raw.values()),
    tuples_capped=sum(r["capped"] for r in raw.values()), found_count=sum(r["found"] for r in raw.values()),
    rows_with_leaves=sum(1 for r in raw.values() if r["leaves"]),
    rows_with_klt_a_minus_1_leaves=sum(1 for r in raw.values() if any(k < 22 for k in r["leaves"])),
    rows_with_Dleaves=sum(1 for r in raw.values() if r["Dleaves"] > 0),
    rows_with_only_k22=sum(1 for r in raw.values() if r["leaves"] and set(r["leaves"]) == {22}),
    rows_with_no_leaves=sum(1 for r in raw.values() if not r["leaves"]),
    max_nodes_tuple=list(max((r["nodes"], i) for i, r in raw.items())),
    min_nodes_tuple=list(min((r["nodes"], i) for i, r in raw.items())),
    invariant_violations=viol,
)
assert agg["total_leaves"] == agg["completionsTried"] == 4399290
assert agg["exactCoverN_invocations"] == 70660296
s = json.loads((A / "results_summary_a23.json").read_text())
for ak, sk in {"total_nodes": "total_nodes", "leaves_by_k": "leaves_by_k", "total_leaves": "total_leaves",
               "completionsTried": "completionsTried", "Dleaves": "Dleaves_final", "d0_leaves": "d0_leaves_k_eq_a_minus_1",
               "exactCoverN_invocations": "exactCoverN_invocations_total", "exactCalls": "exactCalls",
               "exactNodes": "exactNodes", "tuples_capped": "tuples_capped", "found_count": "found_count",
               "rows_with_leaves": "rows_with_leaves", "rows_with_klt_a_minus_1_leaves": "rows_with_klt_a_minus_1_leaves",
               "rows_with_Dleaves": "rows_with_Dleaves", "max_nodes_tuple": "max_nodes_tuple", "min_nodes_tuple": "min_nodes_tuple"}.items():
    sv = s[sk]
    if ak == "leaves_by_k":
        sv = {int(k): v for k, v in sv.items()}
    assert agg[ak] == sv, (ak, agg[ak], sv)
assert s["target_a"] == 23 and s["NN"] == 15 and s["run_complete"] and s["missing"] == [] and s["all_rows_invariants_ok"]
assert s["raw_progress_sha256"] == sha(A / "progress_a23.tsv")
assert s["final_progress_sha256"] == sha(A / "progress_final.tsv")
assert s["binary_sha256"] == sha(A / "pback_general.exe")
assert s["source_sha256"] == sha(A / "pback_general.cpp")
log = (A / "run_a23.log").read_text()
assert "mode a23 TARGET 23 NN 15 range 0..16807 threads 16 elapsed 581.982 s" in log
assert "nodes 16191092792 tuplesCapped 0" in log
assert "leaves by k: k16:126 k18:8820 k19:45360 k20:215712 k21:1075788 k22:3053484" in log
assert "completionsTried 4399290 Dleaves 67606812 exactCalls 0 exactNodes 0" in log
assert "foundCount 0 completedTuples 16807 tuplesCapped 0" in log
assert [p.name for p in A.glob("*.FOUND.json")] == ["control24_progress.tsv.FOUND.json"]
assert sha(A / "pback_general_round24_ref.cpp") == sha(TRACK24 / "pback_general.cpp") == "4b2c6ef3b792cdee99af80c53c8c76f30e97f1df4793098e98d264866ecb3dd4"
# exact diff of ref->a23 source: compare after removing the documented added mode/path/comment lines
ref = (A / "pback_general_round24_ref.cpp").read_text().splitlines()
new = (A / "pback_general.cpp").read_text().splitlines()
import difflib
added = [l for l in difflib.unified_diff(ref, new, n=0) if l.startswith("+") and not l.startswith("+++")]
removed = [l for l in difflib.unified_diff(ref, new, n=0) if l.startswith("-") and not l.startswith("---")]
code_changes = [l for l in added + removed if not (l[1:].lstrip().startswith("//") or "loadGeom(" in l or 'mode=="a23"' in l or 'NN=15' in l or 'unknown mode' in l or 'a23 -> a=23' in l)]
assert not code_changes, code_changes
out = dict(a23_independent_aggregate=agg, summary_and_log_match=True,
           raw_final_exact=True, hashes={k: sha(A / k) for k in ("pback_general.cpp", "pback_general.exe", "progress_a23.tsv", "progress_final.tsv")},
           source_diff_only_mode_path_comments=True, ref_source_equals_tracked_round24=True,
           found_inventory=["control24_progress.tsv.FOUND.json"], ok=True)
(HERE / "audit_a23_report.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))

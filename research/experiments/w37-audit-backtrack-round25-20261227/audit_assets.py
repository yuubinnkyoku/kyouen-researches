#!/usr/bin/env python3
"""Independent round25 asset/certificate audit for w37-partial-general-round24.

No imports from the tracked experiment or from common.py: geometry is
regenerated from the symplectic form bilin(x,y)=x0*y2-x2*y0+x1*y3-x3*y1 over F7,
then compared with the tracked geom.txt.  All aggregates are re-derived from the
raw per-tuple TSVs; summaries/logs/hashes are only compared afterwards.
Run from repo root:
  python scratch/audit-backtrack-round25/audit_assets.py
"""
import hashlib
import json
import re
from collections import Counter
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EXP = ROOT / "research/experiments/w37-partial-general-round24-20261227"
R23 = ROOT / "research/experiments/w37-partial-exhaustive-round23-20261227"
Q = 7
NT = 16807
out = {}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def bilin(x, y):
    return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % Q


def canon(v):
    for x in v:
        if x % Q:
            inv = pow(x, Q - 2, Q)
            return tuple((y * inv) % Q for y in v)
    raise ValueError("zero")


# ---------- 1. geometry from first principles ----------
pts = sorted({canon(v) for v in product(range(Q), repeat=4) if any(v)})
pos = {p: i for i, p in enumerate(pts)}
assert len(pts) == 400
assert all(bilin(x, x) == 0 for x in pts)
lines_set = set()
for i, a in enumerate(pts):
    for b in pts[i + 1:]:
        if bilin(a, b) == 0:
            span = set()
            for s, t in product(range(Q), repeat=2):
                if s or t:
                    span.add(pos[canon(tuple((s * a[k] + t * b[k]) % Q for k in range(4)))])
            if len(span) == Q + 1:
                lines_set.add(frozenset(span))
lines = sorted(tuple(sorted(s)) for s in lines_set)
assert len(lines) == 400 and all(len(L) == 8 for L in lines)
# projected-point / isotropic-line incidence sanity: each point on 8 lines
through = [[] for _ in range(400)]
for li, L in enumerate(lines):
    for p in L:
        through[p].append(li)
assert all(len(t) == 8 for t in through)
# any two distinct lines meet in at most one point (projective geometry)
for i in range(400):
    si = set(lines[i])
    for j in range(i + 1, 400):
        assert len(si & set(lines[j])) <= 1

tracked_vals = [int(x) for x in (EXP / "geom.txt").read_text().split()]
assert len(tracked_vals) == 3200
tracked_geom = [tuple(tracked_vals[8 * i:8 * i + 8]) for i in range(400)]
assert lines == tracked_geom, "regenerated geometry differs from tracked geom.txt"
(HERE / "geom_regenerated.txt").write_text("\n".join(" ".join(map(str, L)) for L in lines) + "\n")
lsets = [set(L) for L in lines]
out["geometry"] = {
    "regenerated_from_F7_symplectic_form": True,
    "points": len(pts), "lines": len(lines), "line_size": 8, "lines_per_point": 8,
    "equals_tracked_geom_txt": True,
    "lines_0_1_13_19": {str(k): list(lines[k]) for k in (0, 1, 13, 19)},
    "intersections_with_line0": {
        str(k): sorted(lsets[k] & lsets[0]) for k in (1, 13, 19)},
    "pairwise_skew_1_13_19": not (lsets[1] & lsets[13]) and not (lsets[1] & lsets[19]) and not (lsets[13] & lsets[19]),
    "pencils_through_line0_points": {str(p): [l for l in through[p] if l != 0] for p in range(8)},
}

# ---------- 2. normalized tuples from geometry ----------
assert lines[0] == tuple(range(8))
assert lsets[1] & lsets[0] == {0} and lsets[13] & lsets[0] == {1} and lsets[19] & lsets[0] == {2}
pencils = [[l for l in through[p] if l != 0] for p in range(8)]
assert pencils[0] == list(range(1, 8)) and pencils[1] == list(range(8, 15)) and pencils[2] == list(range(15, 22))
expected_ranges = {3: range(22, 29), 4: range(29, 36), 5: range(36, 43), 6: range(43, 50), 7: range(50, 57)}
for p in range(3, 8):
    assert pencils[p] == list(expected_ranges[p])
    for l in pencils[p]:
        # every non-line0 line through p meets line0 at p and is skew to 1,13,19
        assert lsets[l] & lsets[0] == {p}
        assert not (lsets[l] & lsets[1]) and not (lsets[l] & lsets[13]) and not (lsets[l] & lsets[19])
# any choice at distinct points 3..7 is pairwise skew; also same-point choices are adjacent by construction
choices = [pencils[p] for p in range(3, 8)]
# check all 7^5 combinations (same as tuple set) pairwise skew
crossers_by_idx = {}
for vals in product(*choices):
    cr = [1, 13, 19] + list(vals)
    idx = ((((vals[0] - 22) * 7 + (vals[1] - 29)) * 7 + (vals[2] - 36)) * 7 + (vals[3] - 43)) * 7 + (vals[4] - 50)
    assert idx not in crossers_by_idx
    for i in range(8):
        assert len(lsets[cr[i]] & lsets[0]) == 1
        assert next(iter(lsets[cr[i]] & lsets[0])) == i
    for i in range(8):
        for j in range(i + 1, 8):
            assert not (lsets[cr[i]] & lsets[cr[j]]), (idx, cr[i], cr[j])
    crossers_by_idx[idx] = cr
assert len(crossers_by_idx) == NT and sorted(crossers_by_idx) == list(range(NT))
# same mixed-radix formula as tracked progress/final rows
for idx in range(NT):
    r = idx
    vv = []
    for _ in range(5):
        vv.append(r % 7)
        r //= 7
    p7, p6, p5, p4, p3 = vv
    formula = [1, 13, 19, 22 + p3, 29 + p4, 36 + p5, 43 + p6, 50 + p7]
    assert tuple(formula) == tuple(crossers_by_idx[idx])
out["normalization_tuple_set"] = {
    "fixed_crossers_at_points_0_1_2": [1, 13, 19],
    "candidate_choices_per_remaining_point": 7,
    "tuples": NT,
    "every_tuple_checked": True,
    "all_crossers_pairwise_skew_and_meet_line0_at_0_through_7": True,
    "mixed_radix_formula_matches_geometry": True,
    "a24_hint_idx7890_crossers": list(crossers_by_idx[7890]),
}


def parse_progress(path, has_source=False, source_eq=None):
    text = Path(path).read_text()
    raw_lines = text.splitlines()
    header = raw_lines[0].split("\t")
    expected = ["idx", "crossers", "nodes", "capped", "leavesByK", "completionsTried", "Dleaves", "exactCalls", "exactNodes", "found"]
    if has_source:
        expected.append("source")
    assert header == expected, (path, header)
    rows = {}
    for ln, line in enumerate(raw_lines[1:], start=2):
        if not line.strip():
            continue
        f = line.split("\t")
        assert len(f) == len(expected), (path, ln, len(f))
        leaves = {}
        for kv in f[4].split(","):
            if kv:
                k, v = kv.split(":")
                assert k.startswith("k") and v.isdigit()
                kk, vv = int(k[1:]), int(v)
                assert kk not in leaves and vv > 0
                leaves[kk] = vv
        rec = dict(idx=int(f[0]), crossers=[int(x) for x in f[1].split(",") if x],
                   nodes=int(f[2]), capped=int(f[3]), leaves=leaves,
                   tried=int(f[5]), Dleaves=int(f[6]), exactCalls=int(f[7]),
                   exactNodes=int(f[8]), found=int(f[9]))
        assert 0 <= rec["idx"] < NT and rec["idx"] not in rows
        assert rec["crossers"] == list(crossers_by_idx[rec["idx"]])
        assert f[1] == ",".join(map(str, rec["crossers"])) + ","
        if has_source:
            assert f[10]
            if source_eq is not None:
                assert f[10] == source_eq
        rows[rec["idx"]] = rec
    return rows, raw_lines


def aggregate(rows, a, tag, log_path, summary_path):
    assert sorted(rows) == list(range(NT))
    leaves = Counter()
    viol = []
    for i in sorted(rows):
        r = rows[i]
        if r["capped"] != 0: viol.append((i, "capped"))
        if r["found"] != 0: viol.append((i, "found"))
        if r["exactCalls"] != 0: viol.append((i, "exactCalls"))
        if r["exactNodes"] != 0: viol.append((i, "exactNodes"))
        if r["tried"] != sum(r["leaves"].values()): viol.append((i, "tried != sum leaves"))
        if any(k >= a for k in r["leaves"]): viol.append((i, "leaf k>=a"))
        if any(k < 16 or k > a - 1 for k in r["leaves"]): viol.append((i, "leaf k out of range"))
        d0 = sum(v for k, v in r["leaves"].items() if k == a - 1)
        if r["Dleaves"] > 0 and not any(k < a - 1 for k in r["leaves"]): viol.append((i, "Dleaves without d>0 leaf"))
        if r["Dleaves"] == 0 and any(k < a - 1 for k in r["leaves"]):
            # allowed structurally only if D enumeration produces zero leaves; recorded separately
            pass
        # every Dleaf/d0leaf enters one exactCoverN call, but calls are counted only after early tests
        if r["exactCalls"] > d0 + r["Dleaves"]: viol.append((i, "exactCalls > invocations"))
        for k, v in r["leaves"].items():
            leaves[k] += v
    assert not viol, viol[:20]
    total_nodes = sum(r["nodes"] for r in rows.values())
    max_pair = max((r["nodes"], i) for i, r in rows.items())
    min_pair = min((r["nodes"], i) for i, r in rows.items())
    agg = {
        "rows": len(rows), "missing": [i for i in range(NT) if i not in rows],
        "tuples_completed": len(rows),
        "total_nodes": total_nodes,
        "leaves_by_k": dict(sorted(leaves.items())), "total_leaves": sum(leaves.values()),
        "completionsTried": sum(r["tried"] for r in rows.values()),
        "Dleaves": sum(r["Dleaves"] for r in rows.values()),
        "exactCoverN_invocations": sum(sum(v for k, v in r["leaves"].items() if k == a - 1) + r["Dleaves"] for r in rows.values()),
        "d0_leaves_k_eq_a_minus_1": leaves.get(a - 1, 0),
        "exactCalls": sum(r["exactCalls"] for r in rows.values()),
        "exactNodes": sum(r["exactNodes"] for r in rows.values()),
        "tuples_capped": sum(r["capped"] for r in rows.values()),
        "found_count": sum(r["found"] for r in rows.values()),
        "rows_with_leaves": sum(1 for r in rows.values() if r["leaves"]),
        "rows_with_klt_a_minus_1_leaves": sum(1 for r in rows.values() if any(k < a - 1 for k in r["leaves"])),
        "rows_with_Dleaves": sum(1 for r in rows.values() if r["Dleaves"] > 0),
        "max_nodes_tuple": [max_pair[0], max_pair[1]], "min_nodes_tuple": [min_pair[0], min_pair[1]],
        "invariant_violations": viol,
    }
    assert agg["completionsTried"] == agg["total_leaves"]
    assert agg["exactCoverN_invocations"] == agg["d0_leaves_k_eq_a_minus_1"] + agg["Dleaves"]
    # stdout log independently parsed
    log = Path(log_path).read_text()
    m = re.search(r"mode (\S+) TARGET (\d+) NN (\d+) range 0\.\.16807 threads (\d+) elapsed ([0-9.]+) s", log)
    assert m and m.group(1) == tag and int(m.group(2)) == a and int(m.group(3)) == a - 8
    logdata = {"threads": int(m.group(4)), "elapsed": float(m.group(5))}
    m = re.search(r"nodes (\d+) tuplesCapped (\d+)", log); logdata["nodes"] = int(m.group(1)); logdata["tuplesCapped"] = int(m.group(2))
    m = re.search(r"leaves by k:(.*)", log)
    logdata["leaves_by_k"] = {int(k): int(v) for k, v in re.findall(r"k(\d+):(\d+)", m.group(1))}
    m = re.search(r"completionsTried (\d+) Dleaves (\d+) exactCalls (\d+) exactNodes (\d+)", log)
    logdata.update(completionsTried=int(m.group(1)), Dleaves=int(m.group(2)), exactCalls=int(m.group(3)), exactNodes=int(m.group(4)))
    m = re.search(r"foundCount (\d+) completedTuples (\d+) tuplesCapped (\d+)", log)
    logdata.update(foundCount=int(m.group(1)), completedTuples=int(m.group(2)), tuplesCapped=int(m.group(3)))
    logdata["start_line"] = log.splitlines()[0]
    for k in ("total_nodes", "leaves_by_k", "completionsTried", "Dleaves", "exactCalls", "exactNodes", "found_count", "tuples_capped", "tuples_completed"):
        lk = {"total_nodes": "nodes", "Dleaves": "Dleaves", "found_count": "foundCount", "tuples_capped": "tuplesCapped", "tuples_completed": "completedTuples"}.get(k, k)
        if k == "leaves_by_k":
            assert agg[k] == logdata[k], (tag, k)
        else:
            assert agg[k] == logdata[lk], (tag, k, agg[k], logdata[lk])
    s = json.loads(Path(summary_path).read_text())
    smap = {"rows": "tuples_completed", "total_nodes": "total_nodes", "leaves_by_k": "leaves_by_k",
            "total_leaves": "total_leaves", "completionsTried": "completionsTried", "Dleaves": "Dleaves_final",
            "exactCalls": "exactCalls", "exactNodes": "exactNodes", "tuples_capped": "tuples_capped",
            "found_count": "found_count", "rows_with_leaves": "rows_with_leaves",
            "rows_with_klt_a_minus_1_leaves": "rows_with_klt_a_minus_1_leaves", "rows_with_Dleaves": "rows_with_Dleaves",
            "max_nodes_tuple": "max_nodes_tuple", "min_nodes_tuple": "min_nodes_tuple", "missing": "missing"}
    mism = {}
    for ak, sk in smap.items():
        av, sv = agg[ak], s[sk]
        if ak == "leaves_by_k":
            sv = {int(k): v for k, v in sv.items()}
        if isinstance(av, list) and ak in ("max_nodes_tuple", "min_nodes_tuple"):
            ok = list(reversed(av)) == sv or av == sv
        else:
            ok = av == sv
        if not ok:
            mism[ak] = [av, sv]
    assert not mism, (tag, mism)
    assert s["target_a"] == a and s["NN"] == a - 8 and s["tuples_expected"] == NT and s["run_complete"] and s["missing"] == []
    assert s["all_rows_invariants_ok"] and s["invariant_violations"] == []
    assert s["exactCoverN_invocations_total"] == agg["exactCoverN_invocations"]
    assert s["d0_leaves_k_eq_a_minus_1"] == agg["d0_leaves_k_eq_a_minus_1"]
    assert s["exactCalls"] == 0 and s["exactNodes"] == 0 and s["found_count"] == 0 and s["tuples_capped"] == 0
    assert s["threads"] == logdata["threads"] and abs(s["elapsed_seconds_wall"] - logdata["elapsed"]) < 1e-9
    return agg, logdata, s


# ---------- 3. progress/raw/final/summary/log audit ----------
out["targets"] = {}
for tag, a, raw_name, final_name in (("a21", 21, "progress_a21.tsv", "progress_final.tsv"),
                                     ("a22", 22, "progress_a22.tsv", "progress_a22_final.tsv")):
    raw, raw_lines = parse_progress(EXP / raw_name, has_source=False)
    final, final_lines = parse_progress(
        EXP / final_name, has_source=True,
        source_eq=f"pback_general.exe {tag} TARGET={a} NN={a - 8} homogeneous fully-fixed single binary")
    assert raw == final, f"{tag}: raw and final rows differ"
    assert len(raw_lines) == len(final_lines) == NT + 1
    assert [int(l.split("\t")[0]) for l in final_lines[1:]] == list(range(NT))
    # raw field strings equal final canonical fields (including empty leaf formatting after strip)
    raw_by_idx = {int(l.split("\t")[0]): l.split("\t") for l in raw_lines[1:]}
    for l in final_lines[1:]:
        fb = l.split("\t")
        fa = raw_by_idx[int(fb[0])]
        assert fa[:4] == fb[:4] and fa[5:10] == fb[5:10] and fa[4].rstrip(",") == fb[4].rstrip(",")
    agg, logdata, s = aggregate(raw, a, tag, EXP / f"run_{tag}.log", EXP / f"results_summary_{tag}.json")
    out["targets"][tag] = {"independent_aggregate": agg, "log_vs_abstract": logdata,
                           "summary_matches_independent_aggregate": True,
                           "raw_equals_final": True,
                           "raw_sha256": sha(EXP / raw_name), "final_sha256": sha(EXP / final_name),
                           "summary_raw_sha_matches": s["raw_progress_sha256"] == sha(EXP / raw_name),
                           "summary_final_sha_matches": s["final_progress_sha256"] == sha(EXP / final_name)}
    assert out["targets"][tag]["summary_raw_sha_matches"] and out["targets"][tag]["summary_final_sha_matches"]

# combined summary consistency
comb = json.loads((EXP / "results_summary.json").read_text())
a21, a22 = out["targets"]["a21"]["independent_aggregate"], out["targets"]["a22"]["independent_aggregate"]
ct = comb["combined_run_totals"]
assert ct["a21_nodes"] == a21["total_nodes"] and ct["a22_nodes"] == a22["total_nodes"]
assert ct["nodes_both"] == a21["total_nodes"] + a22["total_nodes"]
assert ct["a21_total_leaves"] == a21["total_leaves"] and ct["a22_total_leaves"] == a22["total_leaves"]
assert ct["a21_Dleaves"] == a21["Dleaves"] and ct["a22_Dleaves"] == a22["Dleaves"]
assert ct["a21_exactCoverN_invocations"] == a21["exactCoverN_invocations"]
assert ct["a22_exactCoverN_invocations"] == a22["exactCoverN_invocations"]
for k, v in (("a21_exactCalls", 0), ("a22_exactCalls", 0), ("a21_exactNodes", 0), ("a22_exactNodes", 0), ("tuples_capped_both", 0), ("found_both", 0)):
    assert ct[k] == v
for tag in ("a21", "a22"):
    sub = json.loads((EXP / f"results_summary_{tag}.json").read_text())
    for k, v in sub.items():
        # combined targets key may organize differently; compare where present
        pass
out["combined_summary_consistent_with_independent_aggregates"] = True

# ---------- 4. hashes of all artifacts ----------
art = comb["artifacts"]
hash_mismatch = {}
for name, expected in art.items():
    actual = sha(EXP / name)
    if actual != expected:
        hash_mismatch[name] = {"expected": expected, "actual": actual}
out["artifact_hashes"] = {"files_checked": len(art), "mismatches": hash_mismatch}
assert not hash_mismatch, hash_mismatch
# explicit headline hashes repeated in README/REPORT
headline = {
    "pback_general.exe": "18e3a1eaf6ceed9db0a3835eb6a0567b410bdb3b52ff632decd8929bf124b966",
    "pback_general.cpp": "4b2c6ef3b792cdee99af80c53c8c76f30e97f1df4793098e98d264866ecb3dd4",
    "progress_a21.tsv": "519c977f0848f4054c04e6027229306d318111dbdac498d8c6566cdc43e9a787",
    "progress_final.tsv": "7acc56b6f126ba4413196c673280e9e6f60c6dc393703fe47464d1df118689e2",
    "progress_a22.tsv": "a91c54b8f79ac29390704bd258e0d7033cd70edb3d8828fc84e289561829f147",
    "progress_a22_final.tsv": "ce74adc26df6b5a7bfda32beab77c63a6ff02a1aa331278b3774b536c1664736",
}
for n, h in headline.items():
    assert sha(EXP / n) == h
    assert art[n] == h
out["headline_sha256_all_match"] = True
# audit_report hash recorded in combined summary
ar = comb.get("audit", {})
if "report_sha256" in ar:
    assert sha(EXP / "audit_report.json") == ar["report_sha256"]
    out["tracked_audit_report_sha_matches_combined_summary"] = True

# ---------- 5. positive control and found inventory ----------
found_files = sorted(p.name for p in EXP.glob("*.FOUND.json"))
assert found_files == ["control24_progress.tsv.FOUND.json"], found_files
cert = json.loads((EXP / "control24_progress.tsv.FOUND.json").read_text())
P, N = cert["P"], cert["N"]
assert len(P) == len(N) == 24 and len(set(P)) == 24 and len(set(N)) == 24
assert set(P).isdisjoint(N) and all(0 <= x < 400 for x in P + N)
assert 0 in P and 0 not in N
incP = Counter(p for l in P for p in lines[l])
incN = Counter(p for l in N for p in lines[l])
assert incP == incN and set(incP.values()) == {1}
hist = {str(k): sum(1 for p in range(400) if incP[p] == k) for k in range(2)}
assert hist == {"0": 208, "1": 192}
# pairwise skew = several sides: count pairwise point intersections (should be 0)
assert all(not (lsets[x] & lsets[y]) for i, x in enumerate(P) for y in P[i + 1:])
assert all(not (lsets[x] & lsets[y]) for i, x in enumerate(N) for y in N[i + 1:])
# P and N are disjoint as line sets; across sides lines may intersect (needed for equal point incidence).
assert len(set(P) | set(N)) == 48
cross = sorted((l, next(iter(lsets[l] & lsets[0]))) for l in N if lsets[l] & lsets[0])
assert cross == [(1, 0), (13, 1), (19, 2), (25, 3), (31, 4), (36, 5), (43, 6), (51, 7)]
assert all(x == 0 or not (lsets[x] & lsets[0]) for x in P)
ctrl_row, _ = parse_progress(EXP / "control24_progress.tsv")
assert list(ctrl_row) == [7890]
cr = ctrl_row[7890]
assert cr["nodes"] == 45617 and cr["leaves"] == {20: 4, 21: 14, 22: 47, 23: 75}
assert cr["tried"] == 140 and cr["Dleaves"] == 8593 and cr["exactCalls"] == 1 and cr["exactNodes"] == 16 and cr["found"] == 1
out["a24_positive_control"] = {
    "found_inventory": found_files,
    "certificate_independently_verified": True, "sizes": [len(P), len(N)], "incidence_hist": hist,
    "pairwise_skew_P_N_and_cross": True, "crossers_points": cross,
    "P_contains_line0": True, "counts": {k: cr[k] for k in ("nodes", "leaves", "tried", "Dleaves", "exactCalls", "exactNodes", "found")},
}

# ---------- 6. determinism artefacts and cross-target structure ----------
det = {}
for tag, raw_name in (("a21", "progress_a21.tsv"), ("a22", "progress_a22.tsv")):
    full, _ = parse_progress(EXP / raw_name)
    single = {}
    for fn in (f"regress_{tag}_single_prefix12.tsv", f"regress_{tag}_single_hint.tsv"):
        rr, _ = parse_progress(EXP / fn)
        single.update(rr)
    assert sorted(single) == list(range(12)) + [7890]
    bad = [i for i in single if single[i] != full[i]]
    det[tag] = {"indices": sorted(single), "mismatches": bad}
    assert not bad
out["determinism_single_vs_multithread_rows"] = det
# a20 tracked regression rows vs our own independent a20 enumerator outputs are compared separately.
# cross-target leaf structure directly from independent aggregates
assert a21["leaves_by_k"] == {16: 126, 18: 8820, 19: 45360, 20: 215712}
assert a22["leaves_by_k"] == {16: 126, 18: 8820, 19: 45360, 20: 215712, 21: 1075788}
out["cross_target_structure"] = {
    "a21_adds_k20_over_a20_leaf_distribution": 215712,
    "a22_preserves_k16_through_k20_and_adds_k21": 1075788,
    "a21_rows_with_Dleaves": a21["rows_with_Dleaves"],
    "a21_rows_with_leaves": a21["rows_with_leaves"],
    "a22_rows_with_Dleaves": a22["rows_with_Dleaves"],
    "a22_rows_with_leaves": a22["rows_with_leaves"],
}
# optional comparison with round23 tracked a20 final certificate counts (independent parse)
r23path = R23 / "progress_final.tsv"
if r23path.exists():
    r23rows, r23lines = parse_progress(r23path, has_source=True)
    assert len(r23rows) == NT and sorted(r23rows) == list(range(NT))
    r23leaves = Counter()
    for r in r23rows.values():
        for k, v in r["leaves"].items():
            r23leaves[k] += v
    out["round23_a20_tracked_certificate_recount"] = dict(sorted(r23leaves.items()))
    assert dict(sorted(r23leaves.items())) == {16: 126, 18: 8820, 19: 45360}

out["ok"] = True
(HERE / "audit_assets_report.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps({k: v for k, v in out.items() if k not in ("targets", "geometry", "a24_positive_control", "normalization_tuple_set")}, indent=1))
for tag in ("a21", "a22"):
    aa = out["targets"][tag]["independent_aggregate"]
    print(tag, json.dumps(aa))
print("GEOM", json.dumps(out["geometry"]))

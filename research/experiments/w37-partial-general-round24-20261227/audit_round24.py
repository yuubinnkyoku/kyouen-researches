#!/usr/bin/env python3
"""Independent audit for round24: geometry/tuple enumeration, a24 fresh control,
a20 regression against tracked round23 final certificate, multi-vs-single-thread
determinism, raw-vs-final progress, stdout-log vs summary totals, cross-target
structural invariants, and absence of unexpected FOUND files. Run from repo root.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
R23 = ROOT / "research/experiments/w37-partial-exhaustive-round23-20261227"
sys.path.insert(0, str(HERE))
import common
import verify_found


def parse_progress(path):
    rows = {}
    lines = Path(path).read_text().splitlines()
    assert lines, path
    for line in lines[1:]:
        if not line.strip():
            continue
        f = line.split("\t")
        leaves = {}
        for kv in f[4].split(","):
            if kv:
                k, v = kv.split(":")
                leaves[int(k[1:])] = int(v)
        rec = dict(idx=int(f[0]), crossers=tuple(int(x) for x in f[1].split(",") if x),
                   nodes=int(f[2]), capped=int(f[3]), leaves=tuple(sorted(leaves.items())),
                   tried=int(f[5]), D=int(f[6]), calls=int(f[7]), enodes=int(f[8]), found=int(f[9]))
        assert rec["idx"] not in rows, (path, rec["idx"])
        rows[rec["idx"]] = rec
    return rows


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    out = {"ok": True}
    pts, lines, through, _ = common.get_geom()
    lsets = [set(L) for L in lines]
    # --- 1 geometry
    geom = []
    vals = [int(x) for x in (HERE / "geom.txt").read_text().split()]
    assert len(vals) == 400 * 8
    geom = [tuple(sorted(vals[i * 8:(i + 1) * 8])) for i in range(400)]
    assert geom == list(lines), "geom.txt differs from independent common.get_geom"
    assert lines[0] == tuple(range(8)), lines[0]
    assert set(lines[1]) & set(lines[0]) == {0}
    assert set(lines[13]) & set(lines[0]) == {1}
    assert set(lines[19]) & set(lines[0]) == {2}
    assert not (lsets[1] & lsets[13]) and not (lsets[1] & lsets[19]) and not (lsets[13] & lsets[19])
    pencils = {}
    for p in range(8):
        others = sorted(l for l in through[p] if l != 0)
        pencils[p] = others
        assert len(others) == 7 and 0 in through[p]
    assert pencils[0] == list(range(1, 8))
    assert pencils[1] == list(range(8, 15))
    assert pencils[2] == list(range(15, 22))
    assert pencils[3] == list(range(22, 29))
    assert pencils[4] == list(range(29, 36))
    assert pencils[5] == list(range(36, 43))
    assert pencils[6] == list(range(43, 50))
    assert pencils[7] == list(range(50, 57))
    # --- 1b all 16807 tuples: canonical mixed radix, skew, crossings
    seen = set()
    for idx in range(16807):
        # decode independently here
        r = idx
        vv = []
        for _ in range(5):
            vv.append(r % 7)
            r //= 7
        assert r == 0
        p7, p6, p5, p4, p3 = vv
        cross = [1, 13, 19, 22 + p3, 29 + p4, 36 + p5, 43 + p6, 50 + p7]
        seen.add(tuple(cross))
        for pos, l in enumerate(cross):
            assert len(lsets[l] & set(lines[0])) == 1 and next(iter(lsets[l] & set(lines[0]))) == pos
        for i in range(8):
            for j in range(i + 1, 8):
                assert not (lsets[cross[i]] & lsets[cross[j]]), (idx, cross[i], cross[j])
    assert len(seen) == 16807
    out["geometry"] = {"geom_equals_common_get_geom": True, "lines": 400, "points": 400,
                       "pencils_through_line0_points": pencils, "tuples_checked": 16807,
                       "all_crossers_skew_and_cross_points_0_to_7": True}

    # --- 2 a24 fresh control
    fresh_cert_p = HERE / "control24_progress.tsv.FOUND.json"
    ref_cert_p = R23 / "control24_progress.tsv.FOUND.json"
    fresh_cert = json.loads(fresh_cert_p.read_text())
    ref_cert = json.loads(ref_cert_p.read_text())
    assert fresh_cert == ref_cert
    v_fresh = verify_found.verify_obj(fresh_cert, lines, through, lsets, verbose=False)
    v_ref = verify_found.verify_obj(ref_cert, lines, through, lsets, verbose=False)
    assert v_fresh == v_ref and v_fresh["ok"] and v_fresh["a"] == 24
    assert v_fresh["incidence_hist"] == {"0": 208, "1": 192}
    fresh_row = parse_progress(HERE / "control24_progress.tsv")
    ref_row = parse_progress(R23 / "control24_progress.tsv")
    assert fresh_row == ref_row and list(fresh_row) == [7890]
    r = fresh_row[7890]
    assert r["nodes"] == 45617 and r["leaves"] == ((20, 4), (21, 14), (22, 47), (23, 75))
    assert r["tried"] == 140 and r["D"] == 8593 and r["calls"] == 1 and r["enodes"] == 16 and r["found"] == 1
    ctrl_log = (HERE / "control24.log").read_text()
    assert "FOUND tuple index 7890" in ctrl_log and "nodes 45617 tuplesCapped 0" in ctrl_log
    assert "Dleaves 8593 exactCalls 1 exactNodes 16" in ctrl_log and "foundCount 1" in ctrl_log
    out["control_a24"] = {"tuple": 7890, "fresh_matches_round23_ref_certificate": True,
                          "fresh_counts_match_round23": True, "nodes": r["nodes"], "leaves": dict(r["leaves"]),
                          "Dleaves": r["D"], "exactCalls": r["calls"], "exactNodes": r["enodes"],
                          "verified_ok": True, "sizes": v_fresh["sizes"], "incidence_hist": v_fresh["incidence_hist"],
                          "crossers": v_fresh["crossers"], "hex_P": v_fresh["hex_P"], "hex_N": v_fresh["hex_N"]}

    # --- 3 a20 regression against round23 final certificate
    r23 = parse_progress(R23 / "progress_final.tsv")
    assert len(r23) == 16807
    reg = {}
    for name in ("regress_a20_prefix12.tsv", "regress_a20_hint.tsv"):
        reg.update(parse_progress(HERE / name))
    assert sorted(reg) == list(range(12)) + [7890]
    mismatch = [i for i in reg if reg[i] != r23[i]]
    assert not mismatch, mismatch
    assert all(r23[i]["found"] == 0 and r23[i]["capped"] == 0 for i in reg)
    out["regression_a20"] = {"matched_indices": sorted(reg), "matched_count": len(reg), "mismatches": [],
                             "idx4_Dleaves": reg[4]["D"], "idx7_Dleaves": reg[7]["D"],
                             "idx7890_nodes": reg[7890]["nodes"], "idx7890_Dleaves": reg[7890]["D"],
                             "all_found0_capped0": True}

    # --- 4 finalize outputs (raw vs final), summaries, logs
    summaries = {}
    for tag in ("a21", "a22"):
        raw = parse_progress(HERE / f"progress_{tag}.tsv")
        final_path = HERE / ("progress_final.tsv" if tag == "a21" else "progress_a22_final.tsv")
        final = parse_progress(final_path)
        assert raw == final
        assert set(raw) == set(range(16807))
        raw_lines = (HERE / f"progress_{tag}.tsv").read_text().splitlines()
        final_lines = final_path.read_text().splitlines()
        assert len(raw_lines) == len(final_lines) == 16808
        raw_by_idx = {int(line.split("\t")[0]): line for line in raw_lines[1:]}
        assert [int(line.split("\t")[0]) for line in final_lines[1:]] == list(range(16807))
        for b_line in final_lines[1:]:
            idx = int(b_line.split("\t")[0])
            fa = raw_by_idx[idx].split("\t")
            fb = b_line.split("\t")
            assert len(fa) == 10 and len(fb) == 11
            assert fa[:4] == fb[:4] and fa[5:10] == fb[5:10]
            assert fa[4].rstrip(",") == fb[4].rstrip(",")  # raw prints empty leaf set as "", final as ","
            assert "homogeneous fully-fixed single binary" in fb[10]
        s = json.loads((HERE / f"results_summary_{tag}.json").read_text())
        assert s["run_complete"] and s["tuples_completed"] == 16807 and s["missing"] == []
        assert s["all_rows_invariants_ok"] and s["tuples_capped"] == 0 and s["found_count"] == 0
        assert s["exactCalls"] == 0 and s["exactNodes"] == 0
        assert s["raw_progress_sha256"] == sha(HERE / f"progress_{tag}.tsv")
        assert s["final_progress_sha256"] == sha(final_path)
        assert s["binary_sha256"] == sha(HERE / "pback_general.exe")
        assert s["source_sha256"] == sha(HERE / "pback_general.cpp")
        log = (HERE / f"run_{tag}.log").read_text()
        m = re.search(r"mode (\S+) TARGET (\d+) NN (\d+) range 0\.\.16807 threads (\d+) elapsed ([0-9.]+) s", log)
        assert m and m.group(1) == tag and int(m.group(2)) == s["target_a"] and int(m.group(3)) == s["NN"]
        assert int(m.group(4)) == s["threads"] and abs(float(m.group(5)) - s["elapsed_seconds_wall"]) < 1e-6
        m = re.search(r"nodes (\d+) tuplesCapped (\d+)", log)
        assert int(m.group(1)) == s["total_nodes"] and int(m.group(2)) == s["tuples_capped"]
        m = re.search(r"completionsTried (\d+) Dleaves (\d+) exactCalls (\d+) exactNodes (\d+)", log)
        assert [int(x) for x in m.groups()] == [s["completionsTried"], s["Dleaves_final"], s["exactCalls"], s["exactNodes"]]
        m = re.search(r"foundCount (\d+) completedTuples (\d+) tuplesCapped (\d+)", log)
        assert [int(x) for x in m.groups()] == [s["found_count"], s["tuples_completed"], s["tuples_capped"]]
        m = re.search(r"leaves by k:(.*)", log)
        log_leaves = {str(int(k)): int(v) for k, v in re.findall(r"k(\d+):(\d+)", m.group(1))}
        assert log_leaves == s["leaves_by_k"], (tag, log_leaves, s["leaves_by_k"])
        assert s["completionsTried"] == s["total_leaves"]
        assert s["Dleaves_final"] > 0 and s["d0_leaves_k_eq_a_minus_1"] == s["leaves_by_k"].get(str(s["target_a"] - 1), 0)
        assert s["exactCoverN_invocations_total"] == s["d0_leaves_k_eq_a_minus_1"] + s["Dleaves_final"]
        summaries[tag] = s
        out[f"run_{tag}"] = {"rows": len(raw), "raw_equals_final": True, "stdout_log_matches_summary": True,
                             "elapsed_seconds_wall": s["elapsed_seconds_wall"], "threads": s["threads"],
                             "total_nodes": s["total_nodes"], "leaves_by_k": s["leaves_by_k"],
                             "total_leaves": s["total_leaves"], "Dleaves_final": s["Dleaves_final"],
                             "d0_leaves": s["d0_leaves_k_eq_a_minus_1"],
                             "exactCoverN_invocations_total": s["exactCoverN_invocations_total"],
                             "exactCalls": s["exactCalls"], "exactNodes": s["exactNodes"],
                             "rows_with_leaves": s["rows_with_leaves"], "rows_with_Dleaves": s["rows_with_Dleaves"],
                             "max_nodes_tuple": s["max_nodes_tuple"], "min_nodes_tuple": s["min_nodes_tuple"],
                             "raw_sha256": s["raw_progress_sha256"], "final_sha256": s["final_progress_sha256"]}

    # --- 5 determinism single-thread reruns vs multi-thread full rows
    det = {}
    for tag in ("a21", "a22"):
        multi = parse_progress(HERE / f"progress_{tag}.tsv")
        single = {}
        for name in (f"regress_{tag}_single_prefix12.tsv", f"regress_{tag}_single_hint.tsv"):
            single.update(parse_progress(HERE / name))
        assert sorted(single) == list(range(12)) + [7890]
        bad = [i for i in single if single[i] != multi[i]]
        assert not bad, (tag, bad)
        det[tag] = {"compared_indices": sorted(single), "mismatches": []}
        out[f"determinism_{tag}"] = det[tag]

    # --- 6 cross-target structure
    leaves21 = {int(k): v for k, v in summaries["a21"]["leaves_by_k"].items()}
    leaves22 = {int(k): v for k, v in summaries["a22"]["leaves_by_k"].items()}
    r23leaves = {}
    for rr in r23.values():
        for k, v in rr["leaves"]:
            r23leaves[k] = r23leaves.get(k, 0) + v
    assert r23leaves == {16: 126, 18: 8820, 19: 45360}
    assert leaves21 == {16: 126, 18: 8820, 19: 45360, 20: 215712}
    assert all(leaves22[k] == leaves21[k] for k in (16, 18, 19, 20)) and set(leaves22) == {16, 18, 19, 20, 21}
    assert leaves22[21] == 1075788
    assert summaries["a21"]["rows_with_Dleaves"] == 6342 and summaries["a21"]["rows_with_leaves"] == 11046
    assert summaries["a22"]["rows_with_Dleaves"] == 11046 and summaries["a22"]["rows_with_leaves"] == 16758
    out["cross_target"] = {"round23_a20_leaves": {str(k): v for k, v in r23leaves.items()},
                           "a21_extends_with_k20": 215712, "a22_preserves_k16_to_k20_and_adds_k21": 1075788,
                           "a21_rows_with_Dleaves_equals_round23_rows_with_leaves": 6342,
                           "a22_rows_with_DLeaves_equals_a21_rows_with_leaves": 11046}
    # --- 7 FOUND file inventory
    found_files = sorted(p.name for p in HERE.glob("*.FOUND.json"))
    assert found_files == ["control24_progress.tsv.FOUND.json"], found_files
    out["found_files"] = found_files
    out["no_a21_a22_found_certificate"] = True
    out["binary_sha256"] = sha(HERE / "pback_general.exe")
    out["source_sha256"] = sha(HERE / "pback_general.cpp")
    (HERE / "audit_report.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())

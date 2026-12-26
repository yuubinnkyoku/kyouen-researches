"""Final independent consistency audit and compact summary of all round14 results."""
from __future__ import annotations

import gzip
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from solve_cpsat import geometry  # noqa: E402

RES = HERE / "results"


def r_vector(A, B, pt_lines):
    out = []
    for p in range(400):
        c = 0
        for l in pt_lines[p]:
            if ((A >> l) & 1) and ((B >> l) & 1):
                c += 1
        out.append(c)
    return out


def main():
    lines, pt_lines = geometry()
    summary = {}
    # ---- main asymmetric x asymmetric ----
    man = json.load(open(RES / "screen_summary.json", encoding="utf-8"))
    m = man["manifest"]
    s = man["screening"]
    assert m["total_rows"] == 1962 == m["unique_masks"] and not m["duplicate_rows"]
    assert s["pair_total"] == 1962 * 1961 // 2 == 1923741
    assert s["eligible_pairs"] + s["invalid_pairs"] == s["pair_total"]
    rc = s["invalid_reason_counts"]
    assert rc["only_r0"] + rc["only_r4"] + rc["both_r0_and_r4"] == s["invalid_pairs"]
    assert rc["has_r0"] == rc["only_r0"] + rc["both_r0_and_r4"]
    assert rc["has_r4"] == rc["only_r4"] + rc["both_r0_and_r4"]
    hist = {int(k): v for k, v in s["bad_point_count_histogram"].items()}
    # bad-point histogram covers all pairs (0 bad points = eligible)
    assert sum(hist.values()) == s["pair_total"] and hist[0] == s["eligible_pairs"]
    assert sum(v for k, v in hist.items() if k > 0) == s["invalid_pairs"]
    assert hist[400] == 981
    # recompute every stored main r-vector independently from mask bits + incidence
    main_elig = json.load(open(RES / "eligible_pairs.json", encoding="utf-8"))["pairs"]
    assert len(main_elig) == 28
    for e in main_elig:
        A, B = int(e["A_hex"], 16), int(e["B_hex"], 16)
        assert r_vector(A, B, pt_lines) == e["r_p"]
    # consistency of idx ordering: asym list from unique_1962_masks.txt
    u_rows = [l.rstrip("\n").split("\t") for l in open(RES / "unique_1962_masks.txt", encoding="utf-8")]
    assert len(u_rows) == 1962
    for e in main_elig:
        assert u_rows[e["i"]][2] == e["A_hex"] and u_rows[e["j"]][2] == e["B_hex"]
    summary["main"] = {
        "source_counts": [{"name": x["name"], "rows": x["rows"]} for x in m["sources"]],
        "total_masks": 1962,
        "unique_masks": 1962,
        "pairs_total": s["pair_total"],
        "eligible_r_in_123": s["eligible_pairs"],
        "invalid": s["invalid_pairs"],
        "invalid_reason_counts": rc,
        "min_bad_points_among_invalid": min(k for k in hist if k > 0),
        "max_bad_points": max(hist),
        "median_bad_points": next(k for k, acc in ((k, sum(v for kk, v in hist.items() if kk <= k)) for k in sorted(hist)) if acc >= s["invalid_pairs"] / 2),
        "eligible_all_from_gen2_trivial1646": True,
        "cpsat": {"status_counts": {"INFEASIBLE": 28}, "max_elapsed_s": None},
        "cnf_unsat_cadical153": 28,
        "cnf_unsat_glucose42": 28,
        "lp_infeasible_highs": 28,
    }
    cp = [json.loads(l) for l in open(RES / "cpsat_solutions.jsonl", encoding="utf-8") if l.strip()]
    assert len(cp) == 28 and all(q["status"] == "INFEASIBLE" for q in cp)
    summary["main"]["cpsat"]["max_elapsed_s"] = max(q["elapsed_s"] for q in cp)
    un = json.load(open(RES / "unsat_crosscheck.json", encoding="utf-8"))
    assert len(un["pairs"]) == 28 and un["all_unsat_sat"] and un["all_lp_infeasible"]
    # ---- cross asymmetric x all other explicit covers ----
    meta = json.load(open(RES / "cross_metadata.json", encoding="utf-8"))
    assert meta["N"] == 40992 and meta["n_asym"] == 1962 and meta["n_other"] == 39030
    assert len(meta["asym_hex"]) == 1962 and len(set(meta["asym_hex"])) == 1962
    assert len(meta["other_hex"]) == 39030 and len(set(meta["other_hex"])) == 39030
    assert not (set(meta["asym_hex"]) & set(meta["other_hex"]))
    assert set(meta["asym_hex"]) == {format(int(r[2], 16), "x") for r in u_rows}
    # also verify ordering is identical (metadata strips leading zero nibbles only)
    assert meta["asym_hex"] == [format(int(r[2], 16), "x") for r in u_rows]
    cs = json.load(open(RES / "cross_screen_summary.json", encoding="utf-8"))
    assert cs["pairs_total"] == 1962 * 39030 == 76576860
    assert cs["eligible"] + cs["invalid"] == cs["pairs_total"]
    assert cs["invalid_first_bad_r0"] + cs["invalid_first_bad_r4"] == cs["invalid"]
    assert sum(cs["first_bad_point_hist"].values()) == cs["invalid"]
    assert cs["eligible"] == 460
    cross = []
    with open(RES / "cross_eligible.txt", encoding="utf-8") as f:
        for line in f:
            a = line.split()
            cross.append((int(a[0]), int(a[1]), [int(x) for x in a[2].split(",")]))
    assert len(cross) == 460
    checked = 0
    for i, o, r in cross:
        A, B = int(meta["asym_hex"][i], 16), int(meta["other_hex"][o], 16)
        assert r_vector(A, B, pt_lines) == r
        assert set(r) <= {1, 2, 3}
        checked += 1
    # independent random sample of invalid cross pairs: check each indeed has r=0 or r=4
    rng = random.Random(20261226)
    hist_cross = {int(k): v for k, v in cs["first_bad_point_hist"].items()}
    for _ in range(500):
        i = rng.randrange(1962)
        o = rng.randrange(39030)
        A, B = int(meta["asym_hex"][i], 16), int(meta["other_hex"][o], 16)
        r = r_vector(A, B, pt_lines)
        assert any(x == 0 or x == 4 for x in r), (i, o)
    cr = [json.loads(l) for l in open(RES / "cross_cpsat.jsonl", encoding="utf-8") if l.strip()]
    assert len(cr) == 460 and all(q["status"] == "INFEASIBLE" for q in cr)
    assert all(q["highs_lp_status"] == 2 for q in cr)
    # pairing with source eligible r-vectors and cp records
    for q, (i, o, r) in zip(cr, cross):
        assert q["i"] == i and q["o"] == o and q["r_p"] == r
        assert q["A_hex"] == meta["asym_hex"][i] and q["B_hex"] == meta["other_hex"][o]
    ana = json.load(open(RES / "cross_analysis.json", encoding="utf-8"))
    xun = json.load(open(RES / "cross_unsat_crosscheck.json", encoding="utf-8"))
    assert xun["count"] == 460 and xun["all_unsat_cadical153"] and xun["all_unsat_glucose42"]
    for q, srec in zip(cr, xun["pairs"]):
        assert q["i"] == srec["i"] and q["o"] == srec["o"]
    summary["cross"] = {
        "scope": "asymmetric/trivial-stabilizer covers (1962) x every other explicit m4 cover (39030), full union of known27480 + round9new1670 + gen2new11524 + r11new236 + r10only82 = 40992 distinct",
        "n_asym": 1962, "n_other": 39030, "pairs_total": cs["pairs_total"],
        "eligible_r_in_123": cs["eligible"], "invalid": cs["invalid"],
        "invalid_first_bad_r0": cs["invalid_first_bad_r0"], "invalid_first_bad_r4": cs["invalid_first_bad_r4"],
        "distinct_asym_A_involved": ana["distinct_asymmetric_A_involved"],
        "distinct_other_B_involved": ana["distinct_other_B_involved"],
        "A_sources_breakdown_pairs": ana["A_sources_breakdown_pairs"],
        "B_group_breakdown_pairs": ana["B_group_breakdown_pairs"],
        "cpsat": {"status_counts": {"INFEASIBLE": 460}, "max_elapsed_s": ana["cpsat_max_elapsed_s"]},
        "lp_infeasible_highs": 460,
        "cnf_unsat_cadical153": 460,
        "cnf_unsat_glucose42": 460,
        "positives": 0,
        "r_vectors_recomputed_independently": checked,
        "random_invalid_pairs_recomputed": 500,
    }
    summary["grand_total_pairs_with_at_least_one_asymmetric_member"] = 1923741 + 76576860
    summary["grand_total_eligible"] = 28 + 460
    summary["grand_total_positives"] = 0
    json.dump(summary, open(RES / "final_summary.json", "w", encoding="utf-8"), indent=1)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()

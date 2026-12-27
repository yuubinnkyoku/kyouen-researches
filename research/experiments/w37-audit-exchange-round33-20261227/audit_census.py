#!/usr/bin/env python3
"""Independent adversarial audit of K3553's spread census and exchange construction.

Read-only inputs: tracked round6 spread pack + two tracked geometry modules.
Writes only files under scratch/audit-exchange-round33.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import collections
import hashlib
import json
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PACK = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"
TRACKED32 = ROOT / "research/experiments/w37-spread-exchange-round32-20261227"
TRACKED_WORKER = ROOT / "research/experiments/w37-a42-spread-exchange-round32-20261227"
TRACKED_R31 = ROOT / "research/experiments/w37-a42-restricted-trade-round31-20261227"


def main():
    t0 = time.time()
    raw = json.loads(PACK.read_text(encoding="utf-8"))
    pack_sha = hashlib.sha256(PACK.read_bytes()).hexdigest()
    assert raw["enumeration_complete"] is True
    assert raw["n_spreads_found"] == len(raw["spreads"]) == 1176
    assert raw["all_verified_spreads"] is True and raw["all_sizes_50"] is True
    out = {"pack_sha256": pack_sha, "pack_meta_ok": True}

    # Geometry A: clean-room wplane.build(7).
    sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
    import wplane
    geo_w = wplane.build(7)
    lines_w = [tuple(sorted(int(p) for p in L)) for L in geo_w["iso_lines"]]
    assert len(lines_w) == 400 and all(len(L) == 8 and len(set(L)) == 8 for L in lines_w)
    # Geometry B: the verifier's tracked quotient.geometry(7).
    sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261206"))
    import quotient as Q
    pts_q, raw_q = Q.geometry(7)
    lines_q = [tuple(sorted(int(p) for p in L)) for L in raw_q]
    assert len(pts_q) == 400 and len(lines_q) == 400
    out["geometry"] = {
        "wplane_lines": len(lines_w),
        "quotient_lines": len(lines_q),
        "identical_ordered_line_lists": lines_w == lines_q,
        "identical_unordered_line_sets": set(lines_w) == set(lines_q),
        "all_size8": all(len(L) == 8 for L in lines_w),
    }
    assert lines_w == lines_q
    assert len(set(lines_w)) == 400
    # Isotropic line incidence: each point on 8 lines; each pair of distinct
    # lines meets in at most one point.
    through_w = [[] for _ in range(400)]
    for li, L in enumerate(lines_w):
        for p in L:
            through_w[p].append(li)
    out["geometry"]["point_line_degree_hist"] = dict(sorted(collections.Counter(len(x) for x in through_w).items()))
    assert all(len(x) == 8 for x in through_w)
    lpm = [sum(1 << p for p in L) for L in lines_w]  # line -> 400-bit point mask

    # Load packed spreads as 400-bit line masks.
    spreads = []
    for s in raw["spreads"]:
        assert len(s) == 50 and len(set(s)) == 50 and all(0 <= int(x) < 400 for x in s)
        spreads.append(sum(1 << int(x) for x in s))
    assert len(set(spreads)) == 1176
    full = (1 << 400) - 1
    # Independent validation of all 1176 packed spreads against clean-room geometry.
    for si, S in enumerate(spreads):
        cov = 0
        lines_idx = [l for l in range(400) if (S >> l) & 1]
        assert len(lines_idx) == 50
        incidences = 0
        for l in lines_idx:
            cov |= lpm[l]
            incidences += lpm[l].bit_count()
        assert incidences == 400 and cov == full and cov.bit_count() == 400
    out["all_1176_spreads_valid_in_cleanroom_geometry"] = True
    out["all_1176_distinct_masks"] = True

    # Pair intersection histogram + exchange census, all ordered pairs.
    pair_hist = collections.Counter()
    by_k = {}
    for k in (8, 1):
        by_k[k] = {
            "ordered_spread_pairs": 0,
            "oriented": set(),
            "unordered": set(),
            "sides": set(),
            "per_u": collections.Counter(),
            "groups_U0": collections.defaultdict(list),
            "groups_U8": collections.defaultdict(list),
            "constructed_all_valid": True,
            "pointmask_hist": collections.Counter(),
        }
    for i, U in enumerate(spreads):
        for j, V in enumerate(spreads):
            if i == j:
                continue
            inter = U & V
            bc = inter.bit_count()
            if i < j:
                pair_hist[bc] += 1
            if bc not in (8, 1):
                continue
            B = by_k[bc]
            B["ordered_spread_pairs"] += 1
            B["per_u"][i] += 1
            R = U ^ inter
            A = V ^ inter
            a = 50 - bc
            assert R.bit_count() == A.bit_count() == a
            # Direct verification from geometry: disjoint sides, point-support
            # equality, no within-side point repeats; hence partial spreads with
            # equal 400-point incidence vector.
            assert (R & A) == 0
            dpts = 0
            x = inter
            while x:
                lb = x & -x
                l = lb.bit_length() - 1
                dpts |= lpm[l]
                x ^= lb
            assert dpts.bit_count() == 8 * bc
            rpts = 0
            x = R
            while x:
                lb = x & -x
                l = lb.bit_length() - 1
                rpts |= lpm[l]
                x ^= lb
            apts = 0
            x = A
            while x:
                lb = x & -x
                l = lb.bit_length() - 1
                apts |= lpm[l]
                x ^= lb
            if not (rpts == apts == (full ^ dpts) and rpts.bit_count() == 8 * a):
                B["constructed_all_valid"] = False
                raise AssertionError(("invalid exchange", i, j, bc))
            B["pointmask_hist"][(rpts.bit_count(), apts.bit_count())] += 1
            B["oriented"].add((R, A))
            B["unordered"].add((min(R, A), max(R, A)))
            B["sides"].add(R)
            B["sides"].add(A)
            if i == 0:
                B["groups_U0"][inter].append(j)
            if i == 8:
                B["groups_U8"][inter].append(j)

    out["pair_intersection_hist_unordered"] = {str(k): n for k, n in sorted(pair_hist.items())}
    assert out["pair_intersection_hist_unordered"] == {"1": 176400, "8": 514500}
    out["total_unordered_pairs"] = sum(pair_hist.values())
    assert out["total_unordered_pairs"] == 1176 * 1175 // 2 == 690900
    out["by_intersection_size"] = {}
    for k in (8, 1):
        B = by_k[k]
        a = 50 - k
        mult0 = collections.Counter(len(v) for v in B["groups_U0"].values())
        mult8 = collections.Counter(len(v) for v in B["groups_U8"].values())
        rec = {
            "trade_volume_a": a,
            "ordered_spread_pairs": B["ordered_spread_pairs"],
            "per_U_partner_count_histogram": {str(q): n for q, n in sorted(collections.Counter(B["per_u"].values()).items())},
            "distinct_oriented_trades_RA": len(B["oriented"]),
            "distinct_unordered_trades": len(B["unordered"]),
            "distinct_trade_side_line_masks": len(B["sides"]),
            "constructed_all_valid_equal_incidence_partial_spread": B["constructed_all_valid"],
            "support_point_count_histogram": {str(q): n for q, n in sorted(B["pointmask_hist"].items())},
            "fixed_U0_distinct_D_classes": len(B["groups_U0"]),
            "fixed_U0_class_size_histogram": {str(q): n for q, n in sorted(mult0.items())},
            "fixed_U8_distinct_D_classes": len(B["groups_U8"]),
            "fixed_U8_class_size_histogram": {str(q): n for q, n in sorted(mult8.items())},
        }
        # Partners of U0 / U8 are all members of their D-classes.
        rec["fixed_U0_partners"] = sum(len(v) for v in B["groups_U0"].values())
        rec["fixed_U8_partners"] = sum(len(v) for v in B["groups_U8"].values())
        out["by_intersection_size"][str(k)] = rec

    # Expected exact counts from K3553.
    c8 = out["by_intersection_size"]["8"]
    c1 = out["by_intersection_size"]["1"]
    assert c8["ordered_spread_pairs"] == 1029000
    assert c8["distinct_oriented_trades_RA"] == 1029000
    assert c8["distinct_unordered_trades"] == 514500
    assert c8["distinct_trade_side_line_masks"] == 411600
    assert c8["fixed_U0_distinct_D_classes"] == 350
    assert c8["fixed_U0_class_size_histogram"] == {"2": 175, "3": 175}
    assert c8["fixed_U0_partners"] == 875
    assert c8["per_U_partner_count_histogram"] == {"875": 1176}
    assert c1["ordered_spread_pairs"] == 352800
    assert c1["distinct_oriented_trades_RA"] == 352800
    assert c1["distinct_unordered_trades"] == 176400
    assert c1["distinct_trade_side_line_masks"] == 58800
    assert c1["fixed_U0_distinct_D_classes"] == 50
    assert c1["fixed_U0_class_size_histogram"] == {"6": 50}
    assert c1["fixed_U0_partners"] == 300
    assert c1["per_U_partner_count_histogram"] == {"300": 1176}

    # Explicit a49 witness: reconstruct from packed spreads and compare with the
    # tracked root JSON, then run tracked common.verify read-only.
    root = json.loads((TRACKED32 / "root_exchange_census.json").read_text())
    U = spreads[0]
    V = spreads[25]
    inter = U & V
    Rmask = U ^ inter
    Amask = V ^ inter
    assert inter.bit_count() == 1 and ((inter >> 0) & 1) == 1
    Rlist = [l for l in range(400) if (Rmask >> l) & 1]
    Alist = [l for l in range(400) if (Amask >> l) & 1]
    assert Rlist == root["explicit_a49_example"]["R"]
    assert Alist == root["explicit_a49_example"]["A"]
    assert Rlist == [l for l in range(400) if (spreads[0] >> l) & 1 and l != 0]
    assert Alist == [l for l in range(400) if (spreads[25] >> l) & 1 and l != 0]
    sys.path.insert(0, str(TRACKED_WORKER))
    import common as CVER
    v = CVER.verify(Alist, Rlist, lines_q, None)
    keys = ["a", "sizes", "distinct_each", "disjoint", "equal_incidence", "incidence_hist",
            "partial_spread", "ok", "n2", "bipartite_edges", "component_sizes", "indecomposable"]
    out["tracked_common_verify_explicit_a49"] = {k: v[k] for k in keys}
    assert v["ok"] is True and v["partial_spread"] is True and v["equal_incidence"] is True
    assert v["incidence_hist"] == {"0": 8, "1": 392}
    assert v["component_sizes"] == [[49, 49]] and v["indecomposable"] is True
    # Check explicit witness V=A union D is packed spread index25.
    assert (Amask | inter) == spreads[25] and (Rmask | inter) == spreads[0]
    out["explicit_a49_union_is_tracked_spread25"] = True
    out["explicit_a49_witness_matches_root_json"] = True

    out["wall_seconds"] = round(time.time() - t0, 3)
    out["verdict"] = "VALID: independent census reproduces every K3553 count and validates every constructed exchange from clean-room geometry; explicit a49 common.verify ok."
    (HERE / "census_results.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "by_intersection_size"}, indent=1))
    for k, v in out["by_intersection_size"].items():
        print("k", k, json.dumps(v))
    print("WALL", out["wall_seconds"])
    print("VERDICT", out["verdict"])


if __name__ == "__main__":
    main()

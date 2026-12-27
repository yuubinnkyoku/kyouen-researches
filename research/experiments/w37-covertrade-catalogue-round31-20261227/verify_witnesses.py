#!/usr/bin/env python3
"""Independent re-verification of the round31 explicit trade catalogue.

Reads only tracked inputs and the generated catalogue files in this directory.
Geometry is rebuilt independently through tracked wplane.build(7) (and
cross-checked against common.get_geom / tracked N.npy); connectivity is checked
with networkx graphs built from manual line-intersection tests, not with the
bit-set BFS used by build_catalogue.py.  Writes verification.json only.
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
import time
from collections import Counter
from pathlib import Path

import networkx as nx
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EXP = ROOT / "research" / "experiments"
ORBIT = EXP / "w37-bfixed-normalizer-closure-round17-20261226" / "out" / "orbit_closure.json"
R24 = EXP / "w37-bminus-round24-20261227" / "out"
R26 = EXP / "w37-closest-flips-round26-20261227"
TRADES = EXP / "w37-trades25-20261226" / "output"

sys.path.insert(0, str(EXP / "w37-3ovoid-plane-20261205"))
sys.path.insert(0, str(EXP / "w37-quotient-exact-20261206"))
sys.path.insert(0, str(EXP / "w37-drat-a20-round29-20261227"))
import common  # noqa: E402
import wplane  # noqa: E402


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def mask_sha(mask: int) -> str:
    return sha256_bytes(mask.to_bytes(50, "little"))


def lines_sha(lines: list[int]) -> str:
    return sha256_bytes(" ".join(str(x) for x in lines).encode("ascii"))


def permute_mask(mask: int, perm: np.ndarray) -> int:
    out = 0
    x = mask
    while x:
        b = x & -x
        x -= b
        out |= 1 << int(perm[b.bit_length() - 1])
    return out


def main() -> None:
    t0 = time.time()
    out_files = ["results.json", "witnesses.json", "witnesses.tsv"]
    out_hashes = {name: {"sha256": sha256_bytes((HERE / name).read_bytes()), "bytes": (HERE / name).stat().st_size} for name in out_files}
    results = json.loads((HERE / "results.json").read_text())
    wj = json.loads((HERE / "witnesses.json").read_text())
    assert results["witnesses"] == wj["witnesses"] and len(wj["witnesses"]) == 69

    # ---------------------------------------------------- independent geometry
    geom = wplane.build(7)
    assert geom["q"] == 7 and geom["n"] == 400
    wlines = [tuple(sorted(int(p) for p in L)) for L in geom["iso_lines"]]
    wthrough = geom["lines_through"]
    assert len(wlines) == 400 and all(len(L) == 8 for L in wlines)
    assert all(len(wthrough[p]) == 8 for p in range(400))
    # both directions agree
    for p in range(400):
        assert sorted(l for l in range(400) if p in wlines[l]) == sorted(wthrough[p])
    Nw = np.zeros((400, 400), dtype=np.uint8)
    for p in range(400):
        for l in wthrough[p]:
            Nw[p, l] = 1
    Ntracked = np.load(R24 / "N.npy")
    assert np.array_equal(Nw, Ntracked.astype(np.uint8)), "wplane geometry differs from tracked N.npy"
    pts, clines, cthrough, _ = common.get_geom()
    assert wlines == [tuple(sorted(L)) for L in clines], "wplane geometry differs from quotient/common geometry"
    Ht = np.load(R24 / "H.npy")
    # line intersection as explicit point-set intersections in the clean-room geometry
    wsets = [frozenset(L) for L in wlines]
    adj = [set() for _ in range(400)]
    for p in range(400):
        ls = wthrough[p]
        for l in ls:
            adj[l].update(m for m in ls if m != l)
    assert all(len(adj[l]) == 56 for l in range(400))
    assert all(int(Ht[l, m]) == int(m in adj[l]) for l in range(400) for m in range(400))

    # ------------------------------------------------------------ tracked masks
    oc = json.loads(ORBIT.read_text())
    mh = oc["mask_hex"]
    masks = [int(h, 16) for h in mh]
    assert len(masks) == 10080 and len(set(masks)) == 10080
    S = np.load(R24 / "S_known.npy").astype(np.uint8)
    for i, m in enumerate(masks):
        row = S[i]
        assert int(row.sum()) == 100
        assert all(int(row[l]) == ((m >> l) & 1) for l in range(400))
    assert np.all(S.astype(np.int16) @ Nw.T.astype(np.int16) == 2)
    lp = np.load(R24 / "line_perm_B.npy").astype(np.int64)

    hist_tracked = {}
    for line in (R26 / "histogram.txt").read_text().splitlines():
        if line.strip():
            a, b = line.split()
            hist_tracked[int(a)] = int(b)
    r26 = json.loads((R26 / "results.json").read_text())
    assert r26["pair_enumeration"]["overlap_histogram"] == {str(k): v for k, v in hist_tracked.items()}
    hist_res = results["pair_census"]["overlap_histogram"]
    assert hist_res == {str(k): v for k, v in sorted(hist_tracked.items())}
    assert sum(hist_tracked.values()) == 50_798_160
    assert sorted(hist_tracked) == results["pair_census"]["nonzero_overlap_values"]

    # ----------------------------------------------------------------- TSV sync
    with (HERE / "witnesses.tsv").open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    assert len(rows) == 69 and list(rows[0].keys()) == [
        "overlap", "volume_a", "pair_count", "s_index", "t_index", "s_mask_sha256", "t_mask_sha256",
        "P_mask_hex", "N_mask_hex", "P_mask_sha256", "N_mask_sha256", "PN_binary_sha256",
        "P_lines_sha256", "N_lines_sha256", "P_lines", "N_lines",
        "m0_points_load0", "m1_points_load1", "m2_points_load2",
        "partial_spread_both", "classification", "internal_intersecting_pairs_P", "internal_intersecting_pairs_N",
        "cross_PN_edges", "total_support_edges", "all_support_component_count", "all_support_component_sizes",
        "cross_sign_component_count", "cross_sign_component_sizes", "gamma_degree_hist_P", "gamma_degree_hist_N", "b_stable_all", "common_ok",
    ], list(rows[0].keys())

    seen_ov, seen_pairs = set(), set()
    partial_vols, general_vols = [], []
    max_edges = 0
    for idx, (w, row) in enumerate(zip(results["witnesses"], rows)):
        c, a, i, j = w["overlap"], w["volume_a"], w["s_index"], w["t_index"]
        assert int(row["overlap"]) == c and int(row["volume_a"]) == a and int(row["pair_count"]) == w["pair_count"]
        assert int(row["s_index"]) == i and int(row["t_index"]) == j
        assert c not in seen_ov and (i, j) not in seen_pairs and 0 <= i < j < 10080
        seen_ov.add(c); seen_pairs.add((i, j))
        assert hist_tracked[c] == w["pair_count"] and a == 100 - c
        assert 24 <= a <= 99 and 1 <= c <= 76
        # ---- endpoint masks, signed difference, hex/sha256 fields ----
        s_mask, t_mask = masks[i], masks[j]
        assert f"{s_mask:0100x}" == mh[i] == w["s_mask_hex"]
        assert f"{t_mask:0100x}" == mh[j] == w["t_mask_hex"]
        assert mask_sha(s_mask) == w["s_mask_sha256"] == row["s_mask_sha256"]
        assert mask_sha(t_mask) == w["t_mask_sha256"] == row["t_mask_sha256"]
        assert (s_mask & t_mask).bit_count() == c
        P_mask = int(w["P_mask_hex"], 16)
        N_mask = int(w["N_mask_hex"], 16)
        assert P_mask == (t_mask & ~s_mask & ((1 << 400) - 1)), (c, i, j)
        assert N_mask == (s_mask & ~t_mask & ((1 << 400) - 1)), (c, i, j)
        assert P_mask & N_mask == 0 and P_mask.bit_count() == N_mask.bit_count() == a
        assert P_mask | N_mask == s_mask ^ t_mask
        assert P_mask | t_mask == t_mask and N_mask | s_mask == s_mask
        assert f"{P_mask:0100x}" == w["P_mask_hex"] == row["P_mask_hex"]
        assert f"{N_mask:0100x}" == w["N_mask_hex"] == row["N_mask_hex"]
        assert mask_sha(P_mask) == w["P_mask_sha256"] == row["P_mask_sha256"]
        assert mask_sha(N_mask) == w["N_mask_sha256"] == row["N_mask_sha256"]
        assert sha256_bytes(P_mask.to_bytes(50, "little") + N_mask.to_bytes(50, "little")) == w["PN_binary_sha256"] == row["PN_binary_sha256"]
        P_lines, N_lines = w["P_lines"], w["N_lines"]
        assert P_lines == [l for l in range(400) if (P_mask >> l) & 1]
        assert N_lines == [l for l in range(400) if (N_mask >> l) & 1]
        assert P_lines == sorted(set(P_lines)) and N_lines == sorted(set(N_lines)) and len(P_lines) == len(N_lines) == a
        assert not (set(P_lines) & set(N_lines))
        assert row["P_lines"] == " ".join(map(str, P_lines)) and row["N_lines"] == " ".join(map(str, N_lines))
        assert lines_sha(P_lines) == w["P_lines_sha256"] == row["P_lines_sha256"]
        assert lines_sha(N_lines) == w["N_lines_sha256"] == row["N_lines_sha256"]
        assert set(P_lines) <= set(t_mask_lines := [l for l in range(400) if (t_mask >> l) & 1])
        assert set(N_lines) <= set(s_mask_lines := [l for l in range(400) if (s_mask >> l) & 1])

        # ---- manual incidence on clean-room wplane lines ----
        incP = [0] * 400
        incN = [0] * 400
        for l in P_lines:
            for p in wlines[l]:
                incP[p] += 1
        for l in N_lines:
            for p in wlines[l]:
                incN[p] += 1
        assert incP == incN, (c, i, j)
        assert max(incP) <= 2
        cP = Counter(incP)
        m0, m1, m2 = cP.get(0, 0), cP.get(1, 0), cP.get(2, 0)
        assert (m0, m1, m2) == (w["load_hist"]["0"], w["load_hist"]["1"], w["load_hist"]["2"])
        assert m0 + m1 + m2 == 400 and m1 + 2 * m2 == 8 * a
        assert int(row["m0_points_load0"]) == m0 and int(row["m1_points_load1"]) == m1 and int(row["m2_points_load2"]) == m2
        common_lines = [l for l in range(400) if (s_mask & t_mask) >> l & 1]
        incO = [0] * 400
        for l in common_lines:
            for p in wlines[l]:
                incO[p] += 1
        h0, h1, h2 = Counter(incO).get(0, 0), Counter(incO).get(1, 0), Counter(incO).get(2, 0)
        assert (m0, m1, m2) == (h2, h1, h0)
        assert (h0, h1, h2) == tuple(w["overlap_load_hist"][str(k)] for k in range(3))
        partial = (m2 == 0)
        assert partial == w["partial_spread_both"] == (row["partial_spread_both"] == "true")
        assert w["classification"] == ("partial-spread" if partial else "nonpartial/general") == row["classification"]
        (partial_vols if partial else general_vols).append(a)

        # ---- internal intersecting pairs, cross edges, degree histograms ----
        internalP = 0
        for x, l in enumerate(P_lines):
            for m in P_lines[x + 1:]:
                inter = wsets[l] & wsets[m]
                assert len(inter) <= 1
                internalP += int(bool(inter))
        internalN = 0
        for x, l in enumerate(N_lines):
            for m in N_lines[x + 1:]:
                inter = wsets[l] & wsets[m]
                assert len(inter) <= 1
                internalN += int(bool(inter))
        cross_edges = 0
        for l in P_lines:
            for m in N_lines:
                inter = wsets[l] & wsets[m]
                assert len(inter) <= 1
                cross_edges += int(bool(inter))
        assert internalP == internalN == m2
        assert cross_edges == sum(incP[p] * incN[p] for p in range(400)) == m1 + 4 * m2
        total_edges = internalP + internalN + cross_edges
        assert total_edges == m1 + 6 * m2
        assert internalP == w["internal_intersecting_pairs"]["P"] == int(row["internal_intersecting_pairs_P"])
        assert internalN == w["internal_intersecting_pairs"]["N"] == int(row["internal_intersecting_pairs_N"])
        assert cross_edges == w["cross_PN_edges"] == int(row["cross_PN_edges"])
        assert total_edges == w["total_support_edges"] == int(row["total_support_edges"])
        # gamma degree of a side line = number of other same-side lines meeting it
        degP = {l: sum(1 for p in wlines[l] if incP[p] == 2) for l in P_lines}
        degN = {l: sum(1 for p in wlines[l] if incN[p] == 2) for l in N_lines}
        assert sum(degP.values()) == sum(degN.values()) == 2 * m2
        gP = {str(k): v for k, v in sorted(Counter(degP.values()).items())}
        gN = {str(k): v for k, v in sorted(Counter(degN.values()).items())}
        assert gP == w["gamma_degree_hist"]["P"]
        assert gN == w["gamma_degree_hist"]["N"]
        assert row["gamma_degree_hist_P"] == ";".join(f"{k}:{v}" for k, v in gP.items())
        assert row["gamma_degree_hist_N"] == ";".join(f"{k}:{v}" for k, v in gN.items())

        # ---- common.verify on canonical quotient geometry ----
        cv = common.verify(P_lines, N_lines, clines, cthrough)
        assert cv["ok"] and cv["a"] == a and cv["sizes"] == [a, a]
        assert cv["distinct_each"] and cv["disjoint"] and cv["equal_incidence"]
        assert cv["partial_spread"] == partial and cv["n2"] == m2 and cv["bipartite_edges"] == cross_edges
        assert cv["indecomposable"] and cv["component_sizes"] == [[a, a]]
        assert sorted(cv["gamma_A_degrees_sorted"]) == sorted(degP.values())
        assert sorted(cv["gamma_R_degrees_sorted"]) == sorted(degN.values())
        wc = w["common_verify"]
        assert wc["ok"] and wc["a"] == a and wc["sizes"] == [a, a] and wc["incidence_hist"] == cv["incidence_hist"]
        assert wc["partial_spread"] == partial and wc["n2"] == m2 and wc["bipartite_edges"] == cross_edges
        assert wc["component_sizes"] == [[a, a]] and wc["indecomposable"]
        assert row["common_ok"] == "true"

        # ---- networkx connectivity, both graphs, manually built from line intersections ----
        support = sorted(set(P_lines) | set(N_lines))
        assert len(support) == 2 * a
        Pset, Nset = set(P_lines), set(N_lines)
        G = nx.Graph()
        G.add_nodes_from(support)
        Gcross = nx.Graph()
        Gcross.add_nodes_from(support)
        for idx_l, l in enumerate(support):
            for m in support[idx_l + 1:]:
                if adj[l] and m in adj[l]:
                    G.add_edge(l, m)
                    if (l in Pset and m in Nset) or (l in Nset and m in Pset):
                        Gcross.add_edge(l, m)
        assert G.number_of_edges() == total_edges
        assert Gcross.number_of_edges() == cross_edges
        assert nx.is_connected(G) and nx.is_connected(Gcross)
        assert sorted(len(c) for c in nx.connected_components(G)) == [2 * a]
        assert sorted(len(c) for c in nx.connected_components(Gcross)) == [2 * a]
        assert w["all_support_components"] == {"count": 1, "sizes": [2 * a]}
        assert w["cross_sign_components"] == {"count": 1, "sizes": [2 * a]}
        assert int(row["all_support_component_count"]) == 1 and row["all_support_component_sizes"] == str(2 * a)
        assert int(row["cross_sign_component_count"]) == 1 and row["cross_sign_component_sizes"] == str(2 * a)
        max_edges = max(max_edges, total_edges)

        # ---- B-stability of s,t and both signed sides ----
        bs, bt = permute_mask(s_mask, lp) == s_mask, permute_mask(t_mask, lp) == t_mask
        bp, bn = permute_mask(P_mask, lp) == P_mask, permute_mask(N_mask, lp) == N_mask
        assert bs and bt and bp and bn
        assert w["b_stable"] == {"s": True, "t": True, "P": True, "N": True} and row["b_stable_all"] == "true"

    # ------------------------------------------------------- global summaries
    assert seen_ov == set(hist_tracked) and len(seen_ov) == 69
    assert sorted(partial_vols) == [24, 32] and len(general_vols) == 67
    assert sorted(general_vols + partial_vols) == results["summary"]["volume_values_present_in_24_to_99"]
    le65 = sum(hist_tracked[c] for c in hist_tracked if c <= 65)
    assert sum(hist_tracked[c] for c in hist_tracked if c > 65) == 22008
    assert le65 == 50776152 and results["summary"]["volume_ge_35"]["pair_count"] == le65
    assert results["summary"]["volume_values_missing_in_24_to_99"] == [25, 26, 27, 29, 30, 31, 34]
    cls = results["summary"]["classification"]
    assert cls["partial_spread_witness_count"] == 2
    assert cls["nonpartial_general_witness_count"] == 67
    assert cls["all_support_connected_witnesses"] == 69
    assert cls["cross_sign_connected_witnesses"] == 69
    assert cls["b_stable_witnesses"] == 69
    assertion = results["known_trade_comparison"]
    assert assertion["exact_matches"] == []
    assert all(rec.get("coincides_up_to_side_swap", rec.get("coincides")) is False for rec in assertion["per_known_trade"])
    assert all(rec["catalogue_witnesses"] == 0 for rec in assertion["per_known_trade"] if rec["volume"] == 25)
    for name, rec in out_hashes.items():
        assert rec["sha256"] == sha256_bytes((HERE / name).read_bytes())

    verification = {
        "task": "task-147 round31 independent verification of witnesses.tsv/json",
        "verified": True,
        "witnesses_verified": 69,
        "checks": {
            "tsv_rows": len(rows), "nonzero_overlap_values_covered": len(seen_ov), "distinct_endpoint_pairs": len(seen_pairs),
            "all_pair_counts_match_tracked_round26_histogram": True,
            "geometry_routes": ["wplane.build(7) clean-room iso_lines/lines_through", "quotient/common.get_geom", "tracked N.npy/H.npy"],
            "manual_point_incidence_P_equals_N": True,
            "manual_pairwise_line_intersection_counts": True,
            "common_verify_ok": 69,
            "networkx_all_support_connected": 69,
            "networkx_cross_sign_connected": 69,
            "b_stable_s_t_P_N": 69,
            "hashes_hex_lists_recomputed": True,
            "known_tracked_trade_exact_matches": 0,
        },
        "classification": {
            "partial_spread_volumes": sorted(partial_vols),
            "partial_spread_count": len(partial_vols),
            "nonpartial_general_count": len(general_vols),
            "nonpartial_general_volumes": sorted(general_vols),
            "max_total_support_edges": max_edges,
        },
        "summary_cross_checks": {
            "volume_ge_35_pair_count": le65,
            "volume_le_34_pair_count": 22008,
            "catalogue_volumes": sorted(general_vols + partial_vols),
            "missing_volumes_24_to_99": [25, 26, 27, 29, 30, 31, 34],
        },
        "library_versions": {"python": sys.version.split()[0], "numpy": np.__version__, "networkx": nx.__version__},
        "output_hashes": out_hashes,
        "timing_seconds": round(time.time() - t0, 3),
    }
    (HERE / "verification.json").write_text(json.dumps(verification, indent=1) + "\n", encoding="utf-8")
    print("VERIFIED", len(rows), "witnesses; overlaps", min(seen_ov), "..", max(seen_ov), "count", len(seen_ov))
    print("partial-spread volumes", sorted(partial_vols), "general count", len(general_vols))
    print("networkx all-support/cross-sign connected 69/69; manual incidence/edges/common.verify OK; hashes recomputed OK")
    print("known tracked-trade exact matches 0; a25 no witnesses (overlap75 count0)")
    print("timing", verification["timing_seconds"], "s")


if __name__ == "__main__":
    main()

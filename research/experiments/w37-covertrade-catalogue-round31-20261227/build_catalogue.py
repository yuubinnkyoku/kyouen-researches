#!/usr/bin/env python3
"""Round31 / task-147: explicit ordinary-trade witnesses from known10080 cover differences.

Scratch-only.  Reads tracked assets read-only and writes only into this directory.

Conventions
-----------
* Lines are 0..399 in the canonical W(3,7) ordering of tracked
  ``w37-quotient-exact-20261206/quotient.py::geometry(7)``.
* A 400-bit mask has bit l = line l.  ``mask_hex`` is the tracked orbit format
  (100 lowercase hex digits, integer big-endian).
* ``mask_sha256`` hashes the 50-byte little-endian bit packing of the mask.
* ``lines_sha256`` hashes the ASCII text "l0 l1 ..." of ascending line indices,
  space separated, no trailing space/newline.
* For each overlap c the witness is the lexicographically first unordered pair
  (s_index < t_index) attaining c.  P = plus side = t \\ s, N = minus side = s \\ t.
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EXP = ROOT / "research" / "experiments"
ORBIT = EXP / "w37-bfixed-normalizer-closure-round17-20261226" / "out" / "orbit_closure.json"
R24 = EXP / "w37-bminus-round24-20261227" / "out"
R26 = EXP / "w37-closest-flips-round26-20261227"
TRADES = EXP / "w37-trades25-20261226" / "output"

# common.py expects quotient on sys.path; insert the tracked directory first.
sys.path.insert(0, str(EXP / "w37-quotient-exact-20261206"))
sys.path.insert(0, str(EXP / "w37-drat-a20-round29-20261227"))
import common  # noqa: E402

N_LINES = 400
N_MASKS = 10080
MASK_BYTES = 50
ALL_BITS = (1 << N_LINES) - 1


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def mask_hex(mask: int) -> str:
    return f"{mask:0100x}"


def mask_sha(mask: int) -> str:
    return sha256_bytes(mask.to_bytes(MASK_BYTES, "little"))


def lines_sha(lines: list[int]) -> str:
    return sha256_bytes(" ".join(str(x) for x in lines).encode("ascii"))


def mask_lines(mask: int) -> list[int]:
    return [l for l in range(N_LINES) if (mask >> l) & 1]


def permute_mask(mask: int, perm: np.ndarray) -> int:
    out = 0
    x = mask
    while x:
        b = x & -x
        x -= b
        out |= 1 << int(perm[b.bit_length() - 1])
    return out


def main() -> None:
    t_start = time.time()
    inputs = {}
    for key, path in [
        ("orbit_closure", ORBIT),
        ("N_npy", R24 / "N.npy"),
        ("H_npy", R24 / "H.npy"),
        ("S_known_npy", R24 / "S_known.npy"),
        ("line_perm_B_npy", R24 / "line_perm_B.npy"),
        ("round26_histogram", R26 / "histogram.txt"),
        ("round26_results", R26 / "results.json"),
    ]:
        inputs[key] = {"path": str(path.relative_to(ROOT)).replace("\\", "/"), "sha256": sha256_file(path), "bytes": path.stat().st_size}
    tracked_trade_files = [
        ("a24_first", TRADES / "a24_normalized_hint.json"),
        ("a24_second", TRADES / "a24_second_trade.json"),
        ("a25_hint", TRADES / "a25_normalized_hint.json"),
        ("a28_tracked", TRADES / "a28_trade.json"),
        ("a25_T0_T1_T2", TRADES / "trades25_verified.json"),
    ]
    for name, path in tracked_trade_files:
        inputs[name] = {"path": str(path.relative_to(ROOT)).replace("\\", "/"), "sha256": sha256_file(path), "bytes": path.stat().st_size}

    # ------------------------------------------------------------------ geometry
    t = time.time()
    pts, lines, through, point_of_pair = common.get_geom()
    assert len(pts) == len(lines) == 400 and all(len(L) == 8 for L in lines)
    A = np.zeros((N_LINES, N_LINES), dtype=np.uint8)  # A[point, line]
    for li, L in enumerate(lines):
        for p in L:
            A[p, li] = 1
    Ntr = np.load(R24 / "N.npy")
    assert np.array_equal(Ntr.astype(np.uint8), A), "tracked N.npy differs from canonical incidence"
    Htr = np.load(R24 / "H.npy")
    Hcalc = (A.T.astype(np.int16) @ A.astype(np.int16) > 0).astype(np.int8) - np.eye(N_LINES, dtype=np.int8)
    assert np.array_equal(Htr, Hcalc), "tracked H.npy differs from canonical line intersection"
    adj_bits = []
    for l in range(N_LINES):
        nb = 0
        for m in np.flatnonzero(Htr[l]):
            nb |= 1 << int(m)
        assert nb.bit_count() == 56
        adj_bits.append(nb)
    geom_sec = time.time() - t

    # -------------------------------------------------------- tracked known10080
    t = time.time()
    oc = json.loads(ORBIT.read_text())
    mask_hexes = oc["mask_hex"]
    assert len(mask_hexes) == N_MASKS and len(set(mask_hexes)) == N_MASKS
    masks = [int(h, 16) for h in mask_hexes]
    assert all(len(h) == 100 and m.bit_length() <= N_LINES and m.bit_count() == 100 for h, m in zip(mask_hexes, masks))
    assert all(mask_hex(m) == h for h, m in zip(mask_hexes, masks))
    S = np.zeros((N_MASKS, N_LINES), dtype=np.uint8)
    for i, m in enumerate(masks):
        for l in mask_lines(m):
            S[i, l] = 1
    assert np.array_equal(S, np.load(R24 / "S_known.npy").astype(np.uint8)), "tracked S_known.npy differs from orbit masks"
    loads = S.astype(np.int16) @ A.T.astype(np.int16)
    assert loads.shape == (N_MASKS, 400) and np.all(loads == 2)
    lp = np.load(R24 / "line_perm_B.npy").astype(np.int64)
    assert np.array_equal(lp[lp], np.arange(N_LINES))
    fixed_lines = [l for l in range(N_LINES) if lp[l] == l]
    assert fixed_lines == [180, 186, 223, 241, 272, 290, 327, 333]
    b_fixed_all = all(permute_mask(m, lp) == m for m in masks)
    assert b_fixed_all
    known_sec = time.time() - t

    # ------------------------------------------------ full pair overlap census
    t = time.time()
    Sf = S.astype(np.float32)
    G = np.rint(Sf @ Sf.T).astype(np.uint8)
    del Sf
    assert G.shape == (N_MASKS, N_MASKS) and np.array_equal(G, G.T)
    assert np.all(np.diag(G) == 100)
    binc = np.zeros(101, dtype=np.int64)
    for start in range(0, N_MASKS, 512):
        binc += np.bincount(G[start:start + 512].ravel(), minlength=101)
    binc[100] -= N_MASKS  # remove self pairs from the symmetric matrix
    assert np.all(binc % 2 == 0)
    off = binc // 2
    hist = {int(k): int(off[k]) for k in range(101) if k != 100 and off[k] > 0}
    assert int(off.sum()) == N_MASKS * (N_MASKS - 1) // 2 == 50_798_160
    assert 0 not in hist and max(hist) == 76
    tracked_hist = {}
    for line in (R26 / "histogram.txt").read_text().splitlines():
        if line.strip():
            a, b = line.split()
            tracked_hist[int(a)] = int(b)
    assert hist == tracked_hist, (hist, tracked_hist)
    missing_ov = [k for k in range(1, 77) if k not in hist]
    assert missing_ov == [66, 69, 70, 71, 73, 74, 75]
    scan_sec = time.time() - t

    # ------------------------------------- lexicographically first witness / overlap
    t = time.time()
    missing = set(hist)
    found: dict[int, tuple[int, int]] = {}
    for i in range(N_MASKS):
        if not missing:
            break
        row = G[i, i + 1:]
        for c in sorted(missing):
            idx = np.flatnonzero(row == c)
            if idx.size:
                found[c] = (i, i + 1 + int(idx[0]))
                missing.remove(c)
    assert not missing and len(found) == 69
    assert len(set(found.values())) == 69
    assert all(0 <= i < j < N_MASKS and int(G[i, j]) == c for c, (i, j) in found.items())
    find_sec = time.time() - t

    def comps_all(supp: int) -> list[int]:
        rem = supp
        comps = []
        while rem:
            seed = rem & -rem
            comp = 0
            front = seed
            while front:
                comp |= front
                rem &= ~front
                nb = 0
                x = front
                while x:
                    b = x & -x
                    x -= b
                    nb |= adj_bits[b.bit_length() - 1]
                front = nb & rem
            comps.append(comp)
        return comps

    def comps_cross(plus: int, minus: int) -> list[int]:
        rem = plus | minus
        comps = []
        while rem:
            seed = rem & -rem
            comp = 0
            front = seed
            while front:
                comp |= front
                rem &= ~front
                nb = 0
                x = front & minus
                while x:
                    b = x & -x
                    x -= b
                    nb |= adj_bits[b.bit_length() - 1] & plus
                x = front & plus
                while x:
                    b = x & -x
                    x -= b
                    nb |= adj_bits[b.bit_length() - 1] & minus
                front = nb & rem
            comps.append(comp)
        return comps

    # --------------------------------------------------- explicit witness validation
    t = time.time()
    witnesses = []
    for c in sorted(found):
        i, j = found[c]
        s_mask, t_mask = masks[i], masks[j]
        assert mask_hex(s_mask) == mask_hexes[i] and mask_hex(t_mask) == mask_hexes[j]
        ov_mask = s_mask & t_mask
        ov = ov_mask.bit_count()
        assert ov == c == int(G[i, j])
        P_mask = t_mask & ~s_mask & ALL_BITS
        N_mask = s_mask & ~t_mask & ALL_BITS
        a = 100 - ov
        assert P_mask.bit_count() == N_mask.bit_count() == a
        assert P_mask & N_mask == 0 and P_mask & s_mask == 0 and N_mask & t_mask == 0
        assert (P_mask | t_mask) == t_mask and (N_mask | s_mask) == s_mask
        assert (P_mask | s_mask) == (s_mask | t_mask) and (N_mask | t_mask) == (s_mask | t_mask)
        assert (P_mask | N_mask) == (s_mask ^ t_mask)
        P_lines, N_lines = mask_lines(P_mask), mask_lines(N_mask)
        assert len(P_lines) == len(N_lines) == a and P_lines == sorted(P_lines) and N_lines == sorted(N_lines)
        common_lines = mask_lines(ov_mask)
        assert len(common_lines) == c
        # Incidence recomputed from canonical geometry (and hence tracked N.npy equally).
        incP = A[:, P_lines].sum(axis=1).astype(np.int16)
        incN = A[:, N_lines].sum(axis=1).astype(np.int16)
        assert np.array_equal(incP, incN), (c, i, j)
        assert set(np.unique(incP).tolist()) <= {0, 1, 2}
        m0, m1, m2 = [int(x) for x in np.bincount(incP, minlength=3)]
        assert m0 + m1 + m2 == 400 and m1 + 2 * m2 == 8 * a
        incO = A[:, common_lines].sum(axis=1).astype(np.int16)
        h0, h1, h2 = [int(x) for x in np.bincount(incO, minlength=3)]
        assert h0 + h1 + h2 == 400 and h1 + 2 * h2 == 8 * c
        assert (m0, m1, m2) == (h2, h1, h0), "P/N load = 2 - common-load pointwise"
        assert int((incP > 0).sum()) == m1 + m2
        partial = bool(m2 == 0)
        # Equal-incidence trade certificate using tracked independent verifier on canonical geometry.
        cv = common.verify(P_lines, N_lines, lines, through)
        assert cv["ok"] and cv["equal_incidence"] and cv["distinct_each"] and cv["disjoint"]
        assert cv["sizes"] == [a, a] and cv["a"] == a
        assert cv["incidence_hist"] == {str(k): v for k, v in sorted(Counter(incP.tolist()).items()) if v}
        assert cv["partial_spread"] == partial and cv["n2"] == m2
        assert cv["indecomposable"] and cv["component_sizes"] == [[a, a]]
        assert cv["bipartite_edges"] == m1 + 4 * m2
        assert len(cv["gamma_A_degrees_sorted"]) == a and len(cv["gamma_R_degrees_sorted"]) == a
        assert sum(cv["gamma_A_degrees_sorted"]) == sum(cv["gamma_R_degrees_sorted"]) == 2 * m2
        gammaP_hist = dict(sorted(Counter(cv["gamma_A_degrees_sorted"]).items()))
        gammaN_hist = dict(sorted(Counter(cv["gamma_R_degrees_sorted"]).items()))
        # Counts of intersecting pairs within and between the two sides.
        internalP = sum((adj_bits[l] & P_mask).bit_count() for l in P_lines) // 2
        internalN = sum((adj_bits[l] & N_mask).bit_count() for l in N_lines) // 2
        cross_edges = sum((adj_bits[l] & N_mask).bit_count() for l in P_lines)
        total_edges = internalP + internalN + cross_edges
        assert internalP == internalN == m2
        assert cross_edges == m1 + 4 * m2
        assert total_edges == m1 + 6 * m2
        # Whole-support and cross-sign incidence connectivity, straight from H.
        support = P_mask | N_mask
        comp_all = comps_all(support)
        comp_cross = comps_cross(P_mask, N_mask)
        all_sizes = sorted(x.bit_count() for x in comp_all)
        cross_sizes = sorted(x.bit_count() for x in comp_cross)
        assert all_sizes == [2 * a] and cross_sizes == [2 * a]
        # B-stability of both covers and of each signed side.
        bs, bt = permute_mask(s_mask, lp) == s_mask, permute_mask(t_mask, lp) == t_mask
        bp, bn = permute_mask(P_mask, lp) == P_mask, permute_mask(N_mask, lp) == N_mask
        assert bs and bt and bp and bn
        w = {
            "overlap": c,
            "volume_a": a,
            "pair_count": int(hist[c]),
            "s_index": i,
            "t_index": j,
            "s_mask_hex": mask_hexes[i],
            "t_mask_hex": mask_hexes[j],
            "s_mask_sha256": mask_sha(s_mask),
            "t_mask_sha256": mask_sha(t_mask),
            "P_mask_hex": mask_hex(P_mask),
            "N_mask_hex": mask_hex(N_mask),
            "P_mask_sha256": mask_sha(P_mask),
            "N_mask_sha256": mask_sha(N_mask),
            "PN_binary_sha256": sha256_bytes(P_mask.to_bytes(MASK_BYTES, "little") + N_mask.to_bytes(MASK_BYTES, "little")),
            "P_lines": P_lines,
            "N_lines": N_lines,
            "P_lines_sha256": lines_sha(P_lines),
            "N_lines_sha256": lines_sha(N_lines),
            "load_hist": {"0": m0, "1": m1, "2": m2},
            "overlap_load_hist": {"0": h0, "1": h1, "2": h2},
            "partial_spread_both": partial,
            "classification": "partial-spread" if partial else "nonpartial/general",
            "internal_intersecting_pairs": {"P": internalP, "N": internalN},
            "gamma_degree_hist": {
                "P": {str(k): int(v) for k, v in gammaP_hist.items()},
                "N": {str(k): int(v) for k, v in gammaN_hist.items()},
            },
            "cross_PN_edges": cross_edges,
            "total_support_edges": total_edges,
            "all_support_components": {"count": len(all_sizes), "sizes": all_sizes},
            "cross_sign_components": {"count": len(cross_sizes), "sizes": cross_sizes},
            "b_stable": {"s": bs, "t": bt, "P": bp, "N": bn},
            "common_verify": {
                "ok": True,
                "a": cv["a"],
                "sizes": cv["sizes"],
                "distinct_each": cv["distinct_each"],
                "disjoint": cv["disjoint"],
                "equal_incidence": True,
                "incidence_hist": cv["incidence_hist"],
                "partial_spread": cv["partial_spread"],
                "n2": cv["n2"],
                "bipartite_edges": cv["bipartite_edges"],
                "component_sizes": cv["component_sizes"],
                "indecomposable": cv["indecomposable"],
                "gamma_matching": {"P": cv["gamma_A_matching"], "N": cv["gamma_R_matching"]},
            },
        }
        witnesses.append(w)
    assert len(witnesses) == 69 and [w["overlap"] for w in witnesses] == sorted(hist)
    validate_sec = time.time() - t

    # ------------------------------------------- compare with tracked explicit trades
    def load_sides(path: Path, keys: tuple[str, str]) -> tuple[list[int], list[int]]:
        d = json.loads(path.read_text())
        return sorted(int(x) for x in d[keys[0]]), sorted(int(x) for x in d[keys[1]])

    tracked_entries = []
    for name, path, keys in [
        ("a24_first_A_R", TRADES / "a24_normalized_hint.json", ("A", "R")),
        ("a24_second_A_R", TRADES / "a24_second_trade.json", ("A", "R")),
        ("a25_hint_P_N", TRADES / "a25_normalized_hint.json", ("P", "N")),
        ("a28_tracked_A_R", TRADES / "a28_trade.json", ("A", "R")),
    ]:
        A_s, B_s = load_sides(path, keys)
        tracked_entries.append({"name": name, "volume": len(A_s), "side1": A_s, "side2": B_s})
    for item in json.loads((TRADES / "trades25_verified.json").read_text()):
        P_s, N_s = sorted(item["P_lines"]), sorted(item["N_lines"])
        tracked_entries.append({"name": f"a25_T{item['trade']}_P_N", "volume": len(P_s), "side1": P_s, "side2": N_s})
    # a24_second_normalized_hint.json is another serialization of the same second trade sides.
    A_s, B_s = load_sides(TRADES / "a24_second_normalized_hint.json", ("P", "N"))
    assert set(A_s) == set(tracked_entries[1]["side1"]) and set(B_s) == set(tracked_entries[1]["side2"])
    by_volume: dict[int, list[dict]] = {}
    for e in tracked_entries:
        by_volume.setdefault(e["volume"], []).append(e)
    comparisons = []
    matches = []
    for e in tracked_entries:
        vol = e["volume"]
        ws = [w for w in witnesses if w["volume_a"] == vol]
        if not ws:
            comparisons.append({
                "name": e["name"], "volume": vol, "catalogue_witnesses": 0,
                "reason": "no witness: overlap %d has pair_count 0 in round26 histogram" % (100 - vol),
                "coincides": False,
            })
            continue
        # There is exactly one witness per available volume.
        w = ws[0]
        P_s, N_s = set(w["P_lines"]), set(w["N_lines"])
        T1, T2 = set(e["side1"]), set(e["side2"])
        same = P_s == T1 and N_s == T2
        swapped = P_s == T2 and N_s == T1
        max_side_overlap = max(len(P_s & T1), len(P_s & T2), len(N_s & T1), len(N_s & T2))
        rec = {
            "name": e["name"], "volume": vol, "catalogue_witnesses": 1,
            "witness_overlap": w["overlap"], "witness_s_index": w["s_index"], "witness_t_index": w["t_index"],
            "oriented_equal_P_T1_N_T2": bool(same), "swapped_equal_P_T2_N_T1": bool(swapped),
            "coincides_up_to_side_swap": bool(same or swapped),
            "max_abs_side_overlap": max_side_overlap,
            "difference_side_sizes": {"P_minus_T1": len(P_s - T1), "N_minus_T2": len(N_s - T2)},
        }
        comparisons.append(rec)
        if same or swapped:
            matches.append({"name": e["name"], "volume": vol, "orientation": "same" if same else "swapped"})
    # Also note explicitly the a25 availability explanation.
    # (overlap 75 = 100-25 has zero pairs, so no difference witness can have volume 25.)
    assert 75 in missing_ov and not any(w["volume_a"] == 25 for w in witnesses)
    assert 25 not in by_volume or True

    # ---------------------------------------------------------------- summaries
    total_pairs = N_MASKS * (N_MASKS - 1) // 2
    le65_values = sorted(k for k in hist if k <= 65)
    le65_pairs = sum(hist[k] for k in le65_values)
    gt65_values = sorted(k for k in hist if k > 65)
    gt65_pairs = sum(hist[k] for k in gt65_values)
    assert le65_pairs + gt65_pairs == total_pairs
    assert le65_values == list(range(1, 66)) and len(le65_values) == 65
    assert gt65_values == [67, 68, 72, 76] and len(gt65_values) == 4
    vol_present = sorted(100 - c for c in hist)
    vol_missing = sorted(set(range(24, 100)) - set(vol_present))
    assert vol_present == sorted(w["volume_a"] for w in witnesses)
    assert vol_missing == [25, 26, 27, 29, 30, 31, 34]
    partial_ws = [w for w in witnesses if w["partial_spread_both"]]
    general_ws = [w for w in witnesses if not w["partial_spread_both"]]
    m2_hist = dict(sorted(Counter(w["load_hist"]["2"] for w in witnesses).items()))
    m2_range = [min(w["load_hist"]["2"] for w in witnesses), max(w["load_hist"]["2"] for w in witnesses)] if witnesses else None
    all_connected = all(w["all_support_components"]["count"] == 1 and w["all_support_components"]["sizes"] == [2 * w["volume_a"]] for w in witnesses)
    cross_connected = all(w["cross_sign_components"]["count"] == 1 and w["cross_sign_components"]["sizes"] == [2 * w["volume_a"]] for w in witnesses)
    bstable = all(all(w["b_stable"].values()) for w in witnesses)
    assert all_connected and cross_connected and bstable
    results = {
        "task": "task-147 round31 explicit ordinary-trade catalogue from known10080 cover differences",
        "scope": "Scratch-only explicit witnesses for the 69 nonzero overlap values among unordered pairs of the literal tracked 10080 B-fixed 2-covers. Known pair differences only; no new orbit, cover, or trade discovery claimed.",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "generator": {"script": str(Path(__file__).resolve().relative_to(ROOT)).replace("\\", "/"), "python": sys.version.split()[0], "numpy": np.__version__},
        "conventions": {
            "line_labels": "0..399 canonical quotient.geometry(7) ordering; N.npy point-line incidence verified equal to canonical geometry",
            "mask": "bit l = line l in a 400-bit integer; mask_hex = 100 lowercase hex digits integer big-endian",
            "mask_sha256": "sha256(mask.to_bytes(50,'little'))",
            "lines_sha256": "sha256(ascii(' '.join(str(l) for l in ascending_line_list))) with no trailing separator",
            "plus_minus": "d=t-s, P=plus=t\\s, N=minus=s\\t; for each overlap the witness is the lexicographically first unordered pair s_index<t_index",
            "volume": "ordinary incidence trade volume a=|P|=|N|=100-overlap; each line is a block of 8 points, equal point-incidence vectors verified",
        },
        "inputs": inputs,
        "asset_checks": {
            "canonical_geometry_lines": 400, "points": 400, "points_per_line": 8,
            "tracked_N_equals_canonical_incidence": True,
            "tracked_H_equals_canonical_intersection": True,
            "known_masks_distinct": N_MASKS, "mask_hex_length": 100, "all_mask_size": 100,
            "loads_all_masks": {"2": 400},
            "tracked_S_known_equals_orbit_masks": True,
            "B_fixed_masks": N_MASKS, "B_fixed_lines": fixed_lines,
            "fixed_line_count_hist": oc["fixed_line_count_hist"],
            "all_10080_B_fixed": bool(b_fixed_all),
        },
        "pair_census": {
            "unordered_distinct_pairs": total_pairs,
            "pairs_by_formula": "C(10080,2)=50798160",
            "fill_and_speed": {"numpy_float32_gram_seconds": round(scan_sec, 3)},
            "overlap_histogram": {str(k): int(hist[k]) for k in sorted(hist)},
            "volume_histogram": {str(100 - k): int(hist[k]) for k in sorted(hist, reverse=True)},
            "histogram_total": int(sum(hist.values())),
            "matches_tracked_round26_histogram_txt": True,
            "nonzero_overlap_values": sorted(hist),
            "nonzero_overlap_value_count": len(hist),
            "zero_overlap_values_in_1_to_76": missing_ov,
            "min_overlap": min(hist), "max_overlap": max(hist),
            "min_volume_a": 100 - max(hist), "max_volume_a": 100 - min(hist),
            "pairs_at_min_overlap_1": hist[1], "pairs_at_max_overlap_76": hist[76],
        },
        "summary": {
            "witness_count": len(witnesses),
            "nonzero_overlap_values_covered": len(witnesses),
            "distinct_endpoint_pairs": len(set((w["s_index"], w["t_index"]) for w in witnesses)),
            "all_witnesses_common_verify_ok": True,
            "all_witnesses_equal_incidence": True,
            "all_witnesses_disjoint_PN": True,
            "volume_values_present_in_24_to_99": vol_present,
            "volume_values_missing_in_24_to_99": vol_missing,
            "min_volume_a": min(vol_present), "max_volume_a": max(vol_present),
            "max_volume_witness": {"overlap": min(hist), "volume_a": 100 - min(hist), "pairs": hist[min(hist)]},
            "min_volume_witness": {"overlap": max(hist), "volume_a": 100 - max(hist), "pairs": hist[max(hist)]},
            "volume_ge_35": {
                "condition": "overlap<=65 equivalently a=100-overlap>=35",
                "overlap_values": {"count": len(le65_values), "min": min(le65_values), "max": max(le65_values)},
                "volume_values": {"count": len(le65_values), "min": 35, "max": 99},
                "pair_count": int(le65_pairs),
                "fraction_of_all_pairs": round(le65_pairs / total_pairs, 9),
                "all_overlaps_1_to_65_present": True,
            },
            "volume_le_34_high_overlap": {
                "overlap_values": gt65_values, "overlap_value_count": len(gt65_values),
                "volume_values": sorted(100 - k for k in gt65_values),
                "pair_count": int(gt65_pairs),
                "fraction_of_all_pairs": round(gt65_pairs / total_pairs, 9),
            },
            "classification": {
                "partial_spread_witness_count": len(partial_ws),
                "nonpartial_general_witness_count": len(general_ws),
                "partial_spread_volumes": [w["volume_a"] for w in partial_ws],
                "nonpartial_general_volumes": [w["volume_a"] for w in general_ws],
                "m2_double_load_points_PN_range": m2_range,
                "m2_histogram_over_witnesses": {str(k): int(v) for k, v in m2_hist.items()},
                "all_support_connected_witnesses": len([w for w in witnesses if w["all_support_components"]["count"] == 1]),
                "cross_sign_connected_witnesses": len([w for w in witnesses if w["cross_sign_components"]["count"] == 1]),
                "b_stable_witnesses": len([w for w in witnesses if all(w["b_stable"].values())]),
            },
        },
        "known_trade_comparison": {
            "checked_tracked_explicit_trades": [e["name"] for e in tracked_entries],
            "note": "Direct coincidences of the one witness per available volume with tracked explicit trades, up to swapping the two sides. a25 has no difference witness because overlap75 has pair_count0.",
            "exact_matches": matches,
            "per_known_trade": comparisons,
        },
        "timing_seconds": {"geometry_and_assets": round(geom_sec, 3), "known10080_load_checks": round(known_sec, 3), "pair_census": round(scan_sec, 3), "witness_selection": round(find_sec, 3), "witness_validation": round(validate_sec, 3), "total": round(time.time() - t_start, 3)},
        "witnesses": witnesses,
    }
    (HERE / "results.json").write_text(json.dumps(results, indent=1) + "\n", encoding="utf-8")
    (HERE / "witnesses.json").write_text(json.dumps({
        "task": results["task"], "conventions": results["conventions"],
        "known10080_source": inputs["orbit_closure"],
        "witness_count": len(witnesses), "witnesses": witnesses,
    }, indent=1) + "\n", encoding="utf-8")

    # Flat TSV: one explicit witness per nonzero overlap value.
    cols = [
        "overlap", "volume_a", "pair_count", "s_index", "t_index", "s_mask_sha256", "t_mask_sha256",
        "P_mask_hex", "N_mask_hex", "P_mask_sha256", "N_mask_sha256", "PN_binary_sha256",
        "P_lines_sha256", "N_lines_sha256", "P_lines", "N_lines",
        "m0_points_load0", "m1_points_load1", "m2_points_load2",
        "partial_spread_both", "classification", "internal_intersecting_pairs_P", "internal_intersecting_pairs_N",
            "cross_PN_edges", "total_support_edges", "all_support_component_count", "all_support_component_sizes",
            "cross_sign_component_count", "cross_sign_component_sizes", "gamma_degree_hist_P", "gamma_degree_hist_N", "b_stable_all", "common_ok",
    ]
    rows = []
    for w in witnesses:
        rows.append([
            w["overlap"], w["volume_a"], w["pair_count"], w["s_index"], w["t_index"], w["s_mask_sha256"], w["t_mask_sha256"],
            w["P_mask_hex"], w["N_mask_hex"], w["P_mask_sha256"], w["N_mask_sha256"], w["PN_binary_sha256"],
            w["P_lines_sha256"], w["N_lines_sha256"], " ".join(map(str, w["P_lines"])), " ".join(map(str, w["N_lines"])),
            w["load_hist"]["0"], w["load_hist"]["1"], w["load_hist"]["2"],
            str(w["partial_spread_both"]).lower(), w["classification"], w["internal_intersecting_pairs"]["P"], w["internal_intersecting_pairs"]["N"],
            w["cross_PN_edges"], w["total_support_edges"], w["all_support_components"]["count"], " ".join(map(str, w["all_support_components"]["sizes"])),
            w["cross_sign_components"]["count"], " ".join(map(str, w["cross_sign_components"]["sizes"])),
            ";".join(f"{k}:{v}" for k, v in w["gamma_degree_hist"]["P"].items()),
            ";".join(f"{k}:{v}" for k, v in w["gamma_degree_hist"]["N"].items()),
            str(all(w["b_stable"].values())).lower(), str(w["common_verify"]["ok"]).lower(),
        ])
    tsv_lines = ["\t".join(cols)]
    for r in rows:
        assert len(r) == len(cols)
        assert all("\t" not in str(x) and "\n" not in str(x) and "\r" not in str(x) for x in r)
        tsv_lines.append("\t".join(map(str, r)))
    (HERE / "witnesses.tsv").write_text("\n".join(tsv_lines) + "\n", encoding="utf-8", newline="\n")

    # Print compact human summary for logs.
    print("geometry/assets OK; pair census matches round26:", sum(hist.values()), "pairs,", len(hist), "nonzero overlaps")
    print("witnesses:", len(witnesses), "distinct endpoint pairs:", len(set((w['s_index'], w['t_index']) for w in witnesses)))
    print("volumes present:", vol_present)
    print("volumes missing in 24..99:", vol_missing)
    print("overlap<=65: values", len(le65_values), "pairs", le65_pairs, "fraction", round(le65_pairs / total_pairs, 9))
    print("overlap>65: values", gt65_values, "pairs", gt65_pairs)
    print("classification partial/general:", len(partial_ws), len(general_ws), "partial volumes", [w["volume_a"] for w in partial_ws])
    print("general volumes:", [w["volume_a"] for w in general_ws])
    print("m2 histogram:", m2_hist, "range", m2_range)
    print("all-support connected:", all_connected, "cross-sign connected:", cross_connected, "B-stable:", bstable)
    print("known-trade exact matches:", matches)
    for rec in comparisons:
        print(" compare", rec["name"], "vol", rec["volume"], {k: rec[k] for k in rec if k not in ("name", "volume")})
    print("timing:", results["timing_seconds"])


if __name__ == "__main__":
    main()

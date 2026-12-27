#!/usr/bin/env python3
"""Independent audit of tracked explicit >24 trade hints (task-137).

Read-only on tracked files.  Loads two independent tracked geometry modules:
  * quotient.geometry(7) from w37-quotient-exact-20261206
  * wplane.build(7) from w37-3ovoid-plane-20261205
and asserts their line orderings agree.  Also calls the tracked independent
verifier common.verify from w37-trade24-census-round26-20261227.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from collections import Counter, deque
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261206"))
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import quotient as Q  # noqa: E402
import wplane  # noqa: E402

OUT = HERE / "results"
OUT.mkdir(exist_ok=True)
TRADES = ROOT / "research/experiments/w37-trades25-20261226/output"
PACK = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"


def sha_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def sha_json_list(S) -> str:
    return hashlib.sha256(json.dumps(list(S)).encode()).hexdigest()


def mask_of(S) -> int:
    m = 0
    for x in S:
        m |= 1 << x
    return m


def hex400(mask: int) -> str:
    return f"{mask:0100x}"


def load_common():
    path = ROOT / "research/experiments/w37-trade24-census-round26-20261227/common.py"
    spec = importlib.util.spec_from_file_location("common26", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod, str(path)


def main():
    # ---------- 1. Independent geometry loading ----------
    qpts, qraw = Q.geometry(7)
    qlines = [tuple(sorted(L)) for L in qraw]
    wgeo = wplane.build(7)
    wlines = [tuple(sorted(L)) for L in wgeo["iso_lines"]]
    geo = dict(
        quotient_import=str(Path(Q.__file__).resolve()),
        quotient_module_sha256=sha_file(Path(Q.__file__).resolve()),
        wplane_import=str(Path(wplane.__file__).resolve()),
        wplane_module_sha256=sha_file(Path(wplane.__file__).resolve()),
        n_points_quotient=len(qpts),
        n_lines_quotient=len(qlines),
        n_lines_wplane=len(wlines),
        line_order_quotient_equals_wplane=qlines == wlines,
        all_lines_size8=all(len(L) == 8 and len(set(L)) == 8 for L in qlines),
        all_lines_in_range=all(all(0 <= p < 400 for p in L) for L in qlines),
        distinct_lines=len(set(qlines)),
    )
    assert geo["n_points_quotient"] == 400
    assert geo["n_lines_quotient"] == geo["n_lines_wplane"] == geo["distinct_lines"] == 400
    assert geo["all_lines_size8"] and geo["all_lines_in_range"]
    assert geo["line_order_quotient_equals_wplane"]
    lines = qlines
    through = [[] for _ in range(400)]
    for li, L in enumerate(lines):
        for p in L:
            through[p].append(li)
    assert all(len(t) == 8 for t in through)
    # all 79,800 line pairs meet in 0 or 1 point
    pm = [sum(1 << p for p in L) for L in lines]
    pair_hist = Counter()
    for i in range(400):
        for j in range(i + 1, 400):
            c = (pm[i] & pm[j]).bit_count()
            assert c <= 1
            pair_hist[c] += 1
    geo["pairwise_line_intersection_hist"] = {str(k): v for k, v in sorted(pair_hist.items())}
    assert pair_hist == {0: 68600, 1: 11200}
    geo["point_line_degrees_hist"] = dict(sorted(Counter(len(t) for t in through).items()))
    geo["wplane_keys"] = sorted(wgeo.keys())
    print("geometry OK: quotient==wplane order, 400 lines, pairwise intersection", dict(sorted(pair_hist.items())))

    common, common_path = load_common()
    (pts_c, lines_c, through_c, pop_c) = common.get_geom()
    assert lines_c == lines and through_c == through
    geo["common_get_geom_lines_equal"] = True
    geo["common_verify_source_sha256"] = sha_file(Path(common_path))
    geo["common_verify_source"] = "research/experiments/w37-trade24-census-round26-20261227/common.py"

    # ---------- 2. 1176 tracked spreads, re-verified ----------
    pack = json.loads(PACK.read_text())
    spreads = pack["spreads"]
    assert len(spreads) == 1176 and len({tuple(s) for s in spreads}) == 1176
    spread_masks = []
    spread_ok = True
    for S in spreads:
        if len(S) != 50 or len(set(S)) != 50 or not all(0 <= x < 400 for x in S):
            spread_ok = False
            continue
        if tuple(sorted(S)) != tuple(S):
            spread_ok = False
        m = mask_of(S)
        spread_masks.append(m)
        # cover each point exactly once and pairwise skew
        inc = [0] * 400
        for li in S:
            for p in lines[li]:
                inc[p] += 1
        if set(inc) != {1}:
            spread_ok = False
    assert spread_ok and len(spread_masks) == 1176
    spread_union = 0
    for m in spread_masks:
        spread_union |= m
    assert spread_union == (1 << 400) - 1
    # refine: for each spread also verify no repeated line and pairwise skew via masks
    for S, m in zip(spreads, spread_masks):
        assert m.bit_count() == 50
    print("spreads OK: 1176 verified full spreads")
    pack_meta = dict(
        path="research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json",
        sha256=sha_file(PACK),
        count=len(spreads),
        all_verified=spread_ok,
        sha256_sorted_spreads_recorded=pack.get("sha256_sorted_spreads"),
        enumeration_complete=pack.get("enumeration_complete"),
        pairwise_intersection_hist_recorded=pack.get("pairwise_intersection_histogram"),
    )

    # ---------- 3. per-input independent diagnostics ----------
    def analyze(lines_dict, name):
        P = lines_dict["P"]
        N = lines_dict["N"]
        res = {}
        res["mapped_side_keys"] = sorted(lines_dict.keys())
        res["raw"] = lines_dict
        for side, S in (("P", P), ("N", N)):
            res[f"{side}_len"] = len(S)
            res[f"{side}_distinct"] = len(set(S)) == len(S)
            res[f"{side}_range_ok"] = all(isinstance(x, int) and 0 <= x < 400 for x in S)
            res[f"{side}_sorted"] = S == sorted(S)
            res[f"{side}_sha256_json"] = sha_json_list(S)
            res[f"{side}_mask_hex"] = hex400(mask_of(S))
        res["disjoint"] = not (set(P) & set(N))
        res["sizes_equal"] = len(P) == len(N)
        incP = Counter()
        incN = Counter()
        incPv = [0] * 400
        incNv = [0] * 400
        for li in P:
            for p in lines[li]:
                incP[p] += 1
                incPv[p] += 1
        for li in N:
            for p in lines[li]:
                incN[p] += 1
                incNv[p] += 1
        res["hist_P"] = {str(k): v for k, v in sorted(Counter(incPv).items())}
        res["hist_N"] = {str(k): v for k, v in sorted(Counter(incNv).items())}
        diff = [incPv[p] - incNv[p] for p in range(400)]
        res["signed_incidence_l1"] = sum(abs(x) for x in diff)
        res["n_points_incidence_differs"] = sum(1 for x in diff if x)
        res["max_abs_point_load"] = max(max(incPv), max(incNv))
        res["equal_incidence"] = incPv == incNv
        res["support_P"] = [p for p in range(400) if incPv[p]]
        res["support_N"] = [p for p in range(400) if incNv[p]]
        res["support_size_P"] = len(res["support_P"])
        res["support_size_N"] = len(res["support_N"])
        res["same_support"] = res["support_P"] == res["support_N"]
        res["sum_load_P"] = sum(incPv)
        res["sum_load_N"] = sum(incNv)
        res["partial_spread_P"] = max(incPv) <= 1
        res["partial_spread_N"] = max(incNv) <= 1
        # Internal intersections per side (pairs of selected lines sharing a point)
        for side, S, incv in (("P", P, incPv), ("N", N, incNv)):
            pairs = []
            for i in range(len(S)):
                for j in range(i + 1, len(S)):
                    common_pts = sorted(set(lines[S[i]]) & set(lines[S[j]]))
                    if common_pts:
                        assert len(common_pts) == 1
                        pairs.append([S[i], S[j], common_pts[0]])
            res[f"{side}_internal_intersecting_pairs_count"] = len(pairs)
            res[f"{side}_internal_intersecting_pairs"] = pairs
            # line-level multiplicity degrees: number of same-side lines met
            res[f"{side}_internal_degree_hist"] = dict(sorted(Counter(
                sum(1 for Q in pairs if Q[0] == li or Q[1] == li) for li in S).items()))
        # Cross-side intersections: list of (Pline, Nline, point)
        cross = []
        for pli in P:
            for nli in N:
                cp = sorted(set(lines[pli]) & set(lines[nli]))
                assert len(cp) <= 1
                if cp:
                    cross.append([pli, nli, cp[0]])
        res["cross_intersecting_pair_count"] = len(cross)
        # per point number of (P,N) cross incidences = a_p*b_p
        # per line cross-degree = sum over points on line of opposite side load
        degP = {pli: sum(incNv[p] for p in lines[pli]) for pli in P}
        degN = {nli: sum(incPv[p] for p in lines[nli]) for nli in N}
        res["cross_degree_P_hist"] = {str(k): v for k, v in sorted(Counter(degP.values()).items())}
        res["cross_degree_N_hist"] = {str(k): v for k, v in sorted(Counter(degN.values()).items())}
        # simple bipartite incidence graph P vs N, edges for each shared point
        adjP = [set() for _ in P]
        adjN = [set() for _ in N]
        dup = False
        for a, b, pnt in cross:
            i = P.index(a)
            j = N.index(b)
            if j in adjP[i]:
                dup = True
            adjP[i].add(j)
            adjN[j].add(i)
        res["bipartite_simple_no_duplicate_edge"] = not dup
        res["bipartite_edges_distinct_pairs"] = sum(len(s) for s in adjP)
        res["bipartite_edges_with_multiplicity_points"] = len(cross)
        res["bipartite_degrees_P"] = [len(s) for s in adjP]
        res["bipartite_degrees_N"] = [len(s) for s in adjN]
        # connected components of P union N bipartite graph
        seenP, seenN = set(), set()
        comps = []
        for st in range(len(P)):
            if st in seenP:
                continue
            q = deque([("P", st)])
            seenP.add(st)
            cp = cn = 0
            while q:
                side, u = q.popleft()
                if side == "P":
                    cp += 1
                    for v in adjP[u]:
                        if v not in seenN:
                            seenN.add(v)
                            q.append(("N", v))
                else:
                    cn += 1
                    for v in adjN[u]:
                        if v not in seenP:
                            seenP.add(v)
                            q.append(("P", v))
            comps.append({"P": cp, "N": cn, "total": cp + cn,
                          "edges": sum(len(adjP[u]) for u in range(len(P)) if u in seenP and any(False for _ in []))})
            # recompute edges inside this component
            # (vertices recorded by traversing from all P vertices)
        # Recompute component edge counts cleanly
        comp_of = {}
        seenP, seenN = set(), set()
        comps = []
        for st in range(len(P)):
            if st in seenP:
                continue
            verticesP, verticesN = set(), set()
            q = deque([("P", st)])
            seenP.add(st)
            while q:
                side, u = q.popleft()
                if side == "P":
                    verticesP.add(u)
                    for v in adjP[u]:
                        if v not in seenN:
                            seenN.add(v)
                            q.append(("N", v))
                else:
                    verticesN.add(u)
                    for v in adjN[u]:
                        if v not in seenP:
                            seenP.add(v)
                            q.append(("P", v))
            edges = sum(len(adjP[u] & verticesN) for u in verticesP)
            comp = {"P_vertices": len(verticesP), "N_vertices": len(verticesN),
                    "total_vertices": len(verticesP) + len(verticesN), "edges": edges}
            comps.append(comp)
        res["bipartite_components"] = comps
        res["bipartite_component_sizes_total"] = sorted(c["total_vertices"] for c in comps)
        res["genuine_equal_incidence_trade"] = bool(
            res["disjoint"] and res["sizes_equal"] and len(P) > 0 and res["equal_incidence"])
        res["indecomposable_as_bipartite_single_component"] = len(comps) == 1
        # tracked common.verify independent call
        cv = common.verify(P, N, lines, through)
        res["common_verify"] = cv
        # also verify swapped orientation gives same verdict
        cv_swap = common.verify(N, P, lines, through)
        res["common_verify_swapped_ok"] = cv_swap["ok"]
        assert cv["ok"] == cv_swap["ok"] == res["genuine_equal_incidence_trade"]
        assert cv["equal_incidence"] == res["equal_incidence"]
        assert cv["partial_spread"] == (res["partial_spread_P"] and res["partial_spread_N"])
        assert cv["incidence_hist"] == res["hist_P"]
        assert cv["component_sizes"] == [[c["P_vertices"], c["N_vertices"]] for c in comps]
        assert cv["disjoint"] == res["disjoint"] and cv["distinct_each"]
        # Exact partial-spread violations for each side
        viol = []
        for side, S, incv in (("P", P, incPv), ("N", N, incNv)):
            pp = res[f"{side}_internal_intersecting_pairs"]
            viol.append({
                "side": side,
                "partial_spread": max(incv) <= 1,
                "max_point_load": max(incv),
                "points_with_load_ge_2": [{"point": p, "load": incv[p]} for p in range(400) if incv[p] >= 2],
                "internal_intersecting_line_pair_count": len(pp),
                "internal_intersecting_pairs": pp,
                "line_internal_degree_hist": res[f"{side}_internal_degree_hist"],
            })
        res["partial_spread_violations"] = viol
        # containment in 1176 spreads
        def containment(S):
            m = mask_of(S)
            hits = [i for i, sm in enumerate(spread_masks) if (m & ~sm) == 0]
            return m, hits
        for side, S in (("P", P), ("N", N)):
            m, hits = containment(S)
            res[f"{side}_contained_in_tracked_spreads"] = hits
            res[f"{side}_contained_in_S0_index8"] = 8 in hits
            res[f"{side}_completion_candidates_count"] = sum(1 for sm in spread_masks if (m & sm) == m)
        # candidate completion lines for a partial spread: lines skew to all side lines
        for side, S, incv in (("P", P, incPv), ("N", N, incNv)):
            if max(incv) <= 1:
                support_mask = sum(1 << p for p in range(400) if incv[p])
                Sset = set(S)
                # line m is skew to every selected line iff it meets no supported point
                cand = [li for li in range(400) if li not in Sset and (pm[li] & support_mask) == 0]
                remaining = [p for p in range(400) if not incv[p]]
                # coverage by candidates on remaining points
                cov = [0] * 400
                for li in cand:
                    for p in lines[li]:
                        cov[p] += 1
                res[f"{side}_completion_candidate_lines"] = cand
                res[f"{side}_completion_candidate_count"] = len(cand)
                res[f"{side}_completion_candidate_remaining_point_load_hist"] = {
                    str(k): v for k, v in sorted(Counter(cov[p] for p in remaining).items())}
                res[f"{side}_remaining_points_with_zero_candidates"] = sum(1 for p in remaining if cov[p] == 0)
                res[f"{side}_remaining_points_covered_by_candidates"] = sum(1 for p in remaining if cov[p] > 0)
                res[f"{side}_remaining_points"] = len(remaining)
            else:
                res[f"{side}_completion_candidate_lines"] = None
                res[f"{side}_completion_candidate_count"] = None
        return res

    candidates = {}
    for key, rel, Akey, Rkey in [
        ("a25_normalized_hint", "a25_normalized_hint.json", "P", "N"),
        ("a28_trade", "a28_trade.json", "A", "R"),
    ]:
        path = TRADES / rel
        raw = json.loads(path.read_text())
        assert Akey in raw and Rkey in raw
        mapped = {"P": raw[Akey], "N": raw[Rkey]}
        r = analyze(mapped, key)
        r["source_path"] = f"research/experiments/w37-trades25-20261226/output/{rel}"
        r["source_sha256"] = sha_file(path)
        r["source_original_keys"] = sorted(raw.keys())
        r["alias_mapping"] = f"{Akey}->P, {Rkey}->N"
        r["original_non_side_fields"] = {k: v for k, v in raw.items() if k not in (Akey, Rkey)}
        candidates[key] = r
        print(f"=== {key} ({r['alias_mapping']}) raw_keys={sorted(raw)}")
        for fld in ("P_len", "N_len", "disjoint", "hist_P", "hist_N", "signed_incidence_l1",
                    "equal_incidence", "partial_spread_P", "partial_spread_N",
                    "genuine_equal_incidence_trade", "P_internal_intersecting_pairs_count",
                    "N_internal_intersecting_pairs_count", "bipartite_edges_distinct_pairs",
                    "bipartite_edges_with_multiplicity_points", "bipartite_degrees_P",
                    "bipartite_degrees_N", "bipartite_component_sizes_total",
                    "common_verify_ok", "P_contained_in_tracked_spreads",
                    "N_contained_in_tracked_spreads", "P_completion_candidate_count",
                    "N_completion_candidate_count", "source_sha256"):
            v = r.get(fld, r["common_verify"].get(fld))
            if isinstance(v, list) and len(v) > 30:
                v = f"len={len(v)}"
            print(f"  {fld}: {v}")
        print("  common.verify summary:", {k: v for k, v in r["common_verify"].items() if k not in ("A", "R")})
        print("  common.verify.P/A retained and equal to canonical raw:", r["common_verify"]["A"] == sorted(raw[Akey]),
              r["common_verify"]["R"] == sorted(raw[Rkey]))

    # ---------- 4. compare a25 hint with the three tracked certificate trades ----------
    cert = json.loads((TRADES / "trades25_verified.json").read_text())
    assert len(cert) == 3
    hint = candidates["a25_normalized_hint"]
    hp = mask_of(hint["raw"]["P"])
    hn = mask_of(hint["raw"]["N"])
    comp = []
    for t in cert:
        cp = mask_of(t["P_lines"])
        cn = mask_of(t["N_lines"])
        comp.append({
            "trade": t["trade"],
            "exact_P_match": hp == cp, "exact_N_match": hn == cn,
            "exact_P_match_swapped": hp == cn, "exact_N_match_swapped": hn == cp,
            "raw_intersection_P_with_certP": (hp & cp).bit_count(),
            "raw_intersection_P_with_certN": (hp & cn).bit_count(),
            "certificate_P_sha256": t.get("P_sha256"),
            "independent_certificate_P_list_sha256": sha_json_list(t["P_lines"]),
            "certificate_N_sha256": t.get("N_sha256"),
            "independent_certificate_N_list_sha256": sha_json_list(t["N_lines"]),
        })
    print("hint vs tracked p5 certificate trades:", comp)

    out = dict(
        audit="task-137 beyond24-audit-round29",
        geometry=geo, tracked_spreads=pack_meta,
        candidates=candidates, a25_hint_vs_p5_certificate_trades=comp,
    )
    (OUT / "audit_results.json").write_text(json.dumps(out, indent=1, sort_keys=False) + "\n")
    print("wrote", OUT / "audit_results.json")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Round32: verify spread-exchange theorem for all tracked W(3,7) spreads.

For fixed S0 = tracked spread index 8 and every tracked partner T:
  * |S0&T|=8: R=S0-T, A=T-S0, D=S0&T, sizes 42,42,8 => restricted a42 trade.
  * |S0&T|=1: D={shared line}, R=S0-D, A=T-D, sizes 49,49,1 => restricted a49 trade.
Checks pairwise skew, point incidence vectors, loads, equality, common.verify,
analytic family side matches, distinct masks/multiplicities and global pair counts.
Writes results/exchange_results.json.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import json, itertools, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane
import common

PACK = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"
WITNESS = ROOT / "research/experiments/w37-a42-restricted-trade-round31-20261227/witness_lines.json"
ANALYTIC = ROOT / "research/experiments/w37-a42-restricted-trade-round31-20261227/analytic_family.json"


def mask_of(ls):
    m = 0
    for l in ls:
        m |= 1 << l
    return m


def main():
    t_start = time.time()
    spreads = json.load(open(PACK))["spreads"]
    assert len(spreads) == 1176 and len({tuple(sorted(s)) for s in spreads}) == 1176
    geo = wplane.build(7)
    lines = [tuple(sorted(L)) for L in geo["iso_lines"]]
    through = geo["lines_through"]
    _, clines, cthrough, _ = common.get_geom()
    assert lines == clines and through == cthrough, "wplane/common geometry mismatch"
    ptmask = [0] * 400
    for p in range(400):
        ptmask[p] = mask_of(through[p])
    assert all(len(lines[l]) == 8 for l in range(400))
    # line intersection adjacency matrix: for pairwise skew checks
    lineset = [set(L) for L in lines]

    results = {}

    # ---------- global pair census via bitmasks ----------
    t0 = time.time()
    smasks = [mask_of(S) for S in spreads]
    assert all(m.bit_count() == 50 for m in smasks)
    hist = Counter()
    pairs8 = []  # unordered (i,j)
    pairs1 = []
    for i in range(1176):
        mi = smasks[i]
        for j in range(i + 1, 1176):
            inter = (mi & smasks[j]).bit_count()
            hist[inter] += 1
            if inter == 8:
                pairs8.append((i, j))
            elif inter == 1:
                pairs1.append((i, j))
    assert hist == {1: 176400, 8: 514500}, hist
    assert len(pairs8) == 514500 and len(pairs1) == 176400
    results["global_pairs"] = {
        "unordered_pairs_checked": 690900,
        "intersection_hist": {str(k): v for k, v in sorted(hist.items())},
        "disjoint_pairs": 0,
        "pairs_intersection8": len(pairs8),
        "pairs_intersection1": len(pairs1),
    }

    # global counts of restricted trades for intersection8 and intersection1
    for inter_size in (8, 1):
        ordered = []
        for i, j in (pairs8 if inter_size == 8 else pairs1):
            ordered.append((i, j))
            ordered.append((j, i))
        assert len(ordered) == 2 * (len(pairs8) if inter_size == 8 else len(pairs1))
        oriented = set()
        unordered = set()
        sides = set()
        side_sizes = Counter()
        for i, j in ordered:
            Dm = smasks[i] & smasks[j]
            Rm = smasks[i] & ~smasks[j]
            Am = smasks[j] & ~smasks[i]
            assert Dm.bit_count() == inter_size and Rm.bit_count() == 50 - inter_size and Am.bit_count() == 50 - inter_size
            assert Rm & Am == 0 and Rm | Am | Dm == smasks[i] | smasks[j]
            oriented.add((Rm, Am))
            unordered.add((Rm, Am) if Rm < Am else (Am, Rm))
            sides.add(Rm)
            sides.add(Am)
            side_sizes[Rm.bit_count()] += 1
            side_sizes[Am.bit_count()] += 1
        results[f"global_intersection{inter_size}_trades"] = {
            "ordered_pairs": len(ordered),
            "distinct_oriented_trades_RA": len(oriented),
            "distinct_unordered_trades": len(unordered),
            "distinct_side_masks": len(sides),
            "side_mask_sizes": {str(k): v for k, v in sorted(side_sizes.items())},
        }
    results["global_timing"] = time.time() - t0

    # ---------- fixed S0 = index 8: all partners ----------
    S0 = set(spreads[8])
    assert len(S0) == 50
    partner_hist = Counter()
    partners8 = []
    partners1 = []
    for i, T in enumerate(spreads):
        if i == 8:
            continue
        t = set(T)
        k = len(S0 & t)
        partner_hist[k] += 1
        if k == 8:
            partners8.append(i)
        elif k == 1:
            partners1.append(i)
    assert partner_hist == {1: 300, 8: 875}, partner_hist
    results["S0_index8"] = {
        "S0": sorted(S0),
        "partner_intersection_hist_excluding_self": {str(k): v for k, v in sorted(partner_hist.items())},
        "n_partners_intersection8": len(partners8),
        "n_partners_intersection1": len(partners1),
    }

    def verify_partner(i, inter_size):
        T = set(spreads[i])
        D = S0 & T
        assert len(D) == inter_size
        R = sorted(S0 - T)
        A = sorted(T - S0)
        assert len(R) == len(A) == 50 - inter_size
        assert set(R).isdisjoint(A) and set(R) | set(A) | D == S0 | T
        # direct incidence
        incR = [0] * 400
        incA = [0] * 400
        for l in R:
            for p in lines[l]:
                incR[p] += 1
        for l in A:
            for p in lines[l]:
                incA[p] += 1
        assert incR == incA
        suppR = [p for p in range(400) if incR[p]]
        suppA = [p for p in range(400) if incA[p]]
        assert suppR == suppA
        hist = Counter(incR)
        assert max(incR) <= 1
        # explicit pairwise skew: no pair of lines meets in a point
        for X in (R, A):
            for l1, l2 in itertools.combinations(X, 2):
                assert lineset[l1].isdisjoint(lineset[l2]), (i, l1, l2)
        # D is pairwise skew and covers complement of support; X union D is a tracked spread T or S0
        for l1, l2 in itertools.combinations(sorted(D), 2):
            assert lineset[l1].isdisjoint(lineset[l2])
        assert set(R) | D == S0 and set(A) | D == T
        loadSD = [0] * 400
        for l in D:
            for p in lines[l]:
                loadSD[p] += 1
        assert max(loadSD) == 1 and {p for p in range(400) if loadSD[p]} == set(range(400)) - set(suppR)
        cv = common.verify(A, R, lines, through)
        assert cv["ok"] and cv["equal_incidence"] and cv["partial_spread"] and cv["disjoint"] and cv["distinct_each"]
        assert cv["incidence_hist"] == {"0": 400 - len(suppR), "1": len(suppR)}
        assert cv["n2"] == 0 and cv["bipartite_edges"] == len(suppR) and cv["indecomposable"] and cv["component_sizes"] == [[len(R), len(A)]]
        return dict(T=i, R=R, A=A, D=sorted(D), support=len(suppR), incidence_hist=cv["incidence_hist"], common_verify=cv)

    t0 = time.time()
    a42_partners = []
    for i in partners8:
        a42_partners.append(verify_partner(i, 8))
    results["a42_partners_verified"] = len(a42_partners)
    results["a42_partner_checks_all_ok"] = True
    results["a42_fixedS0_timing"] = time.time() - t0

    byD = defaultdict(list)
    for rec in a42_partners:
        byD[frozenset(rec["D"])].append(rec["T"])
    assert len(byD) == 350
    assert Counter(len(v) for v in byD.values()) == {2: 175, 3: 175}
    assert sum(len(v) for v in byD.values()) == 875
    distinct_R = {tuple(rec["R"]) for rec in a42_partners}
    distinct_A = {tuple(rec["A"]) for rec in a42_partners}
    assert len(distinct_R) == 350
    # all spreads containing each D (including S0)
    contain_counts = Counter()
    contain_examples = {}
    for D, ts in byD.items():
        allc = [i for i, S in enumerate(spreads) if D <= set(S)]
        assert sorted(allc) == sorted(ts + [8]), (sorted(D), allc, ts)
        contain_counts[len(allc)] += 1
        contain_examples[str(sorted(D))] = allc
    results["a42_fixedS0_structure"] = {
        "distinct_R": len(distinct_R),
        "distinct_D": len(byD),
        "distinct_A": len(distinct_A),
        "partners_per_D_hist": {str(k): v for k, v in sorted(Counter(len(v) for v in byD.values()).items())},
        "spreads_containing_D_incl_S0_hist": {str(k): v for k, v in sorted(contain_counts.items())},
        "R_size": 42, "A_size": 42, "D_size": 8,
        "support_points": 336, "outside_points": 64,
        "loads_hist": {"0": 64, "1": 336},
        "all_875_common_verify_ok": True,
        "all_875_pairwise_skew_both_sides": True,
        "all_875_S0_R_union_D_and_T_A_union_D": True,
    }
    # D containing-index examples named by lead: fixed analytic D -> [2,4,8,13]
    witness = json.load(open(WITNESS))
    R_wit = sorted(witness["R"])
    D_wit = sorted(S0 - set(R_wit))
    assert D_wit == [0, 57, 126, 188, 250, 263, 325, 387]
    allc_wit = sorted(i for i, S in enumerate(spreads) if set(D_wit) <= set(S))
    assert allc_wit == [2, 4, 8, 13]
    results["a42_fixedS0_structure"]["witness_D"] = D_wit
    results["a42_fixedS0_structure"]["witness_R"] = R_wit
    results["a42_fixedS0_structure"]["spreads_containing_witness_D"] = allc_wit
    results["a42_fixedS0_structure"]["D_examples"] = {str(list(D)): contain_examples[str(sorted(D))] for D in list(byD)[:5]}

    # analytic family c in {0,2,5}: match to partners T_c = A_c union D
    an = json.load(open(ANALYTIC))
    analytic_matches = {}
    for rec in an["family"]:
        c = rec["c"]
        Aset = set(rec["A_line_indices"])
        assert len(Aset) == 42 and Aset.isdisjoint(S0) and Aset.isdisjoint(R_wit)
        # find tracked spread T = A union D and tracked spreads containing A
        hitsT = [i for i, S in enumerate(spreads) if set(S) == Aset | set(D_wit)]
        contA = [i for i, S in enumerate(spreads) if Aset <= set(S)]
        assert len(hitsT) == 1 and contA == hitsT
        Tc = hitsT[0]
        rec_p = next(p for p in a42_partners if p["T"] == Tc)
        assert set(rec_p["A"]) == Aset and rec_p["R"] == R_wit and rec_p["D"] == D_wit
        analytic_matches[str(c)] = dict(T=Tc, A_equals_partner=True, R_equals_witness=True, D=D_wit,
                                        A_line_indices=sorted(Aset), spread_containing_A=hitsT)
    assert {str(k): v["T"] for k, v in analytic_matches.items()} == {"0": 13, "2": 4, "5": 2}
    results["analytic_family_matches"] = analytic_matches
    assert set(analytic_matches["2"]["A_line_indices"]) == set(witness["A"])
    assert set(analytic_matches["5"]["A_line_indices"]) == set(witness["highs_A"])

    # ---------- a49 partners ----------
    t0 = time.time()
    a49_partners = []
    for i in partners1:
        a49_partners.append(verify_partner(i, 1))
    assert len(a49_partners) == 300
    byL = defaultdict(list)
    for rec in a49_partners:
        byL[frozenset(rec["D"])].append(rec["T"])
    assert len(byL) == 50 and all(len(v) == 6 for v in byL.values())
    assert sum(len(v) for v in byL.values()) == 300
    distinct_R49 = {tuple(rec["R"]) for rec in a49_partners}
    distinct_A49 = {tuple(rec["A"]) for rec in a49_partners}
    assert len(distinct_R49) == 50
    # all spreads containing shared line: tracked each line in147 spreads = S0 + 146? Here only partners intersection1 are6; other spreads containing l may meet S0 in more lines?
    results["a49_fixedS0_structure"] = {
        "partners_verified": len(a49_partners),
        "all_300_common_verify_ok": True,
        "all_300_pairwise_skew_both_sides": True,
        "distinct_shared_lines": len(byL),
        "partners_per_shared_line_hist": {str(k): v for k, v in sorted(Counter(len(v) for v in byL.values()).items())},
        "distinct_R": len(distinct_R49),
        "distinct_A": len(distinct_A49),
        "R_size": 49, "A_size": 49, "D_size": 1,
        "support_points": 392, "outside_points": 8,
        "loads_hist": {"0": 8, "1": 392},
    }
    results["a49_fixedS0_timing"] = time.time() - t0
    # Lead's explicit a49 example is pair (U=index0, V=index25), not based on S0=index8.
    U0 = set(spreads[0]); V25 = set(spreads[25])
    shared = sorted(U0 & V25)
    assert shared == [0]
    R0 = sorted(U0 - V25); A0 = sorted(V25 - U0)
    cv0 = common.verify(A0, R0, lines, through)
    assert cv0["ok"] and cv0["equal_incidence"] and cv0["partial_spread"] and cv0["disjoint"]
    assert cv0["incidence_hist"] == {"0": 8, "1": 392} and cv0["bipartite_edges"] == 392 and cv0["indecomposable"]
    results["a49_example_index0_index25"] = dict(shared_line=shared, R=R0, A=A0, U=0, V=25,
                                                 common_verify_ok=cv0["ok"], incidence_hist=cv0["incidence_hist"],
                                                 edges=cv0["bipartite_edges"], indecomposable=cv0["indecomposable"],
                                                 component_sizes=cv0["component_sizes"])
    # compare with lead R/A lists for pair (0,25)
    lead_R = [57,65,73,81,89,97,105,107,115,123,131,139,147,148,157,165,173,181,189,190,198,207,215,223,231,232,240,248,257,265,273,274,282,290,298,307,315,316,324,332,340,348,357,358,366,374,382,390,398]
    lead_A = [58,66,74,82,90,98,99,108,116,124,132,140,141,149,158,166,174,182,183,191,199,208,216,224,225,233,241,249,258,266,267,275,283,291,299,308,309,317,325,333,341,349,351,359,367,375,383,391,399]
    ex = results["a49_example_index0_index25"]
    assert ex["R"] == lead_R and ex["A"] == lead_A and ex["shared_line"] == [0], "lead a49 lists mismatch"
    results["a49_example_matches_lead_lists"] = True

    results["total_wall"] = time.time() - t_start
    out = HERE / "results" / "exchange_results.json"
    out.parent.mkdir(exist_ok=True)
    # compact: drop bulky common_verify details from partner arrays in persisted summary? keep witness lists in separate file
    out.write_text(json.dumps(results, indent=1))
    # write partner witness lists compactly
    wl = dict(
        a42=[dict(T=p["T"], R=p["R"], A=p["A"], D=p["D"]) for p in a42_partners],
        a49=[dict(T=p["T"], R=p["R"], A=p["A"], D=p["D"]) for p in a49_partners],
    )
    (HERE / "results" / "partner_witness_lists.json").write_text(json.dumps(wl))
    print(json.dumps({k: v for k, v in results.items() if k not in ("a42_partners", "a49_partners")}, indent=1))
    print("OK total wall", results["total_wall"])


if __name__ == "__main__":
    main()

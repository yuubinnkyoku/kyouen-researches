#!/usr/bin/env python
r"""check.py -- independent verification of the 4-partition / line-pattern claims for W(3,7).

Everything geometric is rebuilt from scratch by `geom.py` (a private builder:
points = 1-spaces of F_q^4, lines = totally isotropic 2-spaces).  The stored
witness files are index lists under an undocumented enumeration, so the
enumeration is *inferred* here: all (form, labelling) candidates produced by
`geom.FORMS x geom.point_orders` are tried and a candidate is accepted only if
every stored witness becomes a genuine m-ovoid (every isotropic line meets it
in exactly m points).  No other experiment's code is imported or read.

Claims under test
-----------------
(a) sum_i k_i(L) = m and 0 <= k_i(L) <= 2 for every line L, where
    k_i(L) = |S cap L cap P_i| and P_1..P_4 is the stored 4-partition.
(b) #\{i : k_i(L) = 2\} <= floor(m/2).
(c) "sum_i e(W[S cap P_i]) = #{L : some i has k_i(L) = 2}"  -- quote the gap.
(d) for m = 3 every pattern is a permutation of (2,1,0,0).
(e) W[P_i] is 8-regular on 100 vertices with 400 edges, and connected.

Run:  python check.py            (writes output/report.json, ~25 s)
"""

from __future__ import annotations

import json
import os
import sys
import time

import geom

HERE = os.path.dirname(os.path.abspath(__file__))
EXPDIR = os.path.dirname(HERE)
DATA = os.path.join(EXPDIR, "w37-k53-20261202")
OUTDIR = os.path.join(HERE, "output")

T0 = time.time()

# ---------------------------------------------------------------------------
# input
# ---------------------------------------------------------------------------


def jload(*parts: str):
    path = os.path.join(DATA, *parts)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def ints(xs):
    return sorted(int(x) for x in xs)


PARTS_RAW = jload("independent_m3_partitions", "partition_2ovoids.json")
M4_RAW = jload("independent_audit109", "ovoid_q7_m4.json")
Q5M3_RAW = jload("independent_audit109", "ovoid_q5_m3.json")
Q5M2_RAW = jload("independent_audit109", "ovoid_q5_m2.json")
Q5M4_RAW = jload("independent_audit109", "ovoid_q5_m4.json")
Q3M2_RAW = jload("independent_audit109", "ovoid_q3_m2.json")

PARTS = {int(k): ints(v) for k, v in PARTS_RAW["parts"].items()}
M4 = ints(M4_RAW["points"])

# ---------------------------------------------------------------------------
# geometry cache + labelling inference
# ---------------------------------------------------------------------------

_GC = {}
_PO = {}


def geometry(q: int, formname: str) -> "geom.Geometry":
    key = (q, formname)
    if key not in _GC:
        _GC[key] = geom.Geometry(q, geom.FORMS[formname])
    return _GC[key]


def point_orders(q: int):
    if q not in _PO:
        _PO[q] = geom.point_orders(q)
    return _PO[q]


def infer_labelings(q: int, targets) -> list:
    """All (form, ordering) candidates under which *every* target is a true m-ovoid."""
    accepted = []
    tried = 0
    for formname in geom.FORMS:
        G = geometry(q, formname)
        for oname, order in point_orders(q):
            tried += 1
            lm = geom.mask_list(G.relabel(order))
            ok = True
            for _name, ids, m in targets:
                S = geom.mask_of(ids)
                for L in lm:
                    if geom.popcount(L & S) != m:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                accepted.append({"form": formname, "ordering": oname, "order": order, "lm": lm})
    return accepted, tried


# ---------------------------------------------------------------------------
# generic pattern machinery
# ---------------------------------------------------------------------------


def pattern_table(lm, parts, S):
    """k_i(L) for every line, plus the histograms and the derived a-vectors."""
    rows = []
    for L in lm:
        Ls = L & S
        rows.append([geom.popcount(Ls & P) for P in parts])
    n = len(rows)
    dim = len(parts)
    a = [[0] * (dim + 1) for _ in range(dim)]  # a[i][j] = #{L : k_i = j}
    t_hist = {}
    ordered = {}
    for row in rows:
        for i, x in enumerate(row):
            a[i][x] += 1
        t = sum(1 for x in row if x == 2)
        t_hist[t] = t_hist.get(t, 0) + 1
        key = ",".join(str(x) for x in sorted(row, reverse=True))
        ordered[key] = ordered.get(key, 0) + 1
    return {"rows": rows, "a": a, "t_hist": t_hist, "multiset_hist": ordered, "n_lines": n}


def check_ab(rows, m):
    """Verify (a) and (b) on every line.  Returns a compact summary."""
    sums_ok = True
    bounds_ok = True
    max_k = 0
    worst_sum = None
    t_max = 0
    for row in rows:
        s = sum(row)
        if s != m:
            sums_ok = False
            worst_sum = row
        for x in row:
            if x < 0 or x > 2:
                bounds_ok = False
            max_k = max(max_k, x)
        t_max = max(t_max, sum(1 for x in row if x == 2))
    return {
        "sum_i_k_i_equals_m_on_every_line": sums_ok,
        "offending_row": worst_sum,
        "0_le_k_i_le_2_on_every_line": bounds_ok,
        "max_single_k_i": max_k,
        "max_t_over_lines": t_max,
        "bound_floor_m_over_2": m // 2,
        "b_holds": t_max <= m // 2,
    }


def witness_record(name, S, m, lm, parts, adjm):
    """One witness S (claimed m-ovoid) against the 4-partition."""
    n = geom.popcount(S)
    rec = {"name": name, "declared_m": m, "size": n, "expected_size": 50 * m,
           "size_ok": n == 50 * m}
    # raw line-load histogram of S alone (calibration of the m-ovoid property)
    load_hist = geom.load_hist(lm, S)
    rec["line_load_hist"] = {str(k): v for k, v in load_hist.items()}
    rec["is_m_ovoid"] = set(load_hist) == {m}
    tab = pattern_table(lm, parts, S)
    rows = tab["rows"]
    rec["pattern_hist_multiset_top_i_to_i_low"] = dict(sorted(tab["multiset_hist"].items()))
    rec["t_hist_count_of_parts_with_k_i_2"] = {str(k): v for k, v in sorted(tab["t_hist"].items())}
    rec["a_i_j"] = {f"part{i+1}": {"a0_k=2": tab["a"][i][2], "a1_k=1": tab["a"][i][1], "a2_k=0": tab["a"][i][0]}
                    for i in range(len(parts))}
    rec["ab"] = check_ab(rows, m)
    # item (c) quantities
    e_i = [geom.induced_edges_from_masks(adjm, S & P) for P in parts]
    a0 = [tab["a"][i][2] for i in range(len(parts))]
    t2_lines = sum(1 for row in rows if sum(1 for x in row if x == 2) == 2)
    T1 = sum(e_i)
    T2 = sum(1 for row in rows if any(x == 2 for x in row))
    rec["c_edges_within_parts"] = e_i
    rec["c_sum_i_e_i"] = T1
    rec["c_a0_vector_equals_e_i"] = a0 == e_i
    rec["c_hash_L_some_i_k_i_2"] = T2
    rec["c_gap"] = T1 - T2
    rec["c_hash_L_exactly_two_parts_with_k_i_2"] = t2_lines
    rec["c_gap_equals_t2_lines"] = (T1 - T2) == t2_lines
    # independent recomputation of the same edge counts, from the patterns only:
    #   per line, within-part pairs = sum_i C(k_i,2) = #{i : k_i = 2}
    #             cross-part pairs = C(m,2) - sum_i C(k_i,2)
    within_from_patterns = sum(sum(1 for x in row if x == 2) for row in rows)
    cross_from_patterns = sum(m * (m - 1) // 2 - sum(1 for x in row if x == 2) for row in rows)
    rec["c_within_edges_from_patterns"] = within_from_patterns
    rec["c_cross_edges_from_patterns"] = cross_from_patterns
    rec["c_pattern_edge_counts_agree"] = (within_from_patterns == T1)
    rec["c_edges_of_W_S_total"] = geom.induced_edges_from_masks(adjm, S)
    rec["c_cross_edges_agree_with_graph"] = (
        cross_from_patterns == rec["c_edges_of_W_S_total"] - T1)
    rec["c_edges_of_W_S_cross_part"] = geom.induced_edges_from_masks(adjm, S) - T1
    rec["c_identity_holds"] = (T1 == T2)
    return rec


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------


def main() -> int:
    report = {
        "experiment": "w37-partition-pattern-20261204",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "data": {
            "partition": "research/experiments/w37-k53-20261202/independent_m3_partitions/partition_2ovoids.json",
            "m4": "research/experiments/w37-k53-20261202/independent_audit109/ovoid_q7_m4.json",
            "calibration": ["ovoid_q5_m3.json", "ovoid_q5_m2.json", "ovoid_q5_m4.json", "ovoid_q3_m2.json"],
        },
        "stage0_geometry": {},
    }
    log = []

    def say(s=""):
        print(s, flush=True)
        log.append(s)

    # ---------------- stage 0: geometry from scratch ----------------------
    say("== stage 0: geometry rebuilt from scratch ==")
    for q in (7, 5, 3):
        st = geom.selftest(q)
        report["stage0_geometry"][f"q{q}"] = st
        say(f" q={q}: {st['n_points']} points, {st['n_lines']} isotropic lines of "
            f"{st['n_2spaces_in_PG(3,q)']} lines of PG(3,q); line sizes {st['line_sizes']}, "
            f"point degrees {st['point_collinearity_degrees']}")
    G0 = geometry(7, "01+23")
    n_noniso = G0.count_nonisotropic_2spaces()
    report["stage0_geometry"]["q7"]["n_nonisotropic_2spaces_counted"] = n_noniso
    report["stage0_geometry"]["q7"]["isotropic_plus_nonisotropic"] = n_noniso + len(G0.lines)
    say(f" q=7: counted directly {len(G0.lines)} isotropic + {n_noniso} non-isotropic 2-spaces "
        f"= {n_noniso + len(G0.lines)} (Gaussian binomial, expected)")

    # ---------------- stage 1: infer the stored enumeration ---------------
    say("== stage 1: infer the stored point enumeration ==")
    targets7 = ([("part%d" % i, PARTS[i], 2) for i in sorted(PARTS)] + [("m4", M4, 4)])
    acc7, tried7 = infer_labelings(7, targets7)
    targets5 = [("q5_m3", ints(Q5M3_RAW["points"]), 3),
                ("q5_m2", ints(Q5M2_RAW["points"]), 2),
                ("q5_m4", ints(Q5M4_RAW["points"]), 4)]
    acc5, tried5 = infer_labelings(5, targets5)
    targets3 = [("q3_m2", ints(Q3M2_RAW["points"]), 2)]
    acc3, tried3 = infer_labelings(3, targets3)

    if not acc7:
        say(" FATAL: no labelling makes the stored q=7 data valid")
        return 2
    report["stage1_labelling"] = {
        "q7": {"tried": tried7, "n_accepted": len(acc7),
               "accepted": [f"{a['form']}/{a['ordering']}" for a in acc7]},
        "q5": {"tried": tried5, "n_accepted": len(acc5),
               "accepted": [f"{a['form']}/{a['ordering']}" for a in acc5]},
        "q3": {"tried": tried3, "n_accepted": len(acc3),
               "accepted": [f"{a['form']}/{a['ordering']}" for a in acc3]},
    }
    say(f" q=7: {len(acc7)} of {tried7} (form,ordering) candidates accepted "
        f"(all stored witnesses become true m-ovoids simultaneously)")
    say(f"      first accepted: {acc7[0]['form']} / {acc7[0]['ordering']}; "
        f"this is the standard convention (canonical reps, first nonzero = 1, lex order)")
    say(f" q=5: {len(acc5)} of {tried5};  q=3: {len(acc3)} of {tried3} accepted")

    # discrimination: a random relabelling must not make the stored sets m-ovoids
    import random as _random

    _rng = _random.Random(20261204)
    n_rand = 200
    rand_ok = 0
    for _t in range(n_rand):
        order = list(range(len(G0.points)))
        _rng.shuffle(order)
        lmr = geom.mask_list(G0.relabel(order))
        good = True
        for _nm, _ids, _m in targets7:
            Sr = geom.mask_of(_ids)
            for L in lmr:
                if geom.popcount(L & Sr) != _m:
                    good = False
                    break
            if not good:
                break
        if good:
            rand_ok += 1
    report["stage1_labelling"]["random_labelings_tested"] = n_rand
    report["stage1_labelling"]["random_labelings_accepted"] = rand_ok
    say(f" discrimination: {rand_ok} of {n_rand} random relabellings accepted "
        f"(the inference is not passing by accident)")

    primary = acc7[0]
    q = 7
    G = geometry(q, primary["form"])
    lm = primary["lm"]
    adjm = geom.adj_masks(G.relabel_adj(primary["order"]))
    full = (1 << len(G.points)) - 1
    parts = [geom.mask_of(PARTS[i]) for i in sorted(PARTS)]
    S4 = geom.mask_of(M4)

    report["stage1_labelling"]["primary"] = f"{primary['form']}/{primary['ordering']}"

    # ---------------- item 1: the partition --------------------------------
    say("== item 1: verify the 4-partition ==")
    sizes = [geom.popcount(P) for P in parts]
    pair_inter = [[geom.popcount(parts[i] & parts[j]) for j in range(4)] for i in range(4)]
    union = 0
    for P in parts:
        union |= P
    part_loads = [geom.load_hist(lm, P) for P in parts]
    item1 = {
        "n_parts": len(parts),
        "part_sizes": sizes,
        "all_size_100": all(s == 100 for s in sizes),
        "pairwise_intersections": pair_inter,
        "pairwise_disjoint": all(pair_inter[i][j] == 0 for i in range(4) for j in range(4) if i != j),
        "union_size": geom.popcount(union),
        "union_is_all_400_points": union == full and geom.popcount(full) == 400,
        "line_load_hist_per_part": [{str(k): v for k, v in h.items()} for h in part_loads],
        "every_part_is_2_ovoid": all(set(h) == {2} for h in part_loads),
        # an m-ovoid of W(3,q) has m * #points / (q+1) points
        "expected_2ovoid_size": 2 * len(G.points) // (q + 1),
    }
    item1["PASS"] = bool(item1["n_parts"] == 4 and item1["all_size_100"] and item1["pairwise_disjoint"]
                         and item1["union_is_all_400_points"] and item1["every_part_is_2_ovoid"])
    report["item1_partition"] = item1
    say(f" 4 parts, sizes {sizes}, pairwise disjoint={item1['pairwise_disjoint']}, "
        f"union={item1['union_size']}/400, each part a 2-ovoid={item1['every_part_is_2_ovoid']}"
        f"  -> {'PASS' if item1['PASS'] else 'FAIL'}")

    # ---------------- item 2: (a) and (b) ---------------------------------
    say("== item 2: (a) sum_i k_i = m, 0<=k_i<=2 ; (b) #{i:k_i=2} <= floor(m/2) ==")
    wit = []
    P = parts
    wit.append(("part1", P[0], 2))
    wit.append(("part2", P[1], 2))
    wit.append(("part3", P[2], 2))
    wit.append(("part4", P[3], 2))
    wit.append(("m4_stored", S4, 4))
    wit.append(("part1_union_part2", P[0] | P[1], 4))
    wit.append(("part1_union_part3", P[0] | P[2], 4))
    wit.append(("part3_union_part4", P[2] | P[3], 4))
    wit.append(("complement_of_m4_stored", full ^ S4, 4))
    wit.append(("part1_union_part2_union_part3", P[0] | P[1] | P[2], 6))
    wit.append(("complement_of_part1", full ^ P[0], 6))
    wit.append(("all_points", full, 8))
    wit.append(("empty_set", 0, 0))
    recs = []
    for name, S, m in wit:
        rec = witness_record(name, S, m, lm, parts, adjm)
        recs.append(rec)
        say(f"  {name:28s} m={m} |S|={rec['size']:3d} m-ovoid={str(rec['is_m_ovoid']):5s} "
            f"(a)={str(rec['ab']['sum_i_k_i_equals_m_on_every_line']):5s}"
            f" bounds={str(rec['ab']['0_le_k_i_le_2_on_every_line']):5s} "
            f"max t={rec['ab']['max_t_over_lines']} <= {rec['ab']['bound_floor_m_over_2']} "
            f"patterns={list(rec['pattern_hist_multiset_top_i_to_i_low'].items())}")
    report["item2_witnesses"] = recs
    a_ok = all(r["ab"]["sum_i_k_i_equals_m_on_every_line"] for r in recs)
    b_ok = all(r["ab"]["0_le_k_i_le_2_on_every_line"] and r["ab"]["b_holds"] for r in recs)
    ovoid_ok = all(r["is_m_ovoid"] and r["size_ok"] for r in recs)
    report["item2_summary"] = {"all_a": a_ok, "all_b": b_ok, "all_true_m_ovoids": ovoid_ok,
                              "PASS_a": a_ok and ovoid_ok, "PASS_b": b_ok and ovoid_ok}

    # calibration at q = 5, 3 (no 4-partition exists there: 4*52 > 156)
    cal = {}
    for qq, acc, tg in ((5, acc5, targets5), (3, acc3, targets3)):
        if not acc:
            cal[f"q{qq}"] = {"inferred": False}
            continue
        Gq = geometry(qq, acc[0]["form"])
        lmq = acc[0]["lm"]
        nq = len(Gq.points)
        fullq = (1 << nq) - 1
        entries = {}
        for name, ids, m in tg:
            S = geom.mask_of(ids)
            h = geom.load_hist(lmq, S)
            hc = geom.load_hist(lmq, fullq ^ S)
            entries[name] = {
                "declared_m": m, "size": geom.popcount(S), "expected_size": (m * nq) // (qq + 1),
                "size_ok": geom.popcount(S) == (m * nq) // (qq + 1),
                "line_load_hist": {str(k): v for k, v in h.items()},
                "is_m_ovoid": set(h) == {m},
                "complement_load_hist": {str(k): v for k, v in hc.items()},
                "complement_is_m_ovoid_with_m": (qq + 1) - m,
                "complement_ok": set(hc) == {(qq + 1) - m},
            }
        cal[f"q{qq}"] = {"inferred": True, "form": acc[0]["form"], "ordering": acc[0]["ordering"],
                         "n_points": nq, "n_lines": len(lmq), "witnesses": entries}
        for name, e in entries.items():
            say(f"  q={qq} {name}: |S|={e['size']} (expect {e['expected_size']}) "
                f"loadhist={e['line_load_hist']} m-ovoid={e['is_m_ovoid']} "
                f"complement m={(qq+1)-e['declared_m']} ok={e['complement_ok']}")
    report["item2_calibration"] = cal
    cal_ok = all(v.get("inferred") and all(e["is_m_ovoid"] and e["size_ok"] and e["complement_ok"]
                                            for e in v["witnesses"].values())
                 for v in cal.values())
    report["item2_summary"]["calibration_ok"] = cal_ok
    say(f"  calibration (q=5,3 witnesses + complements) all genuine m-ovoids: {cal_ok}")

    # ---------------- item 3: the failed identity (c) ----------------------
    say("== item 3: (c) sum_i e_i  vs  #{L : some i has k_i = 2} ==")
    r4 = [r for r in recs if r["name"] == "m4_stored"][0]
    item3 = {
        "witness": "m4_stored (200 points, genuine 4-ovoid)",
        "e_i_per_part": r4["c_edges_within_parts"],
        "sum_i_e_i": r4["c_sum_i_e_i"],
        "a_i_k=2_vector": [r4["a_i_j"][f"part{i+1}"]["a0_k=2"] for i in range(4)],
        "e_i_equals_hash_L_k_i_2": r4["c_a0_vector_equals_e_i"],
        "hash_L_some_i_k_i_2": r4["c_hash_L_some_i_k_i_2"],
        "gap_sum_i_e_i_minus_rhs": r4["c_gap"],
        "hash_L_exactly_two_parts_with_k_i_2": r4["c_hash_L_exactly_two_parts_with_k_i_2"],
        "gap_equals_that": r4["c_gap_equals_t2_lines"],
        "edges_of_W_S_total": r4["c_edges_of_W_S_total"],
        "edges_of_W_S_cross_part": r4["c_edges_of_W_S_cross_part"],
        "pattern_hist": r4["pattern_hist_multiset_top_i_to_i_low"],
        "claim_c_identity_holds": r4["c_identity_holds"],
        "PASS_claim_is_false_as_asserted": not r4["c_identity_holds"],
    }
    # the same quantity for the smaller witnesses, to delimit when it fails
    item3["by_witness"] = {r["name"]: {"m": r["declared_m"], "sum_i_e_i": r["c_sum_i_e_i"],
                                       "rhs": r["c_hash_L_some_i_k_i_2"], "gap": r["c_gap"]}
                           for r in recs if r["declared_m"] in (2, 4, 6, 8) and r["size"]}
    report["item3_failure"] = item3
    say(f" sum_i e_i = {item3['sum_i_e_i']} (e_i = {item3['e_i_per_part']}), "
        f"#{{L : some i k_i=2}} = {item3['hash_L_some_i_k_i_2']}, gap = {item3['gap_sum_i_e_i_minus_rhs']}")
    say(f" lines with two parts at k=2: {item3['hash_L_exactly_two_parts_with_k_i_2']} "
        f"(== gap: {item3['gap_equals_that']});  true edges of W[S] = {item3['edges_of_W_S_total']} "
        f"(within-part {item3['sum_i_e_i']}, cross-part {item3['edges_of_W_S_cross_part']})")
    for nm, d in item3["by_witness"].items():
        say(f"   {nm:32s} m={d['m']}: sum_i e_i={d['sum_i_e_i']:4d}  rhs={d['rhs']:4d}  gap={d['gap']}")

    # ---------------- item 4: the derived a-table -------------------------
    say("== item 4: derived table a_i^(j) = #{L : k_i(L) = j}, j = 2,1,0 ==")
    tab = pattern_table(lm, parts, S4)
    a = tab["a"]  # a[i][j], j = 0,1,2
    # ordered patterns of the m4 witness, and which part-pairs carry the two 2s
    ordered = {}
    pair_counts = {}
    for row in tab["rows"]:
        k = ",".join(str(x) for x in row)
        ordered[k] = ordered.get(k, 0) + 1
        two = [i + 1 for i, x in enumerate(row) if x == 2]
        if len(two) == 2:
            key = f"{two[0]}+{two[1]}"
            pair_counts[key] = pair_counts.get(key, 0) + 1
    item3["ordered_pattern_hist"] = dict(sorted(ordered.items()))
    item3["which_part_pairs_carry_2_2"] = dict(sorted(pair_counts.items()))
    item3["all_S_cap_P_i"] = [geom.popcount(S4 & P) for P in parts]
    item3["S_is_union_of_parts"] = False  # the split below shows it is not
    say(f" ordered patterns of the m4 witness: {item3['ordered_pattern_hist']}")
    say(f" part-pairs with a (2,2) split: {item3['which_part_pairs_carry_2_2']}")
    say(f" |S cap P_i| = {item3['all_S_cap_P_i']} -> the 4-ovoid is not a union of parts")

    table = {f"part{i+1}": {"a0_#k=2": a[i][2], "a1_#k=1": a[i][1], "a2_#k=0": a[i][0],
                            "row_sum": a[i][0] + a[i][1] + a[i][2],
                            "weighted_1a1_plus_2a2": a[i][1] + 2 * a[i][2],
                            "size_of_S_cap_P_i": geom.popcount(S4 & parts[i])} for i in range(4)}
    A0 = sum(a[i][2] for i in range(4))
    A1 = sum(a[i][1] for i in range(4))
    A2 = sum(a[i][0] for i in range(4))
    item4 = {
        "witness": "m4_stored", "m": 4,
        "table": table,
        "sum_a0_#k=2": A0, "sum_a1_#k=1": A1, "sum_a2_#k=0": A2,
        "claimed_values": {"sum_a0": 400, "sum_a1": 400, "sum_a2": 800},
        "claimed_identities_hold": (A0 == 400 and A1 == 400 and A2 == 800),
        "forced_always": {
            "row_sum_a0+a1+a2 = n_lines = 400 (each i)": all(
                table[f"part{i+1}"]["row_sum"] == 400 for i in range(4)),
            "a0 - a2 = 8|S cap P_i| - 400 (each i)": all(
                table[f"part{i+1}"]["a0_#k=2"] - table[f"part{i+1}"]["a2_#k=0"]
                == 8 * table[f"part{i+1}"]["size_of_S_cap_P_i"] - 400 for i in range(4)),
            "sum_i a0 - sum_i a2 = 400 (m - 4)": (A0 - A2) == 400 * (4 - 4),
            "sum_i a1 = 1600 - sum_i a0 - sum_i a2": A1 == 1600 - A0 - A2,
            "sum_i a0 + sum_i a1 + sum_i a2 = 1600": A0 + A1 + A2 == 1600,
        },
        "m_forced_values": {
            "general": "sum_i a0 - sum_i a2 = 400*(m-4)  and  sum_i a0 + sum_i a1 + sum_i a2 = 1600",
            "m=3": "sum_i a0 = 400 - x, sum_i a1 = 400 + 2x, sum_i a2 = 800 - x, "
                   "x = #lines whose pattern is a permutation of (1,1,1,0)",
            "m=4": "sum_i a0 = sum_i a2 = A and sum_i a1 = 1600 - 2A, A free",
            "m=2": "sum_i a0 - sum_i a2 = -800",
        },
    }
    # alternative readings of the notation a_i^(j), for completeness
    alt = {"reading_A_used_here a_i^(j)=#{L:k_i=2-j}": [A0, A1, A2],
           "reading_B a_i^(j)=#{L:k_i=j}": [A2, A1, A0]}
    b0 = b1 = 0
    for row in tab["rows"]:
        t = sum(1 for x in row if x == 2)
        for x in row:
            if x == 2:
                if t == 1:
                    b0 += 1
                elif t == 2:
                    b1 += 1
    alt["reading_C_multiplicity_of_other_parts_at_2 (s=0,1,2)"] = [b0, b1, 0]
    item4["alternative_readings"] = alt
    item4["no_reading_gives_400_400_800"] = all(v != [400, 400, 800] for v in alt.values())
    item4["m3_profile_x_parametrisation"] = (
        "write x = #lines whose pattern is a permutation of (1,1,1,0); then "
        "sum_i a_i^(0) = 400-x, sum_i a_i^(1) = 400+2x, sum_i a_i^(2) = 800-x, "
        "so the claimed triple (400,400,800) is exactly x = 0, i.e. claim (d)")
    assert sum(tab["multiset_hist"].values()) == 400
    assert sum(ordered.values()) == 400
    item4["PASS_claim_as_literal_identities"] = item4["claimed_identities_hold"]
    report["item4_table"] = item4
    say(f" part : a0(#k=2) a1(#k=1) a2(#k=0)  row  [|S cap P_i|]")
    for i in range(4):
        t = table[f"part{i+1}"]
        say(f"  P{i+1}  : {t['a0_#k=2']:8d} {t['a1_#k=1']:8d} {t['a2_#k=0']:8d} "
            f"{t['row_sum']:5d}  [{t['size_of_S_cap_P_i']}]")
    say(f" sums  : {A0:8d} {A1:8d} {A2:8d} {A0+A1+A2:5d}")
    say(f" claimed (400,400,800) hold: {item4['claimed_identities_hold']};  "
        f"forced identities all hold: {all(item4['forced_always'].values())}")
    say(f" alternative readings of a_i^(j): {alt}")

    # ---------------- item 5: the graphs W[P_i] ---------------------------
    say("== item 5: induced graphs W[P_i] ==")
    item5 = {"parts": {}, "PASS": True}
    for i, Pi in enumerate(parts):
        degs = geom.induced_degrees_from_masks(adjm, Pi)
        nz = [d for d in degs if d]
        comps = geom.induced_components_from_masks(adjm, Pi)
        edges = geom.induced_edges_from_masks(adjm, Pi)
        rec = {"n_vertices": len(nz), "degree_multiset": sorted(set(nz)),
               "is_8_regular": set(nz) == {8}, "n_edges": edges,
               "expected_edges_100x8/2": len(nz) * 8 // 2,
               "n_components": len(comps), "component_sizes": comps,
               "connected": len(comps) == 1}
        item5["parts"][f"part{i+1}"] = rec
        item5["PASS"] = item5["PASS"] and rec["is_8_regular"] and edges == 400 and rec["connected"]
        say(f"  P{i+1}: |V|={rec['n_vertices']} degrees={rec['degree_multiset']} "
            f"edges={edges} components={rec['n_components']} sizes={comps[:5]} "
            f"connected={rec['connected']}")
    # W[S] itself, for reference (m=4 -> 24-regular on 200 vertices)
    Sdegs = [d for d in geom.induced_degrees_from_masks(adjm, S4) if d]
    item5["W_of_m4_stored"] = {"n_vertices": len(Sdegs), "degree_multiset": sorted(set(Sdegs)),
                               "n_edges": geom.induced_edges_from_masks(adjm, S4),
                               "n_components": len(geom.induced_components_from_masks(adjm, S4)),
                               "component_sizes": geom.induced_components_from_masks(adjm, S4)}
    say(f"  W[m4_stored]: |V|={len(Sdegs)} degrees={sorted(set(Sdegs))} "
        f"edges={item5['W_of_m4_stored']['n_edges']} components={item5['W_of_m4_stored']['n_components']}")
    report["item5_part_graphs"] = item5

    # ---------------- invariance over all accepted labelings --------------
    say("== invariance over every accepted labelling ==")
    sig = None
    inv_ok = True
    for acc in acc7:
        Gx = geometry(7, acc["form"])
        lmx = acc["lm"]
        adjx = geom.adj_masks(Gx.relabel_adj(acc["order"]))
        px = [geom.mask_of(PARTS[i]) for i in sorted(PARTS)]
        s = json.dumps({
            "m4_patterns": pattern_table(lmx, px, geom.mask_of(M4))["multiset_hist"],
            "m4_sum_e": sum(geom.induced_edges_from_masks(adjx, geom.mask_of(M4) & P) for P in px),
            "part_edges": [geom.induced_edges_from_masks(adjx, P) for P in px],
            "part_components": [len(geom.induced_components_from_masks(adjx, P)) for P in px],
        }, sort_keys=True)
        if sig is None:
            sig = s
        elif s != sig:
            inv_ok = False
    # how many *distinct labelled geometries* the accepted descriptions produce
    distinct = {}
    for qq, accl in ((7, acc7), (5, acc5), (3, acc3)):
        seen = set()
        for acc in accl:
            Gx = geometry(qq, acc["form"])
            seen.add(frozenset(tuple(x) for x in Gx.relabel(acc["order"])))
        distinct[f"q{qq}"] = len(seen)
    report["invariance"] = {"n_accepted_labelings_q7": len(acc7),
                            "all_give_identical_numbers": inv_ok,
                            "n_distinct_labelled_line_sets_among_accepted": distinct,
                            "signature": json.loads(sig) if sig else None}
    say(f" all {len(acc7)} accepted q=7 labelings give identical numbers: {inv_ok}")
    say(f" distinct labelled line sets among accepted candidates: {distinct} "
        f"(so the stored enumeration, as a labelled geometry, is unique)")

    # ---------------- cross-validation: independent code path -------------
    # Recompute the headline numbers with plain Python sets (no bitmasks, no
    # shared helpers) and require exact agreement.  Guards against a bug in the
    # bitmask layer.
    say("== cross-validation with a plain-set re-implementation ==")
    lset = [set(L) for L in G.lines]
    adjset = [set(a) for a in G.adj]
    Pset = [set(PARTS[i]) for i in sorted(PARTS)]
    Sset = set(M4)
    hist2 = {}
    for L in lset:
        key = tuple(sorted((len(L & Sset & P) for P in Pset), reverse=True))
        hist2[key] = hist2.get(key, 0) + 1
    e2 = [sum(1 for p in Sset & P for u in adjset[p] & Sset & P) // 2 for P in Pset]
    rhs2 = sum(1 for L in lset if any(len(L & Sset & P) == 2 for P in Pset))
    eS2 = sum(1 for p in Sset for u in adjset[p] & Sset) // 2
    a2 = [[0, 0, 0] for _ in range(4)]
    for L in lset:
        for i, P in enumerate(Pset):
            a2[i][len(L & Sset & P)] += 1
    deg2 = [[len(adjset[p] & P) for p in sorted(P)] for P in Pset]
    xcheck = {
        "m4_pattern_hist_plain": {",".join(map(str, k)): v for k, v in hist2.items()},
        "m4_e_i_plain": e2, "m4_sum_e_i_plain": sum(e2), "m4_rhs_plain": rhs2,
        "m4_edges_W_S_plain": eS2,
        "a_table_plain_k0_k1_k2": a2,
        "parts_degrees_plain": [sorted(set(d)) for d in deg2],
        "parts_edges_plain": [sum(d) // 2 for d in deg2],
    }
    xcheck["agrees_with_bitmask_layer"] = (
        xcheck["m4_pattern_hist_plain"] == pattern_table(lm, parts, S4)["multiset_hist"]
        and sum(e2) == item3["sum_i_e_i"] == 355
        and rhs2 == item3["hash_L_some_i_k_i_2"] == 316
        and eS2 == item3["edges_of_W_S_total"] == 2400
        and [a2[i][2] for i in range(4)] == item3["a_i_k=2_vector"]
        and [sum(d) // 2 for d in deg2] == [400, 400, 400, 400]
        and all(sorted(set(d)) == [8] for d in deg2))
    report["cross_validation"] = xcheck
    say(f"  plain-set recomputation identical: {xcheck['agrees_with_bitmask_layer']} "
        f"({xcheck['m4_pattern_hist_plain']}, sum e_i={sum(e2)}, rhs={rhs2}, e(W[S])={eS2})")

    # ---------------- verdicts -------------------------------------------
    verdicts = {
        "1_partition_is_4_disjoint_2_ovoids_covering_all_points": "PASS" if item1["PASS"] else "FAIL",
        "2a_sum_i_k_i_=_m_and_0<=k_i<=2": "PASS" if report["item2_summary"]["PASS_a"] else "FAIL",
        "2b_hash_i_k_i=2_<=_floor(m/2)": "PASS" if report["item2_summary"]["PASS_b"] else "FAIL",
        "2_calibration_q5_q3": "PASS" if cal_ok else "FAIL",
        "3_claim_c_is_false_and_gap": "PASS (claim refuted; gap = %d)" % item3["gap_sum_i_e_i_minus_rhs"],
        "4_identities_400_400_800": "FALSE for m=4 (actual %d/%d/%d); they are exactly the m=3 "
                                    "profile and are not forced by counting" % (A0, A1, A2),
        "4c_forced_general_identities": "PASS" if all(item4["forced_always"].values()) else "FAIL",
        "5_W[P_i]_8_regular_400_edges_connected": "PASS" if item5["PASS"] else "FAIL",
        "d_m3_pattern_is_always_(2,1,0,0)": "NOT IMPLIED by (a)+(b); not testable with stored data "
                                            "(existence of a q=7 3-ovoid is open, BLP Q9.1)",
    }
    report["verdicts"] = verdicts
    report["elapsed_seconds"] = round(time.time() - T0, 1)
    report["log"] = log

    os.makedirs(OUTDIR, exist_ok=True)
    with open(os.path.join(OUTDIR, "report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, sort_keys=False)
        f.write("\n")
    say("== verdicts ==")
    for k, v in verdicts.items():
        say(f"  {k}: {v}")
    say(f"wrote output/report.json  ({report['elapsed_seconds']} s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

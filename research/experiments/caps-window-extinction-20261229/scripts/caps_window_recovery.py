#!/usr/bin/env python3
"""CAPS_q counting-class window extinction tables (fast lane, 2026-12-29).

Recovers the pre-reset CAPS calibration table (lost to a sandbox env reset on
2026-12-29; pre-reset numbers are recorded in
research/log/2026-12-29-1715z-fast-lane-fixed-width-sa-negatives.md) and adds
the new result: full open-window extinction tables for the (4,5) stabilization
race M_{4,5} in {21} u [24,138], plus (5,5)/(5,6) window restatements of the
K1693 frontier dead lists.

Method (profile-only rigorous exclusion, mechanism of K1693/K1694):
  A row-deficient maximal safe config (witness) on w x m (q-point) with row
  profile r has every empty cell of each deficient row (r_i <= q-2) on a
  blocking curve (exactly q-1 stones). Blockings have pairwise distinct
  (q-1)-subsets; a circle meets a row in <= 2 points, a non-horizontal line
  in <= 1; horizontal (q-1)-subsets are exactly the saturated rows' stone sets
  (rows have <= q-1 stones by safety) and cover no deficient-row cell. Hence
    d*m - sum_{i in D} r_i <= CAPS_q(r),   d = |D|,
    B_q(r) = (CAPS_q(r) + sum_{i in D} r_i) // d,
  and a witness with profile r at width m requires m <= B_q(r).
  Closed form (K1694 C1), t = q-1, h = #{r_j = t}:
    CAPS_q(r) = sum_{i in D} [ 2*C(k-r_i, t) + r_i*C(k-r_i, t-1) - 2*h ].

Three implementations, all must agree:
  A: closed form (above).
  B: occupancy-vector enumeration (sum over row-occupancy vectors of the
     (q-1)-subset, weighted by prod C(r_i, a_i), horizontal excluded).
  C: labeled (q-1)-subset enumeration (ground truth), run when C(k, t) <= 60000.

Fail-closed: any gate failure exits 1 and writes no output.
"""

import json
import os
import sys
from math import comb
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
PUB_PATH = os.path.join(HERE, "..", "input", "published_k1693.json")
OUT_PATH = os.path.join(HERE, "..", "output", "caps_window_recovery.json")
LABELED_LIMIT = 60000


def profiles(w, q):
    """All canonical (ascending) row profiles of length w with entries 0..q-1
    and at least one deficient row (r_i <= q-2). Full profile excluded."""
    t = q - 1
    out = []

    def rec(prefix, maxv, left):
        if left == 0:
            p = tuple(reversed(prefix))  # ascending, matching published canonical form
            if p != (t,) * w:
                out.append(p)
            return
        for v in range(min(maxv, t) + 1):
            rec(prefix + [v], v, left - 1)

    rec([], t, w)
    return out  # ascending tuples


def deficient(p, q):
    t = q - 1
    return [r for r in p if r <= t - 1]


def caps_closed(p, q):
    t = q - 1
    k = sum(p)
    D = deficient(p, q)
    h = sum(1 for r in p if r == t)
    caps = 0
    for ri in D:
        caps += 2 * comb(k - ri, t) + ri * comb(k - ri, t - 1) - 2 * h
    return caps


def caps_occ(p, q):
    t = q - 1
    w = len(p)
    Dset = set(i for i in range(w) if p[i] <= t - 1)
    total = 0

    def rec(i, rem, weight, contrib, occ):
        nonlocal total
        if i == w:
            if rem == 0:
                # horizontal (q-1)-subset: all t stones in one row j.
                # only possible when r_j == t (saturated); excluded.
                if any(x == t for x in occ):
                    return
                total += weight * contrib
            return
        for a in range(0, min(p[i], rem) + 1):
            c = contrib
            if i in Dset:
                if a == 0:
                    c += 2
                elif a == 1:
                    c += 1
            rec(i + 1, rem - a, weight * comb(p[i], a), c, occ + [a])

    rec(0, t, 1, 0, [])
    return total


def caps_labeled(p, q):
    t = q - 1
    k = sum(p)
    w = len(p)
    row_of = []
    for i, r in enumerate(p):
        row_of.extend([i] * r)
    Dset = set(i for i in range(w) if p[i] <= t - 1)
    total = 0
    for sub in combinations(range(k), t):
        u = [0] * w
        for s in sub:
            u[row_of[s]] += 1
        # horizontal?
        if any(x == t for x in u):
            continue
        c = 0
        for i in Dset:
            c += max(0, 2 - u[i])
        total += c
    return total


def class_row(p, q):
    """(profile, k, B, caps, d) with implementation cross-checks."""
    t = q - 1
    k = sum(p)
    D = deficient(p, q)
    d = len(D)
    caps_a = caps_closed(p, q)
    caps_b = caps_occ(p, q)
    if caps_a != caps_b:
        raise AssertionError("A!=B for %r q=%d: %d vs %d" % (p, q, caps_a, caps_b))
    labeled_ok = False
    if comb(k, t) <= LABELED_LIMIT:
        caps_c = caps_labeled(p, q)
        if caps_c != caps_a:
            raise AssertionError("A!=C for %r q=%d: %d vs %d" % (p, q, caps_a, caps_c))
        labeled_ok = True
    b = (caps_a + sum(D)) // d
    return (list(p), k, b, caps_a, d), labeled_ok


def build_table(w, q):
    rows = []
    labeled_checked = 0
    for p in profiles(w, q):
        row, lok = class_row(p, q)
        rows.append(row)
        labeled_checked += 1 if lok else 0
    return rows, labeled_checked


def main():
    gates = {}
    ok = True

    def gate(name, cond, detail):
        nonlocal ok
        gates[name] = {"pass": bool(cond), "detail": detail}
        if not cond:
            ok = False

    # ---------- G1: q=4 top B, w=3..7 (K1202/K1207 published values) ----------
    expected_top = {3: 68, 4: 236, 5: 566, 6: 1112, 7: 1928}
    g1 = {}
    for w in range(3, 8):
        rows, _ = build_table(w, 4)
        top = max(r[2] for r in rows)
        g1["w%d" % w] = {"computed": top, "expected": expected_top[w]}
        if top != expected_top[w]:
            ok = False
    gates["G1_q4_topB"] = {"pass": all(v["computed"] == v["expected"] for v in g1.values()), "detail": g1}

    # ---------- G2: (4,4) alive at m=35 == 15 (K1207 via K1693 calibration) ----------
    rows44, _ = build_table(4, 4)
    alive35 = sum(1 for r in rows44 if r[2] >= 35)
    gate("G2_w4q4_alive_at_35", alive35 == 35 - 20, {"computed": alive35, "expected": 15})

    # ---------- G3: bit-exact regression vs K1693 published JSON ----------
    pub = json.load(open(PUB_PATH))
    g3 = {}
    for key, exp_count, exp_top in (("w4_q5", 69, 1647), ("w5_q5", 125, 5315), ("w5_q6", 251, 50384)):
        w, q = {"w4_q5": (4, 5), "w5_q5": (5, 5), "w5_q6": (5, 6)}[key]
        rows, _ = build_table(w, q)
        mine = {tuple(r[0]): r for r in rows}
        pubrows = {tuple(pr[0]): pr for pr in pub["rows"][key]}
        match = len(rows) == exp_count and len(pubrows) == exp_count
        diffs = []
        for prof, pr in pubrows.items():
            mr = mine.get(prof)
            if mr is None:
                match = False
                diffs.append([list(prof), "missing"])
                continue
            if list(pr[1:]) != list(mr[1:]):
                match = False
                diffs.append([list(prof), "pub=%r mine=%r" % (pr[1:], mr[1:])])
        top = max(r[2] for r in rows)
        match = match and top == exp_top
        g3[key] = {"classes": len(rows), "expected": exp_count, "topB": top, "expected_topB": exp_top, "row_mismatches": diffs[:5], "match": match}
        if not match:
            ok = False
    gates["G3_bitexact_vs_K1693"] = {"pass": all(v["match"] for v in g3.values()), "detail": g3}

    # ---------- G4: K1694 w=6 frontier dead counts ----------
    g4 = {}
    for (w, q, m, exp_total, exp_dead) in ((6, 5, 31, 209, 27), (6, 6, 26, 461, 32), (6, 7, 23, 923, 43)):
        rows, _ = build_table(w, q)
        dead = sum(1 for r in rows if r[2] < m)
        g4["(w%d,q%d)@%d" % (w, q, m)] = {"classes": len(rows), "expected_classes": exp_total, "dead": dead, "expected_dead": exp_dead}
        if len(rows) != exp_total or dead != exp_dead:
            ok = False
    gates["G4_K1694_w6_frontiers"] = {"pass": True, "detail": g4}
    # recompute pass flag from details
    gates["G4_K1694_w6_frontiers"]["pass"] = all(v["classes"] == v["expected_classes"] and v["dead"] == v["expected_dead"] for v in g4.values())
    if not gates["G4_K1694_w6_frontiers"]["pass"]:
        ok = False

    # ---------- G5: implementation cross-check coverage (A vs B all, A vs C labeled) ----------
    # (asserts already ran inside build_table; collect coverage numbers)
    g5 = {}
    for (w, q) in ((4, 5), (5, 5), (5, 6), (6, 5), (6, 6), (6, 7)):
        rows, lab = build_table(w, q)
        g5["(w%d,q%d)" % (w, q)] = {"classes": len(rows), "A_vs_B_all": True, "A_vs_C_labeled": lab, "labeled_limit": LABELED_LIMIT}
    gates["G5_impl_cross"] = {"pass": True, "detail": g5}

    # ---------- windows ----------
    def window(w, q, m_lo, m_hi, label, pub_dead_key=None):
        rows, _ = build_table(w, q)
        bvals = sorted(r[2] for r in rows)
        permanent = [r for r in rows if r[2] < m_lo]
        alive_hi = [r for r in rows if r[2] >= m_hi]
        dead_lo = sum(1 for r in rows if r[2] < m_lo)
        dead_hi = sum(1 for r in rows if r[2] < m_hi)
        kmin_lo = min((r[1] for r in rows if r[2] >= m_lo), default=None)
        kmin_hi = min((r[1] for r in rows if r[2] >= m_hi), default=None)
        out = {
            "window": [m_lo, m_hi],
            "classes_total": len(rows),
            "permanent_dead": {"count": len(permanent), "max_B": max((r[2] for r in permanent), default=None),
                               "max_k": max((r[1] for r in permanent), default=None),
                               "list": [[r[0], r[1], r[2]] for r in permanent]},
            "dead_at_m_lo": dead_lo,
            "dead_at_m_hi": dead_hi,
            "alive_at_m_hi": {"count": len(alive_hi), "min_k": kmin_hi,
                              "list": [[r[0], r[1], r[2]] for r in alive_hi]},
            "witness_k_lower_bound_at_m_lo": kmin_lo,
            "witness_k_lower_bound_at_m_hi": kmin_hi,
            "b_values_sorted": bvals,
        }
        # closure vs published frontier dead list if provided
        if pub_dead_key is not None:
            pub_dead = {tuple(d["profile"]): d["B"] for d in pub["frontiers"][pub_dead_key]["dead_list"]}
            mine_dead = {tuple(r[0]): r[2] for r in permanent}
            out["closure_vs_published_frontier"] = {
                "published_dead": len(pub_dead), "mine_permanent": len(mine_dead),
                "identical": pub_dead == mine_dead}
            if pub_dead != mine_dead:
                out["closure_vs_published_frontier"]["diff"] = [
                    [list(k), pub_dead.get(k), mine_dead.get(k)]
                    for k in set(pub_dead) ^ set(mine_dead)][:10]
        return out

    windows = {}
    # (4,5): witness band m=5..20 (K1501), witness-free {21,22,23} (K0857/K1197/K2528),
    # U_{4,5}=138 (K1789, sharpening K0318). Open window [24,138].
    windows["(4,5) [24,138]"] = window(4, 5, 24, 138, "(4,5)")
    # (5,5): witness at m=27 (K0833), U_{5,5}=331 (K1789 new q=5 table).
    windows["(5,5) [28,331]"] = window(5, 5, 28, 331, "(5,5)", pub_dead_key="(5,5) frontier 5x28")
    # (5,6): witness at m=22 (K0852), U_{5,6}=249 (K0318, unsharpened by K1789).
    windows["(5,6) [23,249]"] = window(5, 6, 23, 249, "(5,6)", pub_dead_key="(5,6) frontier 5x23")
    # extra closure: (4,5) dead at m=22 must equal K1693's 4x22 frontier list
    rows45, _ = build_table(4, 5)
    pub_dead22 = {tuple(d["profile"]): d["B"] for d in pub["frontiers"]["(4,5) frontier 4x22"]["dead_list"]}
    mine_dead22 = {tuple(r[0]): r[2] for r in rows45 if r[2] < 22}
    gates["G6_frontier_closure"] = {
        "pass": pub_dead22 == mine_dead22
        and windows["(5,5) [28,331]"].get("closure_vs_published_frontier", {}).get("identical")
        and windows["(5,6) [23,249]"].get("closure_vs_published_frontier", {}).get("identical"),
        "detail": {
            "(4,5)@22": {"published": len(pub_dead22), "mine": len(mine_dead22), "identical": pub_dead22 == mine_dead22},
            "(5,5)@28": windows["(5,5) [28,331]"]["closure_vs_published_frontier"],
            "(5,6)@23": windows["(5,6) [23,249]"]["closure_vs_published_frontier"],
        },
    }
    if not gates["G6_frontier_closure"]["pass"]:
        ok = False

    # ---------- fail-closed ----------
    if not ok:
        print("GATE FAILURE — no output written")
        print(json.dumps(gates, indent=1))
        sys.exit(1)

    result = {
        "meta": {
            "date": "2026-12-29",
            "lane": "fast lane (fixed-width M_{w,q})",
            "recovery_of": "pre-reset CAPS table (env-reset loss, see research/log/2026-12-29-1715z-fast-lane-fixed-width-sa-negatives.md)",
            "mechanism": "K1693 supply-demand / K1694 closed form",
            "calibration_sources": ["K1202/K1207 q=4 top B 68/236/566/1112/1928", "K1693 published 445-class JSON (bit-exact)", "K1694 w=6 frontier dead counts 27/32/43"],
            "claims": "profile-only rigorous exclusion; no absence claims for surviving classes; U bounds are sufficient-condition bounds (K0318/K1789), not true stabilization lengths",
        },
        "gates": gates,
        "windows": windows,
    }
    with open(OUT_PATH, "w") as f:
        json.dump(result, f, indent=1)
    print("ALL GATES PASS — output:", OUT_PATH)
    # human summary
    for k, v in windows.items():
        print("\n===", k, "===")
        print(" classes:", v["classes_total"],
              "| permanent dead (B < m_lo):", v["permanent_dead"]["count"],
              "(max B %s, max k %s)" % (v["permanent_dead"]["max_B"], v["permanent_dead"]["max_k"]),
              "| dead at m_hi:", v["dead_at_m_hi"],
              "| alive at m_hi:", v["alive_at_m_hi"]["count"],
              "(min k %s)" % v["alive_at_m_hi"]["min_k"],
              "| witness k >= %s at m_lo, >= %s at m_hi" % (v["witness_k_lower_bound_at_m_lo"], v["witness_k_lower_bound_at_m_hi"]))
        if "closure_vs_published_frontier" in v:
            print(" closure vs published frontier list:", v["closure_vs_published_frontier"])
    sys.exit(0)


if __name__ == "__main__":
    main()


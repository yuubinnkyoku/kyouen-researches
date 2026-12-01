"""Stage driver: structure check, spread construction, m=1 control, m=3 sweeps."""
import json
import os
import sys
import time
import itertools
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as K

OUT = os.path.join(K.HERE, "results")
os.makedirs(OUT, exist_ok=True)

T0 = time.time()
def log(*a):
    print(f"[{time.time()-T0:7.2f}s]", *a, flush=True)

W29 = [1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85, 90,
       95, 99, 103, 108, 112, 113, 123, 125, 131, 141]


def spread_containing(v, lines, forced_line):
    """Exact cover of the points left over after `forced_line` (150 pts -> 25 lines)."""
    rem = set(range(v)) - set(forced_line)
    assert len(rem) == 150
    pt_lines = K.incidence(v, lines)
    chosen = [tuple(sorted(forced_line))]
    used = set(forced_line)
    free = sorted(rem)

    def rec():
        if len(chosen) == 26:
            return True
        # MRV over uncovered points
        best, best_opts = None, None
        for p in free:
            if p in used:
                continue
            opts = [i for i in pt_lines[p]
                    if not (set(lines[i]) & used)]
            if best_opts is None or len(opts) < len(best_opts):
                best, best_opts = p, opts
                if len(opts) <= 1:
                    break
        if not best_opts:
            return False
        for i in best_opts:
            L = lines[i]
            used.update(L)
            chosen.append(tuple(sorted(L)))
            if rec():
                return True
            chosen.pop()
            used.difference_update(L)
        return False

    assert rec(), "no spread through the forced line"
    return chosen


def sweep(sp, extras_list, tag):
    """extras_list: list of (label, extra_point_tuple).  Returns dict of found C."""
    found = {}          # frozenset -> list of provenance labels
    case_log = []
    n_sat_cases = 0
    for label, E in extras_list:
        sols = K.enumerate_transversal_solutions(sp, E)
        if sols:
            n_sat_cases += 1
            for T in sols:
                C = frozenset(T) | frozenset(E)
                assert len(C) == 26 + len(E)
                found.setdefault(C, []).append((label, T))
        case_log.append({"case": label, "extra": list(E), "n_models": len(sols)})
    log(f"{tag}: {len(extras_list)} cases, {n_sat_cases} SAT cases, "
        f"{len(found)} distinct blocking sets")
    return {"tag": tag, "cases": len(extras_list), "sat_cases": n_sat_cases,
            "distinct_sets": [sorted(C) for C in found],
            "n_distinct": len(found), "case_log": case_log}


def main():
    v, lines = K.load_board()
    info = K.check_structure(v, lines)
    log("structure:", info)
    pt_lines = K.incidence(v, lines)

    # ---------------- spreads ----------------
    S0 = K.find_spread(v, lines)
    sp0 = K.Spread(v, lines, S0)
    log("S0 spread built: 26 classes, %d non-spread lines" % len(sp0.nonspread))

    prof29 = K.blocking_profile(W29, lines)
    assert K.covers_all(W29, lines), "W29 is not blocking!"
    four_line = [L for L in lines if len(set(W29) & set(L)) == 4]
    assert len(four_line) == 1, four_line
    S1 = spread_containing(v, lines, four_line[0])
    sp1 = K.Spread(v, lines, S1)
    log("S1 (spread through the 4-point line of W29) built")

    class_sizes = lambda sp, C: sorted(Counter(sp.class_of[p] for p in C).values(),
                                       reverse=True)
    spreads_doc = {
        "S0": {"classes": [list(L) for L in sp0.spread],
               "W29_class_sizes": class_sizes(sp0, W29)},
        "S1": {"classes": [list(L) for L in sp1.spread],
               "forced_4_point_line_of_W29": list(four_line[0]),
               "W29_class_sizes": class_sizes(sp1, W29)},
    }
    log("W29 profile =", prof29, " class sizes S0:", class_sizes(sp0, W29),
        " S1:", class_sizes(sp1, W29))

    # ---------------- TASK 1: m=1 control, all 156 single extras ----------------
    extras1 = [(f"pt{p}", (p,)) for p in range(v)]
    task1_s0 = sweep(sp0, extras1, "task1_m1_S0_all156")
    task1_s1 = sweep(sp1, extras1, "task1_m1_S1_all156")   # independent spread, same control

    # ---------------- TASK 2: m=3, one class with 4 points ----------------
    def within_class_cases(sp):
        cases = []
        for ci, L in enumerate(sp.spread):
            for E in itertools.combinations(sorted(L), 3):
                cases.append((f"class{ci}:{'+'.join(map(str, E))}", E))
        return cases

    c0 = within_class_cases(sp0)
    assert len(c0) == 26 * 20 == 520
    task2_s0 = sweep(sp0, c0, "task2_m3_within_class_S0")
    c1 = within_class_cases(sp1)
    task2_s1 = sweep(sp1, c1, "task2_m3_within_class_S1")

    doc = {
        "board": {"path": K.BOARD, **info},
        "W29_known": {"points": W29, "blocking": True, "profile": prof29,
                      "collinear_pairs": K.collinear_pairs(W29, lines)},
        "spreads": spreads_doc,
        "task1_m1_control": {"S0": task1_s0, "S1": task1_s1},
        "task2_m3_within_class": {"S0": task2_s0, "S1": task2_s1},
    }
    with open(os.path.join(OUT, "census_raw.json"), "w", encoding="utf-8") as f:
        json.dump(doc, f, indent=1)
    log("wrote census_raw.json")
    log("SUMMARY: task1 S0 sat_cases =", task1_s0["sat_cases"],
        " S1 =", task1_s1["sat_cases"])
    log("SUMMARY: task2 S0 distinct =", task2_s0["n_distinct"],
        " S1 distinct =", task2_s1["n_distinct"])


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Cone + frame double counting -> full-board tables for AG(2,q), s=2.

Inputs (out/): cone_ag2q{q}_{impl}{tag}.json (base triangle per board).
For k>=3 every cap contains C(k,3) triangles and AGL(2,q) is transitive on
triangles, so:
  full_count(k,g)   = N3 * cone_count(k,g)   / C(k,3)
  full_maximal(m)  = N3 * cone_maximal(m)   / C(m,3)
with N3 = q^2 (q^2-1)(q^2-q)/6 = number of triangles.
k<=2 is exact and analytic: g(empty)=0, singletons G=1, pairs G=0.
Also cross-checks published values (K1336/K1338/K1354/K1386) and the
uniform-parity law (K1298).
"""
import json, sys, os
from math import comb

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")

def load(path):
    with open(path) as f:
        return json.load(f)

def main():
    final = {}
    ok = True
    # --- pre-registered / published reference values ---
    PREREG = {
        5: {"cone": 57, "maximal": {"5": 600, "6": 1000}, "g2_total": 3000},
        7: {"cone": 993, "maximal": {"6": 271656, "7": 2352, "8": 6174},
            "g2_total": 49392},
        9: {"cone": 21353,
            "maximal": {"6": 357696, "7": 2332800, "8": 2303640, "9": 6480, "10": 23328},
            "g3_total": 466560,
            "mixed": ["5|7.8.9"], "mixed_q9_counts": {"1": 116640, "3": 466560}},
        11: {"cone": 476720,
            "maximal": {"7": 5324000, "8": 329322675, "9": 98227800, "10": 1623820, "11": 14520, "12": 66550},
            "g_totals": {"0": 911430686, "1": 937982441, "2": 955870960, "3": 304532800},
            "total": 3109816887,
            "mixed": ["5|8.9.10", "5|8.9.10.12", "6|7.8.9", "6|8.9", "6|8.9.10", "6|8.9.11", "6|8.9.12"]},
    }
    for q in [5, 7, 9, 11]:
        cone = load(os.path.join(OUT, f"cone_ag2q{q}_py.json"))
        n = q * q
        N3 = n * (n - 1) * (n - q) // 6
        full_kg = {}
        for k, gs in cone["positions_by_k_g"].items():
            k = int(k)
            assert k >= 3
            div = comb(k, 3)
            for g, c in gs.items():
                v = N3 * c
                assert v % div == 0, (q, k, g, v, div)
                full_kg.setdefault(k, {})[g] = v // div
        full_max = {}
        for m, c in cone["cone_maximal_counts"].items():
            m = int(m)
            v = N3 * c
            assert v % comb(m, 3) == 0, (q, m)
            full_max[m] = v // comb(m, 3)
        # k<=2 analytic
        full_kg[0] = {"0": 1}
        full_kg[1] = {"1": n}
        full_kg[2] = {"0": n * (n - 1) // 2}
        g_totals = {}
        total = 0
        for k in sorted(full_kg):
            for g, c in full_kg[k].items():
                g_totals[g] = g_totals.get(g, 0) + c
                total += c
        entry = {
            "N3": N3,
            "cone_size": cone["cone_size"],
            "full_k_g": {str(k): v for k, v in sorted(full_kg.items())},
            "full_maximal_counts": {str(m): v for m, v in sorted(full_max.items())},
            "g_totals": dict(sorted(g_totals.items())),
            "total_positions": total,
            "max_g": cone["max_g"],
            "uniform_parity_violations": cone["uniform_parity_violations"],
            "mixed_signatures": cone["mixed_signatures"],
        }
        final[str(q)] = entry
        # checks
        pr = PREREG[q]
        assert entry["cone_size"] == pr["cone"], (q, "cone", entry["cone_size"])
        assert entry["full_maximal_counts"] == pr["maximal"], (q, "maximal", entry["full_maximal_counts"])
        if "g_totals" in pr:
            assert entry["g_totals"] == pr["g_totals"], (q, "gtotals", entry["g_totals"])
        if "total" in pr:
            assert entry["total_positions"] == pr["total"], (q, "total")
        if "g3_total" in pr:
            assert entry["g_totals"].get("3", 0) == pr["g3_total"], (q, "g3")
        if "g2_total" in pr:
            assert entry["g_totals"].get("2", 0) == pr["g2_total"], (q, "g2")
        if "mixed" in pr:
            assert entry["mixed_signatures"] == sorted(pr["mixed"]), (q, "mixed", entry["mixed_signatures"])
        if "mixed_q9_counts" in pr:
            sig = cone["signature_g"]["5|7.8.9"]
            got = {"1": N3 * sig["1"] // comb(5, 3), "3": N3 * sig["3"] // comb(5, 3)}
            assert got == pr["mixed_q9_counts"], (q, got)
        assert entry["uniform_parity_violations"] == 0, (q, "parity")
        print(f"q={q}: all pre-registered checks PASS "
              f"(cone={entry['cone_size']}, total={total}, g_totals={entry['g_totals']}, "
              f"maximal={entry['full_maximal_counts']}, mixed={entry['mixed_signatures']})")

    # q=5 full-DP cross-check (all caps enumerated directly)
    fd = load(os.path.join(OUT, "full_dp_ag2q5.json"))
    q5 = final["5"]
    fd_kg = fd["positions_by_k_g"]
    assert fd["total_caps"] == sum(int(c) for k in fd_kg.values() for c in k.values())
    assert fd["total_caps"] == q5["total_positions"], (fd["total_caps"], q5["total_positions"])
    for k, gs in q5["full_k_g"].items():
        assert fd_kg.get(k) == gs, (k, fd_kg.get(k), gs)
    assert fd["full_maximal_counts"] == q5["full_maximal_counts"], (fd["full_maximal_counts"], q5["full_maximal_counts"])
    assert fd["uniform_parity_violations"] == 0
    print("q=5: full-board direct enumeration (all caps) matches cone double counting exactly")

    with open(os.path.join(OUT, "final.json"), "w") as f:
        json.dump(final, f, indent=1, sort_keys=True)
    print("wrote final.json")

if __name__ == "__main__":
    main()

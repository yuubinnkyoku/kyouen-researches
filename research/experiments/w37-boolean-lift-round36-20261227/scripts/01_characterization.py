#!/usr/bin/env python3
"""Exact finite characterization of point degree d in {0..8} by (e1,e2,e4) mod 2.

Also checks every tracked literal known1428 and known10080 2-cover, and
enumerates which conjunctions of constraints (with / without sum x = 100)
are exact.  Writes results/characterization.json.
"""
from __future__ import annotations
import itertools, json, math, sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402
import numpy as np  # noqa: E402

OUT = HERE / "results"
OUT.mkdir(exist_ok=True)


def elem(vals, k):
    """Elementary symmetric polynomial e_k modulo 2."""
    s = 0
    for c in itertools.combinations(vals, k):
        p = 1
        for v in c:
            p &= v
        s ^= p
    return s


def main():
    # 1. Local exhaustive check: all 2^8 assignments of the eight incident bits.
    by_deg_tuple = defaultdict(Counter)
    tuple_deg = defaultdict(set)
    for bits in itertools.product((0, 1), repeat=8):
        d = sum(bits)
        t = (elem(bits, 1), elem(bits, 2), elem(bits, 4))
        # cross-check against binomial coefficients C(d,k) mod 2
        assert t == (math.comb(d, 1) % 2, math.comb(d, 2) % 2, math.comb(d, 4) % 2)
        by_deg_tuple[d][t] += 1
        tuple_deg[t].add(d)
    table = []
    for d in range(9):
        assert len(by_deg_tuple[d]) == 1
        t, cnt = next(iter(by_deg_tuple[d].items()))
        table.append({"d": d, "e1": t[0], "e2": t[1], "e4": t[2], "assignments": cnt,
                      "C(d,1)%2": t[0], "C(d,2)%2": t[1], "C(d,4)%2": t[2],
                      "satisfies_e1=0_e2=1_e4=0": t == (0, 1, 0)})
    assert {d for d, t in ((row["d"], (row["e1"], row["e2"], row["e4"])) for row in table)
            if t == (0, 1, 0)} == {2}
    assert sum(r["assignments"] for r in table) == 256

    # 2. Feasible degree-count patterns under sum_p d_p = 800 (equivalent to sum x=100)
    #    and under no weight.  DP over (number of points, sum of degrees).
    constraints = {
        "none": lambda t: True,
        "e1=0": lambda t: t[0] == 0,
        "e2=1": lambda t: t[1] == 1,
        "e4=0": lambda t: t[2] == 0,
        "e1=0&e2=1": lambda t: t[0] == 0 and t[1] == 1,
        "e1=0&e4=0": lambda t: t[0] == 0 and t[2] == 0,
        "e2=1&e4=0": lambda t: t[1] == 1 and t[2] == 0,
        "e1=0&e2=1&e4=0": lambda t: t == (0, 1, 0),
    }
    redundancies = {}
    for name, pred in constraints.items():
        allowed = [d for d in range(9) if pred(next(iter(by_deg_tuple[d])))]
        # Reachable degree sums at each point count.
        # State: bitset of reachable sums (max 8*400=3200).
        sums = 1  # bit 0
        for _ in range(400):
            nxt = 0
            for d in allowed:
                nxt |= sums << d
            sums = nxt & ((1 << 3201) - 1)
        with_w = bool((sums >> 800) & 1)
        # Without weight: non-2cover exists iff some reachable total from a set including degree != 2.
        non2_without_weight = None
        if len(allowed) > 1:
            # construct reachable sums using only points; drop all-2 case total 800.
            reachable = [s for s in range(3201) if (sums >> s) & 1]
            non2_without_weight = any(s != 800 for s in reachable)
        else:
            non2_without_weight = allowed != [2]
        # With weight: is there reachable total 800 with at least one degree != 2?
        witnesses_with_w = []
        if 2 in allowed and with_w:
            # DP for non-2 counts at sum 800, reconstruct one.
            # Counts c_d for at least one d!=2, sum c=400, sum d*c_d=800.
            # brute-force small DP over degrees excluding one witness d!=2
            for wd in allowed:
                if wd == 2:
                    continue
                # use one wd point, choose 399 other points from allowed with sum 800-wd
                s = 1
                for _ in range(399):
                    nxt = 0
                    for d in allowed:
                        nxt |= s << d
                    s = nxt & ((1 << 3201) - 1)
                target = 800 - wd
                if target >= 0 and ((s >> target) & 1):
                    witnesses_with_w.append(wd)
        exact_with_w = with_w and not witnesses_with_w
        exact_no_w = allowed == [2]
        redundancies[name] = {
            "allowed_degrees": allowed,
            "exact_without_weight": exact_no_w,
            "sum800_reachable_with_weight": with_w,
            "non2_patterns_at_sum800": witnesses_with_w,
            "exact_with_weight100": exact_with_w,
        }

    # 3. Geometry and all known covers.
    g = wplane.build(7)
    lines = [tuple(sorted(L)) for L in g["iso_lines"]]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    pt_lines = [[] for _ in range(400)]
    for l, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(l)
    assert all(len(v) == 8 for v in pt_lines)
    N = np.zeros((400, 400), dtype=np.int8)
    for p in range(400):
        for l in pt_lines[p]:
            N[p, l] = 1
    Ntr = np.load(ROOT / "research/experiments/w37-bminus-round24-20261227/out/N.npy")
    assert np.array_equal(N, Ntr), "geometry incidence differs from tracked N.npy"

    def fingerprint(mask):
        """Return counts of point tuples and violations by point."""
        bad = []
        tuples = Counter()
        loads = [0] * 400
        m = mask
        while m:
            b = m & -m
            l = b.bit_length() - 1
            m ^= b
            for p in lines[l]:
                loads[p] += 1
        for p in range(400):
            row = table[loads[p]]
            t = (row["e1"], row["e2"], row["e4"])
            tuples[t] += 1
            if t != (0, 1, 0):
                bad.append((p, loads[p], t))
        return loads, tuples, bad

    K1428 = [int(h.strip(), 16) for h in
             (ROOT / "research/experiments/w37-orbit-flips-round27-20261227/out/known1428_hex.txt").read_text().splitlines()
             if h.strip()]
    ORB = json.loads((ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json").read_text())
    K10080 = [int(h, 16) for h in ORB["mask_hex"]]
    Y0 = sum(1 << int(l) for l in json.load(open(
        ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"))["solution"])
    assert len(K1428) == len(set(K1428)) == 1428
    assert len(K10080) == len(set(K10080)) == 10080
    known_stats = {}
    for name, masks in [("known1428", K1428), ("known10080", K10080), ("Y0", [Y0])]:
        hist = Counter()
        bad_total = 0
        size_bad = 0
        for m in masks:
            loads, tuples, bad = fingerprint(m)
            hist[tuple(sorted(tuples.items()))] += 1
            bad_total += len(bad)
            if m.bit_count() != 100 or not all(v == 2 for v in loads):
                size_bad += 1
        assert bad_total == 0 and size_bad == 0
        known_stats[name] = {"count": len(masks), "distinct": len(set(masks)),
                             "bitcounts": dict(Counter(m.bit_count() for m in masks)),
                             "e_tuple_histogram": {str(k): v for k, v in hist.items()},
                             "total_e_violations": bad_total}

    # Membership cross-checks between named samples.
    known_stats["membership"] = {
        "known1428_subset_known10080": len(set(K1428) & set(K10080)),
        "Y0_in_known1428": Y0 in set(K1428),
        "Y0_in_known10080": Y0 in set(K10080),
        "Y0_hex": format(Y0, "0100x"),
    }

    # Example non-covers witnessing failures of weaker conjunctions:
    # (a) a known m4 cover from tracked catalog (d=4 everywhere) if readable quickly.
    witnesses = {}
    # 400-point zero selection: d=0 everywhere.
    z = 0
    _, zt, _ = fingerprint(z)
    witnesses["zero_selection"] = {"bitcount": 0, "point_degrees": dict(Counter(
        sum((z >> l) & 1 for l in pt_lines[p]) for p in range(400))),
        "e_tuple_histogram": {str(k): v for k, v in zt.items()}}
    # Single line selection: d=1 on 8 points, 0 elsewhere.
    one = 1
    _, ot, _ = fingerprint(one)
    witnesses["single_line"] = {"bitcount": 1, "point_degrees": dict(Counter(
        sum((one >> l) & 1 for l in pt_lines[p]) for p in range(400))),
        "e_tuple_histogram": {str(k): v for k, v in ot.items()}}
    # Remove 50 lines from a known 2-cover: degree pattern not guaranteed; just report
    # a concrete known 2-cover with single line toggled off (weights 99 / point degrees).
    m0 = K1428[0]
    m_rm = m0 & ~(1 << 0)
    loads_rm, t_rm, bad_rm = fingerprint(m_rm)
    witnesses["known1428_0_without_line0"] = {
        "bitcount": m_rm.bit_count(), "point_degrees": dict(Counter(loads_rm)),
        "e_tuple_histogram": {str(k): v for k, v in t_rm.items()},
        "num_e_violations": len(bad_rm)}
    # Toggle one line on in a known cover if not selected.
    l_on = next(l for l in range(400) if not ((m0 >> l) & 1))
    m_add = m0 | (1 << l_on)
    loads_add, t_add, bad_add = fingerprint(m_add)
    witnesses["known1428_0_plus_one_line"] = {
        "bitcount": m_add.bit_count(), "point_degrees": dict(Counter(loads_add)),
        "e_tuple_histogram": {str(k): v for k, v in t_add.items()},
        "num_e_violations": len(bad_add)}

    result = {
        "local_exhaustive_assignments": 256,
        "truth_table": table,
        "tuple_to_degrees": {str(k): sorted(v) for k, v in sorted(tuple_deg.items())},
        "logical_redundancy": redundancies,
        "identity_sum_p_d_p_equals_8_weight": "sum_p d_p = 8*|x| for every x (each line has 8 points)",
        "known_cover_fingerprints": known_stats,
        "witness_non_covers": witnesses,
        "geometry": {"lines": len(lines), "points": 400, "incidence_ones": int(N.sum()),
                     "N_equals_tracked": True},
    }
    (OUT / "characterization.json").write_text(json.dumps(result, indent=1))
    print("TRUTH TABLE d: e1 e2 e4")
    for r in table:
        print(f"  {r['d']}: {r['e1']} {r['e2']} {r['e4']}  assignments={r['assignments']}  exact2={r['satisfies_e1=0_e2=1_e4=0']}")
    print("TUPLE -> degree sets:", {k: sorted(v) for k, v in sorted(tuple_deg.items())})
    print("REDUNDANCY:")
    for k, v in redundancies.items():
        print(f"  {k:18s} allowed={v['allowed_degrees']} exact_noW={v['exact_without_weight']} exact_withWeight={v['exact_with_weight100']} non2_at_sum800={v['non2_patterns_at_sum800']}")
    print("KNOWN:", {k: v for k, v in known_stats.items() if k != "membership"})
    print("MEMBERSHIP:", known_stats["membership"])
    print("WITNESSES:", witnesses)


if __name__ == "__main__":
    main()

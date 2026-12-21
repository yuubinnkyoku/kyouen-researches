#!/usr/bin/env python3
"""q-general blocking-counting class tables (K1202 mechanism, q>=5 generalization).

For a row-deficient maximal safe configuration on the w x m slab (q-point game):

  - row counts r_i <= q-1 (safety on the row lines, which are census curves for
    m >= q), deficient rows D = {i : r_i <= q-2} (nonempty by the free-extension
    criterion: a configuration with all rows >= q-1 stones is not a witness);
  - every free cell of a deficient row must be blocked by a curve with exactly
    q-1 stones (safe configurations have no curve with >= q stones; the row's
    own line has <= q-2 stones, so each blocker is a circle or a non-horizontal
    line);
  - a circle meets any row in <= 2 points and a non-horizontal line in <= 1
    point, so a blocker C covers at most max(0, 2 - u_i(C)) free cells of a
    deficient row i, where u_i(C) = number of stones of C in row i;
  - distinct blockers have distinct stone sets: a (q-1)-subset with q-1 >= 3
    points determines at most one circle and at most one line (three collinear
    points admit no circle), so total coverage incidences are bounded by
      CAPS_q(r) = sum over non-horizontal (q-1)-subsets Q of the k stones
                  of sum_{i in D} max(0, 2 - u_i(Q)),
    which depends only on the row profile r (a multiset): horizontal
    (q-1)-subsets are exactly the saturated rows' own lines (r_j = q-1) and
    cover no deficient-row free cells, so they are excluded;
  - demand/supply inequality:
        d*m - sum_{i in D} r_i  <=  CAPS_q(r),   d = |D|,
    hence any witness with profile r requires  m <= B_q(r) = (CAPS_q(r) + sum_{i in D} r_i) // d.

At q=4 this reduces verbatim to the published K1202 (w=3) and the 2026-11-21
w-general q=4 lane tables (w=4..7), which serve as calibration gates below.

Two independent implementations (closed-form composition sums vs literal
labeled-subset enumeration) assert-equal for every class of every q>=5 table
published here. The script exits 0 and writes output/caps_table_q5_q6.json only
on full pass (fail-closed).
"""
import json
import os
from itertools import combinations
from math import comb

def caps_composition(r, q):
    """Implementation A: closed-form composition sums. r: tuple of row counts."""
    w = len(r)
    D = [i for i in range(w) if r[i] <= q - 2]
    d = len(D)
    if d == 0:
        return None  # not row-deficient
    t = q - 1
    total = 0
    def rec(i, rem, u, mult):
        nonlocal total
        if i == w:
            if rem == 0:
                if any(u[j] == t for j in range(w)):
                    return  # horizontal subset: excluded
                total += mult * sum(max(0, 2 - u[j]) for j in D)
            return
        for ui in range(0, min(r[i], rem) + 1):
            rec(i + 1, rem - ui, u + [ui], mult * comb(r[i], ui))
    rec(0, t, [], 1)
    return total, d

def caps_literal(r, q):
    """Implementation B: literal enumeration over labeled stones."""
    w = len(r)
    k = sum(r)
    D = [i for i in range(w) if r[i] <= q - 2]
    d = len(D)
    if d == 0:
        return None
    t = q - 1
    stones = []
    for i, ri in enumerate(r):
        stones.extend([i] * ri)
    total = 0
    Dset = set(D)
    for Q in combinations(stones, t):
        if len(set(Q)) == 1:
            continue  # horizontal
        u = [0] * w
        for j in Q:
            u[j] += 1
        total += sum(2 - u[j] for j in D if u[j] < 2)
    return total, d

def bound(r, q):
    a = caps_composition(r, q)
    b = caps_literal(r, q)
    assert a == b, ("implementation mismatch", r, q, a, b)
    caps, d = a
    sum_d = sum(r[i] for i in range(len(r)) if r[i] <= q - 2)
    return (caps + sum_d) // d, caps, d

def profiles(w, q):
    """all multiset profiles: r_i in 0..q-1, min <= q-2 (row-deficient)"""
    def rec(i, cur):
        if i == w:
            if cur and min(cur) <= q - 2:
                yield tuple(sorted(cur))
            return
        for v in range(0, q):
            yield from rec(i + 1, cur + [v])
    seen = set()
    for p in rec(0, []):
        if p not in seen:
            seen.add(p)
            yield p

def main():
    out = {"calibration": {}, "tables": {}, "frontiers": {}}
    # calibration gates: q=4 published values (K1202 w=3; 2026-11-21 w-general q=4 lane)
    for w, expect in [(3, 68), (4, 236), (5, 566), (6, 1112), (7, 1928)]:
        best = max(bound(p, 4)[0] for p in profiles(w, 4))
        assert best == expect, ("q=4 calibration failed", w, best, expect)
        out["calibration"][f"q4_w{w}_topB"] = {"computed": best, "expected": expect}
    alive35 = sorted([p for p in profiles(4, 4) if bound(p, 4)[0] >= 35])
    assert len(alive35) == 15, ("q=4 w=4 m=35 alive-class calibration", len(alive35))
    out["calibration"]["q4_w4_alive_at_m35"] = {"count": 15}
    # q>=5 tables (the new generalization), fully dual-verified
    for (w, q) in [(4, 5), (5, 5), (5, 6)]:
        rows = []
        for p in profiles(w, q):
            B, caps, d = bound(p, q)
            rows.append({"profile": list(p), "k": sum(p), "B": B, "caps": caps, "d": d})
        rows.sort(key=lambda x: (-x["B"], x["profile"]))
        out["tables"][f"w{w}_q{q}"] = {
            "classes": len(rows), "topB": rows[0]["B"],
            "note": "B is profile-only; the aggregate bound max(B)+1 is much weaker than the published curve-packing bounds (K0318) at q>=5 and is NOT claimed as an improvement; the value is the per-class elimination list",
            "rows": rows,
        }
    # frontier dead-class lists (classes rigorously impossible at the frontier width)
    for (w, q, t, label) in [(4, 5, 22, "(4,5) frontier 4x22"),
                             (5, 5, 28, "(5,5) frontier 5x28"),
                             (5, 6, 23, "(5,6) frontier 5x23")]:
        dead = []
        alive = 0
        for p in profiles(w, q):
            B, caps, d = bound(p, q)
            if B < t:
                dead.append({"profile": list(p), "k": sum(p), "B": B})
            else:
                alive += 1
        dead.sort(key=lambda x: (x["k"], x["profile"]))
        out["frontiers"][label] = {
            "w": w, "q": q, "threshold_m": t,
            "classes_total": len(dead) + alive,
            "dead": len(dead), "alive": alive,
            "dead_max_k": max(x["k"] for x in dead),
            "dead_list": dead,
            "claim": f"any row-deficient maximal safe witness on {w}x{t} (q={q}) must have a row profile outside the dead list (m <= B_q(r) violated for each dead class); no claim for surviving classes",
        }
    dest = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output", "caps_table_q5_q6.json")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w") as f:
        json.dump(out, f, indent=1)
    for label, fr in out["frontiers"].items():
        print(f"{label}: dead {fr['dead']}/{fr['classes_total']} at m>={fr['threshold_m']} (max dead k={fr['dead_max_k']}), alive {fr['alive']}")
    for key, tab in out["tables"].items():
        print(f"{key}: {tab['classes']} classes, topB={tab['topB']}")
    print("ALL CALIBRATION AND DUAL-IMPLEMENTATION GATES PASSED; wrote", dest)

if __name__ == "__main__":
    main()
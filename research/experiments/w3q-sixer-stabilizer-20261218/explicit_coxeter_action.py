"""Explicit Coxeter element C13, its fixed tritangent plane, and C14 (K3129).

We explicitize K3126/K3128 by constructing actual elements of W(E6) as
permutations of the 27 lines (from e6.generators()):

  * a random product p of generators of order 12 with line cycle type [12,12,3]:
    it is a Coxeter element (C13).  We compute its action on the 45 tritangent
    planes, find the unique fixed plane, and verify that its 3 lines are exactly
    the unique 3-cycle of p on the 27 lines.
  * p^2 (C12) has line cycle type [6,6,6,6,3], fixes the same unique plane, and
    its 3-cycle is the same set of lines.
  * a random product q of order 9 with line cycle type [9,9,9] (regular order 9,
    C14): no fixed plane; on the 45 planes cycle type [9^4,3^3]; the 9 planes in
    3-cycles are exactly the fixed planes of q^3 (order 3, C11).

Writes output/explicit_coxeter_action.json.
"""
import json
import os
import random
import sys
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (E6DIR, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import e6  # noqa: E402
from tritangent_fixed_counts import tritangent_planes  # noqa: E402

OUT = os.path.join(HERE, "output")


def compose(p, q):
    return e6.compose(p, q)


def power(p, k):
    r = list(range(27))
    for _ in range(k):
        r = compose(r, p)
    return r


def order_of(p):
    seen = [False] * 27
    o = 1
    for i in range(27):
        if seen[i]:
            continue
        j = i
        l = 0
        while not seen[j]:
            seen[j] = True
            l += 1
            j = p[j]
        o = o * l // gcd(o, l)
    return o


def cycle_type(p):
    seen = [False] * 27
    out = []
    for i in range(27):
        if seen[i]:
            continue
        j = i
        l = 0
        while not seen[j]:
            seen[j] = True
            l += 1
            j = p[j]
        out.append(l)
    return sorted(out, reverse=True)


def main():
    gens = e6.generators()
    planes = [frozenset(P) for P in tritangent_planes()]
    plane_index = {P: i for i, P in enumerate(planes)}
    assert len(planes) == 45

    def act_planes(p):
        out = []
        for P in planes:
            Q = frozenset(p[x] for x in P)
            out.append(plane_index[Q])
        return out

    def cycles_on(p, n):
        seen = [False] * n
        out = []
        for i in range(n):
            if seen[i]:
                continue
            j = i
            l = 0
            while not seen[j]:
                seen[j] = True
                l += 1
                j = p[j]
            out.append(l)
        return sorted(out, reverse=True)

    rng = random.Random(1)
    cox = None
    reg9 = None
    for _ in range(5000):
        p = list(range(27))
        for _ in range(rng.randrange(1, 15)):
            p = compose(p, rng.choice(gens))
        o = order_of(p)
        ct = cycle_type(p)
        if cox is None and o == 12 and ct == [12, 12, 3]:
            cox = p
        if reg9 is None and o == 9 and ct == [9, 9, 9]:
            reg9 = p
        if cox is not None and reg9 is not None:
            break
    assert cox is not None and reg9 is not None

    # Coxeter p
    p_planes = act_planes(cox)
    p_tri_ct = cycles_on(p_planes, 45)
    p_fixed = [i for i in range(45) if p_planes[i] == i]
    fixed_plane_lines = sorted(planes[p_fixed[0]])
    p_line_3cycles = []
    seen = [False] * 27
    for i in range(27):
        if seen[i]:
            continue
        j = i
        cyc = []
        while not seen[j]:
            seen[j] = True
            cyc.append(j)
            j = cox[j]
        if len(cyc) == 3:
            p_line_3cycles.append(sorted(cyc))

    # p^2 = Coxeter^2 (C12)
    p2 = power(cox, 2)
    p2_planes = act_planes(p2)
    p2_tri_ct = cycles_on(p2_planes, 45)
    p2_fixed = [i for i in range(45) if p2_planes[i] == i]
    p2_line_3cycles = []
    seen = [False] * 27
    for i in range(27):
        if seen[i]:
            continue
        j = i
        cyc = []
        while not seen[j]:
            seen[j] = True
            cyc.append(j)
            j = p2[j]
        if len(cyc) == 3:
            p2_line_3cycles.append(sorted(cyc))

    # regular order-9 q (C14)
    q_planes = act_planes(reg9)
    q_tri_ct = cycles_on(q_planes, 45)
    q_fixed = [i for i in range(45) if q_planes[i] == i]
    q3 = power(reg9, 3)
    q3_planes = act_planes(q3)
    q3_fixed = [i for i in range(45) if q3_planes[i] == i]

    checks = {
        "p_order12_line_ct_12_12_3": (
            order_of(cox) == 12 and cycle_type(cox) == [12, 12, 3]),
        "p_fixes_unique_plane_tri_cycle_type": (
            len(p_fixed) == 1 and p_tri_ct == [12, 12, 6, 6, 4, 4, 1]),
        "fixed_plane_lines_equal_unique_3cycle": (
            len(p_line_3cycles) == 1
            and p_line_3cycles[0] == fixed_plane_lines),
        "p2_order6_same_plane_lines_6x4_3": (
            order_of(p2) == 6 and cycle_type(p2) == [6, 6, 6, 6, 3]
            and p2_fixed == p_fixed
            and p2_line_3cycles == [fixed_plane_lines]
            and p2_tri_ct == [6, 6, 6, 6, 3, 3, 3, 3, 2, 2, 2, 2, 1]),
        "q_order9_line_ct_9_9_9_no_fixed_plane": (
            order_of(reg9) == 9 and cycle_type(reg9) == [9, 9, 9]
            and q_fixed == []),
        "q_tri_ct_9x4_3x3_and_q3_fixes_9": (
            q_tri_ct == [9, 9, 9, 9, 3, 3, 3]
            and len(q3_fixed) == 9
            and order_of(q3) == 3
            and all(q_planes[i] != i for i in range(45))),
    }
    # verify the 9 q3-fixed planes are exactly the planes in 3-cycles of q
    q_3cycle_planes = []
    seen = [False] * 45
    for i in range(45):
        if seen[i]:
            continue
        j = i
        cyc = []
        while not seen[j]:
            seen[j] = True
            cyc.append(j)
            j = q_planes[j]
        if len(cyc) == 3:
            q_3cycle_planes += cyc
    checks["q3_fixed_planes_are_exact_3cycle_planes"] = (
        sorted(q_3cycle_planes) == sorted(q3_fixed))

    out = {
        "title": "Explicit Coxeter element, its fixed tritangent plane, and regular order-9",
        "coxeter_permutation": cox,
        "coxeter_fixed_plane_index": p_fixed[0],
        "coxeter_fixed_plane_lines": fixed_plane_lines,
        "coxeter_line_3cycles": p_line_3cycles,
        "coxeter_planes_cycle_type": p_tri_ct,
        "coxeter2_fixed_plane_index": p2_fixed[0],
        "coxeter2_line_3cycles": p2_line_3cycles,
        "regular9_permutation": reg9,
        "regular9_planes_cycle_type": q_tri_ct,
        "regular9_fixed_planes": q_fixed,
        "regular9_cube_fixed_planes": q3_fixed,
        "regular9_3cycle_planes": q_3cycle_planes,
        "checks": checks,
    }
    with open(os.path.join(OUT, "explicit_coxeter_action.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("p fixed plane", p_fixed, "lines", fixed_plane_lines,
          "3cycles", p_line_3cycles)
    print("p tri ct", p_tri_ct)
    print("q tri ct", q_tri_ct, "q3 fixed", len(q3_fixed))
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out
if __name__ == "__main__":
    main()

"""Geometric fixed-plane / cycle structure of Coxeter and regular order-9 (K3126).

From the census cycle types:

  * C13 (Coxeter, order12): fixes exactly ONE tritangent plane (tri45=1) and
    NO lines. On the 27 lines its cycle type is [12,12,3]: the unique 3-cycle
    must be the three lines of that fixed tritangent plane (a fixed plane has
    its 3 lines permuted; no fixed lines -> a 3-cycle; there is only one
    3-cycle and the other cycles have length12 > 3).
  * C12 = C13^2: also fixes exactly one tritangent plane and no lines; line
    cycle type [6^4,3]: the 3-cycle is the same plane's lines (C12 is a power
    of C13; the unique C13-fixed plane is also C12-fixed since C12 fixes only
    one plane). The other 24 lines form four 6-cycles.
  * C14 (regular order9): fixes NO tritangent plane and NO lines; tri45 cycle
    type [9^4,3^3]: 9 tritangents in three 3-cycles. These are exactly the
    fixed points of C14^3=C11 (C11 fixes 9 tritangents, no lines); C14 has no
    fixed tritangent. Lines [9^3]: free action on 27 lines.

Writes output/coxeter_fixed_plane_geometry.json.
"""
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    cen = load("we6_set_census.json")
    ct = cen["cycle_types"]
    schemes = cen["schemes"]
    prof = load("coxeter_action_profiles.json")["profiles"]

    def fixed(S, C):
        return ct[S][C].count(1)

    def cycles(C, S):
        return list(ct[S][C])

    C13_lines = cycles("C13", "lines27")
    C12_lines = cycles("C12", "lines27")
    C14_tri = cycles("C14", "tri45")
    C11_tri_fixed = fixed("tri45", "C11")
    full_states = {
        "C13": {S: {"fixed": fixed(S, "C13"),
                     "cycle_type": cycles("C13", S)} for S in schemes},
        "C12": {S: {"fixed": fixed(S, "C12"),
                     "cycle_type": cycles("C12", S)} for S in schemes},
        "C14": {S: {"fixed": fixed(S, "C14"),
                     "cycle_type": cycles("C14", S)} for S in schemes},
        "C11": {S: {"fixed": fixed(S, "C11"),
                     "cycle_type": cycles("C11", S)} for S in schemes},
    }
    checks = {
        "C13_fixed_tri1_lines0": (
            fixed("tri45", "C13") == 1 and fixed("lines27", "C13") == 0),
        "C13_lines_12_12_3_exactly_one_3cycle": (
            C13_lines == [12, 12, 3]
            and sum(1 for x in C13_lines if x == 3) == 1),
        "C12_fixed_tri1_lines0_lines_6x4_3": (
            fixed("tri45", "C12") == 1 and fixed("lines27", "C12") == 0
            and C12_lines == [6, 6, 6, 6, 3]),
        "C14_no_fixed_lines_no_fixed_tri": (
            fixed("lines27", "C14") == 0 and fixed("tri45", "C14") == 0),
        "C14_tri_9x4_3x3_9_points_in_3cycles": (
            C14_tri == [9, 9, 9, 9, 3, 3, 3]
            and sum(x for x in C14_tri if x == 3) == 9),
        "C14_3_9_C11_fixes_9_tri": (
            C11_tri_fixed == 9 and fixed("tri45", "C14") == 0),
        "C14_lines_9x3": cycles("C14", "lines27") == [9, 9, 9],
        "C13_C12_3cycle_same_plane_logical": (
            fixed("tri45", "C13") == fixed("tri45", "C12") == 1),
    }
    out = {
        "title": "Fixed tritangent plane and cycle geometry of Coxeter / regular order-9",
        "fixed_counts_and_cycles": full_states,
        "interpretation": {
            "C13": "fixes unique tritangent plane; its 3 lines are the unique 3-cycle of C13 on 27 lines; other 24 lines in two 12-cycles",
            "C12": "fixes same unique tritangent plane (C12=C13^2); its 3 lines form the unique 3-cycle; other lines four 6-cycles",
            "C14": "fixes no plane/line; tri45 has 9 tritangents in three 3-cycles = fixed points of C14^3=C11 (C11 fixes 9 tritangents); lines free 9^3",
        },
        "checks": checks,
    }
    with open(os.path.join(OUT, "coxeter_fixed_plane_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("C13 tri fixed", fixed("tri45", "C13"), "lines", C13_lines)
    print("C12 tri fixed", fixed("tri45", "C12"), "lines", C12_lines)
    print("C14 tri cycles", C14_tri, "C11 tri fixed", C11_tri_fixed)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()

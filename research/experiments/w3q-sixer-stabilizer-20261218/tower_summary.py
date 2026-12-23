"""Consolidated summary of the F2 -> F_q base-change tower (K2977).

Reads the per-field base-change JSONs and emits output/tower_summary.json:
  q, degree, #Frobenius classes, #isomorphism classes (exact or bounds),
  #27-line orbits, t-value set, point-count range, known complete invariants,
  Aut (where computed), and groups of fields with identical Frobenius
  partitions.

Run: uv run --locked python tower_summary.py
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")

QS = [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192,
      16384, 32768, 65536, 131072, 262144, 524288, 1048576, 2097152,
      4194304, 8388608, 16777216, 33554432, 67108864, 134217728,
      268435456, 536870912, 1073741824, 2147483648, 4294967296,
      8589934592, 17179869184, 34359738368, 68719476736, 137438953472,
      274877906944, 549755813888, 1099511627776, 2199023255552,
      4398046511104, 8796093022208, 17592186044416, 35184372088832,
      70368744177664, 140737488355328, 281474976710656,
      562949953421312, 1125899906842624, 2251799813685248,
      4503599627370496, 9007199254740992, 18014398509481984,
      36028797018963968, 72057594037927936, 144115188075855872,
      288230376151711744, 576460752303423488, 1152921504606846976,
      2305843009213693952, 4611686018427387904, 9223372036854775808,
      18446744073709551616]

# exact isomorphism-class counts (complete invariant separation)
ISO_EXACT = {2: 36, 4: 25, 8: 30, 16: 22, 32: 35, 64: 21}

# bounds from the per-field JSONs (lo, hi)
BOUNDS = {
    128: (18, 36), 256: (6, 22), 512: (11, 30), 1024: (9, 24),
    2048: (18, 36), 4096: (4, 19), 8192: (18, 36), 16384: (10, 25),
    32768: (10, 29), 65536: (6, 22), 131072: (18, 36), 262144: (5, 21),
    524288: (18, 36), 1048576: (6, 21), 2097152: (12, 30),
    4194304: (10, 25), 8388608: (18, 36), 16777216: (3, 19),
    33554432: (17, 35), 67108864: (10, 25), 134217728: (11, 30),
    268435456: (7, 22), 536870912: (18, 36), 1073741824: (5, 20),
    2147483648: (18, 36), 4294967296: (6, 22),
    8589934592: (12, 30), 17179869184: (10, 25),
    34359738368: (17, 35), 68719476736: (3, 19),
    137438953472: (18, 36), 274877906944: (10, 25),
    549755813888: (12, 30), 1099511627776: (5, 21),
    2199023255552: (18, 36), 4398046511104: (6, 21),
    8796093022208: (18, 36), 17592186044416: (7, 25),
    35184372088832: (9, 29), 70368744177664: (10, 25),
    140737488355328: (18, 36), 281474976710656: (3, 19),
    562949953421312: (18, 36), 1125899906842624: (9, 24),
    2251799813685248: (12, 30), 4503599627370496: (7, 25),
    9007199254740992: (18, 36), 18014398509481984: (5, 21),
    36028797018963968: (17, 35), 72057594037927936: (6, 22),
    144115188075855872: (12, 30), 288230376151711744: (10, 25),
    576460752303423488: (18, 36), 1152921504606846976: (3, 18),
    2305843009213693952: (18, 36), 4611686018427387904: (10, 25),
    9223372036854775808: (11, 30), 18446744073709551616: (6, 22),
}

INVARIANTS = {
    2: "tangent profile complete (36 values)",
    4: "two-point complete (25 values)",
    8: "tangent profile complete (30 values)",
    16: "two-point complete (22 values); tangent profile 21 values (incomplete)",
    32: "tangent profile complete (35 values)",
    64: "two-point complete (21 values); tangent profile 19 values (incomplete)",
}

AUT = {2: 720, 4: 25920, 8: 720, 16: 25920, 32: 720, 64: 25920}


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    iso = load("f2_isomorphism_classes.json")
    fs = load("field_spectrum.json")
    pc = {r["short_label"]: r for r in fs["per_class"]}
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}

    # Frobenius partition per field: list of member-lists
    parts = {}
    # q=2: blocks = W(E6) classes class(g) among the 36 F2-isomorphism classes
    # (18 blocks; the 36 F2-iso classes are NOT 36 Frobenius classes)
    g2 = {}
    for r in reps:
        g2.setdefault(cls_f2[r], []).append(r)
    parts[2] = [sorted(v) for v in g2.values()]
    f4 = load("f4_base_change_geometry.json")
    parts[4] = [sorted(e["reps"]) for e in f4["partition_by_square_class"]]
    for q in (8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384,
              32768, 65536, 131072, 262144, 524288, 1048576, 2097152,
              4194304, 8388608, 16777216, 33554432, 67108864, 134217728,
              268435456, 536870912, 1073741824, 2147483648, 4294967296,
              8589934592, 17179869184, 34359738368, 68719476736,
              137438953472, 274877906944, 549755813888,
              1099511627776, 2199023255552, 4398046511104,
              8796093022208, 17592186044416, 35184372088832,
              70368744177664, 140737488355328, 281474976710656,
              562949953421312, 1125899906842624, 2251799813685248,
              4503599627370496, 9007199254740992, 18014398509481984,
              36028797018963968, 72057594037927936, 144115188075855872,
              288230376151711744, 576460752303423488,
              1152921504606846976, 2305843009213693952,
              4611686018427387904, 9223372036854775808,
              18446744073709551616):
        d = load("f%d_base_change_geometry.json" % q)
        key = "f%d_frobenius_classes" % q
        c2r = d[key]["class_to_reps"]
        parts[q] = [sorted(v) for v in c2r.values()]

    rows = []
    for q in QS:
        d = 0
        x = q
        while x > 1:
            x //= 2
            d += 1
        p = parts[q]
        nf = len(p)
        sizes = {}
        for mem in p:
            sizes[len(mem)] = sizes.get(len(mem), 0) + 1
        # 27-line orbits = number of reps whose Frob class is the identity (C1)
        if q == 2:
            n27 = sum(1 for r in reps if pc[cls_f2[r]]["cycle_type_27"].count(1) == 27)
            tvals = {pc[cls_f2[r]]["trace"] for r in reps}
        elif q == 4:
            sq = f4["partition_by_square_class"]
            n27 = sum(len(e["reps"]) for e in sq if e["square_class"] == "C1")
            tvals = {pc[e["square_class"]]["trace"] for e in sq}
        else:
            dd = load("f%d_base_change_geometry.json" % q)
            key = "f%d_frobenius_classes" % q
            c2r = dd[key]["class_to_reps"]
            n27 = len(c2r.get("C1", []))
            tvals = {pc[lab]["trace"] for lab in c2r}
        if q in ISO_EXACT:
            lo = hi = ISO_EXACT[q]
            exact = True
        else:
            lo, hi = BOUNDS[q]
            exact = False
        rows.append({
            "q": q, "degree": d,
            "n_frobenius_classes": nf,
            "n_iso_classes_lower": lo, "n_iso_classes_upper": hi,
            "iso_classes_exact": exact,
            "n_27_line_orbits": n27,
            "t_values": sorted(tvals),
            "min_points": q * q + 1 + q * min(tvals),
            "max_points": q * q + 1 + q * max(tvals),
            "invariants_complete": INVARIANTS.get(q),
            "aut": AUT.get(q),
            "partition_sizes": {str(k): v for k, v in sorted(sizes.items())},
        })

    # fields sharing the exact same Frobenius partition
    sig = {}
    for q in QS:
        s = frozenset(frozenset(m) for m in parts[q])
        sig.setdefault(s, []).append(q)
    same_partition_groups = sorted([v for v in sig.values() if len(v) > 1])
    for g in same_partition_groups:
        g.sort()

    out = {
        "q_values": QS,
        "rows": rows,
        "same_partition_groups": same_partition_groups,
        "notes": {
            "n_iso_classes": "exact for q<=64; otherwise [lower, upper] where lower = "
                             "#Frobenius classes and upper = closure bound.",
            "aut": "computed: F2=720, F8=720, F16=25920, F32=720, F64=25920, F4=25920 "
                   "(Fermat class, mass). Sandwich propagation (K3000): for d even "
                   "(F4 subset F_{2^d}) |Aut|=25920 exactly; for d odd "
                   "720 <= |Aut| <= 25920 (exact 720 computed at d=1,3,5 only).",
            "n_27_line_orbits": "reps whose 27 lines are all defined over F_q "
                                "(= Frob class C1).",
        },
        "source": "per-field base-change JSONs in research/experiments/"
                  "w3q-sixer-stabilizer-20261218/output/",
    }
    with open(os.path.join(OUT, "tower_summary.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("q      deg  Frob  iso(lower-upper)   27lines  tvals               points")
    for r in rows:
        iso_s = ("= %d" % r["n_iso_classes_lower"] if r["iso_classes_exact"]
                 else "%d..%d" % (r["n_iso_classes_lower"], r["n_iso_classes_upper"]))
        print("%-7d %2d  %3d   %-18s %3d      %-20s %d..%d" % (
            r["q"], r["degree"], r["n_frobenius_classes"], iso_s,
            r["n_27_line_orbits"], r["t_values"], r["min_points"], r["max_points"]))
    print("same partition groups:", same_partition_groups)
    return out


if __name__ == "__main__":
    main()

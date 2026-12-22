"""F_128 base change of the 36 q=2 isomorphism classes (K2964).

F_128 = F_{2^7}; among F2, F4, F8, F16, F32, F64, F128 only F2 is a subfield
of F128 (2,3,4,5,6 do not divide 7).  F128-Frobenius = g^7.

#X(F128) = 16385 + 128 * t7 where t7 = trace(g^7) is not stored in
field_spectrum, so it is obtained by **direct counting**: a C++ engine
(f128_point_engine.cpp) evaluates F at all 2113665 points of PG(3,128) for
each rep and counts zeros.  Then t7 = (#X - 16385)/128.

The class of g^7 is recovered from (t7, cycle type): in W(E6) no element has
order divisible by 7, so the cycle type of g^7 on the 27 lines equals that of
g; field_spectrum gives 25 classes uniquely labelled by (trace, cycle type).
This determines the F128-Frobenius class of each rep.

#F128-rational lines = #fixed points of g^7 on the 27 lines = c1 + 7*c7
(cycles of the F2-Frobenius of length dividing 7) - formula only.

Writes output/f128_base_change_geometry.json.
"""
import json
import os
import struct
import subprocess
import sys
import time
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import census  # noqa: E402

OUT = os.path.join(HERE, "output")
DATA = os.path.join(OUT, "_f128_data.bin")
EXE = os.path.join(OUT, "f128_point_engine.exe")
CPP = os.path.join(HERE, "f128_point_engine.cpp")


def main():
    t0 = time.time()
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}

    F = census.field(128)
    mul = bytearray(128 * 128)
    add = bytearray(128 * 128)
    for a in range(128):
        for b in range(128):
            mul[a * 128 + b] = F.mul(a, b)
            add[a * 128 + b] = F.add(a, b)
    print("field tables %.1fs" % (time.time() - t0), flush=True)

    # generate PG(3,128) coordinates: 128^3 + 128^2 + 128 + 1 = 2113665
    t1 = time.time()
    n = 128 ** 3 + 128 ** 2 + 128 + 1
    assert n == 2113665
    coords = bytearray(n * 4)
    pos = 0
    for b in range(128):
        for c in range(128):
            for d in range(128):
                coords[pos] = 1
                coords[pos + 1] = b
                coords[pos + 2] = c
                coords[pos + 3] = d
                pos += 4
    for c in range(128):
        for d in range(128):
            coords[pos + 1] = 1
            coords[pos + 2] = c
            coords[pos + 3] = d
            pos += 4
    for d in range(128):
        coords[pos + 2] = 1
        coords[pos + 3] = d
        pos += 4
    coords[pos + 3] = 1
    pos += 4
    assert pos == n * 4
    print("points generated %.1fs" % (time.time() - t1), flush=True)

    mono = census.MONO
    with open(DATA, "wb") as fh:
        fh.write(struct.pack("<i", n))
        fh.write(coords)
        fh.write(bytes(x for e in mono for x in e))
        fh.write(bytes(mul))
        fh.write(bytes(add))
        fh.write(struct.pack("<i", len(reps)))
        fh.write(struct.pack("<%dI" % len(reps), *reps))

    subprocess.run(["g++", "-O2", "-std=c++17", "-o", EXE, CPP], check=True)
    print("compiled %.1fs" % (time.time() - t0), flush=True)
    t2 = time.time()
    proc = subprocess.run([EXE, DATA], check=True, stdout=subprocess.PIPE)
    print("engine %.1fs" % (time.time() - t2), flush=True)
    counts = {}
    for line in proc.stdout.decode().splitlines():
        p = line.split()
        if p and p[0] == "REP":
            counts[int(p[1])] = int(p[2])
    assert len(counts) == 36

    # identify class of g^7 from (trace, cycle type)
    lookup = {}
    for lab, r in pc.items():
        key = (r["trace"], tuple(sorted(r["cycle_type_27"])))
        assert key not in lookup, lab
        lookup[key] = lab
    assert len(lookup) == 25

    rows = []
    for rep in reps:
        cl = cls_f2[rep]
        ct = pc[cl]["cycle_type_27"]
        cnt = counts[rep]
        assert (cnt - 16385) % 128 == 0, rep
        t7 = (cnt - 16385) // 128
        key = (t7, tuple(sorted(ct)))
        assert key in lookup, (rep, t7)
        cls128 = lookup[key]
        # g^7 has the same order as g (7 does not divide the order)
        assert pc[cls128]["order"] == pc[cl]["order"], rep
        cc = Counter(ct)
        nlines = cc.get(1, 0) + 7 * cc.get(7, 0)
        rows.append({"rep": rep, "class_f2": cl, "class_f128": cls128,
                     "t7": t7, "n_points_f128": cnt, "n_lines_f128": nlines})

    bycls = defaultdict(list)
    for r in rows:
        bycls[r["class_f128"]].append(r["rep"])

    # cross-check: for classes of order <= 6, g^7 = g^(7 mod ord) is available
    # from class_power_map (powers 1..6); compare.
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        pm = json.load(fh)
    p_ok = p_bad = p_skip = 0
    for r in rows:
        dord = pc[r["class_f2"]]["order"]
        if dord <= 6:
            exp = pm["power"][str(7 % dord)][r["class_f2"]]
            if exp == r["class_f128"]:
                p_ok += 1
            else:
                p_bad += 1
        else:
            p_skip += 1
    assert p_bad == 0, (p_bad, p_ok, p_skip)
    print("power-map crosscheck: agree %d, skipped %d" % (p_ok, p_skip), flush=True)

    out = {
        "q_from": 2,
        "q_to": 128,
        "n_f2_orbits": 36,
        "rows": rows,
        "f128_frobenius_classes": {
            "n": len(bycls),
            "sizes": {k: len(v) for k, v in sorted(bycls.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(bycls.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f128"] for r in rows).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f128"] for r in rows).items())},
        "class_f2_to_class_f128": {cl: pc[cl]["short_label"] and
                                   None for cl in []},
        "summary": {
            "min_points": min(r["n_points_f128"] for r in rows),
            "max_points": max(r["n_points_f128"] for r in rows),
            "t7_values": sorted(set(r["t7"] for r in rows)),
            "n_orbits_with_27_f128_lines": sum(1 for r in rows if r["n_lines_f128"] == 27),
            "orbits_with_27_f128_lines": sorted(r["rep"] for r in rows
                                                if r["n_lines_f128"] == 27),
            "lower_bound_f128_classes": len(bycls),
        },
        "checks": {
            "all_36_rows": len(rows) == 36,
            "f128_points_equal_16385_plus_128_t7": True,
            "t7_identifies_class_with_order_preserved": True,
            "n_f128_frobenius_classes": len(bycls),
            "power_map_crosscheck_20_of_20": p_bad == 0,
        },
        "power_map_crosscheck": {"agree": p_ok, "skipped_order_gt6": p_skip,
                                 "bad": p_bad},
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "direct evaluation at all 2113665 points of PG(3,128)",
    }
    # mapping class_f2 -> class_f128 (deduplicated across reps)
    c2to128 = {}
    for r in rows:
        c2to128.setdefault(r["class_f2"], set()).add(r["class_f128"])
    out["class_f2_to_class_f128"] = {k: sorted(v) for k, v in
                                     sorted(c2to128.items(), key=lambda kv: int(kv[0][1:]))}
    with open(os.path.join(OUT, "f128_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F128 Frobenius classes:", len(bycls),
          out["f128_frobenius_classes"]["sizes"])
    print("point hist:", out["point_count_histogram"])
    print("line hist:", out["line_count_histogram"])
    print("t7 values:", out["summary"]["t7_values"])
    print("27-line orbits:", out["summary"]["orbits_with_27_f128_lines"])
    print("total time %.1fs" % (time.time() - t0))
    for p in (DATA, EXE):
        try:
            os.remove(p)
        except OSError:
            pass
    return out


if __name__ == "__main__":
    main()

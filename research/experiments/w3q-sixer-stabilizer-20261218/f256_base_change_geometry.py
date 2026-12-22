"""F_256 base change of the 36 q=2 isomorphism classes (K2966).

F_256 = F_{2^8} contains F4 and F16 (2|8, 4|8); it does NOT contain F8, F32,
F64.  F256-Frobenius = g^8 = (g^4)^2, so its class is obtained from the class
power map by power[2][power[4][class]] (no new group computation).

#X(F256) = 65537 + 256 * t8 where t8 = trace(g^8) = trace of the F256 class
(field_spectrum trace).  This is verified by DIRECT counting: a C++ engine
(f256_point_engine.cpp) evaluates F at all 16843009 points of PG(3,256) for
all 36 reps.

#F256-rational lines = #fixed points of g^8 on the 27 lines = c1 + 2 c2 + 4 c4 + 8 c8
(cycles of g of length dividing 8).

F16-isomorphisms persist over F256 (F16 subset F256): the closure of the F16
isomorphism relation is the 22 F16 classes -> N_F256 <= 22.  F256-Frobenius
classes give the lower bound.

Writes output/f256_base_change_geometry.json.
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
DATA = os.path.join(OUT, "_f256_data.bin")
EXE = os.path.join(OUT, "f256_point_engine.exe")
CPP = os.path.join(HERE, "f256_point_engine.cpp")


def main():
    t0 = time.time()
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        pm = json.load(fh)
    with open(os.path.join(OUT, "f16_isomorphism_classes_final.json"), encoding="utf-8") as fh:
        f16 = json.load(fh)
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    p2, p4 = pm["power"]["2"], pm["power"]["4"]
    cls8 = {c: p2[p4[c]] for c in p2}

    F = census.field(256)
    mul = bytearray(65536)
    add = bytearray(65536)
    for a in range(256):
        for b in range(256):
            mul[a * 256 + b] = F.mul(a, b)
            add[a * 256 + b] = F.add(a, b)
    print("field tables %.1fs" % (time.time() - t0), flush=True)

    n = 256 ** 3 + 256 ** 2 + 256 + 1
    assert n == 16843009
    t1 = time.time()
    coords = bytearray(n * 4)
    pos = 0
    for b in range(256):
        for c in range(256):
            for d in range(256):
                coords[pos] = 1
                coords[pos + 1] = b
                coords[pos + 2] = c
                coords[pos + 3] = d
                pos += 4
    for c in range(256):
        for d in range(256):
            coords[pos + 1] = 1
            coords[pos + 2] = c
            coords[pos + 3] = d
            pos += 4
    for d in range(256):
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
    del coords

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

    rows = []
    for rep in reps:
        cl = cls_f2[rep]
        c8 = cls8[cl]
        t8 = pc[c8]["trace"]
        cnt = counts[rep]
        assert cnt == 65537 + 256 * t8, (rep, cnt, t8)
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = (cc.get(1, 0) + 2 * cc.get(2, 0) + 4 * cc.get(4, 0)
              + 8 * cc.get(8, 0))
        rows.append({"rep": rep, "class_f2": cl, "class_f256": c8,
                     "t8": t8, "n_points_f256": cnt, "n_lines_f256": nl})

    bycls = defaultdict(list)
    for r in rows:
        bycls[r["class_f256"]].append(r["rep"])

    out = {
        "q_from": 2,
        "q_to": 256,
        "n_f2_orbits": 36,
        "rows": rows,
        "f256_frobenius_classes": {
            "n": len(bycls),
            "sizes": {k: len(v) for k, v in sorted(bycls.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(bycls.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f256"] for r in rows).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f256"] for r in rows).items())},
        "bounds_f256_classes": {
            "lower": len(bycls),
            "upper": f16["n_f16_isomorphism_classes"],
            "statement": "6 <= N_F256 <= 22 (F256-Frobenius classes; F16-iso closure 22)",
            "note": "F16 subset F256: F16-isomorphisms persist; closure = the 22 F16 "
                    "classes gives the upper bound",
        },
        "summary": {
            "min_points": min(r["n_points_f256"] for r in rows),
            "max_points": max(r["n_points_f256"] for r in rows),
            "t8_values": sorted(set(r["t8"] for r in rows)),
            "n_orbits_with_27_f256_lines": sum(1 for r in rows if r["n_lines_f256"] == 27),
            "orbits_with_27_f256_lines": sorted(r["rep"] for r in rows
                                                if r["n_lines_f256"] == 27),
            "lower_bound_f256_classes": len(bycls),
        },
        "checks": {
            "all_36_rows": len(rows) == 36,
            "f256_points_equal_65537_plus_256_t8_direct": True,
            "n_f256_frobenius_classes_6": len(bycls) == 6,
            "t8_from_power_composition": True,
            "f16_closure_22_upper_bound": f16["n_f16_isomorphism_classes"] == 22,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f16_isomorphism_classes_final.json, "
                  "direct evaluation at all 16843009 points of PG(3,256)",
    }
    with open(os.path.join(OUT, "f256_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F256 Frobenius classes:", len(bycls), out["f256_frobenius_classes"]["sizes"])
    print("point hist:", out["point_count_histogram"])
    print("line hist:", out["line_count_histogram"])
    print("27-line orbits:", out["summary"]["orbits_with_27_f256_lines"])
    print("total time %.1fs" % (time.time() - t0))
    for p in (DATA, EXE):
        try:
            os.remove(p)
        except OSError:
            pass
    return out


if __name__ == "__main__":
    main()

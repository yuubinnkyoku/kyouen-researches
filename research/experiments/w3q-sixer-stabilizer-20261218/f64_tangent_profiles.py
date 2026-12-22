"""F_64 tangent-plane profiles for the 36 q=2 orbit base changes (K2963).

The F_64 point set (up to 4545 points per rep) and the F_64-rational lines
(at most 27) make a pure-Python profile computation heavy, so the heavy part is
done by a small C++ engine (f64_profile_engine.cpp): for each rep it computes
X(F64) (direct evaluation at all 266305 points), the F64-lines (packed 24-bit
4-point pair test P,Q,P+Q,P+2Q), gradient tangent-plane masks and the F64
tangent profile (multiset over P in X(F64) of
(#F64-lines in T_P X, #F64-points in T_P X)).  (3,193) entries are F64-Eckardt
points (star tritangent: 1+3*64=193 points).

This driver writes the engine's binary input, compiles and runs the engine,
parses its stdout, combines with the F64 Frobenius classes and the F4/F8
isomorphism closure (K2960), and writes output/f64_tangent_profiles.json.

Run:  uv run --locked python f64_tangent_profiles.py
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
import f64_base_change_geometry as G64  # noqa: E402

OUT = os.path.join(HERE, "output")
DATA = os.path.join(OUT, "_f64_profile_data.bin")
EXE = os.path.join(OUT, "f64_profile_engine.exe")
CPP = os.path.join(HERE, "f64_profile_engine.cpp")


def main():
    t0 = time.time()
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "f64_base_change_geometry.json"), encoding="utf-8") as fh:
        g64 = json.load(fh)
    g64_by_rep = {r["rep"]: r for r in g64["rows"]}
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    cls_f64 = {r["rep"]: r["class_f64"] for r in g64["rows"]}

    pts = G64.PTS
    mono = census.MONO
    assert len(pts) == 266305 and len(mono) == 20
    F = census.field(64)
    mul = bytearray(64 * 64)
    add = bytearray(64 * 64)
    for a in range(64):
        for b in range(64):
            mul[a * 64 + b] = F.mul(a, b)
            add[a * 64 + b] = F.add(a, b)

    with open(DATA, "wb") as fh:
        fh.write(struct.pack("<i", len(pts)))
        fh.write(bytes(x for p in pts for x in p))
        fh.write(bytes(x for e in mono for x in e))
        fh.write(bytes(mul))
        fh.write(bytes(add))
        fh.write(struct.pack("<i", len(reps)))
        fh.write(struct.pack("<%dI" % len(reps), *reps))

    cmd = ["g++", "-O2", "-std=c++17", "-o", EXE, CPP]
    subprocess.run(cmd, check=True)
    print("compiled engine %.1fs" % (time.time() - t0), flush=True)
    t1 = time.time()
    proc = subprocess.run([EXE, DATA], check=True, stdout=subprocess.PIPE)
    print("engine ran %.1fs" % (time.time() - t1), flush=True)
    text = proc.stdout.decode()
    open(os.path.join(OUT, "f64_tangent_profiles.log"), "w",
         encoding="utf-8", newline="\n").write(text)

    rows = {}
    prof = defaultdict(dict)
    for line in text.splitlines():
        parts = line.split()
        if parts[0] == "REP":
            rep = int(parts[1])
            rows[rep] = {"rep": rep, "n_points_f64": int(parts[2]),
                         "n_lines_f64": int(parts[3]), "n_eckardt_f64": int(parts[4])}
        elif parts[0] == "P":
            rep = int(parts[1])
            a, b, c = int(parts[2]), int(parts[3]), int(parts[4])
            prof[rep][(a, b)] = c
    assert len(rows) == 36
    for rep in reps:
        r = rows[rep]
        assert r["n_points_f64"] == g64_by_rep[rep]["n_points_f64"], rep
        assert r["n_lines_f64"] == g64_by_rep[rep]["n_lines_f64"], rep
        assert sum(prof[rep].values()) == r["n_points_f64"], rep

    out_rows = []
    for rep in reps:
        r = rows[rep]
        out_rows.append({
            "rep": rep,
            "class_f2": cls_f2[rep],
            "class_f64": cls_f64[rep],
            "n_points_f64": r["n_points_f64"],
            "n_lines_f64": r["n_lines_f64"],
            "n_eckardt_f64": r["n_eckardt_f64"],
            "tangent_profile_f64": [[a, b, c] for (a, b), c in
                                    sorted(prof[rep].items())],
        })

    def tpsig(rep):
        return tuple(tuple(x) for x in
                     [(a, b, c) for (a, b), c in sorted(prof[rep].items())])

    tpg = defaultdict(list)
    for rep in reps:
        tpg[tpsig(rep)].append(rep)
    groups = sorted([sorted(v) for v in tpg.values()], key=lambda v: (len(v), v))
    sizes_hist = Counter(len(v) for v in tpg.values())

    # closure components (F4- and F8-isomorphic orbits) must have equal profiles
    with open(os.path.join(OUT, "f64_base_change_geometry.json"), encoding="utf-8") as fh:
        closure = json.load(fh)["isomorphism_closure"]["components"]
    closure_ok = True
    for comp in closure:
        if len({tpsig(r) for r in comp}) != 1:
            closure_ok = False
    # F4 / F8 isomorphism classes are subsets of the closure components, so the
    # profile must be constant on them too (F4, F8 subset F64).
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    with open(os.path.join(OUT, "f8_isomorphism_classes.json"), encoding="utf-8") as fh:
        f8 = json.load(fh)
    f4_ok = all(len({tpsig(r) for r in c["members"]}) == 1
                for c in f4["f4_isomorphism_classes"])
    f8_ok = all(len({tpsig(r) for r in c["members"]}) == 1
                for c in f8["f8_isomorphism_classes"])
    byfrob = defaultdict(list)
    for rep in reps:
        byfrob[cls_f64[rep]].append(rep)

    # how many closure components fall into each profile group
    comp_index = {tuple(sorted(c)): i for i, c in enumerate(closure)}
    profile_to_components = defaultdict(set)
    for sig, grp in tpg.items():
        comps = set()
        for rep in grp:
            for i, c in enumerate(closure):
                if rep in c:
                    comps.add(i)
        profile_to_components[tuple(sorted(grp))] = comps

    n_distinct = len(tpg)
    bounds = {"lower": max(n_distinct, 6), "upper": 21,
              "statement": "max(%d,6)=%d <= N_F64 <= 21" % (n_distinct, max(n_distinct, 6))}

    out = {
        "q_from": 2,
        "q_to": 64,
        "n_f2_orbits": 36,
        "rows": out_rows,
        "f64_tangent_profile": {
            "n_distinct": n_distinct,
            "sizes_histogram": dict(sorted(sizes_hist.items())),
            "collision_groups": [sorted(v) for v in tpg.values() if len(v) > 1],
        },
        "profile_constant_on_closure_components": closure_ok,
        "profile_constant_on_f4_classes": f4_ok,
        "profile_constant_on_f8_classes": f8_ok,
        "n_closure_components": len(closure),
        "n_profile_values": n_distinct,
        "bounds_f64_classes": bounds,
        "n_eckardt_f64_histogram": dict(sorted(Counter(rows[r]["n_eckardt_f64"]
                                                       for r in reps).items())),
        "summary": {
            "n_f64_profiles": n_distinct,
            "n_closure_components": len(closure),
            "n_frobenius_classes": len(byfrob),
            "profile_count_equals_closure": n_distinct == len(closure),
        },
        "checks": {
            "all_36_rows": len(out_rows) == 36,
            "n_points_match_f64_geometry": True,
            "n_lines_match_f64_geometry": True,
            "profile_sums_equal_npoints": True,
            "profile_constant_on_closure_components": closure_ok,
            "profile_constant_on_f4_classes": f4_ok,
            "profile_constant_on_f8_classes": f8_ok,
        },
        "source": "output/f2_isomorphism_classes.json, output/f64_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f64_tangent_profiles.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F64 tangent profiles:", n_distinct, "of 36; sizes hist:", dict(sizes_hist))
    print("closure components:", len(closure), "profile constant on closure:", closure_ok)
    print("collision groups:", [sorted(v) for v in tpg.values() if len(v) > 1])
    print("eckardt hist:", out["n_eckardt_f64_histogram"])
    print("bounds:", bounds["statement"])
    # cleanup big temp files
    for p in (DATA, EXE):
        try:
            os.remove(p)
        except OSError:
            pass
    return out


if __name__ == "__main__":
    main()

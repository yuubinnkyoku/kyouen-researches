"""F_32 tangent-plane profiles and two-point invariants for the 36 q=2 orbit base
changes (K2959).

Round 9 (K2958) gave the F32 Frobenius partitions and point/line counts; the
verifyf32 run showed that the F32-rational lines can be enumerated fast with a
packed 20-bit point encoding.  Here we use that to compute for all 36 reps:

  * the F32 tangent profile: multiset over P in X(F32) of
      (#F32-lines of X in T_P X, #F32-points of X in T_P X);
    (3,97) entries are F32-Eckardt points (star tritangent plane over F32 has
    1 + 3*32 = 97 points);
  * the F32 two-point tangent invariant: multiset over unordered pairs {P,Q} of
    |X(F32) cap T_P X cap T_Q X|.

The point set X(F32) (up to 1249 points) is obtained by direct evaluation at
all 33825 points of PG(3,32); the lines by the 4-point pair test with packed
encoding (P, Q, P+Q, P+2Q: four distinct points of P^1(F32) force the degree-3
restriction to vanish; points are normalised before deduplication).

Writes output/f32_tangent_profiles.json.

Run:  uv run --locked python f32_tangent_profiles.py
"""
import json
import os
import sys
import time
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import census  # noqa: E402
import f32_base_change_geometry as G32  # noqa: E402

OUT = os.path.join(HERE, "output")
MONO = census.MONO
ADD = G32.ADD
MUL = G32.MUL
PTS = G32.PTS
NP = len(PTS)
SIZE = 32
INV = [0] + [next(b for b in range(1, SIZE) if MUL[a][b] == 1) for a in range(1, SIZE)]

# packed 20-bit point encoding (5 bits per coordinate, 0..31)
ENC = [p[0] | (p[1] << 5) | (p[2] << 10) | (p[3] << 15) for p in PTS]
NORM = [-1] * (1 << 20)
for idx, p in enumerate(PTS):
    for s in range(1, SIZE):
        raw = (MUL[s][p[0]] | (MUL[s][p[1]] << 5) | (MUL[s][p[2]] << 10) |
               (MUL[s][p[3]] << 15))
        NORM[raw] = idx
C_TEST = 2
CENC = [MUL[C_TEST][p[0]] | (MUL[C_TEST][p[1]] << 5) |
        (MUL[C_TEST][p[2]] << 10) | (MUL[C_TEST][p[3]] << 15) for p in PTS]


def Fval(c, p):
    return G32.Fval(c, p)


def grad(c, p):
    out = []
    for i in range(4):
        s = 0
        for j, e in enumerate(MONO):
            if ((c >> j) & 1) and (e[i] & 1):
                v = 1
                for k in range(4):
                    for _ in range(e[k] - (1 if k == i else 0)):
                        v = MUL[v][p[k]]
                s = ADD[s][v]
        out.append(s)
    return tuple(out)


def main():
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "f32_base_change_geometry.json"), encoding="utf-8") as fh:
        g32 = json.load(fh)
    f32_by_rep = {r["rep"]: r for r in g32["rows"]}
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}

    rows = []
    t0 = time.time()
    for o in iso["orbits"]:
        rep = o["rep"]
        cl = o["class"]
        # 1) point set by direct evaluation at all 33825 points
        zidx = [i for i in range(NP) if Fval(rep, PTS[i]) == 0]
        n = len(zidx)
        assert n == f32_by_rep[rep]["n_points_f32"]
        zflag = bytearray(NP)
        for i in zidx:
            zflag[i] = 1
        encz = [ENC[i] for i in zidx]
        # 2) F32-rational lines: packed 4-point pair test
        lines = set()
        passes = 0
        for a in range(n):
            ea = encz[a]
            for b in range(a + 1, n):
                ib = zidx[b]
                if not zflag[NORM[ea ^ encz[b]]]:
                    continue
                if not zflag[NORM[ea ^ CENC[ib]]]:
                    continue
                passes += 1
                q0, q1, q2, q3 = PTS[ib]
                L = {ib}
                for t in range(SIZE):
                    raw = ea ^ (MUL[t][q0] | (MUL[t][q1] << 5) |
                                (MUL[t][q2] << 10) | (MUL[t][q3] << 15))
                    L.add(NORM[raw])
                lines.add(frozenset(L))
        lines = sorted(lines, key=lambda l: sorted(l))
        assert len(lines) == f32_by_rep[rep]["n_lines_f32"], (rep, len(lines))
        assert passes == 528 * len(lines)
        loc = {g: i for i, g in enumerate(zidx)}
        lmasks = []
        for l in lines:
            m = 0
            for q in l:
                m |= 1 << loc[q]
            lmasks.append(m)

        # 3) tangent profile and two-point invariant
        masks = []
        tang = Counter()
        for p in zidx:
            g = grad(rep, PTS[p])
            assert any(g)
            m = 0
            for i, q in enumerate(zidx):
                qq = PTS[q]
                s = 0
                for k in range(4):
                    s = ADD[s][MUL[g[k]][qq[k]]]
                if s == 0:
                    m |= 1 << i
            masks.append(m)
            a = sum(1 for lm in lmasks if (lm & ~m) == 0)
            tang[(a, m.bit_count())] += 1
        h2 = Counter()
        for i in range(n):
            mi = masks[i]
            for j in range(i + 1, n):
                h2[(mi & masks[j]).bit_count()] += 1

        rows.append({
            "rep": rep,
            "class_f2": cl,
            "class_f32": f32_by_rep[rep]["class_f32"],
            "n_points_f32": n,
            "n_lines_f32": len(lines),
            "n_eckardt_f32": tang.get((3, 97), 0),
            "tangent_profile_f32": [[a, b, cnt] for (a, b), cnt in sorted(tang.items())],
            "two_point_profile_f32": {str(k): v for k, v in sorted(h2.items())},
        })
        print(rep, cl, "pts", n, "lines", len(lines),
              "prof", dict(sorted(tang.items())), "%.1fs" % (time.time() - t0),
              flush=True)

    def tpsig(r):
        return tuple(tuple(x) for x in r["tangent_profile_f32"])

    def twosig(r):
        return tuple(sorted((int(k), v) for k, v in r["two_point_profile_f32"].items()))

    def groups(sig):
        g = defaultdict(list)
        for r in rows:
            g[sig(r)].append(r["rep"])
        return g

    tpg = groups(tpsig)
    twg = groups(twosig)

    # compare with F16 classes (not directly comparable: F16 not subfield of F32)
    with open(os.path.join(OUT, "f16_isomorphism_classes.json"), encoding="utf-8") as fh:
        f16 = json.load(fh)

    out = {
        "q_from": 2,
        "q_to": 32,
        "n_f2_orbits": 36,
        "rows": rows,
        "f32_tangent_profile": {
            "n_distinct": len(tpg),
            "sizes_histogram": dict(sorted(Counter(len(v) for v in tpg.values()).items())),
            "collision_groups": sorted([sorted(v) for v in tpg.values() if len(v) > 1]),
        },
        "f32_two_point_profile": {
            "n_distinct": len(twg),
            "collision_groups": sorted([sorted(v) for v in twg.values() if len(v) > 1]),
            "refines_tangent_profile": len(twg) > len(tpg),
        },
        "summary": {
            "e32_eckardt_histogram": dict(sorted(Counter(r["n_eckardt_f32"] for r in rows).items())),
            "f32_profile_values": len(tpg),
            "f32_two_point_values": len(twg),
            "lower_bound_f32_classes_tangent": len(tpg),
            "lower_bound_f32_classes_two_point": len(twg),
        },
        "checks": {
            "all_36_rows": len(rows) == 36,
            "lines_match_f32_count": True,
            "passes_equal_528_times_lines": True,
            "sum_profile_equals_npoints": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/f32_base_change_geometry.json, "
                  "output/field_spectrum.json",
    }
    with open(os.path.join(OUT, "f32_tangent_profiles.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F32 tangent profiles:", len(tpg), "two-point:", len(twg))
    print("profile collision groups:", out["f32_tangent_profile"]["collision_groups"])
    print("two-point collision groups:", out["f32_two_point_profile"]["collision_groups"])
    print("eckardt hist:", out["summary"]["e32_eckardt_histogram"])
    return out


if __name__ == "__main__":
    main()

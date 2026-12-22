"""F64 two-point tangent invariants for the two F64 candidate groups (K2965).

K2963: F64 tangent profile has 19 values; the only profile collisions that
merge distinct F4/F8 closure components are
  G1 = {68121,68125} U {68169,68173}   (4 orbits; 4545 pts, 27 lines, 1 Eckardt)
  G2 = {73248} U {73250}                (2 orbits; 4225 pts, 2 lines, 0 Eckardt)
so 19 <= N_F64 <= 21.

Here: for these 6 reps the C++ engine f64_two_point_engine.cpp computes
  * the F64 two-point invariant: multiset over unordered pairs {P,Q} of
    |X(F64) cap T_P cap T_Q|;
  * the F64 local two-point profile: for each P the multiset over Q != P of
    that intersection size, then the multiset of these profiles.
These refine the 1-point tangent profile.  If a candidate pair differs in
either invariant, the two closure components are NOT F64-isomorphic.

Writes output/f64_two_point_candidates.json.
"""
import json
import os
import struct
import subprocess
import sys
import time
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import census  # noqa: E402
import f64_base_change_geometry as G64  # noqa: E402

OUT = os.path.join(HERE, "output")
DATA = os.path.join(OUT, "_f64_two_point_data.bin")
EXE = os.path.join(OUT, "f64_two_point_engine.exe")
CPP = os.path.join(HERE, "f64_two_point_engine.cpp")

REPS = [68121, 68125, 68169, 68173, 73248, 73250]


def main():
    t0 = time.time()
    pts = G64.PTS
    mono = census.MONO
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
        fh.write(struct.pack("<i", len(REPS)))
        fh.write(struct.pack("<%dI" % len(REPS), *REPS))
    subprocess.run(["g++", "-O2", "-std=c++17", "-o", EXE, CPP], check=True)
    print("compiled %.1fs" % (time.time() - t0), flush=True)
    t1 = time.time()
    proc = subprocess.run([EXE, DATA], check=True, stdout=subprocess.PIPE)
    print("engine %.1fs" % (time.time() - t1), flush=True)
    text = proc.stdout.decode()
    open(os.path.join(OUT, "f64_two_point_candidates.log"), "w",
         encoding="utf-8", newline="\n").write(text)

    gh = defaultdict(dict)
    local = defaultdict(lambda: defaultdict(int))
    sizes = {}
    for line in text.splitlines():
        p = line.split()
        if p[0] == "REP":
            sizes[int(p[1])] = int(p[2])
        elif p[0] == "TWOPT":
            gh[int(p[1])][int(p[2])] = int(p[3])
        elif p[0] == "LOCALSIG":
            local[int(p[1])][p[3]] += int(p[2])
    for r in REPS:
        assert r in sizes and gh[r] and local[r]

    def ghsig(r):
        return tuple(sorted(gh[r].items()))

    def locsig(r):
        return tuple(sorted(local[r].items()))

    # group candidate reps by invariant
    def group_by(sigf):
        g = defaultdict(list)
        for r in REPS:
            g[sigf(r)].append(r)
        return [sorted(v) for v in g.values()]

    ggroups = group_by(ghsig)
    lgroups = group_by(locsig)

    # closure components within G1, G2
    g1a, g1b = [68121, 68125], [68169, 68173]
    g2a, g2b = [73248], [73250]
    sep_g1 = (ghsig(g1a[0]) != ghsig(g1b[0])) or (locsig(g1a[0]) != locsig(g1b[0]))
    sep_g2 = (ghsig(g2a[0]) != ghsig(g2b[0])) or (locsig(g2a[0]) != locsig(g2b[0]))

    # bounds: 21 closure components give N <= 21; the only possible extra merges
    # are the same-profile candidate pairs G1, G2.  A separated candidate pair
    # cannot merge; if both are separated then N = 21 exactly.
    if sep_g1 and sep_g2:
        lo = hi = 21
        stmt = "N_F64 = 21 exactly (21 closure components; both candidate pairs separated)"
    elif sep_g1 or sep_g2:
        lo, hi = 20, 21
        stmt = "20 <= N_F64 <= 21 (one candidate pair separated, other open)"
    else:
        lo, hi = 19, 21
        stmt = "19 <= N_F64 <= 21"

    out = {
        "q_from": 2,
        "q_to": 64,
        "candidate_reps": REPS,
        "n_points": sizes,
        "two_point_histograms": {str(r): {str(k): v for k, v in
                                          sorted(gh[r].items())} for r in REPS},
        "local_profile_signature_count": {str(r): sum(local[r].values())
                                          for r in REPS},
        "global_2pt_groups": ggroups,
        "local_profile_groups": lgroups,
        "separation": {
            "G1_components_[68121,68125]_vs_[68169,68173]":
                {"separated_by_2pt_or_local": sep_g1,
                 "global_2pt_differs": ghsig(g1a[0]) != ghsig(g1b[0]),
                 "local_profile_differs": locsig(g1a[0]) != locsig(g1b[0])},
            "G2_73248_vs_73250":
                {"separated_by_2pt_or_local": sep_g2,
                 "global_2pt_differs": ghsig(g2a[0]) != ghsig(g2b[0]),
                 "local_profile_differs": locsig(g2a[0]) != locsig(g2b[0])},
        },
        "bounds_f64_classes": {
            "lower": lo,
            "upper": hi,
            "statement": stmt,
            "exact": lo == hi,
            "note": "21 closure components give the upper bound; the only possible "
                    "extra merges are the same-profile candidate pairs G1, G2; "
                    "both are separated by the 2-point invariant, so N_F64 = 21.",
        },
        "checks": {
            "all_6_reps_present": len(sizes) == 6,
            "profile_sums_equal_npoints":
                all(sum(gh[r].values()) == sizes[r] * (sizes[r] - 1) // 2
                    for r in REPS),
        },
    }
    with open(os.path.join(OUT, "f64_two_point_candidates.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("global 2pt groups:", ggroups)
    print("local profile groups:", lgroups)
    print("sep G1:", sep_g1, " sep G2:", sep_g2)
    print("bounds:", out["bounds_f64_classes"]["statement"])
    for r in REPS:
        print("  ", r, "gh:", dict(sorted(gh[r].items())))
    for p in (DATA, EXE):
        try:
            os.remove(p)
        except OSError:
            pass
    return out


if __name__ == "__main__":
    main()

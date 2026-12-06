"""The three involution classes of Aut(W(3,7)) = PGSp(4,7), at m = 2 and m = 3.

Involution classes of PGSp(4,7) = GammaSp(4,7)/F_7^*:
  (A) inner: images of involutions of Sp(4,7)   -- K1714's theorem, no search
  (B) pseudo: order-4 elements of Sp            -- g^2 = -I, similitude +1
  (C) outer:  similitudes of factor -1, g^2 = I -- g^2 = +I, similitude -1
  (D) the fourth: g^2 = -I AND similitude -1    -- class4.py

The invariant that separates (A)..(D) is the square class of g^2 together with
the similitude, because scaling g by mu multiplies g^2 by the square mu^2.

(B) is the class the corpus never examined: K1735's prime-order table covers
orders 3, 5, 7 and K1741 adds the outer involution, but an order-4 element of
Sp(4,7) is an involution *of PGSp* and is in neither list.

The geometry, the orbit quotient and the model live in quotient.py; this script
only chooses the matrices, serialises the systems and runs the C enumerator.
"""
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, "../w37-quotient-exact-20261206")
import quotient as Q

HERE = Path(__file__).resolve().parent
SYS = HERE / "output" / "systems"
RUN = HERE / "output" / "runs"
EXE = HERE.parent / "w37-quotient-exact-20261206" / "quotient_search.exe"

IDENT = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]
# g^2 = -I, g^4 = I, B(gx,gy) = B(x,y): multiplication by a square root of -1
PSEUDO = [0, 0, 6, 0, 0, 0, 0, 6, 1, 0, 0, 0, 0, 1, 0, 0]
# g^2 = I, B(gx,gy) = -B(x,y): the outer involution diag(1,1,-1,-1)
OUTER = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 6, 0, 0, 0, 0, 6]
# g^2 = -I AND similitude -1: the fourth class, built by class4.py
CLASS4 = [0, 0, 0, 1, 0, 0, 6, 0, 0, 1, 0, 0, 6, 0, 0, 0]

CELLS = [
    # name, rep, q, m, force, note
    ("W33-identity-m2", IDENT, 3, 2, False, "calibration: K1716 census, expect 432"),
    ("pseudo-m3", PSEUDO, 7, 3, False, "odd m, all orbits of size 2 -> parity"),
    ("pseudo-m2", PSEUDO, 7, 2, False, "the untested class at m=2"),
    ("outer-m3", OUTER, 7, 3, True, "reproduce K1741's outer cell (208 vars, 21670 nodes)"),
    ("outer-m2", OUTER, 7, 2, True, "the untested class at m=2"),
    ("class4-m3", CLASS4, 7, 3, False, "the fourth class (g^2=-I, similitude -1) at m=3"),
    ("class4-m2", CLASS4, 7, 2, False, "the fourth class at m=2"),
]


def dump(name, info, mod, path):
    out = ["# quotient_search system dump",
           f"# cell {name}  side points  q {info['q']}  m {info['m']}",
           f"name {name}", "side points", f"q {info['q']}", f"m {info['m']}",
           f"order {info['order']}", f"target_size {info['target_size']}",
           f"nvars {mod.nvars}", f"ncons {len(mod.cons)}",
           f"trivial_fail {1 if mod.trivial_fail else 0}"]
    for v in sorted(mod.forced):
        out.append(f"forced {v} {mod.forced[v]}")
    for rhs, terms in mod.cons:
        out.append(" ".join([f"c {rhs} {len(terms)}"] +
                            [f"{v} {w}" for v, w in terms]))
    path.write_text("\n".join(out) + "\n")


def run(system, opts):
    p = subprocess.run([str(EXE), str(system)] + opts,
                       capture_output=True, text=True)
    text = p.stdout + p.stderr
    stats = {}
    for line in text.splitlines():
        parts = line.split()
        if len(parts) == 2 and parts[0] in (
                "status", "solutions", "nodes", "conflicts", "forced",
                "capped", "limited", "timeout", "elapsed_ms", "nvars", "ncons"):
            stats[parts[0]] = parts[1]
    return stats, text


def main():
    SYS.mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    summary = {"binary": "quotient_search.exe (w37-quotient-exact-20261206)",
               "model": "quotient.model_for(name, rep, q, m, force=..., side='points')",
               "cells": []}
    for name, rep, q, m, force, note in CELLS:
        mod, info, (pts, lines, variables, side) = Q.model_for(
            name, rep, q=q, m=m, verbose=False, force=force, side="points")
        path = SYS / f"{name}.txt"
        dump(name, info, mod, path)
        weights = Counter(w for _r, t in mod.cons for _v, w in t)
        rhs = Counter(r for r, _t in mod.cons)
        sizes = Counter(len(t) for _r, t in mod.cons)
        # parity certificate: every weight even and some rhs odd => infeasible
        parity_blocked = (all(w % 2 == 0 for w in weights)
                          and any(r % 2 == 1 for r in rhs))
        opts = ["--node-cap", "200000000", "--time-limit", "600"]
        stats, text = run(path, opts)
        (RUN / f"{name}.log").write_text(text)
        entry = dict(name=name, note=note, q=q, m=m, order=info["order"],
                     nvars=mod.nvars, ncons=len(mod.cons),
                     point_orbits=info["point_orbits"],
                     orbit_sizes=info["orbit_sizes"],
                     target_size=info["target_size"],
                     weights=dict(sorted(weights.items())),
                     rhs=dict(sorted(rhs.items())),
                     sizes=dict(sorted(sizes.items())),
                     forced=len(mod.forced), trivial_fail=mod.trivial_fail,
                     parity_blocked=parity_blocked, stats=stats)
        if stats.get("solutions", "0") not in ("0", None):
            # re-check every solution against the full geometry
            sols = [ln for ln in text.splitlines()
                    if ln.strip().startswith("sol ")]
            checks = []
            for ln in sols[:20]:
                bits = ln.split(None, 1)[1].strip()
                chosen = [k for k, c in enumerate(bits) if c == "1"]
                size, bad = Q.verify_solution(pts, lines, variables, chosen, m)
                checks.append({"size": size, "bad": bad})
            entry["solution_checks"] = checks
        summary["cells"].append(entry)
        print(f"{name}: order {info['order']} nvars {mod.nvars} "
              f"orbits {info['orbit_sizes']} weights {dict(weights)} "
              f"rhs {dict(rhs)}")
        print(f"    parity_blocked={parity_blocked} stats={stats}")
    (HERE / "output" / "census_involutions.json").write_text(
        json.dumps(summary, indent=1, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()

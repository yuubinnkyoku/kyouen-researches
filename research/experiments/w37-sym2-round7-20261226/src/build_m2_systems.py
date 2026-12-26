#!/usr/bin/env python3
"""Build m=2 line-side quotient systems for the five involution reps.

Imports tracked quotient.py and tracked reps.py read-only. Writes only under
scratch/sym2-round7/.
"""
from __future__ import annotations
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
QDIR = ROOT / "research/experiments/w37-quotient-exact-20261206"
RDIR = ROOT / "research/experiments/w37-invariant-m4-census-20261226"
sys.path.insert(0, str(QDIR))
sys.path.insert(0, str(RDIR))
import quotient as Q  # noqa: E402
from reps import BY_NAME  # noqa: E402

CELLS = ["A_inner_diag_a", "A_inner_diag_b", "B_pseudo", "C_outer", "D_class4"]
SYS = HERE / "systems"


def system_lines(name, info, mod):
    out = [
        "# quotient_search system dump (scratch/sym2-round7, m=2 line-side)",
        "# cell %s side %s q %s m %s" % (name, info["side"], info["q"], info["m"]),
        "name %s" % name,
        "side %s" % info["side"],
        "q %s" % info["q"],
        "m %s" % info["m"],
        "order %s" % info["order"],
        "target_size %s" % info["target_size"],
        "nvars %d" % mod.nvars,
        "ncons %d" % len(mod.cons),
        "trivial_fail %d" % (1 if mod.trivial_fail else 0),
    ]
    for v in sorted(mod.forced):
        out.append("forced %d %d" % (v, mod.forced[v]))
    for rhs, terms in mod.cons:
        parts = ["c %d %d" % (rhs, len(terms))]
        for v, w in terms:
            parts.append("%d %d" % (v, w))
        out.append(" ".join(parts))
    return out


def main():
    SYS.mkdir(parents=True, exist_ok=True)
    rows = []
    for name in CELLS:
        mod, info, (pts, lines, variables, side) = Q.model_for(
            name, BY_NAME[name], q=7, m=2, verbose=True, side="lines")
        assert side == "lines"
        path = SYS / ("%s_lines_m2.txt" % name)
        path.write_text("\n".join(system_lines(name, info, mod)) + "\n")
        sizes = Counter(len(t) for _r, t in mod.cons)
        weights = Counter(w for _r, t in mod.cons for _v, w in t)
        rhs = Counter(r for r, _t in mod.cons)
        used = set(v for _r, terms in mod.cons for v, _w in terms)
        unconstrained = [v for v in range(mod.nvars) if v not in used and v not in mod.forced]
        row = dict(cell=name, matrix=BY_NAME[name], order=info["order"],
                   point_order=info["order"], projective_order=info["order"] // 2 if info["order"] % 2 == 0 else None,
                   nvars=mod.nvars, ncons=len(mod.cons), forced=len(mod.forced),
                   trivial_fail=mod.trivial_fail, unconstrained=unconstrained,
                   equation_sizes=dict(sorted(sizes.items())),
                   weights=dict(sorted(weights.items())),
                   rhs=dict(sorted(rhs.items())),
                   target_size=info["target_size"],
                   point_orbits=info["point_orbits"], line_orbits=info["line_orbits"],
                   point_orbit_sizes=info["orbit_sizes"],
                   line_orbit_sizes=info["line_orbit_sizes"],
                   terms=sum(len(t) for _r, t in mod.cons),
                   system_file=str(path.relative_to(HERE)).replace("\\", "/"))
        rows.append(row)
        print("%s: order=%s nvars=%d ncons=%d forced=%d trivial_fail=%s unconstrained=%d "
              "eqsizes=%s rhs=%s weights=%s terms=%d"
              % (name, info["order"], mod.nvars, len(mod.cons), len(mod.forced),
                 mod.trivial_fail, len(unconstrained), row["equation_sizes"], row["rhs"],
                 row["weights"], row["terms"]), flush=True)
    (HERE / "out" / "systems_m2_summary.json").write_text(json.dumps(rows, indent=1) + "\n")


if __name__ == "__main__":
    main()

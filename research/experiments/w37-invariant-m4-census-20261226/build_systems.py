#!/usr/bin/env python3
"""Build quotient.py m=4 line-side systems and dump them for quotient_search.c.

Geometry and orbit quotient come only from the tracked
w37-quotient-exact-20261206/quotient.py; nothing is re-implemented here.
The dumped text format is the one consumed by quotient_search.c (same as
dump_system.py, but with m=4 and no forcing, since forced=0 for side=lines).
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
QUOTIENT_DIR = ROOT / "research/experiments/w37-quotient-exact-20261206"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(QUOTIENT_DIR))
import quotient as Q  # noqa: E402
from reps import BY_NAME  # noqa: E402

SYS_DIR = HERE / "output" / "systems"


def system_lines(name, info, mod):
    out = [
        "# quotient_search system dump (w37-invariant-m4-census-20261226)",
        "# cell %s  side %s  q %s  m %s" % (name, info["side"], info["q"], info["m"]),
        "# weights are general; no equation is assumed unit-weight",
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
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells", default=None, help="comma-separated subset")
    ap.add_argument("--out-dir", default=str(SYS_DIR))
    args = ap.parse_args()
    wanted = args.cells.split(",") if args.cells else list(BY_NAME)
    outdir = Path(args.out_dir)
    outdir.mkdir(parents=True, exist_ok=True)
    rows = []
    for name in wanted:
        mod, info, (pts, lines, variables, side) = Q.model_for(
            name, BY_NAME[name], q=7, m=4, verbose=True, side="lines")
        assert side == "lines"
        path = outdir / ("%s_lines_m4.txt" % name)
        path.write_text("\n".join(system_lines(name, info, mod)) + "\n")
        sizes = Counter(len(t) for _r, t in mod.cons)
        weights = Counter(w for _r, t in mod.cons for _v, w in t)
        rhs = Counter(r for r, _t in mod.cons)
        used = set()
        for _r, terms in mod.cons:
            for v, _w in terms:
                used.add(v)
        unconstrained = [v for v in range(mod.nvars)
                         if v not in used and v not in mod.forced]
        row = dict(cell=name, order=info["order"], nvars=mod.nvars,
                   ncons=len(mod.cons), forced=len(mod.forced),
                   trivial_fail=mod.trivial_fail,
                   unconstrained=unconstrained,
                   equation_sizes=dict(sorted(sizes.items())),
                   weights=dict(sorted(weights.items())),
                   rhs=dict(sorted(rhs.items())),
                   target_size=info["target_size"],
                   point_orbits=info["point_orbits"],
                   line_orbit_sizes=info["line_orbit_sizes"],
                   point_orbit_sizes=info["orbit_sizes"],
                   terms=sum(len(t) for _r, t in mod.cons),
                   system_file="output/systems/%s_lines_m4.txt" % name)
        rows.append(row)
        print("  %s: order=%s nvars=%d ncons=%d forced=%d trivial_fail=%s "
              "unconstrained=%d sizes=%s rhs=%s weights=%s terms=%d"
              % (name, info["order"], mod.nvars, len(mod.cons), len(mod.forced),
                 mod.trivial_fail, len(unconstrained), row["equation_sizes"],
                 row["rhs"], row["weights"], row["terms"]), flush=True)
    (HERE / "output" / "systems_summary.json").write_text(
        json.dumps(rows, indent=1) + "\n")


if __name__ == "__main__":
    main()

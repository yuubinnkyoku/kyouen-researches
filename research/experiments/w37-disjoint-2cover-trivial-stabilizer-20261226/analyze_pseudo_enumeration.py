#!/usr/bin/env python3
"""Analyze the pseudo-involution invariant line-side 2-cover enumeration.

The C enumerator output is a time-limited (not exhaustive) list of models.
For every listed model this independent Python script expands the selected
line orbits to 100 actual lines in W(3,7), checks the point loads and the
g-invariance, and measures the overlap with K2903 Y0.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261206"))
import quotient as Q  # noqa: E402

PSEUDO = [0, 0, 6, 0, 0, 0, 0, 6, 1, 0, 0, 0, 0, 1, 0, 0]
Y0_PATH = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("log", nargs="?", default=str(HERE / "output" / "pseudo_full_240.log"))
    ap.add_argument("--out", default=str(HERE / "output" / "pseudo_involution_scan.json"))
    args = ap.parse_args()
    logpath = Path(args.log)
    text = logpath.read_text(errors="replace")
    stats = {}
    for line in text.splitlines():
        parts = line.split()
        if len(parts) == 2 and parts[0] in ("status", "solutions", "nodes", "capped",
                                            "limited", "timeout", "elapsed_s"):
            stats[parts[0]] = parts[1]
    sols_bits = [line.split(None, 1)[1].strip() for line in text.splitlines()
                 if line.strip().startswith("sol ")]
    mod, info, (pts, lines, variables, side) = Q.model_for(
        "B_pseudo", PSEUDO, q=7, m=2, verbose=False, side="lines")
    assert side == "lines" and info["order"] == 4
    Y0 = set(json.loads(Y0_PATH.read_text())["solution"])

    # The action of PSEUDO on lines, independently rebuilt from coordinates.
    pos = {p: i for i, p in enumerate(pts)}
    lindex = {s: i for i, s in enumerate(lines)}
    pp, lp = Q.action(PSEUDO, pts, lines, pos, lindex, 7)

    overlaps = Counter()
    distinct = set()
    all_ok = True
    min_row = None
    for idx, bits in enumerate(sols_bits):
        assert len(bits) == len(variables), (idx, len(bits), len(variables))
        chosen_vars = [k for k, c in enumerate(bits) if c == "1"]
        S = {li for k in chosen_vars for li in variables[k]}
        size, bad = Q.verify_solution(pts, lines, variables, chosen_vars, 2, side="lines")
        invariant = all(lp[li] in S for li in S)
        ok = size == 100 and bad == 0 and invariant and len(S) == 100
        all_ok &= ok
        distinct.add(tuple(sorted(S)))
        ov = len(S & Y0)
        overlaps[ov] += 1
        if min_row is None or ov < min_row[0]:
            min_row = (ov, idx, sorted(S & Y0), sorted(S))
    assert len(distinct) == len(sols_bits), "duplicate models/expansions"
    result = dict(
        matrix=PSEUDO, matrix_order=4, projective_order=2, side="lines", m=2,
        log=logpath.name, log_bytes=logpath.stat().st_size,
        log_sha256=hashlib.sha256(logpath.read_bytes()).hexdigest(),
        enumerator_stats=stats,
        exhaustive=(stats.get("status") == "exhausted"),
        solutions_listed=len(sols_bits), distinct_line_sets=len(distinct),
        all_verified=bool(all_ok),
        orbit_variables=len(variables),
        orbit_size_hist={str(s): sum(1 for o in variables if len(o) == s)
                         for s in sorted({len(o) for o in variables})},
        overlap_Y0_histogram={str(k): v for k, v in sorted(overlaps.items())},
        min_overlap_Y0=min_row[0] if min_row else None,
        min_witness_lines=min_row[3] if min_row else None,
        min_witness_shared_lines=min_row[2] if min_row else None,
        conclusion=("Partial time-limited enumeration: %d distinct pseudo-involution "
                    "invariant line-side 2-covers found before cutoff; this is a "
                    "lower bound, not the full count. None is disjoint from Y0 "
                    "(min overlap %d)." % (len(sols_bits), min_row[0])))
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=1) + "\n")
    print(json.dumps({k: v for k, v in result.items()
                      if k not in ("min_witness_lines",)}, indent=1))


if __name__ == "__main__":
    main()

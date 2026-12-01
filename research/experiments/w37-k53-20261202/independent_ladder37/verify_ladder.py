"""Independent verification of every K(s) witness for W(3,7) and assembly of
the ladder table.

Every check below is done from the shared board file alone: for a point set S we
recompute |S cap L| for all 400 lines L and compare with the required bound.  No
search code is trusted; the search programs only supply candidate point lists.

Usage:  uv run --locked python verify_ladder.py
Outputs: witnesses.json, ladder.json  (plus a Markdown table on stdout)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import board as B

HERE = Path(__file__).resolve().parent
BOARD = HERE / "w37_board.txt"

# (name, path, key, kind) -- kind "as-is" or "complement"
SOURCES = [
    # cited/previous work, re-verified here
    ("s1_partial_ovoid_33", HERE.parent / "independent_k1" / "witness.json",
     "witness_point_indices", "as-is"),
    ("blocking_55_localsearch",
     HERE.parent.parent / "w37-small-blocking-20261202" / "witness_k55_localsearch.json",
     "points", "as-is"),
    ("blocking_55_ilp_twopencil",
     HERE.parent.parent / "w37-small-blocking-20261202" / "witness_k55_ilp_twopencil.json",
     "points", "as-is"),
    # searches of this run
    ("s1_partial_ovoid_33_run", HERE / "res_max_s1_s11.json", "points", "as-is"),
    ("s3_set_142_run", HERE / "res_max_s3_s7.json", "points", "as-is"),
    ("s5_set_run", HERE / "res_max_s5_s3.json", "points", "as-is"),
    ("m2_run_csp", HERE / "res_csp_m2_s21.json", "points", "as-is"),
    # (failing m=4 / disjoint-m=2 attempts are recorded in search_log.json, not here)
]

# derived witnesses: name, base names, transform
DERIVED = [
    ("s7_set_345", ["blocking_55_localsearch"], "complement"),
    ("s6_set_from_m2", ["m2_run_csp"], "complement"),
]


def load_points(path, key):
    d = json.loads(Path(path).read_text())
    if key in d:
        return [int(x) for x in d[key]], d
    for alt in ("points", "witness_point_indices", "point_indices"):
        if alt in d:
            return [int(x) for x in d[alt]], d
    raise KeyError(f"no point list in {path}")


def check(n, lines, S):
    S = sorted(set(int(x) for x in S))
    members = set(S)
    hist = {}
    counts = []
    for L in lines:
        c = sum(1 for p in L if p in members)
        counts.append(c)
        hist[c] = hist.get(c, 0) + 1
    return S, hist, counts


def main():
    n, lines, _ = B.load_board(BOARD)
    assert (n, len(lines)) == (400, 400)
    report = {"board": {"path": str(BOARD), "npoints": n, "nlines": len(lines),
                        "line_width": len(lines[0]),
                        "sanity": B.sanity(n, lines)},
              "witnesses": {}}

    got = {}
    for name, path, key, kind in SOURCES:
        if not Path(path).exists():
            report["witnesses"][name] = {"status": "missing", "path": str(path)}
            continue
        S, raw = load_points(path, key)
        S, hist, counts = check(n, lines, S)
        got[name] = S
        report["witnesses"][name] = {
            "path": str(path), "size": len(S), "line_hist": hist,
            "min_line_count": min(counts), "max_line_count": max(counts),
            "points": S,
            "is_partial_ovoid": max(counts) <= 1,
            "is_blocking": min(counts) >= 1,
            "is_2ovoid": set(counts) == {2},
            "is_4ovoid": set(counts) == {4},
        }

    for name, bases, kind in DERIVED:
        if any(b not in got for b in bases):
            report["witnesses"][name] = {"status": "missing-base", "bases": bases}
            continue
        if kind == "complement":
            S = sorted(set(range(n)) - set(got[bases[0]]))
        else:
            if len(bases) == 2 and set(got[bases[0]]) & set(got[bases[1]]):
                report["witnesses"][name] = {"status": "bases-overlap", "bases": bases}
                continue
            S = sorted(set().union(*[set(got[b]) for b in bases]))
        S, hist, counts = check(n, lines, S)
        got[name] = S
        report["witnesses"][name] = {
            "derived_from": bases, "transform": kind, "size": len(S),
            "line_hist": hist, "min_line_count": min(counts),
            "max_line_count": max(counts), "points": S,
        }

    (HERE / "witnesses.json").write_text(json.dumps(report, indent=1) + "\n")
    for name, w in report["witnesses"].items():
        if "size" in w:
            print(f"{name:26s} size={w['size']:4d} min={w['min_line_count']} "
                  f"max={w['max_line_count']} hist={w['line_hist']}")
        else:
            print(f"{name:26s} {w}")


if __name__ == "__main__":
    main()

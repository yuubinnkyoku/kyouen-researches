#!/usr/bin/env python3
"""K0232 Layer-2 aggregation: kind-count reversal bands for circle windows.

Independent recomputation (third system: this script; second: the aggregation
session's in-sandbox JS; first: the published round4_circle_windows.py) of the
fixed-side square-window spectra of the 13 published example circles in
research/experiments/original-claims/output/round4_circle_windows.json
(pinned at commit 9a574ca80380e35ef46fbbc99324218a38c7551e).

For every example the fixed-side spectrum S_n(P) = {|P cap W| : W a fixed
n x n integer square window} is recomputed from the published point set with
exact integer arithmetic. All published fixed_side_checks are re-verified
(fail-closed). The center denominator q is recomputed from the published
center fractions. For each exact point count m that has both a q>=3 circle
and a q<=2 circle among the examples, the kind counts
kinds(n, class) = max over circles in class of |S_n(P)| are compared, and the
reversal band {n : kinds(n, q>=3) < kinds(n, q<=2)} is reported, together with
the equality band and the onset n from which kinds(n, q>=3) >= kinds(n, q<=2)
holds for the rest of the sweep. Both the with-0 and the without-0 spectrum
conventions are reported.

This is a finite observation over the published example circles. It refutes
the unrestricted ordering "same m, same n => kinds(q>=3) >= kinds(q<=2)" and
maps the reversal bands for these pairs; it does not characterize other
circles, and the statistical-tendency layer of K0232 remains unspecified.
"""
import json
import sys
from math import gcd
from pathlib import Path

DEFAULT_INPUT = Path("research/experiments/original-claims/output/round4_circle_windows.json")
SWEEP_MARGIN = 8  # sweep n up to max(diameter)+SWEEP_MARGIN


def lcm(a, b):
    return a // gcd(a, b) * b


def center_denominator(center):
    denoms = []
    for part in center:
        if "/" in part:
            denoms.append(int(part.split("/")[1]))
        else:
            denoms.append(1)
    return lcm(denoms[0], denoms[1])


def spectrum_fixed_side(points, n):
    """{|P cap W|} over all integer n x n windows W (including empty hit 0)."""
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
    pset = list(points)
    out = {0}
    for a in range(minx - n + 1, maxx + 1):
        for b in range(miny - n + 1, maxy + 1):
            out.add(sum(1 for x, y in pset if a <= x < a + n and b <= y < b + n))
    return sorted(out)


def main():
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_INPUT
    data = json.loads(src.read_text(encoding="utf-8"))
    examples = data["examples"]

    rows = []
    checks = mismatches = 0
    for e in examples:
        pts = [tuple(p) for p in e["points"]]
        q = center_denominator(e["center"])
        row = {"name": e["name"], "m": e["m"], "q": q, "points": pts}
        for chk in e.get("fixed_side_checks", []):
            rec = spectrum_fixed_side(pts, chk["n"])
            checks += 1
            if rec != sorted(chk["spectrum"]):
                mismatches += 1
                print(f"MISMATCH {e['name']} n={chk['n']}: published {chk['spectrum']} recomputed {rec}", file=sys.stderr)
        rows.append(row)
    if mismatches:
        print(f"FAIL-CLOSED: {mismatches} published fixed_side_checks disagree with recomputation", file=sys.stderr)
        return 1

    by_m = {}
    for r in rows:
        by_m.setdefault(r["m"], []).append(r)

    result = {
        "input": "research/experiments/original-claims/output/round4_circle_windows.json",
        "input_commit": "9a574ca80380e35ef46fbbc99324218a38c7551e",
        "recomputed_fixed_side_checks": checks,
        "mismatches": mismatches,
        "kinds_convention": "kinds(n) = |S_n(P)| including 0; kinds_no0 excludes 0",
        "comparisons": [],
        "minimal_counterexample": None,
    }
    minimal = None
    for m in sorted(by_m):
        hi = [r for r in by_m[m] if r["q"] >= 3]
        lo = [r for r in by_m[m] if r["q"] <= 2]
        if not hi or not lo:
            continue
        diam = max(max(x for x, _ in r["points"]) - min(x for x, _ in r["points"]) for r in by_m[m])
        diam = max(diam, max(max(y for _, y in r["points"]) - min(y for _, y in r["points"]) for r in by_m[m])) + 1
        nmax = diam + SWEEP_MARGIN
        per_n = []
        for n in range(1, nmax + 1):
            hi_specs = [spectrum_fixed_side(r["points"], n) for r in hi]
            lo_specs = [spectrum_fixed_side(r["points"], n) for r in lo]
            entry = {
                "n": n,
                "kinds_qge3": max(len(s) for s in hi_specs),
                "kinds_qle2": max(len(s) for s in lo_specs),
                "kinds_qge3_no0": max(len([v for v in s if v > 0]) for s in hi_specs),
                "kinds_qle2_no0": max(len([v for v in s if v > 0]) for s in lo_specs),
            }
            entry["reversed"] = entry["kinds_qge3"] < entry["kinds_qle2"]
            entry["reversed_no0"] = entry["kinds_qge3_no0"] < entry["kinds_qle2_no0"]
            per_n.append(entry)
        rev = [e["n"] for e in per_n if e["reversed"]]
        eq = [e["n"] for e in per_n if not e["reversed"]]
        onset = None
        for e in per_n:
            if not any(f["reversed"] for f in per_n if f["n"] >= e["n"]):
                onset = e["n"]
                break
        result["comparisons"].append({
            "m": m,
            "qge3_circles": [f"{r['name']}(q={r['q']})" for r in hi],
            "qle2_circles": [f"{r['name']}(q={r['q']})" for r in lo],
            "sweep_n_range": [1, nmax],
            "reversal_band": rev,
            "non_reversal_n": eq,
            "onset_qge3_ge_qle2_stable": onset,
            "per_n": per_n,
        })
        if rev:
            first = rev[0]
            cand = (m, first)
            if minimal is None or cand < minimal:
                minimal = cand
    result["minimal_counterexample"] = {"m": minimal[0], "n": minimal[1]} if minimal else None

    out = json.dumps(result, indent=1, sort_keys=False) + "\n"
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("kinds_reversal_aggregation.json")
    dst.write_text(out, encoding="utf-8")
    print(f"checks={checks} mismatches={mismatches} comparisons={len(result['comparisons'])} minimal={result['minimal_counterexample']}")
    for c in result["comparisons"]:
        print(f"m={c['m']}: reversal band n in {c['reversal_band']}, stable-onset n={c['onset_qge3_ge_qle2_stable']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""K0232 Layer-3 bounded specification: fixed-side window kind-count statistics
over a fully enumerated finite population of complete lattice circles.

Population Pop(m; Q=8, R2=100): every complete lattice circle with
  - centre (a/q, b/q), 1 <= q <= 8, 0 <= a, b < q, gcd(a, b, q) = 1
    (so q is the exact common denominator of the centre),
  - radius^2 = p/q^2 with 1 <= p <= 100 * q^2 (true radius^2 <= 100),
  - exactly m lattice points on it,
enumerated with exact integer arithmetic (no floating point anywhere in the
enumeration or the window spectra).

For every such circle the fixed-side square-window spectrum
S_n(P) = {|P cap W| : W an n x n integer square window} is computed exactly
(including the empty-window value 0), and kinds_n(P) = |S_n(P)| is recorded
for n in 2..6. Aggregates per (m, n):

  - per class (q >= 3 "hi" vs q <= 2 "lo"): count, mean/min/max kinds_n,
    and the full kinds_n histogram;
  - cross-class three-way pair split over all (hi, lo) pairs:
    hi < lo (reversal: violates the universal reading
    kinds_n(q>=3) >= kinds_n(q<=2) at equal m, n), tie, hi > lo;
  - descriptive radius statistics per class (exact min/max as fractions,
    float mean and Pearson corr(r^2, kinds_n) marked as descriptive floats);
  - full-spectrum witnesses: circles attaining kinds_n = m + 1, the maximum
    possible (all counts 0..m realised).

This is a complete computation over the declared finite population. It gives
K0232 Layer 3 (the "statistical tendency" reading of B457) one fully specified
population instantiation and measurement. It is NOT a universal law about all
circles and does not by itself change K0232's scope-unclear status.

Usage (from repo root):
  python3 research/experiments/circle-window-kinds-population-20261207/scripts/kinds_population_stats.py \
      research/experiments/circle-window-kinds-population-20261207/output \
      [research/experiments/original-claims/output/round4_circle_windows.json]

The optional second input is the published round4 data (commit 9a574ca8).
When given, every circle of that file that also lies in this population is
cross-checked window by window against the independently computed spectra;
any mismatch aborts with rc=1 (fail-closed). Standard library only.
"""
import json
import sys
from collections import Counter
from math import gcd, isqrt
from pathlib import Path

QMAX = 8
R2MAX = 100
MS = (4, 6)
WINDOWS = (2, 3, 4, 5, 6)


def points_on(a, b, q, p):
    """All lattice points on the circle with centre (a/q, b/q) and
    radius^2 = p/q^2, i.e. integer (x, y) with (q x - a)^2 + (q y - b)^2 = p.
    Exact integer arithmetic."""
    pts = set()
    r = isqrt(p) + 1
    for X in range(-r, r + 1):
        rem = p - X * X
        if rem < 0:
            continue
        s = isqrt(rem)
        if s * s != rem:
            continue
        for Y in ({s} if s == 0 else {s, -s}):
            if X % q == (-a) % q and Y % q == (-b) % q:
                pts.add(((X + a) // q, (Y + b) // q))
    return sorted(pts)


def kinds(points, n):
    """kinds_n(P) = |S_n(P)| including the empty-window value 0."""
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
    out = {0}
    for a in range(minx - n + 1, maxx + 1):
        for b in range(miny - n + 1, maxy + 1):
            out.add(sum(1 for x, y in points if a <= x < a + n and b <= y < b + n))
    return len(out)


def pearson(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    sx2 = sum((x - mx) ** 2 for x in xs)
    sy2 = sum((y - my) ** 2 for y in ys)
    if sx2 == 0 or sy2 == 0:
        return None
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return cov / (sx2 * sy2) ** 0.5


def main():
    outdir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    outdir.mkdir(parents=True, exist_ok=True)
    r4path = Path(sys.argv[2]) if len(sys.argv) > 2 else None

    population = {m: {"hi": [], "lo": []} for m in MS}
    census = {}
    for q in range(1, QMAX + 1):
        pmax = R2MAX * q * q
        for a in range(q):
            for b in range(q):
                if gcd(gcd(a, b), q) != 1:
                    continue
                for p in range(1, pmax + 1):
                    pts = points_on(a, b, q, p)
                    m = len(pts)
                    census[m] = census.get(m, 0) + 1
                    if m in MS:
                        rec = {"q": q, "a": a, "b": b, "p": p, "m": m,
                               "kinds": {str(n): kinds(pts, n) for n in WINDOWS}}
                        population[m]["hi" if q >= 3 else "lo"].append(rec)

    result = {
        "population": {
            "definition": ("complete lattice circles: centre (a/q, b/q) with "
                           "1<=q<=8, 0<=a,b<q, gcd(a,b,q)=1 (q = exact common "
                           "denominator), radius^2 = p/q^2 with 1<=p<=100*q^2 "
                           "(true radius^2 <= 100), exact point count m"),
            "QMAX": QMAX,
            "R2MAX": R2MAX,
            "windows": list(WINDOWS),
            "kinds_convention": "kinds_n = |S_n(P)| including the empty-window value 0",
            "epistemic_note": ("complete computation over this declared finite "
                               "population; not a universal law; does not by "
                               "itself change K0232 scope-unclear status"),
        },
        "census_all_m": {str(k): v for k, v in sorted(census.items())},
        "per_class": {},
        "histograms": {},
        "pair_splits": {},
        "radius_stats": {},
        "full_spectrum_witnesses": {},
    }
    for m in MS:
        for cls in ("hi", "lo"):
            recs = population[m][cls]
            for n in WINDOWS:
                vals = [r["kinds"][str(n)] for r in recs]
                result["per_class"][f"m={m},{cls},n={n}"] = {
                    "count": len(vals),
                    "mean": sum(vals) / len(vals) if vals else None,
                    "min": min(vals) if vals else None,
                    "max": max(vals) if vals else None,
                }
                result["histograms"][f"m={m},{cls},n={n}"] = dict(sorted(Counter(vals).items()))
            # exact radius extremes + descriptive floats
            from fractions import Fraction
            frv = [Fraction(r["p"], r["q"] * r["q"]) for r in recs]
            mn, mx = min(frv), max(frv)
            r2f = [float(v) for v in frv]
            result["radius_stats"][f"m={m},{cls}"] = {
                "r2_min": f"{mn.numerator}/{mn.denominator}",
                "r2_max": f"{mx.numerator}/{mx.denominator}",
                "r2_mean_descriptive": sum(r2f) / len(r2f),
                "corr_r2_kinds_descriptive": {
                    str(n): pearson(r2f, [r["kinds"][str(n)] for r in recs]) for n in WINDOWS
                },
            }
        hi, lo = population[m]["hi"], population[m]["lo"]
        for n in WINDOWS:
            lt = eq = gt = 0
            for r1 in hi:
                k1 = r1["kinds"][str(n)]
                for r2 in lo:
                    k2 = r2["kinds"][str(n)]
                    if k1 < k2:
                        lt += 1
                    elif k1 == k2:
                        eq += 1
                    else:
                        gt += 1
            tot = lt + eq + gt
            result["pair_splits"][f"m={m},n={n}"] = {
                "pairs": tot, "hi_lt_lo": lt, "tie": eq, "hi_gt_lo": gt,
                "reversal_rate": lt / tot if tot else None,
            }
        wit = []
        for cls in ("hi", "lo"):
            for r in population[m][cls]:
                for n in WINDOWS:
                    if r["kinds"][str(n)] == m + 1:
                        wit.append({"class": "q>=3" if cls == "hi" else "q<=2",
                                    "center": [f"{r['a']}/{r['q']}", f"{r['b']}/{r['q']}"],
                                    "r2": f"{r['p']}/{r['q'] * r['q']}",
                                    "n": n, "kinds": m + 1})
        result["full_spectrum_witnesses"][f"m={m}"] = wit

    # optional fail-closed cross-check against published round4 data
    if r4path is not None:
        from fractions import Fraction as _Fr
        r4 = json.loads(r4path.read_text(encoding="utf-8"))
        mine = {}
        for m in MS:
            for cls in ("hi", "lo"):
                for r in population[m][cls]:
                    mine[(_Fr(r["a"], r["q"]), _Fr(r["b"], r["q"]),
                          _Fr(r["p"], r["q"] * r["q"]))] = (m, r["kinds"])
        checked = mismatch = 0
        in_bounds_other_m = 0
        for ex in r4["examples"]:
            key = (_Fr(ex["center"][0]), _Fr(ex["center"][1]), _Fr(ex["r2"]))
            if key not in mine:
                # informational: published circle inside the population bounds
                # but with a point count outside MS (kinds not computed here)
                if max(key[0].denominator, key[1].denominator) <= QMAX and key[2] <= R2MAX:
                    in_bounds_other_m += 1
                continue
            m, kmap = mine[key]
            if ex["m"] != m:
                print(f"MISMATCH m for {ex['name']}: {ex['m']} vs {m}", file=sys.stderr)
                mismatch += 1
                continue
            for fsc in ex["fixed_side_checks"]:
                n = fsc["n"]
                if str(n) in kmap:
                    checked += 1
                    if len(set(fsc["spectrum"])) != kmap[str(n)]:
                        print(f"MISMATCH kinds for {ex['name']} n={n}", file=sys.stderr)
                        mismatch += 1
        result["cross_check_round4"] = {
            "input": str(r4path),
            "overlapping_circles": sum(1 for ex in r4["examples"]
                                       if (_Fr(ex["center"][0]), _Fr(ex["center"][1]), _Fr(ex["r2"])) in mine),
            "in_bounds_but_m_outside_ms": in_bounds_other_m,
            "checked_circle_window_pairs": checked,
            "mismatches": mismatch,
        }
        if mismatch:
            print("FAIL-CLOSED: round4 cross-check mismatch", file=sys.stderr)
            return 1

    with open(outdir / "kinds_population_stats.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=1, ensure_ascii=False)
        f.write(chr(10))
    for m in MS:
        with open(outdir / f"kinds_population_per_circle_m{m}.tsv", "w", encoding="utf-8") as f:
            f.write("q\ta\tb\tp\tk2\tk3\tk4\tk5\tk6" + chr(10))
            for cls in ("hi", "lo"):
                for r in sorted(population[m][cls], key=lambda r: (r["q"], r["a"], r["b"], r["p"])):
                    f.write(chr(9).join(str(x) for x in
                             [r["q"], r["a"], r["b"], r["p"]] +
                             [r["kinds"][str(n)] for n in WINDOWS]) + chr(10))
    for m in MS:
        hi, lo = len(population[m]["hi"]), len(population[m]["lo"])
        print(f"m={m}: q>=3 circles={hi}, q<=2 circles={lo}")
        for n in WINDOWS:
            r = result["pair_splits"][f"m={m},n={n}"]
            print(f"  n={n}: reversal {r['hi_lt_lo']}/{r['pairs']} = {r['reversal_rate']:.4f}, tie {r['tie']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""INDEPENDENT verification of a claimed blocking set of W(3,q).

The geometry is rebuilt from the point *coordinates* only (no reuse of the
line list produced by build_w37.py): points are re-read as canonical vectors,
lines are regenerated as the spans of unordered orthogonal pairs, and the
claimed set is checked against those lines.  A witness is accepted only if
every regenerated line meets it.

usage:
  python verify_witness.py                 # verifies every witness_*.json here
  python verify_witness.py file.json       # one file: {"q":7,"points":[ids...]}
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def build(q):
    """points (canonical vectors), lines (point-id lists) from scratch."""

    def canon(v):
        for c in v:
            c %= q
            if c:
                inv = pow(c, -1, q)
                return tuple((x * inv) % q for x in v)
        return None

    def B(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q

    pp = {canon((a, b, c, d))
          for a in range(q) for b in range(q) for c in range(q) for d in range(q)
          if (a, b, c, d) != (0, 0, 0, 0)}
    points = sorted(pp)
    idx = {p: i for i, p in enumerate(points)}
    ls = set()
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            if B(points[i], points[j]) != 0:
                continue
            span = frozenset(
                idx[canon(tuple((a * points[i][t] + b * points[j][t]) % q for t in range(4)))]
                for a in range(q) for b in range(q) if (a or b))
            ls.add(span)
    lines = sorted(sorted(s) for s in ls)
    return points, lines, B


def verify(q, ids, verbose=True):
    points, lines, B = build(q)
    n, nl = len(points), len(lines)
    out = {"q": q, "n_points": n, "n_lines": nl,
           "line_sizes": sorted({len(L) for L in lines}),
           "claimed_size": len(ids), "distinct": len(set(ids)) == len(ids),
           "in_range": all(0 <= i < n for i in ids)}
    if not (out["distinct"] and out["in_range"]):
        out["verdict"] = "REJECTED (malformed set)"
        return out
    S = set(ids)
    uncovered = [li for li, L in enumerate(lines) if not any(p in S for p in L)]
    out["uncovered_lines"] = len(uncovered)
    out["blocks_every_line"] = not uncovered
    out["verdict"] = ("VERIFIED BLOCKING SET" if not uncovered
                      else f"NOT blocking ({len(uncovered)} uncovered lines)")
    # sanity: coordinates of the selected points, and the pairwise structure
    out["coordinates"] = [list(points[i]) for i in sorted(S)]
    if verbose:
        print(f"q={q}: {n} points, {nl} lines, line sizes {out['line_sizes']}")
        print(f"  claimed size {out['claimed_size']}, distinct {out['distinct']}, "
              f"in range {out['in_range']}")
        print(f"  uncovered lines: {len(uncovered)}  ->  {out['verdict']}")
    return out


def main():
    args = [a for a in sys.argv[1:]]
    files = [Path(a) for a in args] if args else sorted(HERE.glob("witness_*.json"))
    if not files:
        print("no witness files given/found")
        return
    summary = {}
    for f in files:
        d = json.loads(Path(f).read_text(encoding="utf-8"))
        q = d.get("q", 7)
        print(f"--- {f.name} ---")
        r = verify(q, d["points"])
        r["source"] = f.name
        r["note"] = d.get("note", "")
        summary[f.name] = r
    outp = HERE / ("verify_" + "_".join(f.stem for f in files) + ".json")
    outp.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("wrote", outp.name)


if __name__ == "__main__":
    main()

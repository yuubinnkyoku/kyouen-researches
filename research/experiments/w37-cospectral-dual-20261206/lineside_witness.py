"""Extract a verified 3-ovoid of Q(4,7) from the round-41 line-side census.

`side="lines"` in quotient.py varies over line orbits and imposes, for every
point orbit, total coverage m*|orbit|; invariance forces the coverage to be
constant on orbits, so a solution is exactly a set of lines of W(3,7) meeting
every point in m = 3 lines.  That is a 3-cover of the lines of W(3,7), i.e. a
3-ovoid of the dual quadrangle Q(4,7) (K1733 duality).

This script re-runs that cell, expands the solution to explicit line ids,
re-verifies the cover by direct counting in quotient.py's own geometry, and
then tests the spectral characterisation on the same model: the 150-line
indicator t must satisfy A_Q w = -8 w for w = t - (3/8)*1, where A_Q is the
line-intersection graph.  A pass means the -8 eigenspace of the dual GQ's
point graph really does contain a {5,-3}-vector, while the same statement for
the W(3,7) point graph is the open question.
"""

import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__),
                                                "..", "w37-quotient-exact-20261206")))
import quotient as Q  # noqa: E402


def load_reps():
    reps = {}
    for f in ("classes.json", "extra_classes.json"):
        d = json.load(open(Q.SRC / f))
        rows = d["classes"] if isinstance(d, dict) else d
        for r in rows:
            reps[r["name"]] = [x for row in r["matrix"] for x in row]
    return reps


def verify_cover(lines, chosen, npoints, m=3):
    """Independent recount: every point on exactly m of the chosen lines."""
    loads = [0] * npoints
    for li in chosen:
        for p in lines[li]:
            loads[p] += 1
    hist = {}
    for v in loads:
        hist[v] = hist.get(v, 0) + 1
    return {"n_lines": len(chosen), "load_histogram": hist,
            "is_3_cover": len(chosen) == 150 and all(v == m for v in loads)}


def spectral_check(lines, chosen, npoints, nlines):
    """A_Q on the line-intersection graph, and the -8 eigenvector condition."""
    sets = [set(L) for L in lines]
    A = np.zeros((nlines, nlines), dtype=np.float64)
    for i in range(nlines):
        si = sets[i]
        for j in range(i + 1, nlines):
            if si & sets[j]:
                A[i, j] = A[j, i] = 1.0
    deg = A.sum(axis=1)
    ev = np.linalg.eigvalsh(A)
    vals = {}
    for x in ev:
        key = round(float(x), 6)
        vals[key] = vals.get(key, 0) + 1

    t = np.zeros(nlines, dtype=np.float64)
    t[list(chosen)] = 1.0
    w = t - 0.375
    resid = float(np.linalg.norm(A @ w + 8.0 * w))
    P8 = (A - 56 * np.eye(nlines)) @ (A - 6 * np.eye(nlines)) / 896.0
    w6 = w - P8 @ w
    defect = sum((sum(1 for li in chosen if p in sets[li]) - 3) ** 2
                 for p in range(npoints))
    return {
        "n": nlines,
        "degree": sorted(set(deg.tolist())),
        "srgb_ok": sorted(set(deg.tolist())) == [56.0],
        "spectrum": vals,
        "cospectral_with_W_point_graph": vals == {-8.0: 175, 6.0: 224, 56.0: 1},
        "w_is_minus8_eigenvector": resid < 1e-6,
        "residual": resid,
        "norm_w6_squared": float(w6 @ w6),
        "defect": defect,
        "identity_14_norm_w6_sq": 14.0 * float(w6 @ w6),
    }


def main():
    reps = load_reps()
    name = "p5_02"
    mod, info, (pts, lines, variables, side) = Q.model_for(
        name, reps[name], q=7, m=3, side="lines", verbose=True)
    assert side == "lines"
    sols, stats, capped = mod.solve(want_all=True)
    print(f"solutions={len(sols)} nodes={stats['nodes']} capped={capped}")

    out = {"cell": name, "side": side, "info": info,
           "n_solutions": len(sols), "nodes": stats["nodes"], "capped": capped,
           "witnesses": []}
    for s in sols:
        chosen = sorted({li for k in s for li in variables[k]})
        v = verify_cover(lines, chosen, len(pts))
        sp = spectral_check(lines, chosen, len(pts), len(lines))
        out["witnesses"].append({"line_ids": chosen, "cover": v, "spectral": sp})
        print("  cover:", v)
        print("  spectral:", {k: sp[k] for k in
                              ("cospectral_with_W_point_graph",
                               "w_is_minus8_eigenvector", "defect",
                               "norm_w6_squared")})
        assert v["is_3_cover"], "extracted set is not a 3-cover"
        assert sp["w_is_minus8_eigenvector"], "not a -8 eigenvector"
        assert sp["defect"] == 0

    with open("output/lineside_witness.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote output/lineside_witness.json")


if __name__ == "__main__":
    main()

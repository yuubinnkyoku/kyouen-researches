"""(m, side) cells for W(3,q) over a genuine finite field, for any prime power q.

`spectrum_mip.py` is restricted to prime q because it canonicalises projective
points with a modular inverse (mod 8 is not a field, so it refuses q = 8).  This
driver uses `gfext` for the field and its GQ-verified incidence matrix, then runs
exactly the same integer program through `spectrum_mip.feasible`:

    N x = m * 1,  x in {0,1}^n

with rows = lines (point side, m-ovoid) or rows = points (line side, m-cover).
For even q, W(3,q) is isomorphic to Q(4,q), so the two sides coincide there and a
disagreement between them would indicate a bug.

The symmetry breaking (fix x[0] = 1) is only used when the transvection group is
checked to be transitive on that side, so it remains a WLOG.
"""

import argparse
import json
from itertools import product
from pathlib import Path

import numpy as np

import spectrum_mip as S
import gfext

OUT = Path(__file__).parent / "output"

# (p, m, monic irreducible polynomial with coefficients in GF(p), constant first)
FIELDS = {
    4: (2, 2, [1, 1, 1]),        # x^2 + x + 1
    8: (2, 3, [1, 1, 0, 1]),     # x^3 + x + 1
    9: (3, 2, [1, 0, 1]),        # x^2 + 1
    16: (2, 4, [1, 1, 0, 0, 1]),  # x^4 + x + 1
}


def field_for(q):
    if q in FIELDS:
        p, m, poly = FIELDS[q]
    else:
        p, m, poly = q, 1, [0, 1]     # prime q
    F = gfext.GF(p, m, poly)
    assert F.is_field(), f"{poly} is not irreducible over GF({p})"
    return F


def transvection_orbits(F, pts, lines):
    """Orbit sizes of the transvection group on points and on lines."""
    q = F.q
    pos = {p: i for i, p in enumerate(pts)}
    lindex = {frozenset(s): i for i, s in enumerate(lines)}

    dirs, seen_dirs = [], set()
    for v in product(range(q), repeat=4):
        nz = next((x for x in v if x != 0), 0)
        if nz == 0:
            continue
        sc = F.inv[nz]
        c = tuple(F.mul[sc][x] for x in v)
        if c not in seen_dirs:
            seen_dirs.add(c)
            dirs.append(c)
    assert len(dirs) == (q ** 4 - 1) // (q - 1)

    def bil(x, y):
        a = F.add[F.mul[x[0]][y[1]]][F.mul[x[2]][y[3]]]
        b = F.add[F.mul[x[1]][y[0]]][F.mul[x[3]][y[2]]]
        return F.sub(a, b)

    point_perms, line_perms = [], []
    for a in dirs:
        pp = []
        for x in pts:
            c = bil(x, a)
            v = [F.add[x[k]][F.mul[c][a[k]]] for k in range(4)]
            nz = next(y for y in v if y != 0)
            sc = F.inv[nz]
            pp.append(pos[tuple(F.mul[sc][y] for y in v)])
        point_perms.append(pp)
        line_perms.append([lindex[frozenset(pp[i] for i in s)] for s in lines])

    def orbit(seed, perms, universe):
        seen, front = {seed}, [seed]
        uni = set(universe)
        while front:
            nxt = []
            for x in front:
                for perm in perms:
                    y = frozenset(perm[o] for o in x) if isinstance(x, frozenset) else perm[x]
                    if y in uni and y not in seen:
                        seen.add(y)
                        nxt.append(y)
            front = nxt
        return len(seen)

    # both sides are orbits of *indices*; `line_perms` already maps line index to
    # line index, so feed it an integer seed, not a set of point indices.
    return (orbit(0, point_perms, range(len(pts))),
            orbit(0, line_perms, range(len(lines))))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--sides", default="point,line")
    ap.add_argument("--ms", default="1")
    ap.add_argument("--time-limit", type=float, default=600.0)
    ap.add_argument("--symmetry-break", action="store_true", default=False)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    q = args.q
    F = field_for(q)
    pts, lines, N = gfext.build(F)
    n = len(pts)
    N = np.array(N, dtype=np.int8)
    print(f"W(3,{q}) over GF({F.p}^{F.m}): {n} points, {n} lines, GQ verified",
          flush=True)

    p_orbit, l_orbit = transvection_orbits(F, pts, lines)
    print(f"transvection orbits: points {p_orbit}/{n}, lines {l_orbit}/{n}", flush=True)

    point_sets = [set(np.nonzero(N[:, p])[0].tolist()) for p in range(n)]
    line_sets = [set(np.nonzero(N[l])[0].tolist()) for l in range(n)]

    results = {}
    for side in args.sides.split(","):
        trans = (p_orbit if side == "point" else l_orbit) == n
        A = N if side == "point" else N.T
        other = line_sets if side == "point" else point_sets
        for m in [int(x) for x in args.ms.split(",")]:
            if not 1 <= m <= q:
                continue
            fix = bool(args.symmetry_break and trans)
            name, msg, wit = S.feasible(A, m, args.time_limit, fix_first=fix)
            rec = {"side": side, "m": m, "status": name, "fixed_first": fix}
            if wit is not None:
                chosen = set(wit)
                hist = {}
                for s in other:
                    k = len(s & chosen)
                    hist[str(k)] = hist.get(str(k), 0) + 1
                rec.update(witness_size=len(wit), histogram=hist,
                           witness_ok=hist == {str(m): n}, witness=wit)
            results[f"{side}_m{m}"] = rec
            print(f"{side:5s} m={m}: {name:10s} size={rec.get('witness_size')} "
                  f"ok={rec.get('witness_ok')}", flush=True)

    payload = {"q": q, "field": f"GF({F.p}^{F.m})", "poly": F.poly, "n": n,
               "transvection_point_orbit": p_orbit, "transvection_line_orbit": l_orbit,
               "results": results}
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(json.dumps(payload, indent=1))
    print(json.dumps({k: v["status"] for k, v in results.items()}))
    return payload


if __name__ == "__main__":
    main()

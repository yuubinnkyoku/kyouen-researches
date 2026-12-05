"""All lines of PG(3,q) by RREF, and the polarity pairing on non-isotropic ones.

A line is a 2-dimensional subspace, which has a unique reduced row-echelon basis
with pivot columns i < j.  That enumerates every line exactly once and costs
q^2-ish work per line -- no dedupe over point pairs, which is what makes the
2450 non-isotropic lines of PG(3,7) cheap to obtain.

The polarity: for a non-isotropic line M spanned by u, v the perpendicular
M^perp is the index set perp[u] & perp[v] (a line of PG(3,q) again).  M is
isotropic exactly when <u,v> = 0, and then M^perp = M.

    python lines.py --q 7      # counts + assertion of the polar-pair theorem
"""

import argparse
import itertools
import sys

HERE = __file__.rsplit("/", 1)[0] if "/" in __file__ else "."
sys.path.insert(0, HERE)

import wplane  # noqa: E402


def rref_lines(q):
    """Every 2-dim subspace as (u, v): RREF basis rows, q-vectors of length 4.

    Row u has pivot i, so u is zero before i and at j; it is free at columns
    k > i, k != j.  Row v has pivot j, so v is zero before j (i included) and
    free at columns k > j.  Every line appears exactly once.
    """
    out = []
    for i, j in itertools.combinations(range(4), 2):
        a_cols = [k for k in range(i + 1, 4) if k != j]
        b_cols = [k for k in range(j + 1, 4)]
        for av in itertools.product(range(q), repeat=len(a_cols)):
            u = [0, 0, 0, 0]
            u[i] = 1
            for k, c in zip(a_cols, av):
                u[k] = c
            for bv in itertools.product(range(q), repeat=len(b_cols)):
                v = [0, 0, 0, 0]
                v[j] = 1
                for k, c in zip(b_cols, bv):
                    v[k] = c
                out.append((tuple(u), tuple(v)))
    return out


def all_lines(q):
    pts = wplane.points_lex(q)
    idx = {p: i for i, p in enumerate(pts)}
    seen = set()
    iso, noniso = [], []
    for u, v in rref_lines(q):
        assert any(u) and any(v)
        assert wplane.canon(u, q) != wplane.canon(v, q)
        pts_set = set()
        for s in range(q):
            for t in range(q):
                if s or t:
                    w = tuple((s * a + t * b) % q for a, b in zip(u, v))
                    pts_set.add(idx[wplane.canon(w, q)])
        key = frozenset(pts_set)
        if key in seen:
            raise AssertionError("line enumerated twice")
        seen.add(key)
        (iso if wplane.dot(u, v, q) == 0 else noniso).append(tuple(sorted(key)))
    return pts, iso, noniso


def polar_pairs(q):
    """(M, M^perp) pairs of non-isotropic lines, one per pair."""
    pts, iso, noniso = all_lines(q)
    geo = wplane.build(q)
    perp = [set(v) for v in geo["perp"]]
    out = []
    seen = set()
    for M in noniso:
        if M in seen:
            continue
        a, b = M[0], M[1]
        Mp = tuple(sorted(perp[a] & perp[b]))
        assert len(Mp) == q + 1, ("perp of a line is not a line", len(Mp))
        assert Mp in set(noniso), "perp of a non-isotropic line is isotropic"
        assert Mp != M
        seen.add(M)
        seen.add(Mp)
        out.append((M, Mp))
    assert len(seen) == len(noniso)
    assert len(out) * 2 == len(noniso)
    return geo, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    a = ap.parse_args()
    geo, pairs = polar_pairs(a.q)
    pts, iso, noniso = all_lines(a.q)
    print(f"q={a.q} points={len(pts)} iso={len(iso)} noniso={len(noniso)} "
          f"pairs={len(pairs)}")
    assert len(pts) == geo["n"]
    assert len(iso) == (a.q + 1) * (a.q * a.q + 1)
    assert set(iso) == set(geo["iso_lines"]), "RREF lines disagree with wplane"
    assert len(iso) + len(noniso) == (a.q * a.q + 1) * (a.q * a.q + a.q + 1)
    print("checks ok: iso set identical to wplane, total = (q^2+1)(q^2+q+1)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

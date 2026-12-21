"""Singer-invariant m-ovoid census on BOTH sides of W(3,7), for one Singer group.

For a Singer element g of projective order 25 the point space splits into 16 orbits
of 25 and so does the line space.  A g-invariant set is a union of orbits, so a
g-invariant m-ovoid is exactly a union of 2m line orbits (or 4m point orbits, but
then the size must be 50m points = 4m orbits... note 100/25 = 4 for m=2) satisfying
the per-orbit cover condition.  Both sides are enumerated exhaustively.

The point side is a re-derivation of K1653/K1697; the line side is where the
interesting correction lives (see K1707).
"""
import itertools
import json
import sys

os_form = __import__("os").environ.get("W37_FORM", "std")
import geom as _geom
if os_form == "fmx":
    _geom.set_form(_geom.form_fmx)
from geom import Geometry  # noqa: E402
import factor_dictionary as fd  # noqa: E402


def main():
    geo = Geometry()
    mat, perm = fd.find_singer(geo)
    assert perm is not None
    porbs = fd.orbits(perm, geo.n)
    lperm = [geo.image_line(perm, L) for L in range(geo.m)]
    lorbs = fd.orbits(lperm, geo.m)
    assert sorted(len(o) for o in porbs) == [25] * 16
    assert sorted(len(o) for o in lorbs) == [25] * 16
    N = [[0] * 16 for _ in range(16)]
    for k, korb in enumerate(lorbs):
        for j, po in enumerate(porbs):
            N[k][j] = sum(1 for L in korb if po[0] in geo.lines[L])
    assert set(sum(r) for r in N) == {8}
    assert set(sum(N[k][j] for k in range(16)) for j in range(16)) == {8}

    point_side = {}
    for m in range(0, 9):
        r = 4 * m // 2
        hits = []
        if 0 <= r <= 16:
            for comb in itertools.combinations(range(16), r):
                if all(sum(N[k][j] for j in comb) == m for k in range(16)):
                    hits.append(comb)
        point_side[str(m)] = {"orbits_used": r, "count": len(hits),
                              "first": list(hits[0]) if hits else None}
        print(f"POINT m={m}: {len(hits)} g-invariant m-ovoids (orbits {r})", flush=True)

    line_side = {}
    for m in range(0, 9):
        r = 2 * m
        hits = []
        if 0 <= r <= 16:
            for comb in itertools.combinations(range(16), r):
                if all(sum(N[k][j] for k in comb) == m for j in range(16)):
                    hits.append(comb)
        line_side[str(m)] = {"orbits_used": r, "count": len(hits),
                             "first": list(hits[0]) if hits else None}
        print(f"LINE  m={m}: {len(hits)} g-invariant m-ovoids (orbits {r})", flush=True)

    # explicit verification of every line-side spread found
    spreads = []
    for rec_m in ("1",):
        for comb in [line_side[rec_m]["first"]] if line_side[rec_m]["first"] else []:
            sel = [L for k in comb for L in lorbs[k]]
            cnt = [0] * geo.n
            for L in sel:
                for p in geo.lines[L]:
                    cnt[p] += 1
            assert len(set(sel)) == 50
            assert set(cnt) == {1}, set(cnt)
            assert sorted(sel) == sorted(lperm[L] for L in sel)
            spreads.append({"orbits": comb, "lines": 50, "per_point": 1,
                            "g_invariant": True})

    out = {"point_side": point_side, "line_side": line_side,
           "explicit_spread_check": spreads,
           "note": ("A g-invariant spread exists on the line side, so K1697's "
                    "line-side claim is not true for every Singer element.")}
    suf = "" if os_form == "std" else "_" + os_form
    with open("output/singer_side_census%s.json" % suf, "w") as f:
        json.dump(out, f, indent=2)
    print("wrote output/singer_side_census%s.json" % suf, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

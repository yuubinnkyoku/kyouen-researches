"""Driver: sweep q for Singer-invariant m-ovoids / m-covers of W(3,q).

For q = 3, 5, 7 the whole ladder is enumerated (every union of orbits, so every
m at once).  For q = 11, 13 the full 2^(2(q+1)) sweep is out of reach, so a
list of target m values is enumerated instead.

Every union reported as a solution is re-checked by the slow, independent
verifier in geo.py (all lines / all points, no bit tricks), and the result is
recorded per (q, side, m).  Outputs are deterministic: fixed seed, sorted keys,
no timing fields.
"""

import io
import json
import os
import sys
from itertools import combinations
from math import comb

import geo as G
import singer_census as S


def census_by_m(orbit_sets, block_masks, ms, report_limit=40):
    """Count Singer-invariant m-ovoids for each requested m, and verify them.

    An orbit has (q^2+1)/2 elements and an m-ovoid has m(q^2+1), so a union of
    orbits is an m-ovoid only when it uses exactly 2m orbits.  We enumerate
    unions of 2m orbits and record the constant that is actually achieved, so
    the reported parameter is measured, never assumed.
    """
    masks = []
    for o in orbit_sets:
        bm = 0
        for i in o:
            bm |= 1 << i
        masks.append(bm)
    first = block_masks[0]
    rest = block_masks[1:]
    out = {}
    for m in ms:
        k = 2 * m
        if k > len(orbit_sets):
            out[str(m)] = {"count": None, "note": "needs %d orbits, only %d exist" % (k, len(orbit_sets))}
            continue
        good = []
        for combo in combinations(range(len(orbit_sets)), k):
            S_mask = 0
            for b in combo:
                S_mask |= masks[b]
            c0 = bin(first & S_mask).count("1")
            ok = True
            for bm in rest:
                if bin(bm & S_mask).count("1") != c0:
                    ok = False
                    break
            if ok:
                good.append((combo, c0))
        attained = sorted({c for _, c in good})
        out[str(m)] = {
            "count": len(good),
            "orbits_used": k,
            "attained_constants": attained,
            "combos": [list(c) for c, _ in good[:report_limit]],
        }
    return out


def predict_point(q, m):
    if m % 2:
        return 0
    k = (q + 1) // 2
    if m // 2 > k:
        return 0
    return comb(k, m // 2)


def predict_line(q, m):
    table = {0: 1, 1: 1, (q + 1) // 2: 2 * (q - 1), q: 1, q + 1: 1}
    return table.get(m, 0)


def unflatten(orbit_sets, combo):
    out = []
    for b in combo:
        out.extend(orbit_sets[b])
    return sorted(out)


def run_q(q, ms_points=None, ms_lines=None, seed=20261208, full=False):
    geo, A, T, pperm, lperm = S.singer_data(q, seed=seed)
    porb = S.orbits_of(pperm)
    lorb = S.orbits_of(lperm)

    if full:
        point_all = S.census(porb, geo["line_mask"])
        line_all = S.census(lorb, geo["point_mask"])
        point_tab = {str(m): {"count": len(v), "combos": [list(x) for x in v[:40]]}
                     for m, v in sorted(point_all.items())}
        line_tab = {str(m): {"count": len(v), "combos": [list(x) for x in v[:40]]}
                    for m, v in sorted(line_all.items())}
        pmode = lmode = "full"
    else:
        point_tab = census_by_m(porb, geo["line_mask"], ms_points)
        line_tab = census_by_m(lorb, geo["point_mask"], ms_lines)
        pmode = lmode = "by_m"

    # independent verification of every reported union
    ver = {}
    for tag, tab, orbit_sets in (("point", point_tab, porb), ("line", line_tab, lorb)):
        for m, rec in tab.items():
            if rec.get("count") in (None, 0):
                continue
            sel = [unflatten(orbit_sets, c) for c in rec["combos"]]
            if tag == "point":
                checks = [G.check_ovoid(geo, s) for s in sel]
            else:
                checks = [G.check_cover(geo, s) for s in sel]
            ver["%s_%s" % (tag, m)] = {
                "checked": len(sel),
                "expected_m": int(m),
                "all_match": all(c == int(m) for c in checks),
            }

    point_counts = {int(m): rec["count"] for m, rec in point_tab.items()}
    line_counts = {int(m): rec["count"] for m, rec in line_tab.items()}

    return {
        "q": q,
        "seed": seed,
        "singer_matrix": [list(r) for r in A],
        "singer_order": T,
        "projective_singer_order": T // 2,
        "num_points": geo["num_points"],
        "num_lines": geo["num_lines"],
        "point_orbit_sizes": sorted({len(o) for o in porb}),
        "line_orbit_sizes": sorted({len(o) for o in lorb}),
        "point_orbits": len(porb),
        "line_orbits": len(lorb),
        "mode": pmode,
        "point_side": point_tab,
        "line_side": line_tab,
        "point_side_predicted": {str(m): predict_point(q, m) for m in sorted(point_counts)},
        "line_side_predicted": {str(m): predict_line(q, m) for m in sorted(line_counts)},
        "point_side_match": all(point_counts[m] == predict_point(q, m) for m in point_counts),
        "line_side_match": all(line_counts[m] == predict_line(q, m) for m in line_counts),
        "constant_consistent": all(
            rec.get("attained_constants", [int(m)]) == [int(m)]
            for tab in (point_tab, line_tab)
            for m, rec in tab.items()
            if rec.get("count")
        ),
        "verification": {k: ver[k] for k in sorted(ver)},
        "verification_all_ok": all(v["all_match"] for v in ver.values()),
    }


CONFIG = {
    3: {},
    5: {},
    7: {},
}


def main(argv):
    results = []
    for q in (3, 5, 7):
        results.append(run_q(q, full=True))
    results.append(run_q(11, ms_points=[1, 2, 3, 4],
                         ms_lines=[1, 2, 3, 6]))
    results.append(run_q(13, ms_points=[1, 2, 3],
                         ms_lines=[1, 2, 3]))
    # Write the file directly with LF endings: redirecting stdout would pick up
    # the platform newline translation and break the pinned hash.
    text = json.dumps({"seed": 20261208, "results": results}, indent=1, sort_keys=True) + "\n"
    os.makedirs("output", exist_ok=True)
    with io.open("output/singer_ladder.json", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

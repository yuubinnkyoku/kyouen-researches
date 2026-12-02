"""Search for three pairwise disjoint spreads of W(3,7) (=> a 3-cover)."""

import json
import random
import sys
import time

from w37lib import build_space

Q = 7


def exact_cover(sp, avail, rng, node_limit=300000):
    """Partition all 400 points by lines from `avail`. Returns list of line ids or None."""
    line_pts = sp["lines"]
    point_lines = sp["point_lines"]
    linemask = []
    for ps in line_pts:
        m = 0
        for p in ps:
            m |= 1 << p
        linemask.append(m)
    cand = [[l for l in point_lines[p] if l in avail] for p in range(400)]
    chosen = []
    nodes = [0]

    def rec(U):
        nodes[0] += 1
        if nodes[0] > node_limit:
            raise TimeoutError
        if U == 0:
            return True
        # lowest uncovered point
        p = (U & -U).bit_length() - 1
        lst = [l for l in cand[p] if (linemask[l] & U) == linemask[l]]
        if not lst:
            return False
        rng.shuffle(lst)
        # try lines covering the fewest still-uncovered points? all cover 8 new pts
        for l in lst:
            chosen.append(l)
            if rec(U & ~linemask[l]):
                return True
            chosen.pop()
        return False

    try:
        ok = rec((1 << 400) - 1)
    except TimeoutError:
        return None
    return chosen if ok else None


def main():
    t0 = time.time()
    sp = build_space()
    print(f"space built: {len(sp['points'])} points, {len(sp['lines'])} lines, "
          f"{time.time()-t0:.2f}s", flush=True)
    rng = random.Random(20261202)
    all_lines = set(range(400))
    spreads = []
    avail = set(all_lines)
    for k in range(3):
        found = None
        for attempt in range(60):
            r = random.Random(1000 * k + attempt)
            sol = exact_cover(sp, avail, r)
            if sol is not None:
                found = sol
                print(f"spread {k+1}: found on attempt {attempt+1} "
                      f"({len(sol)} lines, {time.time()-t0:.1f}s)", flush=True)
                break
        if found is None:
            print(f"spread {k+1}: FAILED", flush=True)
            return 1
        spreads.append(sorted(found))
        avail -= set(found)

    # verification inside the generator
    cover = [0] * 400
    for s in spreads:
        for l in s:
            for p in sp["lines"][l]:
                cover[p] += 1
    assert all(c == 3 for c in cover), sorted(set(cover))
    assert all(len(s) == 50 for s in spreads)
    allsel = [l for s in spreads for l in s]
    assert len(allsel) == len(set(allsel)) == 150

    out = {
        "q": 7,
        "model": {
            "points": "1-spaces of F_7^4, representative = first non-zero coord 1, "
                      "stored as 4-tuples in lexicographic order of all 2400 non-zero vectors",
            "form": "<x,y> = x0*y2 - x2*y0 + x1*y3 - x3*y1 mod 7",
            "lines": "totally isotropic 2-spaces; each stored as the sorted 8 point indices",
            "point_count": 400,
            "line_count": 400,
        },
        "points": [list(p) for p in sp["points"]],
        "all_lines": [list(l) for l in sp["lines"]],
        "spreads": spreads,
        "cover_lines": sorted(allsel),
        "verification": {
            "distinct_lines": len(set(allsel)),
            "coverage_histogram": {str(c): cover.count(c) for c in set(cover)},
        },
    }
    with open("cover3_w37.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print(f"wrote cover3_w37.json  ({time.time()-t0:.1f}s)", flush=True)
    print("coverage histogram:", out["verification"]["coverage_histogram"])
    return 0


if __name__ == "__main__":
    sys.exit(main())

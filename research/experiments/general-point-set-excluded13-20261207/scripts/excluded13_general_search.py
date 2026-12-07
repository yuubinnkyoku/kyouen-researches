#!/usr/bin/env python3
"""
General point sets: does count m-1 realisable imply count m-3 realisable?

Background:
  K1829 (proved): containment windows, count m-1 iff unique extreme point
    (general finite point sets in Z^2).
  K1830 (proved): lo circles, tangent => BOTH m-1 and m-3 realised (Extension E).
  Open here: for ARBITRARY finite point sets, does some window realising
    count m-1 imply some window realising count m-3?

Window families:
  RECT: all axis-parallel rectangles [l,r) x [b,u), integer edges.
        Complete enumeration: coverage only depends on critical cut positions,
        so edges in [min-1, max+1] suffice (edges beyond change nothing).
  SQ:   all n x n squares [l,l+n) x [b,b+n), n >= 1, any integer position.
        n in [1, span+2], l in [minx-n, maxx+1], b in [miny-n, maxy+1]
        (complete).

count m-1 realisable <=> excluded 1 in spectrum; m-3 <=> excluded 3.

Modes (argv[1]):
  cross                     -> detailed cross analysis, writes output JSON (argv[2])
  exhaustive G MLO MHI OUT  -> all m-point subsets of GxG grid, translation-normalised
  random G M TRIALS SEED OUT -> random m-point subsets of GxG grid (fixed seed)

Fail-closed: internal assertions abort nonzero; JSON always written on success.
"""
import sys, json, random
from itertools import combinations

def spectrum_rect(P):
    m = len(P)
    xs = [p[0] for p in P]; ys = [p[1] for p in P]
    minx, maxx = min(xs), max(xs)
    miny, maxy = min(ys), max(ys)
    out = set()
    ledges = list(range(minx - 1, maxx + 2))
    bedges = list(range(miny - 1, maxy + 2))
    for l in ledges:
        for r in ledges:
            if r <= l: continue
            for b in bedges:
                for u in bedges:
                    if u <= b: continue
                    c = sum(1 for (x, y) in P if l <= x < r and b <= y < u)
                    out.add(m - c)
    return out

def spectrum_sq(P):
    m = len(P)
    xs = [p[0] for p in P]; ys = [p[1] for p in P]
    minx, maxx = min(xs), max(xs)
    miny, maxy = min(ys), max(ys)
    span = max(maxx - minx, maxy - miny)
    out = set()
    for n in range(1, span + 3):
        for l in range(minx - n, maxx + 2):
            for b in range(miny - n, maxy + 2):
                c = sum(1 for (x, y) in P if l <= x < l + n and b <= y < b + n)
                out.add(m - c)
    return out

def normalise(pts):
    minx = min(p[0] for p in pts); miny = min(p[1] for p in pts)
    return tuple(sorted((x - minx, y - miny) for (x, y) in pts))

def check_set(P, m):
    """Return (excl1_rect, excl3_missing_rect_ce, same for sq)."""
    sr = spectrum_rect(P)
    ss = spectrum_sq(P)
    assert 0 in sr and m in sr, "internal error: 0/m not in rect spectrum"
    assert 0 in ss and m in ss, "internal error: 0/m not in sq spectrum"
    ce_r = (1 in sr) and (m >= 5) and (3 not in sr)
    ce_s = (1 in ss) and (m >= 5) and (3 not in ss)
    return (1 in sr), ce_r, (1 in ss), ce_s

CROSS = ((0, 1), (1, 0), (1, 1), (1, 2), (2, 1))

def mode_cross(outpath):
    P = CROSS
    m = len(P)
    sr = sorted(spectrum_rect(P))
    ss = sorted(spectrum_sq(P))
    # witnesses
    wit = {}
    for v in (1, 3):
        w = None
        xs = [p[0] for p in P]; ys = [p[1] for p in P]
        for l in range(-2, 5):
            for r in range(-1, 6):
                for b in range(-2, 5):
                    for u in range(-1, 6):
                        if r <= l or u <= b: continue
                        c = sum(1 for (x, y) in P if l <= x < r and b <= y < u)
                        if m - c == v:
                            w = [l, r, b, u]; break
                    if w: break
                if w: break
            if w: break
        wit["rect_excl%d" % v] = w
    wit_sq = {}
    for v in (1, 3):
        w = None
        for n in range(1, 8):
            for l in range(-4, 6):
                for b in range(-4, 6):
                    c = sum(1 for (x, y) in P if l <= x < l + n and b <= y < b + n)
                    if m - c == v:
                        w = [l, b, n]; break
                if w: break
            if w: break
        wit_sq["sq_excl%d" % v] = w
    res = {
        "mode": "cross", "set": list(P), "m": m,
        "rect_spectrum_excluded": sr,
        "sq_spectrum_excluded": ss,
        "rect_realises_excl1": 1 in sr, "rect_realises_excl3": 3 in sr,
        "sq_realises_excl1": 1 in ss, "sq_realises_excl3": 3 in ss,
        "witnesses_rect": wit, "witnesses_sq": wit_sq,
        "claim": "cross realises square count m-1 (excl 1) but not square "
                 "count m-3 (excl 3); rectangles realise both",
    }
    with open(outpath, "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1)[:1200])
    # fail-closed core claims
    assert 1 in ss and 3 not in ss, "cross sq claim violated"
    assert 1 in sr and 3 in sr, "cross rect claim violated"
    return 0

def mode_exhaustive(g, m_lo, m_hi, outpath):
    cells = [(x, y) for x in range(g) for y in range(g)]
    ce_rect = set(); ce_sq = set()
    sets_checked = 0; m1_rect = 0; m1_sq = 0
    for m in range(m_lo, m_hi + 1):
        for comb in combinations(cells, m):
            P = normalise(comb)
            sets_checked += 1
            r1, cer, s1, ces = check_set(comb, m)
            if r1: m1_rect += 1
            if s1: m1_sq += 1
            if cer: ce_rect.add(P)
            if ces: ce_sq.add(P)
    res = {
        "mode": "exhaustive", "grid": g, "m_range": [m_lo, m_hi],
        "sets_checked": sets_checked,
        "sets_realising_excl1_rect": m1_rect,
        "sets_realising_excl1_sq": m1_sq,
        "counterexamples_rect": len(ce_rect),
        "counterexamples_sq": len(ce_sq),
        "ce_shapes_sq": [list(p) for p in sorted(ce_sq)],
        "ce_shapes_rect": [list(p) for p in sorted(ce_rect)],
    }
    with open(outpath, "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res)[:800])
    return 0

def mode_random(g, m, trials, seed, outpath):
    rng = random.Random(seed)
    cells = [(x, y) for x in range(g) for y in range(g)]
    ce_rect = set(); ce_sq = set()
    m1 = 0
    for _ in range(trials):
        comb = rng.sample(cells, m)
        P = normalise(comb)
        r1, cer, s1, ces = check_set(comb, m)
        if r1: m1 += 1
        if cer: ce_rect.add(P)
        if ces: ce_sq.add(P)
    res = {
        "mode": "random", "grid": g, "m": m, "trials": trials, "seed": seed,
        "sets_realising_excl1": m1,
        "counterexamples_rect": len(ce_rect),
        "counterexamples_sq": len(ce_sq),
        "ce_shapes_sq": [list(p) for p in sorted(ce_sq)],
        "ce_shapes_rect": [list(p) for p in sorted(ce_rect)],
    }
    with open(outpath, "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res)[:600])
    return 0

def main():
    a = sys.argv
    if a[1] == "cross":
        return mode_cross(a[2])
    if a[1] == "exhaustive":
        return mode_exhaustive(int(a[2]), int(a[3]), int(a[4]), a[5])
    if a[1] == "random":
        return mode_random(int(a[2]), int(a[3]), int(a[4]), int(a[5]), a[6])
    print("unknown mode", a[1]); return 1

if __name__ == "__main__":
    sys.exit(main())

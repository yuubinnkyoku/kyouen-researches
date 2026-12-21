"""Structure of the multiplicity-8 class of 55-sets (analogue of the q=5 class-B analysis).

At q=5 the repeated 29-sets (multiplicity 6) are exactly the "star" sets: six 4-fold lines
concurrent in a point p not in S, and the six producing pairs are the star (p, y_i) with one
y_i on each line through p.  The q=7 census shows exactly one repeated class, with
multiplicity 8 = q+1 and line histogram {1:392, 6:8}.  Here we verify for ALL 19600 sets of
that class:

  * the 8 lines meeting S in 6 points are exactly the 8 board lines through one point p;
  * p is not in S;  the 8 lines carry 6 points of S each, S has 55 - 48 = 7 further points;
  * every pair (p, y) with y on one of those lines (8 pairs) produces S, hence
    (census says exactly 8 distinct producing pairs per such set) the producing pairs are
    exactly the star at p;
  * each of the 400 points is the apex of exactly 49 = q^2 of these sets.

Writes class_c.json.  Requires ~2 min.
"""
import json
import time
from pathlib import Path

from w37_model import Model, attach_line_of_pair, collinear_pairs, components_of

HERE = Path(__file__).resolve().parent

t0 = time.time()
m = attach_line_of_pair(Model())
pairs = collinear_pairs(m)
V = m.v
LINE = m.line_masks

# phase A (same construction as census55.py): keep only sets with multiplicity 8
rec = {}
for pid, (x, y) in enumerate(pairs):
    L = m.lines[m.line_of_pair(x, y)]
    Lset = set(L)
    base = 0
    for z in Lset - {x, y}:
        base |= 1 << z
    comps = components_of(m.perp[x] - Lset, m.perp[y] - Lset, m.adj)
    mu, mw = [], []
    for Ut, Wt in comps:
        a = b = 0
        for z in Ut:
            a |= 1 << z
        for z in Wt:
            b |= 1 << z
        mu.append(a)
        mw.append(b)
    usum = [0] * 128
    wsum = [0] * 128
    for T in range(1, 128):
        lb = T & (-T)
        i = lb.bit_length() - 1
        usum[T] = usum[T ^ lb] | mu[i]
        wsum[T] = wsum[T ^ lb] | mw[i]
    for T in range(1, 127):
        mask = base | usum[T] | wsum[127 ^ T]
        rec[mask] = rec.get(mask, 0) + 1
repeated = {mask: c for mask, c in rec.items() if c > 1}
del rec
print("distinct=%d repeated=%d mult_values=%s (%.0fs)"
      % (len(repeated) + sum(1 for c in [0]) * 0, len(repeated),
         sorted(set(repeated.values())), time.time() - t0), flush=True)

# line -> point set, lines through a point
line_pts = [frozenset(L) for L in m.lines]

bad = dict(heavy_not_8=0, no_concurrency=0, apex_in_S=0, heavy_ne_lines_at_apex=0,
           star_pair_fails=0, n_heavy_not_6=0, extra_points=0, star_partner_not_unique=0)
apex_count = {}
cache = {}
n = 0
nstar = 0
t1 = time.time()
for mask, mult_i in repeated.items():
    n += 1
    pts = [z for z in range(V) if (mask >> z) & 1]
    S = frozenset(pts)
    inter = [((mask & z).bit_count(), li) for li, z in enumerate(LINE)]
    heavy = [li for k, li in inter if k == 6]
    if len(heavy) != 8:
        bad["heavy_not_8"] += 1
        continue
    if any(k not in (1, 6) for k, _ in inter):
        bad["n_heavy_not_6"] += 1
        continue
    common = None
    for li in heavy:
        common = line_pts[li] if common is None else (common & line_pts[li])
    if common is None or len(common) != 1:
        bad["no_concurrency"] += 1
        continue
    apex = next(iter(common))
    if (mask >> apex) & 1:
        bad["apex_in_S"] += 1
        continue
    on_union = set()
    for li in heavy:
        on_union |= line_pts[li]
    # the heavy lines are exactly the 8 lines through the apex, so they cover perp(apex)
    if on_union != set(m.perp[apex]):
        bad["extra_points"] += 1
    if len(S & set(m.perp[apex])) != 48 or len(S - set(m.perp[apex])) != 7:
        bad["extra_points"] += 1
    if set(heavy) != set(m.lines_of[apex]):
        bad["heavy_ne_lines_at_apex"] += 1
    apex_count[apex] = apex_count.get(apex, 0) + 1
    # every star pair (apex, y_i) must produce S, where y_i is the unique point of
    # line_i outside S u {apex} (the line meets S in 6 = q-1 points)
    for li in heavy:
        missing = line_pts[li] - S - {apex}
        if len(missing) != 1:
            bad["star_partner_not_unique"] += 1
            continue
        y = next(iter(missing))
        key = (min(apex, y), max(apex, y))
        comps = cache.get(key)
        if comps is None:
            L = m.lines[m.line_of_pair(apex, y)]
            comps = components_of(m.perp[apex] - set(L), m.perp[y] - set(L), m.adj)
            cache[key] = comps
        ok = all(U <= S or W <= S for U, W in comps)
        if not ok:
            bad["star_pair_fails"] += 1
        nstar += 1
res = {
    "repeated_class_sets": len(repeated),
    "multiplicities": sorted(set(repeated.values())),
    "all_checks_zero": all(v == 0 for v in bad.values()),
    "failures": bad,
    "sets_checked": n,
    "apex_points_used": len(apex_count),
    "apex_multiplicity_values": sorted(set(apex_count.values())),
    "sets_per_apex_if_uniform": len(repeated) // max(1, len(apex_count)),
    "expected_q_squared": 49,
    "star_pairs_verified": nstar,
    "timing_s": round(time.time() - t0, 1),
    "note": "the census reports exactly 8 distinct producing pairs for every set of this "
            "class; 8 star pairs produce it, so the producing pairs are exactly the star",
}
json.dump(res, open(HERE / "class_c.json", "w", encoding="utf-8"), indent=1)
print(json.dumps(res, indent=1))

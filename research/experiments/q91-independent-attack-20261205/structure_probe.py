"""structure_probe.py -- the structural facts that govern any exhaustive search.

For P0 a point of W(3,7):
  * the 8 lines through P0 cover exactly 57 points (P0 plus 56 others): the plane
    P0^perp, and they are precisely the points collinear with P0;
  * every line not through P0 meets that plane in exactly one point;
  * consequently a 3-ovoid containing P0 has 17 points in the plane (P0 + 2 on
    each of the 8 lines) and 150-17 = 133 outside, and after a fan is fully
    chosen NOT ONE of the 392 remaining lines is fully determined, i.e. the fan
    yields zero propagation;
  * the residual problem is 343 points / 392 lines of 7 points, with 112 lines
    needing exactly 2 more points and 280 needing exactly 3
    (112*2 + 280*3 = 8*133 = 1064).

Usage: python structure_probe.py
"""
import collections
import json
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
geo = json.load(open(os.path.join(HERE, "data", "w3_7.json")))
LINES = [tuple(l) for l in geo["lines"]]
NL = len(LINES)


def fan_report(P0, rng, trials=300):
    through = [l for l in LINES if P0 in l]
    plane = set()
    for l in through:
        plane.update(l)
    outside = [p for p in range(400) if p not in plane]
    assert len(through) == 8 and len(plane) == 57 and len(outside) == 343
    other = [l for l in LINES if P0 not in l]
    assert len(other) == 392
    meet = collections.Counter(len(set(l) & plane) for l in other)
    status_hist = collections.Counter()
    need_hist = collections.Counter()
    for _ in range(trials):
        status = {P0: 1}
        for l in through:
            rest = [p for p in l if p != P0]
            two = rng.sample(rest, 2)
            for p in rest:
                status[p] = 1 if p in two else 0
        assert len(status) == 57
        det = sum(1 for l in other if all(p in status for p in l))
        status_hist[det] += 1
        nh = collections.Counter()
        for l in other:
            nh[3 - sum(status[p] for p in l if p in plane)] += 1
        need_hist[tuple(sorted(nh.items()))] += 1
    print(f"P0={P0}: |plane|={len(plane)} |outside|={len(outside)} "
          f"lines outside meeting plane in {dict(meet)}")
    print(f"  lines fully determined by a complete fan: {dict(status_hist)} (over {trials} fans)")
    print(f"  (need-per-line, count) patterns: {len(need_hist)} distinct; "
          f"example {list(need_hist)[0]}")
    for pat in list(need_hist)[:1]:
        tot = sum(k * v for k, v in pat)
        print(f"  check: sum need = {tot} = 8*133 = {8*133}")


if __name__ == "__main__":
    rng = random.Random(5)
    for P0 in (0, 1, 17, 123):
        fan_report(P0, rng)

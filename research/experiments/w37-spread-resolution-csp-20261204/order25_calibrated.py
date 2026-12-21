"""Order-25 orbit test for 3-ovoids of W(3,7), self-calibrated.

Round 10 enumerated unions of three orbits of a *Singer cycle of order 50*
(C(8,3) = 56 candidates): every union had plane numbers exactly {17,24} and none
was a 3-ovoid.  An element of order 25 acts with sixteen orbits of size 25, so a
25-invariant 3-ovoid is a union of six of sixteen orbits -- C(16,6) = 8008
candidates, a strictly finer family *not* covered by the order-50 test.

Not every order-25 element can carry an m-ovoid.  The control is internal: for
each element, first enumerate C(16,4) unions demanding exactly 2 points per line.
If none of the 1820 is a 2-ovoid the element is set aside and the m = 3 result
for it is not reported as evidence.  For an element that does carry a 2-ovoid
the m = 3 count is a meaningful (bounded) negative over that orbit system.
"""

from __future__ import annotations

import itertools
import json
import os
import random
import sys
import time

from geom import FORMS, Geometry
from order25_orbits import build_symplectic, order_of, orbits_of


def mask_of(ids) -> int:
    m = 0
    for p in ids:
        m |= 1 << p
    return m


def count_unions(line_masks, orbit_masks, k: int, m: int) -> list:
    hits = []
    need = m * 50
    for combo in itertools.combinations(range(len(orbit_masks)), k):
        mask = 0
        for i in combo:
            mask |= orbit_masks[i]
        if mask.bit_count() != need:
            continue
        if all((mask & lm).bit_count() == m for lm in line_masks):
            hits.append(list(combo))
    return hits


def main(argv) -> int:
    budget = float(argv[1]) if len(argv) > 1 else 90.0
    rng = random.Random(0)
    q = 7
    G = Geometry(q, FORMS["01+23"])
    line_masks = [mask_of(L) for L in G.lines]

    t0 = time.time()
    elements = 0
    with_two = 0
    three_total = 0
    rows = []
    while time.time() - t0 < budget:
        A = build_symplectic(rng, q, G.M)
        if order_of(A, q) != 25:
            continue
        orbs = orbits_of(A, G, q)
        if len(orbs) != 16 or any(len(o) != 25 for o in orbs):
            continue
        elements += 1
        om = [mask_of(o) for o in orbs]
        hit2 = count_unions(line_masks, om, 4, 2)
        if not hit2:
            rows.append({"element": elements, "two_ovoids": 0, "three_ovoids": None})
            continue
        with_two += 1
        hit3 = count_unions(line_masks, om, 6, 3)
        three_total += len(hit3)
        rows.append({"element": elements, "two_ovoids": len(hit2),
                     "three_ovoids": len(hit3), "hits3": hit3[:5]})
        print("element #%d: C(16,4) -> %d 2-ovoid(s); C(16,6) -> %d 3-ovoid(s)"
              % (elements, len(hit2), len(hit3)), flush=True)

    print("\norder-25 elements examined: %d ; carrying a 2-ovoid: %d ; "
          "3-ovoids found in those systems: %d ; %.1f s"
          % (elements, with_two, three_total, time.time() - t0))
    os.makedirs("output", exist_ok=True)
    json.dump({"elements": elements, "with_two_ovoid": with_two,
               "three_ovoid_total": three_total, "rows": rows},
              open(os.path.join("output", "order25_orbits.json"), "w", encoding="utf-8"),
              indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

"""Validate the reformulation on real m-ovoids.

Checks for each solvable control instance (q,m):
  (1) the witness really is an m-ovoid, verified by direct line counting with
      no reference to the CSP machinery;
  (2) the witness meets every line of *every* spread tried, not only the spread
      the encoding happened to use -- this is the claim that makes the
      reformulation lossless;
  (3) the perp identity |S cap p^perp| = (q+1)m - q[p in S] holds for all p.
"""

from __future__ import annotations

import random
import sys
from typing import List

from spread_csp import SpreadCSP, find_spread


def randomised_spread(G, seed: int) -> List[int]:
    """A spread built with a shuffled candidate order, so it differs from the
    deterministic one in spread_csp unless the shuffle is a no-op."""
    rng = random.Random(seed)
    v = len(G.points)
    full = (1 << v) - 1
    masks = [sum(1 << p for p in L) for L in G.lines]
    pl = [list(x) for x in G.point_lines]
    for row in pl:
        rng.shuffle(row)
    chosen: List[int] = []

    def dfs(covered: int) -> bool:
        if covered == full:
            return True
        p = 0
        while covered >> p & 1:
            p += 1
        for li in pl[p]:
            if masks[li] & covered:
                continue
            chosen.append(li)
            if dfs(covered | masks[li]):
                return True
            chosen.pop()
        return False

    if not dfs(0):
        raise RuntimeError("randomised spread failed")
    return chosen


def main(argv) -> int:
    cases = [(3, 2), (5, 2), (5, 3)]
    for q, m in cases:
        csp = SpreadCSP(q, m)
        res = csp.solve(time_limit=120)
        print("(%d,%d) solver status=%s nodes=%d" % (q, m, res["status"], res["nodes"]))
        if res["status"] != "sat":
            print("   no witness, skipped")
            continue
        S = res["witness"]
        mask = 0
        for p in S:
            mask |= 1 << p

        # (1) direct verification, independent of the CSP
        size_ok = mask.bit_count() == m * (q * q + 1)
        counts = [sum(1 for p in L if mask >> p & 1) for L in csp.G.lines]
        print("   (1) |S|=%d expected=%d ok=%s ; line counts distinct=%s all m=%s"
              % (mask.bit_count(), m * (q * q + 1), size_ok, sorted(set(counts)),
                 all(c == m for c in counts)))

        # (2) every spread, not just the encoding's
        spread_ok = True
        tried = 0
        for seed in range(5):
            sp = randomised_spread(csp.G, seed)
            tried += 1
            for li in sp:
                c = sum(1 for p in csp.G.lines[li] if mask >> p & 1)
                if c != m:
                    spread_ok = False
                    print("   (2) FAIL: spread line has %d points" % c)
                    break
            if not spread_ok:
                break
        print("   (2) old spread had %d lines; %d further spreads each give exactly %d per line: %s"
              % (len(csp.spread), tried, m, spread_ok))

        # (3) perp identity
        csp.check_perp_identity(S)
        print("   (3) |S cap p^perp| = (q+1)m - q[p in S] holds for all %d points" % csp.v)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

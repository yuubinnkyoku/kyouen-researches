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


def check_stored_q7() -> None:
    """Does the encoding accept the stored q=7 witnesses?

    This separates "the encoding is wrong at q=7" from "the search is too weak".
    The stored 2-ovoid parts and the 4-ovoid are re-checked against *this*
    geometry first, so a label mismatch shows up as an explicit failure rather
    than a silent pass.
    """
    import json
    import os

    repo = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
    w37 = os.path.join(repo, "research", "experiments", "w37-k53-20261202")
    cases = [
        (2, os.path.join(w37, "independent_m3_partitions", "partition_2ovoids.json")),
        (4, os.path.join(w37, "independent_audit109", "ovoid_q7_m4.json")),
    ]
    for m, path in cases:
        data = json.load(open(path, encoding="utf-8"))
        if m == 2:
            sets = [data["parts"][k] for k in sorted(data["parts"])]
        else:
            sets = [data["points"]]
        csp = SpreadCSP(7, m)
        for si, S in enumerate(sets):
            Sm = set(S)
            if not csp.check(S):
                print("   stored q=7 m=%d set %d: NOT an m-ovoid in this labelling" % (m, si))
                continue
            dom = [0] * len(csp.spread)
            ok = True
            for vi, li in enumerate(csp.spread):
                bits = 0
                for off, p in enumerate(csp.G.lines[li]):
                    if p in Sm:
                        bits |= 1 << off
                if bits.bit_count() != m:
                    ok = False
                    break
                dom[vi] = 1 << csp.values.index(bits)
            if not ok:
                print("   stored q=7 m=%d set %d: spread line does not carry %d points" % (m, si, m))
                continue
            kept = csp.propagate(dom)
            print("   stored q=7 m=%d set %d: is an m-ovoid, and the encoding "
                  "propagates it without wipeout: %s" % (m, si, kept))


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

    print("stored q=7 witnesses against this encoding:")
    check_stored_q7()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

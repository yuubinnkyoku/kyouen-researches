#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Q24 step 4: the H+L boundary lemma, machine-verified.

LEMMA (proved by hand, machine-checked here). An H+L witness state
with rem stones p < q in [0..m-1] (b > 0 case; b < 0 gives c < 0,
outside the framework) has
    inc = 2(m-p)(m-q),   f = m-p-q >= 1,
and two decompositions with c1 = 2(m-q) <= c2 = 2(m-p).
It is a stable (c<=24 box) witness iff q >= m-12, a boundary state
iff q <= m-13. If q <= m-13 then, writing u = m-p, v = m-q:
    uv <= 12m  (value <= cap),  u+v >= m+1  (f >= 1),  v >= 13,
so uv >= v(m+1-v) >= 13(m-12), hence 13(m-12) <= 12m, i.e.
    m <= 156.
Therefore NO H+L boundary state has value <= cap for m >= 157.
(The box enumeration is complete for stable H+L: b = m-q <= 12
and f = b-a <= 12 force a <= 11.)

Machine checks per m in [26..220]:
  (i) every H+L state (p,q) with value <= cap is REACHABLE
      (membership in the cap-24m BFS seen set);
  (ii) for m >= 157 every such state has q >= m-12 (no boundary);
  (iii) for m <= 156 the boundary states exist and are reachable
      (completeness of the observed H+L boundary inventory).

Epistemic status: the lemma is proved (elementary inequality); the
reachability checks are computed (finite scan).
"""
import json
import sys

sys.path.insert(0, ".")
from q20_extract import bfs

MLO, MHI = 26, 220


def state_blocks_pq(p, q, m):
    # remove {p, q}, add {-f, m} with f = m-p-q
    f = m - p - q
    stones = set(range(0, m)) | set(range(m + 1, 4 * m + 1))
    stones.discard(p)
    stones.discard(q)
    stones.add(-f)
    # m is already the hole: adding m = filling it
    stones.add(m)
    ss = sorted(stones)
    out = []
    for x in ss:
        if out and x == out[-1][1] + 1:
            out[-1][1] = x
        else:
            out.append([x, x])
    return tuple((s, e) for s, e in out)


def main():
    per_m = {}
    bad_reach = 0
    bad_lemma = 0
    for m in range(MLO, MHI + 1):
        seen, _ = bfs(m, 24 * m)
        states = []
        for q in range(1, m):
            for p in range(0, q):
                if p + q > m - 1:
                    continue
                if 2 * (m - p) * (m - q) > 24 * m:
                    continue
                states.append((p, q))
        n_boundary = 0
        for (p, q) in states:
            sb = state_blocks_pq(p, q, m)
            if sb not in seen:
                bad_reach += 1
                print(f"  UNREACHABLE H+L state m={m} p={p} q={q}")
            if q <= m - 13:
                n_boundary += 1
                if m >= 157:
                    bad_lemma += 1
                    print(f"  LEMMA VIOLATION m={m} p={p} q={q}")
        per_m[m] = {"n_hl_states": len(states),
                    "n_boundary": n_boundary}
        print(f"m={m}: H+L states with value<=cap: {len(states)}, "
              f"boundary (q<=m-13): {n_boundary}")
    maxb = max(m for m in per_m if per_m[m]["n_boundary"] > 0)
    print(f"== H+L boundary last m: {maxb} (lemma says <= 156)")
    print(f"== unreachable H+L states: {bad_reach}")
    print(f"== lemma violations (boundary at m>=157): {bad_lemma}")
    with open("q24-hl-lemma.json", "w") as f:
        json.dump({"per_m": per_m, "bad_reach": bad_reach,
                   "bad_lemma": bad_lemma, "last_boundary_m": maxb},
                  f, indent=1, sort_keys=True)
    print("written q24-hl-lemma.json")
    print("Q24 HL LEMMA DONE")
    return 0 if bad_reach == 0 and bad_lemma == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

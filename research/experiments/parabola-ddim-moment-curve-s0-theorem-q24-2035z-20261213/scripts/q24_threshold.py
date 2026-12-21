#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Q24 step 2: exact stabilization threshold of the cap-24m
reachable set, by full BFS scan over m in [26..220].

For every m in the scan range we compare the cap-24m BFS reachable
state set against {valid 9-class box witness states} + {identity}:

  extra    = reachable states that are neither witness nor identity
             (boundary states: c>24 column witnesses whose affine
             value form dips under the cap below a crossing point)
  missing  = valid witness states that are NOT reachable at m

M24 (computed) = the smallest M such that for ALL m in [M..220]:
extra = 0 and missing = 0, i.e. reachable == witnesses + identity.

Scan starts at m=26 (K2290 lemma 4: box validity is m-independent
for m >= 26; below that validity is m-dependent and the comparison
is not well-posed). The per-m extra STATE data is recomputed by
q24_boundary.py (self-contained); this script stores per-m counts.

Epistemic status: computed (finite scan; a universal claim for all
m >= M24 needs the symbolic critical-value method, future work).
"""
import json
import sys

sys.path.insert(0, ".")
from q20_extract import bfs
from q24_census import (form_of, valid_at, blocks_of, state_blocks,
                        gen_hl, gen_hr, gen_lr, gen_hlr, gen_hll,
                        gen_hllr, gen_hlll, gen_hlllr, gen_hrr,
                        M_CHECK)

MLO, MHI = 26, 220


def framework_witnesses():
    out = []
    for gen in (gen_hl, gen_hr, gen_lr, gen_hlr, gen_hll, gen_hllr,
                gen_hlll, gen_hlllr, gen_hrr):
        for cls, key, rem, add in gen():
            c, d = form_of(rem, add)
            if not (2 <= c <= 24) or (c == 24 and d > 0):
                continue
            if not valid_at(rem, add, M_CHECK):
                continue
            out.append((cls, key, rem, add, (c, d)))
    return out


def main():
    fw = framework_witnesses()
    assert len(fw) == 442, len(fw)
    per_m = {}
    extra_total = 0
    for m in range(MLO, MHI + 1):
        seen, _ = bfs(m, 24 * m)
        ident = blocks_of(sorted(set(range(0, m))
                                 | set(range(m + 1, 4 * m + 1))))
        wstates = set()
        for w in fw:
            assert valid_at(w[2], w[3], m), (w[0], m)
            wstates.add(state_blocks(w[2], w[3], m))
        extra = sorted(set(seen) - wstates - {ident})
        missing = sorted(wstates - set(seen))
        per_m[m] = {
            "nstates": len(seen),
            "nvals": len(set(seen.values())),
            "n_extra": len(extra),
            "n_missing": len(missing),
        }
        extra_total += len(extra)
        tag = ""
        if extra or missing:
            tag = f"  EXTRA {len(extra)} MISSING {len(missing)}"
        print(f"m={m}: {len(seen)} states, {len(set(seen.values()))} "
              f"values{tag}")
    # stabilization threshold
    M24 = None
    for M in range(MLO, MHI + 1):
        ok = all(per_m[m]["n_extra"] == 0 and per_m[m]["n_missing"] == 0
                 for m in range(M, MHI + 1))
        if ok:
            M24 = M
            break
    print(f"== M24 (stabilization threshold, scan [{MLO},{MHI}]): "
          f"{M24}")
    print(f"   total extra states over scan: {extra_total}")
    ex_ms = [m for m in range(MLO, MHI + 1) if per_m[m]["n_extra"]]
    mi_ms = [m for m in range(MLO, MHI + 1) if per_m[m]["n_missing"]]
    print(f"   m with extras: [{ex_ms[0]}..{ex_ms[-1]}] "
          f"({len(ex_ms)} values)" if ex_ms else "   no extras")
    print(f"   m with missing witnesses: {mi_ms}")
    with open("q24-threshold.json", "w") as f:
        json.dump({"M24": M24, "range": [MLO, MHI],
                   "witnesses": len(fw), "per_m": per_m},
                  f, indent=1, sort_keys=True)
    print("written q24-threshold.json")
    print("Q24 THRESHOLD DONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())

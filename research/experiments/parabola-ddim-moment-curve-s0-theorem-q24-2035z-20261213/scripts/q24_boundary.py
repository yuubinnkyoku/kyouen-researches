#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Q24 step 3: decomposition of the cap-24m boundary states.

The threshold scan (q24_threshold.py) found that for m in [26,156]
the reachable set = {442 c<=24 witnesses} + {identity} + extras
(14,873 extra-state instances; 0 for m >= 157). This script asks:

  (A)  does EVERY extra state decompose as a column witness with
       c > 24 (i.e. the 3-column framework is COMPLETE for the
       cap-24m reachable set at state level over the whole scan)?
       Decomposition: match the slope multiset of rem vs add
       (L: a -> -f, slope 0; H: m-b -> m, slope 1; R: 4m-e -> 4m+g,
       slope 4); add stones pin their columns (-f < 0 -> L,
       m -> H, > 4m -> R); rem stones in [0..m-1] are L or H,
       in [m+1..4m] are H or R (enumerated). The class (nL, nH, nR)
       is pinned by the add stones, so all decompositions of one
       state lie in the SAME class; the CANONICAL decomposition is
       the one with minimal c (used for the family inventory).
  (B)  decomposition ambiguity: states can have several parameter
       decompositions with different c (e.g. H+L rem stones p<q
       give c1 = 2(m-q) and c2 = 2(m-p)). High-c "witnesses" at
       large m are then simultaneously c<=24 stable witnesses --
       the S-family probe at m=220 (H+L+L a=(1,S-4), f=(1,2),
       b=S, c=2S in [424..440]) is reachable for every valid S,
       because the same state is the stable witness
       a=(1,220-S), f=(1,2), b=224-S with c = 2(224-S) <= 24.
       No unreachable-witness counterexample found: on the scan,
       every valid column-witness state with value <= cap that
       occurs in these probes is reachable.

Self-contained: recomputes the extras by BFS (same engine as
q24_threshold.py); reads no JSON.

Epistemic status: computed (finite per-state decomposition over
the scan range; the m >= 157 equality and the [26,156] boundary
are machine-verified per m, no universal claim beyond the scan).
"""
import json
import sys
from itertools import product

sys.path.insert(0, ".")
from q20_extract import bfs
from q24_census import (form_of, valid_at, blocks_of, state_blocks)
from q24_threshold import framework_witnesses, MLO, MHI


def decode(blocks, m):
    stones = set()
    for s, e in blocks:
        stones.update(range(s, e + 1))
    W = set(range(0, m)) | set(range(m + 1, 4 * m + 1))
    return sorted(W - stones), sorted(stones - W)


def decompose(rem, add, m):
    """All column-witness decompositions of (rem, add) at m.
    Returns list of (class, params, form) with form == (c, d)."""
    lad = [x for x in add if x < 0]
    had = [x for x in add if x == m]
    rad = [x for x in add if x > 4 * m]
    assert len(lad) + len(had) + len(rad) == len(add), (rem, add, m)
    assert len(had) <= 1
    opts = []
    for x in rem:
        o = []
        if 0 <= x <= m - 1:
            o.append(("L", x))            # a = x
            o.append(("H", m - x))        # b = m - x (b != 0 since x != m)
        if m + 1 <= x <= 4 * m:
            o.append(("H", m - x))        # b < 0
            o.append(("R", 4 * m - x))    # e >= 0
        opts.append(o)
    out = []
    for pick in product(*opts):
        kinds = [k for k, _ in pick]
        if (kinds.count("H") != len(had)
                or kinds.count("L") != len(lad)
                or kinds.count("R") != len(rad)):
            continue
        remf = []
        addf = []
        ok = True
        for (k, p), x in zip(pick, rem):
            if k == "L":
                if p < 0 or p > m - 1:
                    ok = False
                    break
                remf.append((0, p))
            elif k == "H":
                b = p
                if b == 0 or b < -3 * m or b > m:
                    ok = False
                    break
                remf.append((1, -b))
            else:
                e = p
                if e < 0 or e > 3 * m - 1:
                    ok = False
                    break
                remf.append((4, -e))
        if not ok:
            continue
        for x in lad:
            addf.append((0, x))           # stone -f, beta = -f < 0
        for _ in had:
            addf.append((1, 0))
        for x in rad:
            addf.append((4, x - 4 * m))   # g = x - 4m
        if not valid_at(remf, addf, m):
            continue
        c, d = form_of(remf, addf)
        nL, nH, nR = len(lad), len(had), len(rad)
        cls = f"{nH}*H+{nL}*L+{nR}*R"
        params = tuple(sorted(remf)) + tuple(sorted(addf))
        out.append((cls, params, (c, d)))
    return out


def main():
    fw = framework_witnesses()
    total = 0
    undecomposed = []
    amb_states = 0
    cls_hist = {}
    forms = {}
    for m in range(MLO, MHI + 1):
        seen, _ = bfs(m, 24 * m)
        wstates = {state_blocks(w[2], w[3], m) for w in fw}
        ident = blocks_of(sorted(set(range(0, m))
                                 | set(range(m + 1, 4 * m + 1))))
        for st in sorted(set(seen) - wstates - {ident}):
            total += 1
            rem, add = decode(st, m)
            decs = decompose(rem, add, m)
            good = [dc for dc in decs
                    if dc[2][0] * m + dc[2][1] == seen[st]]
            if not good:
                undecomposed.append((m, st, seen[st], rem, add))
                continue
            if len(good) > 1:
                amb_states += 1
            cls, params, (c, d) = min(good, key=lambda g: g[2][0])
            cls_hist[cls] = cls_hist.get(cls, 0) + 1
            fam = forms.setdefault((c, d),
                                   {"cls": set(), "ms": [],
                                    "n": 0})
            fam["cls"].add(cls)
            fam["ms"].append(m)
            fam["n"] += 1
    print(f"== (A) decomposition of extras over [{MLO},{MHI}]: "
          f"{total} extra-state instances")
    print(f"   undecomposed (outside column framework): "
          f"{len(undecomposed)}")
    for u in undecomposed[:10]:
        print("      ", u)
    print(f"   states with >1 decomposition (ambiguity): "
          f"{amb_states}")
    print(f"   canonical class histogram: "
          f"{sorted(cls_hist.items())}")
    print(f"   distinct canonical boundary inc forms: {len(forms)}")
    badc = [f for f in forms if f[0] <= 24]
    print(f"   canonical forms with c <= 24 (must be none): {badc}")
    print("== canonical family table (top 40 by state count)")
    for (c, d) in sorted(forms, key=lambda f: -forms[f]["n"])[:40]:
        fam = forms[(c, d)]
        ms = fam["ms"]
        print(f"   {c}m{d:+d}: states {fam['n']}, m in "
              f"[{min(ms)},{max(ms)}] ({len(set(ms))} m-values), "
              f"crossing m* = {-d / (c - 24):.1f}, classes "
              f"{sorted(fam['cls'])}")
    # ---- (B) ambiguity probe at m=220 ----
    print("== (B) high-c witnesses at m=220 are simultaneously "
          "stable (reachable)")
    seen, _ = bfs(220, 24 * 220)
    n_reach = 0
    n_valid = 0
    for S in range(212, 221):
        a1, a2, f1, f2 = 1, S - 4, 1, 2
        b = S
        remf = [(0, a1), (0, a2), (1, -b)]
        addf = [(0, -f1), (0, -f2), (1, 0)]
        if not valid_at(remf, addf, 220):
            print(f"   S={S}: invalid (duplicate rem stone), skipped")
            continue
        n_valid += 1
        c, d = form_of(remf, addf)
        v = c * 220 + d
        assert v <= 24 * 220, (S, v)
        sb = state_blocks(remf, addf, 220)
        reach = sb in seen
        if reach:
            n_reach += 1
        print(f"   S={S}: form {c}m{d:+d}, value {v} <= {24*220}, "
              f"reachable={reach}")
    print(f"   reachable in probe family: {n_reach}/{n_valid} valid")
    out = {
        "total_extras": total,
        "undecomposed": len(undecomposed),
        "ambiguous_states": amb_states,
        "canonical_class_histogram": cls_hist,
        "canonical_families": {
            f"{c},{d}": {
                "n_states": v["n"],
                "ms_range": [min(v["ms"]), max(v["ms"])],
                "n_m": len(set(v["ms"])),
                "classes": sorted(v["cls"]),
                "crossing_mstar": round(-d / (c - 24), 2),
            } for (c, d), v in forms.items()},
        "probe_m220_reachable": n_reach,
        "probe_m220_valid": n_valid,
    }
    with open("q24-boundary.json", "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("written q24-boundary.json")
    print("Q24 BOUNDARY DONE")
    return 0 if not undecomposed and not badc else 1


if __name__ == "__main__":
    sys.exit(main())

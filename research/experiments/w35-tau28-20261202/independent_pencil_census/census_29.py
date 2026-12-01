r"""Exact census of the 29-point blocking sets produced by the pencil construction.

For every collinear pair (x,y) (2340 of them) and every nonempty proper T of the 5 matched
group labels, build

    S(T) = (L \ {x,y})  u  (u_{t in T} U_t)  u  (u_{t not in T} W_t),

verify directly that |S(T)| = 29 and that S(T) meets all 156 board lines, then deduplicate
the multiset of 70200 sets and report the exact counts.

Outputs census_summary.json and census_sets.json next to this file.
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from pencil_geometry import Board, bits, pair_data  # noqa: E402

WITNESS29 = [1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85,
             90, 95, 99, 103, 108, 112, 113, 123, 125, 131, 141]


def mask_of(seq):
    m = 0
    for i in seq:
        m |= 1 << i
    return m


def main():
    bd = Board()
    line_masks = bd.line_masks
    pairs = [(x, y) for x in range(156) for y in range(x + 1, 156) if (bd.adj[x] >> y) & 1]
    assert len(pairs) == 2340, len(pairs)

    triples = collections.defaultdict(list)  # set mask -> [(x, y, T), ...]
    n_built = 0
    bad_size = []
    bad_block = []
    per_pair_distinct = collections.Counter()

    for (x, y) in pairs:
        d = pair_data(bd, x, y)
        L, Px, Py, W = d["L"], d["Px"], d["Py"], d["W"]
        ug, wg = d["ug"], d["wg"]
        base = L & ~((1 << x) | (1 << y))
        assert base.bit_count() == 4
        assert (Px | Py).bit_count() == 56 and (Px & Py) == L
        assert sum(g.bit_count() for g in ug) == 25 and sum(g.bit_count() for g in wg) == 25
        local = set()
        for T in range(1, 31):
            UT = 0
            WT = 0
            for t in range(5):
                if (T >> t) & 1:
                    UT |= ug[t]
                    WT |= wg[t]
            S = base | UT | (W & ~WT)
            n_built += 1
            if S.bit_count() != 29:
                bad_size.append((x, y, T, S.bit_count()))
                continue
            if not all(S & m for m in line_masks):
                bad_block.append((x, y, T))
                continue
            triples[S].append((x, y, T))
            local.add(S)
        per_pair_distinct[len(local)] += 1

    print("triples built:", n_built)
    print("bad sizes:", len(bad_size), "bad blocking:", len(bad_block))
    assert n_built == 70200 and not bad_size and not bad_block
    print("distinct sets produced:", len(triples))
    print("per-pair distinct sets (should be all 30):", dict(per_pair_distinct))

    # ---- per distinct set: line histogram, E, multiplicity, pair list ----
    hist_counter = collections.Counter()
    E_counter = collections.Counter()
    mult = collections.Counter()
    npairs_counter = collections.Counter()
    detail = []
    for S, hits in triples.items():
        sizes = S.bit_count()
        cnts = [(S & m).bit_count() for m in line_masks]
        hist = dict(sorted(collections.Counter(cnts).items()))
        assert 0 not in hist, "produced set fails to block"
        E = sum(c * (c - 1) // 2 for c in cnts)
        assert sum(cnts) == 29 * 6, (sum(cnts), sizes)
        hist_counter[tuple(hist.items())] += 1
        E_counter[E] += 1
        mult[len(hits)] += 1
        ps = sorted({(x, y) for x, y, _ in hits})
        npairs_counter[len(ps)] += 1
        detail.append({
            "points": bits(S),
            "E_collinear_pairs": E,
            "line_histogram": {str(k): v for k, v in hist.items()},
            "multiplicity_triples": len(hits),
            "n_pairs": len(ps),
            "pairs": [156 * x + y for x, y in ps],
            "T_set": sorted({t for _, _, t in hits}),
        })

    detail.sort(key=lambda r: r["points"])
    print("line histograms:", [dict(h) for h in hist_counter])
    print("E values:", dict(E_counter))
    print("multiplicity distribution (triples -> #sets):", dict(sorted(mult.items())))
    print("n_pairs distribution (pairs -> #sets):", dict(sorted(npairs_counter.items())))

    # ---- sampled cross-check: the recorded pairs are exactly the pairs whose
    # P_x u P_y contains S (containment is equivalent to membership among the 30) ----
    pair_masks = {}
    for (x, y) in pairs:
        pair_masks[(x, y)] = bd.perp[x] | bd.perp[y]
    sample = detail[::max(1, len(detail) // 200)][:200]
    containment_ok = 0
    for rec in sample:
        S = mask_of(rec["points"])
        rec_pairs = {(p // 156, p % 156) for p in rec["pairs"]}
        found = {k for k, m in pair_masks.items() if (S & ~m) == 0}
        if found == rec_pairs:
            containment_ok += 1
    print("containment cross-check on %d sampled sets: %d ok" % (len(sample), containment_ok))
    assert containment_ok == len(sample)

    # ---- is the known 29-witness of the sibling run among them? ----
    wmask = mask_of(WITNESS29)
    witness_in = wmask in triples
    print("sibling witness29 produced by the pencil construction:", witness_in)

    total_mult = sum(len(v) for v in triples.values())
    out_sets = {
        "n_distinct_sets": len(triples),
        "n_triples": total_mult,
        "per_pair_distinct_sets": dict(per_pair_distinct),
        "sets": detail,
    }
    (HERE / "census_sets.json").write_text(json.dumps(out_sets), encoding="utf-8")

    summary = {
        "construction": "S(T) = (L\\{x,y}) u (u_{t in T} U_t) u (u_{t not in T} W_t)",
        "n_collinear_pairs": len(pairs),
        "n_T_per_pair": 30,
        "n_triples_built": n_built,
        "n_triples_verified_blocking_and_size29": total_mult,
        "n_distinct_sets": len(triples),
        "multiplicity_distribution_triples_to_nsets": {
            str(k): v for k, v in sorted(mult.items())
        },
        "multiplicity_total": total_mult,
        "n_pairs_per_set_distribution": {str(k): v for k, v in sorted(npairs_counter.items())},
        "per_pair_distinct_sets": {str(k): v for k, v in sorted(per_pair_distinct.items())},
        "line_histogram_distribution": {
            json.dumps({str(k): v for k, v in h}): c for h, c in hist_counter.items()
        },
        "E_collinear_pairs_distribution": {str(k): v for k, v in sorted(E_counter.items())},
        "sibling_witness29_is_produced": witness_in,
        "containment_crosscheck": {
            "sampled_sets": len(sample),
            "ok": containment_ok,
            "statement": "for every sampled set, the pairs (x,y) with S subset P_x u P_y are "
                         "exactly the recorded producing pairs",
        },
        "size_and_blocking": {
            "bad_sizes": len(bad_size),
            "bad_blocking": len(bad_block),
            "all_70200_block": not bad_block and not bad_size,
        },
    }
    (HERE / "census_summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    print("wrote census_summary.json / census_sets.json")


if __name__ == "__main__":
    main()

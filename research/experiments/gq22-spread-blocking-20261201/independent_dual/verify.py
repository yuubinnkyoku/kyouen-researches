#!/usr/bin/env python3
"""Independent cross-check of result.json.

Rebuilds the two boards with a different line-generation method, recomputes
the Grundy spectrum with recursive memoisation (lru_cache), and re-verifies
the explicit duality stored in result.json.  Read-only with respect to
result.json; prints PASS/FAIL lines.
"""

import json
from functools import lru_cache
from itertools import combinations

N = 15


def build():
    # Points: 2-subsets of {0,...,5}, represented by 6-bit masks.
    pairs = list(combinations(range(6), 2))
    masks = [(1 << a) | (1 << b) for a, b in pairs]
    idx = {m: i for i, m in enumerate(masks)}

    # Lines: brute-force partitions into three pairs, canonicalized.
    partitions = set()
    for a in combinations(range(6), 2):
        rest = [x for x in range(6) if x not in a]
        for b in combinations(rest, 2):
            c = tuple(sorted(set(rest) - set(b)))
            partitions.add(tuple(sorted((a, b, c))))
    lines = []
    for part in sorted(partitions):
        lines.append(tuple(sorted(idx[(1 << x) | (1 << y)] for x, y in part)))
    assert len(lines) == 15

    primal_blocks = [sum(1 << p for p in line) for line in lines]
    dual_blocks = [
        [li for li, line in enumerate(lines) if p in line] for p in range(15)
    ]
    dual_masks = [sum(1 << li for li in block) for block in dual_blocks]
    return pairs, lines, primal_blocks, dual_blocks, dual_masks


def spectrum(block_masks, s):
    @lru_cache(maxsize=None)
    def safe(mask):
        return all((mask & bm).bit_count() <= s for bm in block_masks)

    @lru_cache(maxsize=None)
    def grundy(mask):
        opts = set()
        for x in range(N):
            bit = 1 << x
            if not (mask & bit) and safe(mask | bit):
                opts.add(grundy(mask | bit))
        g = 0
        while g in opts:
            g += 1
        return g

    size_dist = [0] * (N + 1)
    M = [[0] * 16 for _ in range(N + 1)]
    max_g = -1
    grundy_dist = {}
    maximal_by_size = {}
    for mask in range(1 << N):
        if not safe(mask):
            continue
        k = mask.bit_count()
        g = grundy(mask)
        size_dist[k] += 1
        M[k][g] += 1
        max_g = max(max_g, g)
        grundy_dist[g] = grundy_dist.get(g, 0) + 1
        if not any(
            safe(mask | (1 << x)) for x in range(N) if not (mask & (1 << x))
        ):
            maximal_by_size[k] = maximal_by_size.get(k, 0) + 1
    return {
        "N": size_dist,
        "M": [row[: max_g + 1] for row in M],
        "max_grundy": max_g,
        "max_safe_size": max(k for k in range(N + 1) if size_dist[k]),
        "total_positions": sum(size_dist),
        "grundy_distribution": {str(k): v for k, v in sorted(grundy_dist.items())},
        "inclusion_maximal_by_size": {
            str(k): v for k, v in sorted(maximal_by_size.items())
        },
    }


def verify_duality(pairs, lines, dual_blocks, mapping):
    point_masks = [(1 << a) | (1 << b) for a, b in pairs]
    line_sets = [set(line) for line in lines]
    block_sets = [frozenset(b) for b in dual_blocks]
    assert sorted(mapping) == list(range(N))
    for i, j in combinations(range(N), 2):
        assert ((point_masks[i] & point_masks[j]) == 0) == bool(
            line_sets[mapping[i]] & line_sets[mapping[j]]
        )
    images = set()
    line_to_block = {}
    for li, line in enumerate(lines):
        img = frozenset(mapping[p] for p in line)
        assert img in block_sets
        images.add(img)
        line_to_block[li] = block_sets.index(img)
    assert len(images) == 15
    # Polarity: f(q(line)) == line for the induced q.
    assert all(mapping[q] == li for li, q in line_to_block.items())
    return True


def main():
    pairs, lines, primal_blocks, dual_blocks, dual_masks = build()
    with open("result.json", encoding="utf-8") as f:
        data = json.load(f)

    # Geometry checks.
    assert len(set(primal_blocks)) == 15
    assert len({tuple(b) for b in dual_blocks}) == 15
    assert all(bm.bit_count() == 3 for bm in primal_blocks)
    assert all(len(b) == 3 for b in dual_blocks)
    assert len({tuple(sorted(b)) for b in dual_blocks}) == 15
    for p in range(N):
        assert sum(1 for line in lines if p in line) == 3
    for p, q in combinations(range(N), 2):
        assert sum(1 for line in lines if p in line and q in line) <= 1
    print("geometry: PASS")

    for s in (1, 2):
        primal = spectrum(primal_blocks, s)
        dual = spectrum(dual_masks, s)
        for side, got in (("primal", primal), ("dual", dual)):
            want = data[f"s{s}"][side]
            assert got["N"] == want["N"], (s, side, "N")
            assert got["M"] == want["M"], (s, side, "M")
            for key in (
                "max_grundy",
                "max_safe_size",
                "total_positions",
                "grundy_distribution",
                "inclusion_maximal_by_size",
            ):
                assert got[key] == want[key], (s, side, key, got[key], want[key])
        assert primal["N"] == dual["N"]
        assert primal["M"] == dual["M"]
        print(
            f"s={s}: PASS (primal maxG={primal['max_grundy']}, "
            f"dual maxG={dual['max_grundy']}, total={primal['total_positions']})"
        )

    mapping = [
        entry["dual_point_index"] for entry in data["duality"]["mapping"]
    ]
    assert verify_duality(pairs, lines, dual_blocks, mapping)
    print("duality mapping: PASS")

    print("ALL CROSS-CHECKS PASS")


if __name__ == "__main__":
    main()

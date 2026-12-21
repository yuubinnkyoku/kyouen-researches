"""Constant-intersection spectrum (CIS) of a uniform Kyouen board.

For a board (v points, blocks all of size k) and an integer t, a set S is
"constant-t" if |S ∩ B| = t for EVERY block B.  The Kyouen parameter s attains
its counting ceiling s*b/r exactly when such a set exists, so the set of
admissible t is the invariant that governs the ceiling.

This script computes, for each board, the number of constant-t sets for every t,
by exact depth-first search with unit propagation on the block counts.
"""

from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(parents=True, exist_ok=True)


def solve_exact_t(v: int, blocks: list[tuple[int, ...]], t: int, limit: int = 200000):
    """All point sets meeting every block in exactly t points."""
    nb = len(blocks)
    through: list[list[int]] = [[] for _ in range(v)]
    for bi, B in enumerate(blocks):
        for p in B:
            through[p].append(bi)

    sols: list[tuple[int, ...]] = []
    nodes = 0

    def propagate(state: list[int], cnt: list[int]) -> bool:
        changed = True
        while changed:
            changed = False
            for bi, B in enumerate(blocks):
                c = cnt[bi]
                unknown = [p for p in B if state[p] < 0]
                if c > t or c + len(unknown) < t:
                    return False
                if c == t and unknown:
                    for p in unknown:
                        state[p] = 0
                    changed = True
                elif c + len(unknown) == t and unknown:
                    for p in unknown:
                        state[p] = 1
                        for bj in through[p]:
                            cnt[bj] += 1
                    changed = True
        return True

    def rec(state: list[int], cnt: list[int]) -> None:
        nonlocal nodes
        nodes += 1
        if len(sols) >= limit:
            return
        if not propagate(state, cnt):
            return
        best = None
        best_free = None
        for bi, B in enumerate(blocks):
            if cnt[bi] == t:
                continue
            free = [p for p in B if state[p] < 0]
            if not free:
                return
            if best_free is None or len(free) < len(best_free):
                best, best_free = bi, free
        if best is None:
            sols.append(tuple(p for p in range(v) if state[p] == 1))
            return
        need = t - cnt[best]
        import itertools

        for combo in itertools.combinations(best_free, need):
            ns = state[:]
            nc = cnt[:]
            for p in combo:
                ns[p] = 1
                for bj in through[p]:
                    nc[bj] += 1
            rec(ns, nc)
            if len(sols) >= limit:
                return

    rec([-1] * v, [0] * nb)
    return sols, nodes


def board_doily():
    pairs = [(i, j) for i in range(1, 7) for j in range(i + 1, 7)]
    idx = {p: k for k, p in enumerate(pairs)}

    def parts(items):
        if not items:
            yield []
            return
        a = items[0]
        for k in range(1, len(items)):
            b = items[k]
            rest = items[1:k] + items[k + 1 :]
            for tail in parts(rest):
                yield [(a, b)] + tail

    blocks = []
    for part in parts(list(range(1, 7))):
        blocks.append(tuple(sorted(idx[(min(a, b), max(a, b))] for a, b in part)))
    return 15, sorted(set(blocks))


def board_pg2(q):
    vecs = [
        (a, b, c)
        for a in range(q)
        for b in range(q)
        for c in range(q)
        if (a, b, c) != (0, 0, 0)
    ]

    def canon(v):
        for x in v:
            if x % q:
                inv = pow(x, -1, q)
                return tuple((inv * y) % q for y in v)
        raise ValueError

    pts = sorted({canon(v) for v in vecs})
    idx = {p: k for k, p in enumerate(pts)}
    blocks = set()
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            # line through i and j: span of the two
            span = set()
            for a in range(q):
                for b in range(q):
                    if (a, b) == (0, 0):
                        continue
                    span.add(canon(tuple((a * x + b * y) % q for x, y in zip(pts[i], pts[j]))))
            blocks.add(tuple(sorted(idx[p] for p in span)))
    return len(pts), sorted(blocks)


def board_ag2(q):
    pts = [(x, y) for x in range(q) for y in range(q)]
    idx = {p: k for k, p in enumerate(pts)}
    blocks = set()
    dirs = [(1, m) for m in range(q)] + [(0, 1)]
    for dx, dy in dirs:
        for bx in range(q):
            for by in range(q):
                line = []
                for s in range(q):
                    x = (bx + s * dx) % q
                    y = (by + s * dy) % q
                    line.append(idx[(x, y)])
                blocks.add(tuple(sorted(line)))
    return len(pts), sorted(blocks)


def board_rook33():
    blocks = []
    for r in range(3):
        blocks.append(tuple(3 * r + c for c in range(3)))
    for c in range(3):
        blocks.append(tuple(3 * r + c for r in range(3)))
    return 9, sorted(set(blocks))


def board_ag32():
    pts = [(a, b, c) for a in range(2) for b in range(2) for c in range(2)]
    idx = {p: k for k, p in enumerate(pts)}
    # 2-dimensional affine subspaces (4 points each): cosets of 2-dim subspaces
    subs = []
    for i in range(1, 8):
        for j in range(i + 1, 8):
            # ensure the two vectors and their sum are distinct: a 2-dim subspace
            a = pts[i]
            b = pts[j]
            c = tuple((a[d] + b[d]) % 2 for d in range(3))
            if c in {a, b}:
                continue
            sub = frozenset({(0, 0, 0), a, b, c})
            subs.append(sub)
    subs = sorted(set(subs), key=sorted)
    blocks = set()
    for sub in subs:
        for p in pts:
            coset = frozenset(
                tuple((p[d] + s[d]) % 2 for d in range(3)) for s in sub
            )
            blocks.add(tuple(sorted(idx[x] for x in coset)))
    return 8, sorted(blocks)


def main() -> None:
    boards = {
        "doily GQ(2,2)": board_doily(),
        "PG(2,2)": board_pg2(2),
        "PG(2,3)": board_pg2(3),
        "AG(2,2)": board_ag2(2),
        "AG(2,3)": board_ag2(3),
        "3x3 rook": board_rook33(),
        "AG(3,2) 4-point blocks": board_ag32(),
    }
    result = {}
    for name, (v, blocks) in boards.items():
        k = sorted({len(B) for B in blocks})
        ks = k[0]
        assert len(k) == 1, (name, k)
        spectrum = {}
        counts = {}
        for t in range(0, ks + 1):
            sols, nodes = solve_exact_t(v, blocks, t)
            spectrum[str(t)] = {"count": len(sols), "nodes": nodes}
            if sols:
                counts[str(t)] = len(sols)
        adm = sorted(int(t) for t, c in counts.items() if c > 0)
        result[name] = {
            "v": v,
            "b": len(blocks),
            "k": ks,
            "per_t": spectrum,
            "spectrum": adm,
            "counts": counts,
        }
        print(f"{name}: v={v} b={len(blocks)} k={ks} spectrum={adm} counts={counts}")
    (OUT / "cis_small_boards.json").write_text(
        json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8"
    )
    print("wrote", OUT / "cis_small_boards.json")


if __name__ == "__main__":
    main()

"""Rank, corank and the constant-intersection spectrum, with the GQ boards added.

For a uniform board the incidence matrix A always admits the rational solution
x = (t/k)*1 of A x = t*1, so a constant-t set exists only if the affine space
(t/k)*1 + ker(A) contains a 0/1 vector.  Consequently rank(A) = v forces the
trivial spectrum {0, k}.  This script records rank(A), the corank, the spectrum
and the counts for a mixed list of boards.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(parents=True, exist_ok=True)


def solve_exact_t(v, blocks, t, limit=200000):
    nb = len(blocks)
    through = [[] for _ in range(v)]
    for bi, B in enumerate(blocks):
        for p in B:
            through[p].append(bi)
    sols = []
    nodes = 0

    def propagate(state, cnt):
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

    def rec(state, cnt):
        nonlocal nodes
        nodes += 1
        if len(sols) >= limit:
            return
        if not propagate(state, cnt):
            return
        best, best_free = None, None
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
        import itertools

        for combo in itertools.combinations(best_free, t - cnt[best]):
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


def rank_q(rows, ncols):
    """Exact rank over Q of a list of integer rows."""
    mat = [[Fraction(x) for x in row] for row in rows]
    r = 0
    nrows = len(mat)
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if mat[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = Fraction(1, 1) / mat[r][c]
        mat[r] = [x * inv for x in mat[r]]
        for i in range(nrows):
            if i != r and mat[i][c] != 0:
                f = mat[i][c]
                mat[i] = [a - f * b for a, b in zip(mat[i], mat[r])]
        r += 1
        if r == nrows:
            break
    return r


def incidence_rank(v, blocks):
    rows = []
    for B in blocks:
        row = [0] * v
        for p in B:
            row[p] = 1
        rows.append(row)
    return rank_q(rows, v)


# ---------------- boards ----------------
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


def board_sp4(p):
    def B(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % p

    def canon(v):
        for x in v:
            if x % p:
                inv = pow(x, -1, p)
                return tuple((inv * y) % p for y in v)
        raise ValueError

    vecs = [
        (a, b, c, d)
        for a in range(p)
        for b in range(p)
        for c in range(p)
        for d in range(p)
        if (a, b, c, d) != (0, 0, 0, 0)
    ]
    pts = sorted({canon(v) for v in vecs})
    idx = {q: k for k, q in enumerate(pts)}
    blocks = set()
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            if B(pts[i], pts[j]) != 0:
                continue
            span = set()
            for a in range(p):
                for b in range(p):
                    if (a, b) == (0, 0):
                        continue
                    span.add(
                        canon(
                            tuple(
                                (a * x + b * y) % p for x, y in zip(pts[i], pts[j])
                            )
                        )
                    )
            blocks.add(tuple(sorted(idx[q] for q in span)))
    return len(pts), sorted(blocks)


def board_rook33():
    blocks = [tuple(3 * r + c for c in range(3)) for r in range(3)]
    blocks += [tuple(3 * r + c for r in range(3)) for c in range(3)]
    return 9, sorted(set(blocks))


def main() -> None:
    boards = {
        "doily GQ(2,2)": board_doily(),
        "W(3,3)": board_sp4(3),
        "3x3 rook": board_rook33(),
    }
    result = {}
    for name, (v, blocks) in boards.items():
        ks = sorted({len(B) for B in blocks})
        assert len(ks) == 1
        k = ks[0]
        rk = incidence_rank(v, blocks)
        counts = {}
        nodes = {}
        for t in range(0, k + 1):
            sols, nn = solve_exact_t(v, blocks, t)
            nodes[str(t)] = nn
            if sols:
                counts[str(t)] = len(sols)
        adm = sorted(int(t) for t in counts)
        result[name] = {
            "v": v,
            "b": len(blocks),
            "k": k,
            "rank": rk,
            "corank": v - rk,
            "spectrum": adm,
            "counts": counts,
            "nodes": nodes,
        }
        print(
            f"{name}: v={v} b={len(blocks)} k={k} rank={rk} corank={v-rk} "
            f"spectrum={adm} counts={counts}"
        )
    (OUT / "cis_ranks.json").write_text(
        json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8"
    )
    print("wrote", OUT / "cis_ranks.json")


if __name__ == "__main__":
    main()

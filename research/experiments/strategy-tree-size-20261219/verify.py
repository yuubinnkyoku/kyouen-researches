#!/usr/bin/env python3
"""Independent literal verifier for treesize.cpp, for small n.

Recomputes, from scratch in Python:
  - forbidden 4-sets (via the 4x4 determinant, sign by inversion parity),
  - all safe positions (DFS in increasing point order),
  - normal-play outcomes, Grundy numbers, misere outcomes,
  - T(S) by the LITERAL recurrence:
        T(S) = 0                                            if terminal
        T(S) = 1 + min_{winning p} sum_{legal q at S+{p}} T(S+{p,q})  if N
        T(S) = sum_{legal p} T(S+{p})                        if P
    (note the inner sum is evaluated directly over grandchildren, not via
    the shortcut T(S+{p}) that the C++ DP uses).
Then compares T(empty), totals, F_n, empty outcome and Grundy against
results.json.  Usage: python verify.py [max_n]   (default 4)
"""
import itertools
import json
import sys

EXPECTED_F = {1: 0, 2: 1, 3: 14, 4: 194, 5: 826, 6: 2491}
EXPECTED_TOTAL = {1: 2, 2: 15, 3: 298, 4: 5811, 5: 151394, 6: 5081289}
EXPECTED_EMPTY = {1: "N", 2: "N", 3: "N", 4: "P", 5: "N", 6: "N"}
EXPECTED_GRUNDY = {1: 1, 2: 1, 3: 1, 4: 0, 5: 1, 6: 1}


def det4(rows):
    total = 0
    for perm in itertools.permutations(range(4)):
        inv = sum(1 for i in range(4) for j in range(i + 1, 4) if perm[i] > perm[j])
        prod = 1
        for i in range(4):
            prod *= rows[i][perm[i]]
        total += -prod if inv % 2 else prod
    return total


def analyse(n):
    N = n * n
    pts = [(p % n, p // n) for p in range(N)]
    triples_for = [[] for _ in range(N)]  # point -> list of triple bitmasks
    F = 0
    for quad in itertools.combinations(range(N), 4):
        rows = []
        for p in quad:
            x, y = pts[p]
            rows.append([x * x + y * y, x, y, 1])
        if det4(rows) == 0:
            F += 1
            for omit in range(4):
                rest = [quad[i] for i in range(4) if i != omit]
                tmask = 0
                for q in rest:
                    tmask |= 1 << q
                triples_for[quad[omit]].append(tmask)

    def legal_moves(mask):
        out = []
        for p in range(N):
            bit = 1 << p
            if mask & bit:
                continue
            if any(mask & tm == tm for tm in triples_for[p]):
                continue
            out.append(p)
        return out

    masks = []

    def dfs(start, mask):
        masks.append(mask)
        for p in range(start, N):
            if any(mask & tm == tm for tm in triples_for[p]):
                continue
            dfs(p + 1, mask | (1 << p))

    dfs(0, 0)
    index = {m: i for i, m in enumerate(masks)}
    legal = [legal_moves(m) for m in masks]
    order = sorted(range(len(masks)), key=lambda i: -masks[i].bit_count())
    outcome = [None] * len(masks)   # True = N (player to move wins)
    misere_win = [False] * len(masks)
    grundy = [0] * len(masks)
    T = [0] * len(masks)
    for idx in order:
        mask = masks[idx]
        lm = legal[idx]
        child = [index[mask | (1 << p)] for p in lm]
        if not lm:
            outcome[idx] = False
            misere_win[idx] = True
            grundy[idx] = 0
            T[idx] = 0
            continue
        winning = [ci for ci in child if not outcome[ci]]
        outcome[idx] = len(winning) > 0
        misere_win[idx] = any(not misere_win[ci] for ci in child)
        seen = {grundy[ci] for ci in child}
        g = 0
        while g in seen:
            g += 1
        grundy[idx] = g
        if winning:
            best = None
            for ci in winning:
                # literal inner sum over ALL legal opponent replies at child
                s = 0
                for gj in legal[ci]:
                    s += T[index[masks[ci] | (1 << gj)]]
                if best is None or s < best:
                    best = s
            T[idx] = 1 + best
        else:
            T[idx] = sum(T[ci] for ci in child)
    e = index[0]
    return {
        "F": F,
        "total": len(masks),
        "empty": "N" if outcome[e] else "P",
        "grundy_empty": grundy[e],
        "misere_empty": "wins" if misere_win[e] else "loses",
        "T_empty": T[e],
    }


def main():
    max_n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    with open("results.json") as fh:
        res = json.load(fh)
    ok_all = True
    for n in range(1, max_n + 1):
        r = analyse(n)
        entry = res[str(n)]
        checks = {
            "F": r["F"] == EXPECTED_F[n] == entry["num_forbidden_4sets"],
            "total": r["total"] == EXPECTED_TOTAL[n] == entry["total_safe_positions"],
            "empty": r["empty"] == EXPECTED_EMPTY[n] == entry["empty_board_outcome_normal"],
            "grundy": r["grundy_empty"] == EXPECTED_GRUNDY[n] == entry["grundy_empty"],
            "misere": r["misere_empty"] == entry["empty_board_outcome_misere_player_to_move"],
            "T_empty": r["T_empty"] == entry["T_empty"] == int(entry["T_empty_decimal"]),
        }
        ok = all(checks.values())
        ok_all &= ok
        print(f"n={n}: python={r} checks={checks} -> {'PASS' if ok else 'FAIL'}")
    print("OVERALL:", "PASS" if ok_all else "FAIL")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())

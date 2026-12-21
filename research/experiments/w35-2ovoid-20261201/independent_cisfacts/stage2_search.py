"""Stage 2: constant-intersection sets of W(3,5).

Lemma used throughout: if |S n L| = m for every line L, then double counting incidences
gives  m * 156 = sum_L |S n L| = 6 * |S|,  hence |S| = 26 m.  So m=1 -> 26 points,
m=2 -> 52, m=3 -> 78, m=4 -> 104, m=5 -> 130, m=6 -> 156.

m = 1 : exhaustive depth-first search (exact-cover / cap enumeration).  A set with
        exactly one point on every line is an *ovoid*; its 26 points are pairwise
        non-collinear.  The search branches on a still-unsatisfied line, trying each of
        its still-available points, and propagates: the chosen point forbids all its
        collinear partners and satisfies the 6 lines through it.
m = 2 : CP-style backtracking with unit propagation (line sums must end at 2), plus
        simulated annealing as a backup; capped at 120 s.
m = 3 : same machinery, capped at 180 s.
m = 4 : complement of an m = 2 set.       m = 5 : complement of an m = 1 set (none).
m = 0, 6 : empty set, full point set.

Every claimed set is verified by direct line-by-line counting against all 156 lines.
"""
import json
import math
import random
import time

from board import build_board

popcount = int.bit_count


def build_masks():
    board = build_board()
    v, b = board["v"], board["b"]
    lines = [sorted(L) for L in board["lines"]]
    line_mask = [sum(1 << p for p in L) for L in lines]
    pt_lines = [0] * v
    lines_of = [[] for _ in range(v)]
    for li, L in enumerate(lines):
        for p in L:
            pt_lines[p] |= 1 << li
            lines_of[p].append(li)
    neigh = [0] * v
    for L in lines:
        for p in L:
            for q in L:
                if p != q:
                    neigh[p] |= 1 << q
    assert all(popcount(neigh[p]) == 30 for p in range(v))
    assert all(popcount(pt_lines[p]) == 6 for p in range(v))
    return {"board": board, "v": v, "b": b, "pts": board["points"], "lines": lines,
            "line_mask": line_mask, "pt_lines": pt_lines, "lines_of": lines_of,
            "neigh": neigh, "FULL_P": (1 << v) - 1, "FULL_L": (1 << b) - 1}


def histogram(masks, S):
    mask = 0
    for p in S:
        mask |= 1 << p
    return [popcount(mask & lm) for lm in masks["line_mask"]]


def valid_m(masks, S, m):
    h = histogram(masks, S)
    return (len(set(h)) == 1 and h[0] == m), h


# --------------------------------------------------------------------------- m = 1
def search_m1(masks, size=26, time_cap=90.0):
    """Exhaustive DFS: is there a set of `size` points meeting every line exactly once?

    `size` must equal q^2+1 for W(3,q); default 26 = 5^2+1 for W(3,5).
    """
    t0 = time.time()
    v = masks["v"]
    line_mask, pt_lines, neigh = masks["line_mask"], masks["pt_lines"], masks["neigh"]
    nodes = 0
    sols = []
    timed_out = [False]

    def rec(avail, live, chosen, depth):
        nonlocal nodes
        nodes += 1
        if (nodes & 0x1FFF) == 0 and time.time() - t0 > time_cap:
            timed_out[0] = True
            raise TimeoutError
        if live == 0:
            sols.append(tuple(chosen))
            return
        need = size - depth
        if popcount(avail) < need:
            return
        # fail-first: unsatisfied line with the fewest still-available points
        best_li, best_cnt = -1, 99
        l = live
        while l:
            lb = l & -l
            li = lb.bit_length() - 1
            l ^= lb
            c = popcount(avail & line_mask[li])
            if c == 0:
                return
            if c < best_cnt:
                best_cnt, best_li = c, li
        cand = avail & line_mask[best_li]
        order = []
        while cand:
            pb = cand & -cand
            p = pb.bit_length() - 1
            cand ^= pb
            order.append((-popcount(neigh[p] & avail), p))
        order.sort()
        for _, p in order:
            rec(avail & ~((1 << p) | neigh[p]), live & ~pt_lines[p], chosen + [p], depth + 1)

    try:
        rec(masks["FULL_P"], masks["FULL_L"], [], 0)
    except TimeoutError:
        pass
    return {"nodes": nodes, "sols": sols, "seconds": round(time.time() - t0, 3),
            "timed_out": timed_out[0], "exhaustive": not timed_out[0]}


# ------------------------------------------------------------ generic m: CP search
def cp_m_ovoid(masks, target_m, time_cap=120.0, seed=0, node_cap=3_000_000, max_sols=1):
    """Backtracking with unit propagation for |S n L| = target_m on every line."""
    t0 = time.time()
    v, b = masks["v"], masks["b"]
    lines, lines_of = masks["lines"], masks["lines_of"]
    rng = random.Random(seed)
    nodes = 0
    found = []
    aborted = [False]

    def solve(status, lsum, lund):
        nonlocal nodes
        nodes += 1
        if nodes > node_cap or ((nodes & 0x0FFF) == 0 and time.time() - t0 > time_cap):
            aborted[0] = True
            return False
        # ---- unit propagation to fixpoint
        changed = True
        while changed:
            changed = False
            for li in range(b):
                if lund[li] == 0:
                    if lsum[li] != target_m:
                        return False
                    continue
                if lsum[li] > target_m or lsum[li] + lund[li] < target_m:
                    return False
                if lsum[li] == target_m or lsum[li] + lund[li] == target_m:
                    val = 1 if lsum[li] + lund[li] == target_m else 0
                    for q in lines[li]:
                        if status[q] == -1:
                            status[q] = val
                            for lj in lines_of[q]:
                                lund[lj] -= 1
                                if val == 1:
                                    lsum[lj] += 1
                            changed = True
                    # points of `li` that are already decided are consistent by the
                    # bounds check above (they already contribute to lsum[li]); no
                    # further conflict test is needed here.
        if all(lund[li] == 0 for li in range(b)):
            if all(lsum[li] == target_m for li in range(b)):
                found.append(tuple(p for p in range(v) if status[p] == 1))
                return len(found) >= max_sols
            return False
        # ---- branch
        best_li, best_u = -1, 99
        for li in range(b):
            if lund[li] == 0:
                continue
            u = sum(1 for q in lines[li] if status[q] == -1)
            if u < best_u:
                best_u, best_li = u, li
                if u == 1:
                    break
        cands = [q for q in lines[best_li] if status[q] == -1]
        cands.sort(key=lambda q: -sum(1 for lj in lines_of[q] if lund[lj] > 0))
        if rng.random() < 0.4:
            rng.shuffle(cands)
        for q in cands:
            for val in (1, 0):
                st2, ls2, lu2 = status[:], lsum[:], lund[:]
                st2[q] = val
                ok = True
                for lj in lines_of[q]:
                    lu2[lj] -= 1
                    if val == 1:
                        ls2[lj] += 1
                    if ls2[lj] > target_m or ls2[lj] + lu2[lj] < target_m:
                        ok = False
                        break
                if not ok:
                    continue
                if solve(st2, ls2, lu2):
                    return True
                if aborted[0]:
                    return False
        return False

    status = [-1] * v
    lsum = [0] * b
    lund = [len(L) for L in lines]
    solve(status, lsum, lund)
    return {"sets": found, "nodes": nodes, "seconds": round(time.time() - t0, 3),
            "aborted": aborted[0]}


# --------------------------------------------------------------- simulated annealing
def sa_m_ovoid(masks, target_m, time_cap=120.0, seed=1, restarts=60):
    """Swap-based simulated annealing on sum_L (|S n L| - m)^2 with |S| = 26 m fixed."""
    t0 = time.time()
    v, b = masks["v"], masks["b"]
    lines_of = masks["lines_of"]
    rng = random.Random(seed)
    size = 26 * target_m
    for r in range(restarts):
        if time.time() - t0 > time_cap:
            break
        x = [0] * v
        for p in rng.sample(range(v), size):
            x[p] = 1
        sums = [0] * b
        for p in range(v):
            if x[p]:
                for li in lines_of[p]:
                    sums[li] += 1
        cost = sum((s - target_m) ** 2 for s in sums)
        T = 2.0
        it = 0
        while cost > 0 and time.time() - t0 < time_cap:
            it += 1
            T = max(0.2, 1.5 * (0.9995 ** it))
            on = [p for p in range(v) if x[p]]
            off = [p for p in range(v) if not x[p]]
            p = rng.choice(on)
            q = rng.choice(off)
            pl, ql = lines_of[p], lines_of[q]
            common = set(pl) & set(ql)
            delta = 0
            for li in pl:
                if li in common:
                    continue
                s = sums[li]
                delta += (s - 1 - target_m) ** 2 - (s - target_m) ** 2
            for li in ql:
                if li in common:
                    continue
                s = sums[li]
                delta += (s + 1 - target_m) ** 2 - (s - target_m) ** 2
            if delta <= 0 or rng.random() < math.exp(-delta / T):
                x[p], x[q] = 0, 1
                for li in pl:
                    if li not in common:
                        sums[li] -= 1
                for li in ql:
                    if li not in common:
                        sums[li] += 1
                cost += delta
        if cost == 0:
            S = [p for p in range(v) if x[p]]
            ok, h = valid_m(masks, S, target_m)
            if ok:
                return {"set": S, "seconds": round(time.time() - t0, 3), "restart": r,
                        "method": "simulated annealing (swap moves)", "iters_last_restart": it}
    return None


# ------------------------------------------------------------------ parent cross-check
def check_parent_file(masks, path):
    """Attempt to read the parent's 52-point set under natural point orderings."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        idxs = data["points"]
    except Exception as e:  # noqa: BLE001
        return {"error": repr(e)}
    v, pts = masks["v"], masks["pts"]
    orderings = {
        "lex_sorted": sorted(range(v), key=lambda i: pts[i]),
        "pivot_then_tuple": sorted(range(v), key=lambda i: (next(k for k in range(4) if pts[i][k]), pts[i])),
        "pivot_then_base5": sorted(range(v), key=lambda i: (next(k for k in range(4) if pts[i][k]),
                                                           int("".join(str(c) for c in pts[i]), 5))),
        "base5_only": sorted(range(v), key=lambda i: int("".join(str(c) for c in pts[i]), 5)),
    }
    out = {"declared_t": data.get("t"), "declared_size": data.get("size"),
           "declared_histogram": data.get("histogram"), "orderings": {}}
    for name, perm in orderings.items():
        S = [perm[j] for j in idxs]
        ok, h = valid_m(masks, S, 2)
        out["orderings"][name] = {"valid_2ovoid": ok, "histogram_values": sorted(set(h)),
                                 "size": len(S)}
    return out


if __name__ == "__main__":
    t0 = time.time()
    masks = build_masks()
    print("board ready", masks["v"], masks["b"], "seconds", round(time.time() - t0, 2))

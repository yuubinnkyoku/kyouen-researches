#!/usr/bin/env python3
"""K(s) ladder + blocking number tau for W(3,q), q = 2,3,4  (independent build).

Board W(3,q): points = 1-dim subspaces of GF(q)^4, lines = totally isotropic
2-spaces for B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2.  GF(4) = {0,1,w,w+1},
w^2 = w+1.

Elementary facts used (proofs in SUMMARY.md):

 (T1) ceiling. A set S with |S cap L| <= s on every line uses disjoint line
      stars at distinct points, so |S|(q+1) <= s|L| = s(q+1)(q^2+1), i.e.
      |S| <= s(q^2+1) =: ceiling(s).  Hence ceiling(s) is always an upper
      bound and K(s) = ceiling(s) iff a witness of that size exists.

 (T2) s = q.  S is q-moderate iff P \\ S is a blocking set, so
      K(q) = |P| - tau.

Distinct points p,r are collinear iff B(p,r) = 0, so the collinearity graph is
read straight off the form; partial ovoids are its independent sets, i.e.
cliques of the non-collinearity graph, which is what the branch and bound
searches (maximum clique, MCQ colouring bound).

usage: python ladders234.py q1 q2 ...
"""
import json
import random
import sys
import time


class GF:
    def __init__(self, q):
        self.q = q
        if q == 4:  # elements 0,1,w,w+1 with w^2 = w+1; add = xor; 2=w, 3=w+1
            self.add = [[i ^ j for j in range(4)] for i in range(4)]
            self.mul = [[GF._m4(i, j) for j in range(4)] for i in range(4)]
            self.neg = [0, 1, 2, 3]
            self.inv = [0, 1, 3, 2]
        elif q in (2, 3):
            self.add = [[(i + j) % q for j in range(q)] for i in range(q)]
            self.mul = [[(i * j) % q for j in range(q)] for i in range(q)]
            self.neg = [(-i) % q for i in range(q)]
            self.inv = [0] + [pow(i, q - 2, q) for i in range(1, q)]
        else:
            raise ValueError("only q = 2,3,4 implemented")

    @staticmethod
    def _m4(i, j):
        a, b, c, d = i & 1, i >> 1, j & 1, j >> 1
        return ((a * c + b * d) & 1) | (((a * d + b * c + b * d) & 1) << 1)


def build_board(q):
    F = GF(q)

    def norm(v):
        i = 0
        while v[i] == 0:
            i += 1
        iv = F.inv[v[i]]
        return tuple(F.mul[iv][x] for x in v)

    seen = set()
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for d in range(q):
                    v = (a, b, c, d)
                    if v == (0, 0, 0, 0):
                        continue
                    seen.add(norm(v))
    pts = sorted(seen)
    idx = {p: i for i, p in enumerate(pts)}
    n = len(pts)

    def B(x, y):
        t1 = F.mul[x[0]][y[1]]
        t2 = F.mul[x[1]][y[0]]
        t3 = F.mul[x[2]][y[3]]
        t4 = F.mul[x[3]][y[2]]
        return F.add[F.add[t1][F.neg[t2]]][F.add[t3][F.neg[t4]]]

    Bm = [[B(pts[i], pts[j]) for j in range(n)] for i in range(n)]
    lines = set()
    for i in range(n):
        for j in range(i + 1, n):
            if Bm[i][j] != 0:
                continue
            sp = set()
            for a in range(q):
                for b in range(q):
                    if a == 0 and b == 0:
                        continue
                    v = tuple(
                        F.add[F.mul[a][pts[i][k]]][F.mul[b][pts[j][k]]] for k in range(4)
                    )
                    sp.add(idx[norm(v)])
            lines.add(frozenset(sp))
    lines = sorted(lines, key=sorted)
    line_pts = [sorted(s) for s in lines]
    line_masks = [sum(1 << p for p in lp) for lp in line_pts]
    pt_lines = [[] for _ in range(n)]
    for li, lp in enumerate(line_pts):
        for p in lp:
            pt_lines[p].append(li)
    adj = [0] * n
    for i in range(n):
        m = 0
        for j in range(n):
            if i != j and Bm[i][j] == 0:
                m |= 1 << j
        adj[i] = m
    full = (1 << n) - 1
    nadj = [full & ~adj[i] & ~(1 << i) for i in range(n)]
    return dict(q=q, n=n, pts=pts, lines=line_pts, line_masks=line_masks,
                pt_lines=pt_lines, adj=adj, nadj=nadj, nlines=len(line_pts))


# ------------------------------------------------------------- predicates


def is_s_moderate(board, S, s):
    return all(bin(lm & S).count("1") <= s for lm in board["line_masks"])


def is_blocking(board, S):
    return all(lm & S for lm in board["line_masks"])


# --------------------------------------- max partial ovoid = max clique in nadj


def colour_sort(P, gadj):
    """Greedy colouring of the graph whose adjacency is gadj, restricted to P.

    Returns vertices in colour order with nondecreasing colour numbers.  Each
    colour class is an independent set of gadj, so it is a clique of the
    complement, hence |maximum clique| <= number of colours.
    """
    order, colors = [], []
    col = 0
    U = P
    while U:
        col += 1
        avail = U
        cls = 0
        while avail:
            v = (avail & -avail).bit_length() - 1
            avail &= ~(1 << v)
            avail &= ~gadj[v]
            cls |= 1 << v
            order.append(v)
            colors.append(col)
        U &= ~cls
    return order, colors


def max_clique(gadj, n, cap, time_limit, stats):
    """Exact maximum clique; stops early (optimality proved) at `cap`."""
    best = [0]
    start = time.time()
    stats["proved"] = False
    stats["nodes"] = 0

    def expand(P, size):
        stats["nodes"] += 1
        if stats["nodes"] % 2048 == 0 and time.time() - start > time_limit:
            raise TimeoutError
        if P == 0:
            if size > best[0]:
                best[0] = size
            return
        if size + bin(P).count("1") <= best[0]:
            return
        order, colors = colour_sort(P, gadj)
        if size + colors[-1] <= best[0]:
            return
        for i in range(len(order) - 1, -1, -1):
            v = order[i]
            if size + colors[i] <= best[0]:
                return
            if size + 1 > best[0]:
                best[0] = size + 1
            if best[0] >= cap:
                return
            expand(P & gadj[v], size + 1)
            P &= ~(1 << v)
            if best[0] >= cap:
                return

    try:
        expand((1 << n) - 1, 0)
        stats["proved"] = True
    except TimeoutError:
        pass
    stats["seconds"] = round(time.time() - start, 3)
    return best[0]


def count_max_cliques(board, target, time_limit):
    """Count cliques of nadj of size exactly `target` (unique by last vertex)."""
    gadj = board["nadj"]
    n = board["n"]
    start = time.time()
    out = {"count": 0, "complete": False, "seconds": 0.0, "nodes": 0}

    def rec(P, size, store):
        out["nodes"] += 1
        if out["nodes"] % 4096 == 0 and time.time() - start > time_limit:
            raise TimeoutError
        if P == 0:
            if size == target:
                out["count"] += 1
                if store is not None and len(store) < 3:
                    store.append(P)
            return
        if size + bin(P).count("1") < target:
            return
        order, colors = colour_sort(P, gadj)
        if size + colors[-1] < target:
            return
        for i in range(len(order) - 1, -1, -1):
            if size + colors[i] < target:
                return
            v = order[i]
            rec(P & gadj[v], size + 1, store)
            P &= ~(1 << v)

    try:
        rec((1 << n) - 1, 0, None)
        out["complete"] = True
    except TimeoutError:
        pass
    out["seconds"] = round(time.time() - start, 3)
    return out


# ------------------------------------------------------------ m-ovoid witness


def find_m_ovoid(board, m, time_limit, seed):
    """Min-conflicts search for a set of size m(q^2+1) with <= m points per line."""
    q = board["q"]
    n = board["n"]
    target = m * (q * q + 1)
    line_pts = board["lines"]
    pt_lines = board["pt_lines"]
    nl = len(line_pts)
    rng = random.Random(seed)
    start = time.time()
    while time.time() - start < time_limit:
        S = set(rng.sample(range(n), target))
        cnt = [0] * nl
        for p in S:
            for li in pt_lines[p]:
                cnt[li] += 1

        def pen():
            return sum((c - m) ** 2 for c in cnt if c > m)

        cur = pen()
        for _ in range(30000):
            if cur == 0:
                return sum(1 << p for p in S), cur
            if time.time() - start > time_limit:
                break
            over = [li for li in range(nl) if cnt[li] > m]
            li = rng.choice(over)
            x = rng.choice([p for p in line_pts[li] if p in S])
            under = [lj for lj in range(nl) if cnt[lj] < m]
            if not under:
                break
            lj = rng.choice(under)
            cands = [p for p in line_pts[lj] if p not in S]
            if not cands:
                continue
            y = rng.choice(cands)
            for l2 in pt_lines[x]:
                cur -= (cnt[l2] - m) ** 2 if cnt[l2] > m else 0
                cnt[l2] -= 1
                cur += (cnt[l2] - m) ** 2 if cnt[l2] > m else 0
            for l2 in pt_lines[y]:
                cur -= (cnt[l2] - m) ** 2 if cnt[l2] > m else 0
                cnt[l2] += 1
                cur += (cnt[l2] - m) ** 2 if cnt[l2] > m else 0
            S.remove(x)
            S.add(y)
    return None, None


# ------------------------------------------------------ minimum blocking sets


def greedy_disjoint_bound(uncovered, line_masks):
    cnt, blocked, U = 0, 0, uncovered
    while U:
        li = (U & -U).bit_length() - 1
        U &= ~(1 << li)
        if line_masks[li] & blocked:
            continue
        blocked |= line_masks[li]
        cnt += 1
    return cnt


def min_blocking(board, time_limit):
    """Exact tau, count of minimum blocking sets, one witness.

    Branching: take the smallest uncovered line L and commit *all* points the
    final set uses on L at once (non-empty subsets of the still-available
    points of L); after the choice every other point of L is forbidden for the
    rest of that branch.  The (line, subset) sequence is then a function of the
    final set, so each blocking set is generated exactly once.
    """
    q = board["q"]
    n = board["n"]
    nl = board["nlines"]
    line_masks = board["line_masks"]
    line_pts = board["lines"]
    pt_masks = [sum(1 << li for li in board["pt_lines"][p]) for p in range(n)]
    start = time.time()
    res = {"tau": None, "count": 0, "complete": False, "witness": None,
           "disjoint_lines_lb": greedy_disjoint_bound((1 << nl) - 1, line_masks),
           "ceil_lb": -(-nl // (q + 1))}
    lb0 = max(res["disjoint_lines_lb"], res["ceil_lb"])
    res["tau_lower_bound"] = lb0
    state = {"tau": None, "count": 0, "witness": 0}

    def rec(uncovered, used, chosen, forbidden, budget):
        if time.time() - start > time_limit:
            raise TimeoutError
        if uncovered == 0:
            if state["tau"] is None or used < state["tau"]:
                state["tau"], state["count"], state["witness"] = used, 1, chosen
            elif used == state["tau"]:
                state["count"] += 1
            return
        unc = bin(uncovered).count("1")
        lb = max(-(-unc // (q + 1)), greedy_disjoint_bound(uncovered, line_masks))
        if used + lb > budget:
            return
        li = (uncovered & -uncovered).bit_length() - 1
        cand = [p for p in line_pts[li]
                if not (chosen >> p) & 1 and not (forbidden >> p) & 1]
        k = len(cand)
        for sub in range(1, 1 << k):
            T = [cand[i] for i in range(k) if (sub >> i) & 1]
            if used + len(T) > budget:
                continue
            # every point of L not in T can no longer be used in this branch
            forb = forbidden
            for p in cand:
                if p not in T:
                    forb |= 1 << p
            um, ch, pm = uncovered, chosen, 0
            for p in T:
                um &= ~pt_masks[p]
                ch |= 1 << p
            if um == uncovered:
                continue
            rec(um, used + len(T), ch, forb, budget)

    for budget in range(lb0, nl + 1):
        try:
            rec((1 << nl) - 1, 0, 0, 0, budget)
        except TimeoutError:
            break
        if state["tau"] is not None:
            res.update(tau=state["tau"], count=state["count"],
                       witness=state["witness"], complete=True)
            break
        if time.time() - start > time_limit:
            break
    if state["tau"] is not None and res["tau"] is None:
        res.update(tau=state["tau"], count=state["count"],
                   witness=state["witness"])
    res["seconds"] = round(time.time() - start, 3)
    return res


# ------------------------------------------------------------------- driver


def brute_force_q2(board):
    """Exhaustive check of every subset for q = 2 (2^15 sets)."""
    n, nl = board["n"], board["nlines"]
    lms = board["line_masks"]
    best = [0] * (n + 1)
    independent_by_size = [0] * (n + 1)
    blockcnt = [0] * (n + 1)
    for S in range(1 << n):
        k = bin(S).count("1")
        mx = 0
        allcov = True
        for lm in lms:
            c = bin(lm & S).count("1")
            if c > mx:
                mx = c
            if lm & S == 0:
                allcov = False
        if k > best[mx]:
            best[mx] = k
        if mx <= 1:
            independent_by_size[k] += 1
        if allcov:
            blockcnt[k] += 1
    # K(s) = max{k : max intersection <= s}
    ladder = {}
    cur = 0
    for s in range(0, n + 1):
        cur = max([cur] + best[: s + 1])
        ladder[s] = {"K": cur, "ceiling": s * (board["q"] ** 2 + 1)}
    mintau = min(k for k in range(n + 1) if blockcnt[k])
    return {"ladder_by_s": ladder, "tau": mintau,
            "count_min_blocking": blockcnt[mintau],
            "max_partial_ovoid": best[1],
            "count_max_partial_ovoids": independent_by_size[best[1]],
            "independent_sets_by_size": independent_by_size}


def main(qs):
    out = {"generated": time.strftime("%Y-%m-%dT%H:%M:%S"), "q": {}}
    for q in qs:
        t0 = time.time()
        board = build_board(q)
        n, nl = board["n"], board["nlines"]
        assert nl == (q + 1) * (q * q + 1), (nl, (q + 1) * (q * q + 1))
        assert all(len(lp) == q + 1 for lp in board["lines"])
        assert all(len(board["pt_lines"][p]) == q + 1 for p in range(n))
        rec = {"q": q, "points": n, "lines": nl, "line_size": q + 1,
               "point_degree": q + 1, "ceiling": "s*(q^2+1)"}
        print(f"q={q}: {n} points, {nl} lines", flush=True)

        if q == 2:
            bf = brute_force_q2(board)
            rec["brute_force"] = bf
            print("  brute force:", json.dumps(bf), flush=True)

        # --- K(1): maximum partial ovoid
        st = {}
        k1 = max_clique(board["nadj"], n, q * q + 1, 300, st)
        rec["max_partial_ovoid"] = k1
        rec["max_partial_ovoid_search"] = st
        c1 = count_max_cliques(board, k1, 150)
        rec["count_max_partial_ovoids"] = c1["count"] if c1["complete"] else None
        rec["count_max_partial_ovoids_search"] = {
            "complete": c1["complete"], "nodes": c1["nodes"],
            "seconds": c1["seconds"]}
        print(f"  K(1)={k1} count={rec['count_max_partial_ovoids']} "
              f"({st}, count complete={c1['complete']})", flush=True)

        # --- tau
        mb = min_blocking(board, 180)
        rec["tau"] = mb["tau"]
        rec["count_minimum_blocking"] = mb["count"] if mb["complete"] else None
        rec["blocking_search"] = {k: v for k, v in mb.items() if k != "witness"}
        w = mb["witness"]
        assert mb["tau"] is not None and is_blocking(board, w)
        assert bin(w).count("1") == mb["tau"]
        print(f"  tau={mb['tau']} count={mb['count']} lb={mb['tau_lower_bound']} "
              f"complete={mb['complete']} ({mb['seconds']}s)", flush=True)

        # --- ladder
        q2 = q * q + 1
        ladder = {}
        for s in range(0, q + 2):
            ceiling = s * q2
            e = {"ceiling": ceiling}
            if s == 0:
                e.update(K=0, attained=True, count=1, witness="empty set")
            elif s == q + 1:
                e.update(K=n, attained=(n == ceiling), count=1,
                         witness="whole point set")
            elif s == q:
                K = n - mb["tau"]
                comp = ((1 << n) - 1) ^ w
                assert is_s_moderate(board, comp, q)
                assert bin(comp).count("1") == K
                e.update(K=K, attained=(K == ceiling),
                         count=mb["count"] if mb["complete"] else None,
                         witness=f"complement of minimum blocking set "
                                 f"({mb['tau']} points)",
                         source="K(q) = |P| - tau")
            elif s == 1:
                e.update(K=k1, attained=(k1 == ceiling),
                         count=rec["count_max_partial_ovoids"],
                         witness=f"maximum partial ovoid ({k1} points)",
                         source="max clique of the non-collinearity graph")
            else:
                mask, val = find_m_ovoid(board, s, 90, 1000 * q + s)
                ok = (mask is not None and is_s_moderate(board, mask, s)
                      and bin(mask).count("1") == ceiling)
                if ok:
                    e.update(K=ceiling, attained=True,
                             witness=f"{s}-ovoid: {ceiling} points, exactly "
                                     f"{s} on every line",
                             source="explicit witness, verified")
                else:
                    e.update(K=None, attained=None,
                             witness="no witness found inside the time limit")
            ladder[str(s)] = e
            print(f"  s={s}: ceiling={ceiling} K={e.get('K')} "
                  f"attained={e.get('attained')}", flush=True)
        rec["ladder"] = ladder
        rec["seconds"] = round(time.time() - t0, 3)
        out["q"][str(q)] = rec
        print(f"q={q} done in {rec['seconds']}s", flush=True)
    with open("ladders234_raw.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    return out


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or [2, 3, 4])

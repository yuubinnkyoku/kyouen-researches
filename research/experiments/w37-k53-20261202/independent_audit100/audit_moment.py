"""Audit of K1511 (moment identity). Fresh implementation only.

T = sum_u C(e(u),2),  e(u) = sum_{L ni u} (k_L - 1),  k_L = |C cap L|
E = sum_L C(k_L,2),   X = sum_L (k_L - 1) = (q+1)K - v

Claimed identity:  T = (q+1)C(K,2) - C(q+1,2)(v-K) - (q+1)^2 X + 2q E
Claimed key step:  e(u) = d_u + (q+1)x_u - (q+1),  d_u = #{c in C : c ~ u}
"""
import json
import random
import sys

from board import Board

OUT = {}

QCH = [2, 3, 5, 7]

_BCACHE = {}


def get_board(q):
    if q not in _BCACHE:
        _BCACHE[q] = Board(q)
    return _BCACHE[q]


def measure(b, C):
    q = b.q
    Cset = set(C)
    v = b.n
    kL = [len(Cset & set(L)) for L in b.lines]
    E = sum(k * (k - 1) // 2 for k in kL)
    X = sum(k - 1 for k in kL)
    e = [0] * v
    for li, L in enumerate(b.lines):
        el = kL[li] - 1
        if el:
            for p in L:
                e[p] += el
    T = sum(x * (x - 1) // 2 for x in e)
    K = len(Cset)
    pred = ((q + 1) * K * (K - 1) // 2
            - (q + 1) * q // 2 * (v - K)
            - (q + 1) ** 2 * X
            + 2 * q * E)
    # key step: e(u) = d_u + (q+1) x_u - (q+1)
    d = [0] * v
    for c in Cset:
        for u in b.adj[c]:
            d[u] += 1
    key_ok = all(e[u] == d[u] + (q + 1) * (1 if u in Cset else 0) - (q + 1)
                 for u in range(v))
    # claimed upper-side inequality  T <= (X^2 - (2E - X))/2
    ub_rhs = (X * X - (2 * E - X)) / 2.0
    return dict(K=K, E=E, X=X, T=T, pred=pred, identity=(T == pred),
                key_step=key_ok, sum_e=sum(e), sum_e_should=(q + 1) * X,
                ub_rhs=ub_rhs, ub_ok=(T <= ub_rhs), blocking=None)


def structured_sets(b):
    q = b.q
    v = b.n
    sets = []
    sets.append(("empty", []))
    sets.append(("full", list(range(v))))
    sets.append(("point", [0]))
    sets.append(("line", list(b.lines[0])))
    sets.append(("pencil", b.perp_plane(0)))          # {u : B(u,e0)=0}, q^2+q+1 points
    sets.append(("complement_of_pencil",
                 [u for u in range(v) if u not in set(b.perp_plane(0))]))
    sets.append(("two_lines", sorted(set(b.lines[0]) | set(b.lines[b.point_lines[0][1]]))))
    # an arc-like (partial ovoid) set: greedy cap
    cap = []
    banned = set()
    for u in range(v):
        if u not in banned:
            cap.append(u)
            banned.add(u)
            banned.update(b.adj[u])
    sets.append(("greedy_cap", cap))
    sets.append(("complement_of_line",
                 [u for u in range(v) if u not in set(b.lines[0])]))
    return sets


def main():
    rng = random.Random(20261202)
    res = {}
    for q in QCH:
        b = get_board(q)
        rows = []
        bad_id = 0
        bad_key = 0
        for name, C in structured_sets(b):
            r = measure(b, C)
            r["name"] = name
            rows.append(r)
            bad_id += 0 if r["identity"] else 1
            bad_key += 0 if r["key_step"] else 1
        rand_rows = []
        for t in range(40):
            K = rng.randrange(1, b.n)
            C = rng.sample(range(b.n), K)
            r = measure(b, C)
            r["name"] = f"rand{t}"
            rand_rows.append(r)
            bad_id += 0 if r["identity"] else 1
            bad_key += 0 if r["key_step"] else 1
        res[q] = dict(n=b.n, nlines=b.nlines, structured=rows, random=rand_rows,
                      bad_identity=bad_id, bad_key_step=bad_key)
        print(f"q={q}: {len(rows)+len(rand_rows)} sets, identity mismatches={bad_id}, "
              f"key-step mismatches={bad_key}")

    # ---- specific numbers from the item ----
    spec = {}
    for q, K in ((7, 53), (5, 28)):
        b = get_board(q)
        v, r = b.n, q + 1
        X = r * K - v
        lb_num = (r * r * X + (q + 1) * q // 2 * (v - K) - r * K * (K - 1) // 2)
        lb = -(-lb_num // (2 * q))  # ceil
        # random sets of exactly K points
        Es = []
        bad_id = 0
        ub_fail = 0
        ub_fail_blocking = 0
        for t in range(40):
            C = rng.sample(range(v), K)
            m = measure(b, C)
            m["blocking"] = None
            Es.append(m["E"])
            bad_id += 0 if m["identity"] else 1
            if not m["ub_ok"]:
                ub_fail += 1
        spec[q] = dict(K=K, v=v, X=X, lb_num=lb_num, lb_ceil=lb, Es=Es,
                       min_E=min(Es), max_E=max(Es), bad_identity=bad_id,
                       ub_violations=ub_fail, n_samples=40)
        print(f"q={q} K={K}: X={X}  T>=0 gives E >= {lb_num}/{2*q} -> {lb}; "
              f"random K-sets E in [{min(Es)},{max(Es)}]; ub-inequality violated "
              f"{ub_fail}/40")

    # upper-side inequality on structured sets, to locate a counterexample
    counter = {}
    for q in QCH:
        b = get_board(q)
        bad = []
        for name, C in structured_sets(b):
            m = measure(b, C)
            if not m["ub_ok"]:
                bad.append((name, m["K"], m["E"], m["X"], m["T"], m["ub_rhs"]))
        counter[q] = bad

    # is the ub-inequality ever true?  count on random sets
    ub_true = {}
    for q in (2, 3, 5, 7):
        b = get_board(q)
        ok = 0
        n = 60
        for t in range(n):
            K = rng.randrange(1, b.n)
            m = measure(b, rng.sample(range(b.n), K))
            ok += 1 if m["ub_ok"] else 0
        ub_true[q] = (ok, n)
    print("ub inequality holds on random sets:", ub_true)

    OUT["per_q"] = {str(k): v for k, v in res.items()}
    OUT["specific"] = {str(k): v for k, v in spec.items()}
    OUT["upper_bound_counterexamples"] = {str(k): v for k, v in counter.items()}
    OUT["ub_true_random"] = {str(k): v for k, v in ub_true.items()}
    with open("moment_results.json", "w", encoding="utf-8") as f:
        json.dump(OUT, f, indent=1)
    print("wrote moment_results.json")


if __name__ == "__main__":
    main()

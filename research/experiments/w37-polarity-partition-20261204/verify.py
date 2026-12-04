"""Verification driver: the polarity partition of the non-isotropic lines,
and the local clique structure, on every m-ovoid witness this repo stores.

(A) Structural sanity of W(3,q) rebuilt from scratch (geom.W.sanity).

(B) Witness recovery.  Stored witnesses are lists of *indices* produced by
    another script, so we do not assume an index convention: we try the natural
    enumerations and accept the one under which the stored list really is an
    m-ovoid (every isotropic line meets it in exactly m).  A wrong convention
    cannot pass that test by accident.

(C) Theorem PP on non-isotropic lines: |S cap M| + |S cap M^perp| = 2m for
    every non-isotropic line M.  For such M the two lines are disjoint and
    M^perp is again non-isotropic.

(D) The distribution n_j = #{non-isotropic M : |S cap M| = j} with the moment
    identities implied by (C), each compared against an independently
    computable value:
        n_j = n_{2m-j}
        sum_j n_j j        = |S| * (#non-isotropic lines through a point)
        sum_j n_j C(j,2)   = # non-orthogonal pairs in S
        sum_j n_j C(j,2)(2m-j) = # 2-paths p-a-q with p !~ q

(E) The local clique theorem: for every point x the induced subgraph on
    (S cap x^perp) - {x} is a disjoint union of q+1 cliques of size
    m - [x in S], with no other edges.  Consequences: W[S] is
    (q+1)(m-1)-regular with lambda = m-2, and #triangles(W[S]) = #lines.

Run:  python verify.py
"""

import json
import os
import sys
import time
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from geom import W, check_polar_pair, is_m_ovoid, k_distribution, points_first_seen  # noqa: E402

REPO = "C:/Users/yuubi/ghq/github.com/yuubinnkyoku/kyouen-researches"
W37 = os.path.join(REPO, "research/experiments/w37-k53-20261202")

WITNESSES = [
    (7, 2, os.path.join(W37, "independent_m3_partitions/partition_2ovoids.json"), "parts"),
    (7, 4, os.path.join(W37, "independent_audit109/ovoid_q7_m4.json"), "points"),
    (5, 3, os.path.join(W37, "independent_audit109/ovoid_q5_m3.json"), "points"),
    (5, 2, os.path.join(W37, "independent_audit109/ovoid_q5_m2.json"), "points"),
    (3, 2, os.path.join(W37, "independent_audit109/ovoid_q3_m2.json"), "points"),
]


_CACHE = {}


def geo(q):
    """Build W(3,q) once per process: the q=7 build takes about 32 seconds."""
    if q not in _CACHE:
        _CACHE[q] = W(q)
    return _CACHE[q]


def orderings(q, w):
    """Candidate index -> point conventions another script may have used."""
    return {"lex": w.pts, "first_seen": points_first_seen(q)}


def neighbourhoods(w, S):
    return {p: (set(w.perp[p]) & S) - {p} for p in S}


def local_clique_check(w, S, m):
    """(E): for every point x the induced subgraph on (S cap x^perp) - {x}."""
    q = w.q
    S = set(S)
    for x in range(len(w.pts)):
        inside = (set(w.perp[x]) & S) - {x}
        per_line = m - (1 if x in S else 0)
        if len(inside) != (q + 1) * per_line:
            return [("size", x, len(inside), (q + 1) * per_line)]
        groups, seen = [], set()
        for li in w.lines_through[x]:
            g = set(w.iso_idx[li]) & inside
            if g:
                if len(g) != per_line:
                    return [("group size", x, len(g), per_line)]
                groups.append(g)
                seen |= g
        if seen != inside or len(groups) != q + 1:
            return [("groups", x, len(groups), len(inside))]
        for a in sorted(inside):
            for b in sorted(inside):
                if a >= b:
                    continue
                same = any(a in g and b in g for g in groups)
                coll = any(set(w.iso_idx[li]) >= {a, b} for li in w.lines_through[a])
                if same != coll:
                    return [("edge", x, a, b, same, coll)]
    return []


def mu_coclique_check(w, S, m):
    """For p !~ q the common neighbours lie on <p,q>^perp, so they form a coclique."""
    nbr = neighbourhoods(w, S)
    for p in sorted(S):
        for r in sorted(S):
            if r <= p or r in nbr[p]:
                continue
            common = nbr[p] & nbr[r]
            for a in sorted(common):
                for b in sorted(common):
                    if a < b and b in nbr[a]:
                        return [(p, r, a, b)]
    return []


def induced_stats(w, S, m):
    nbr = neighbourhoods(w, S)
    lam, mu = {}, {}
    for p in sorted(S):
        for r in sorted(S):
            if r <= p:
                continue
            c = len(nbr[p] & nbr[r])
            d = lam if r in nbr[p] else mu
            d[c] = d.get(c, 0) + 1
    tris = sum(len(nbr[p] & nbr[r]) for p in S for r in nbr[p] if r > p) // 3
    return {
        "degrees": sorted({len(nbr[p]) for p in S}),
        "lambda": dict(sorted(lam.items())),
        "mu": dict(sorted(mu.items())),
        "triangles": tris,
        "edges": sum(len(v) for v in nbr.values()) // 2,
    }


def audit_block(w, S, m):
    q = w.q
    bad = check_polar_pair(w, S, m)
    dist = k_distribution(w, S)
    nbr = neighbourhoods(w, S)
    kG = (q + 1) * (m - 1)
    return {
        "size": len(S),
        "pair_failures": len(bad),
        "dist": {str(k): v for k, v in sorted(dist.items())},
        "symmetric": all(dist.get(j, 0) == dist.get(2 * m - j, 0) for j in range(0, 2 * m + 2)),
        "noniso_lines": sum(dist.values()),
        "sum_k": sum(j * c for j, c in dist.items()),
        "sum_k_expected": len(S) * ((q * q + q + 1) - (q + 1)),
        "sum_c2": sum(c * comb(j, 2) for j, c in dist.items()),
        "sum_c2_expected": len(S) * (len(S) - 1 - kG) // 2,
        "sum_c2_kperp": sum(c * comb(j, 2) * (2 * m - j) for j, c in dist.items()),
        "sum_c2_kperp_expected": sum(
            len(nbr[p] & nbr[r]) for p in S for r in S if r > p and r not in nbr[p]
        ),
        "local_clique_failures": len(local_clique_check(w, S, m)),
        "mu_coclique_failures": len(mu_coclique_check(w, S, m)),
        "induced": induced_stats(w, S, m),
    }


def solve_system(q, m, cap=2000000):
    """Integer feasibility of the polarity-partition identities for W(3,q).

    The free data is the distribution n_j (j = 0..q+1) of |S cap M| over the
    non-isotropic lines M, subject to n_j = n_{2m-j} and the two linear
    equations
        sum_j n_j        = # non-isotropic lines
        sum_j n_j C(j,2) = # non-orthogonal pairs in S.
    Symmetry pairs j with 2m-j, so the independent unknowns are x_j = n_j for
    j = 0..m: count weight 1 for j = m and 2 otherwise, and pair contribution
    C(j,2) + C(2m-j,2) (or C(m,2) alone when j = m).
    With two equations and m+1 unknowns the solution set is (m-1)-dimensional;
    we enumerate x_0..x_{m-2} and solve the last two exactly.
    """
    v = (q + 1) * (q * q + 1)
    size = m * (q * q + 1)
    total = (q * q + 1) * (q * q + q + 1) - v
    kG = (q + 1) * (m - 1)
    pairs = size * (size - 1 - kG) // 2

    ws, ps = [], []
    for j in range(m + 1):
        ws.append(1 if j == m else 2)
        ps.append(comb(j, 2) + (0 if j == m else comb(2 * m - j, 2)))

    # last two unknowns, solved by Cramer's rule
    a11, a12, a21, a22 = ws[m - 1], ws[m], ps[m - 1], ps[m]
    det = a11 * a22 - a12 * a21
    if det == 0:
        return {"q": q, "m": m, "feasible": None, "reason": "degenerate system"}

    found, sample = 0, []
    limits = [total // ws[j] + 1 for j in range(m - 1)]

    def rec(j, rem_c, rem_p, acc):
        nonlocal found
        if found >= cap:
            return
        if j == m - 1:
            rc = rem_c
            rp = rem_p
            x1 = (rc * a22 - a12 * rp) / det
            x2 = (a11 * rp - rc * a21) / det
            if x1 >= 0 and x2 >= 0 and abs(x1 - round(x1)) < 1e-9 and abs(x2 - round(x2)) < 1e-9:
                found += 1
                if len(sample) < 8:
                    d = {f"n_{k}": val for k, val in acc}
                    d["n_%d" % (m - 1)] = int(round(x1))
                    d["n_%d" % m] = int(round(x2))
                    sample.append(d)
            return
        hi = min(limits[j], rem_c // max(ws[j], 1), (rem_p // ps[j]) if ps[j] else rem_c)
        for x in range(0, hi + 1):
            rec(j + 1, rem_c - ws[j] * x, rem_p - ps[j] * x, acc + [(j, x)])

    rec(0, total, pairs, [])
    return {
        "q": q,
        "m": m,
        "total_noniso_lines": total,
        "expected_sum_c2": pairs,
        "num_solutions": found,
        "truncated": found >= cap,
        "feasible": found > 0,
        "samples": sample,
    }


def main():
    report = {"generated": time.strftime("%Y-%m-%dT%H:%M:%S"), "parts": {}}

    for q in (3, 5, 7):
        t0 = time.time()
        w = geo(q)
        san = w.sanity()
        san["seconds"] = round(time.time() - t0, 1)
        report["parts"][f"sanity_q{q}"] = san
        print(f"[sanity q={q}] {san}", flush=True)

    for (q, m, path, key) in WITNESSES:
        if not os.path.exists(path):
            report["parts"][f"witness_q{q}_m{m}"] = {"missing": path}
            continue
        d = json.load(open(path, encoding="utf-8"))
        w = geo(q)
        ords = orderings(q, w)
        blocks = [v for _, v in sorted(d["parts"].items())] if key == "parts" else [d["points"]]
        res = {"q": q, "m": m, "path": os.path.relpath(path, REPO), "blocks": []}
        for bi, indices in enumerate(blocks):
            hit = None
            for name, pts in ords.items():
                if max(indices) >= len(pts):
                    continue
                S = {w.idx[pts[i]] for i in indices}
                if is_m_ovoid(w, S, m):
                    hit = (name, S)
                    break
            if hit is None:
                res["blocks"].append({"block": bi, "recovered": False})
                print(f"[q={q} m={m} block={bi}] NOT RECOVERED", flush=True)
                continue
            name, S = hit
            entry = audit_block(w, S, m)
            entry.update({"block": bi, "order": name})
            res["blocks"].append(entry)
            print(f"[q={q} m={m} block={bi}] order={name} size={entry['size']} "
                  f"PP_fail={entry['pair_failures']} symmetric={entry['symmetric']} "
                  f"dist={entry['dist']} sum_k={entry['sum_k']}/{entry['sum_k_expected']} "
                  f"sum_c2={entry['sum_c2']}/{entry['sum_c2_expected']} "
                  f"sum_c2k={entry['sum_c2_kperp']}/{entry['sum_c2_kperp_expected']} "
                  f"local_fail={entry['local_clique_failures']} "
                  f"mu_fail={entry['mu_coclique_failures']}", flush=True)
        report["parts"][f"witness_q{q}_m{m}"] = res

    for (q, m) in ((7, 3), (5, 3), (7, 2), (7, 4), (3, 2)):
        report["parts"][f"system_q{q}_m{m}"] = solve_system(q, m)
        print(f"[system q={q} m={m}] {report['parts'][f'system_q{q}_m{m}']}", flush=True)

    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with open(os.path.join(HERE, "output", "report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=1, ensure_ascii=False)
    print("\nwrote output/report.json")


if __name__ == "__main__":
    main()

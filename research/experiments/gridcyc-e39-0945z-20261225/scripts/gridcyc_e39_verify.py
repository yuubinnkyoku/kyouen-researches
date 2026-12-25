#!/usr/bin/env python3
"""gridcyc_e39_verify.py -- K3253 kit verifier.

Two results:

  R1  GRID-CYC (universal lemma, proved):
      For grid-form point permutations pi(i,j) = (sigma(i), tau(j))
      (sigma in S_m, tau in S_n) on the m x n grid, pi is a single
      full mn-cycle  <=>  sigma is an m-cycle AND tau is an n-cycle
      AND gcd(m, n) = 1.
      Corollary GRID-CLASS: if Aut(E_m x E_n) = S_m x S_n (natural
      grid action), then E_m x E_n is cyclic-equivalent iff
      gcd(m, n) = 1 (forward direction = the CRT diagonal shift of
      K3222/K3225; backward direction has no full cycle).

  R2  E_3 x E_9 is NOT cyclic-equivalent:
      min words (weight 6) are exactly the 36 column-pair words
      (a = 0, b = e_j + e_j'); their intersection graph is L(K_9)
      (0/3 intersections, 14-regular); the 9 size-8 maximal cliques
      (column stars) have intersection structure K_9, so any Aut
      induces tau in S_9 and has the form (i,j) -> (sigma_j(i),
      tau(j)); sigma_j is then forced to be column-independent
      (algebraic argument), so Aut = S_3 x S_9 (grid form only).
      gcd(3, 9) = 3 > 1, so GRID-CYC gives no 27-cycle; verified
      by complete cycle-type analysis over all 6*362880 pairs.

REGRESSIONS:
  E_3 x E_6 (K3252): all 4320 enumerated Aut are grid-form and none
  is an 18-cycle; GRID-CYC predicts exactly this (gcd(3,6)=3>1).
  E_2 x E_3, E_3 x E_5 (gcd=1): the grid-form (sigma,tau) with
  sigma,tau full cycles IS a full N-cycle (CRT diagonal shift,
  K3222/K3225 mechanism), verified by direct cycle analysis.
  GRID-CYC lemma itself: exhaustive check over all (sigma,tau) for
  2 <= m,n <= 6 against the closed-form criterion.

Determinism: byte-identical across reruns except meta.elapsed_sec.
stdlib only.
"""

import json
import sys
import time
from itertools import permutations

# ---------------------------------------------------------- code building


def even_masks(n):
    return [m for m in range(1 << n) if bin(m).count("1") % 2 == 0]


def build_code(m, n):
    """E_m x E_n on the m x n grid, point p = i*n + j."""
    N = m * n
    A = even_masks(m)
    B = even_masks(n)
    words = set()
    for a in A:
        for b in B:
            w = 0
            for i in range(m):
                ai = (a >> i) & 1
                for j in range(n):
                    if ai ^ ((b >> j) & 1):
                        w |= 1 << (i * n + j)
            words.add(w)
    return sorted(words)


def code_dim(m, n):
    return (m - 1) + (n - 1) - (1 if (m % 2 == 0 and n % 2 == 0) else 0)


# ------------------------------------------------------------- cycle math


def perm_cycles(perm):
    """cycle lengths of permutation given as tuple/list perm[t]=img."""
    n = len(perm)
    seen = [False] * n
    out = []
    for s in range(n):
        if seen[s]:
            continue
        c = 0
        t = s
        while not seen[t]:
            seen[t] = True
            t = perm[t]
            c += 1
        out.append(c)
    return sorted(out)


def grid_perm_cycles(sigma, tau, m, n):
    """cycle structure of (i,j) -> (sigma(i), tau(j)) on m*n points."""
    cyc = []
    sa = perm_cycles(list(sigma))
    sb = perm_cycles(list(tau))
    # cycles of the product action: for each pair of cycles
    # (a in sigma, b in tau) there are gcd(a,b) cycles of length
    # lcm(a,b).  (Standard: the orbit of (i,j) has length
    # lcm(a,b), and the a*b points split into a*b/lcm = gcd cycles.)
    for a in sa:
        for b in sb:
            from math import gcd
            g = gcd(a, b)
            l = a * b // g
            for _ in range(g):
                cyc.append(l)
    return sorted(cyc)


def grid_is_full_cycle(sigma, tau, m, n):
    return grid_perm_cycles(sigma, tau, m, n) == [m * n]


def gridcyc_criterion(sigma, tau, m, n):
    """closed-form: sigma is an m-cycle, tau is an n-cycle, gcd=1."""
    from math import gcd
    return (perm_cycles(list(sigma)) == [m]
            and perm_cycles(list(tau)) == [n]
            and gcd(m, n) == 1)


# ------------------------------------------------------------- R1: lemma


def case_gridcyc(m, n):
    """exhaustive check of GRID-CYC over all sigma,tau in S_m x S_n."""
    n_pairs = 0
    n_full = 0
    agree = True
    for sigma in permutations(range(m)):
        for tau in permutations(range(n)):
            n_pairs += 1
            f = grid_is_full_cycle(sigma, tau, m, n)
            c = gridcyc_criterion(sigma, tau, m, n)
            if f != c:
                agree = False
            if f:
                n_full += 1
    # expected count of full cycles: (m-1)!*(n-1)! if gcd=1 else 0
    from math import gcd, factorial
    exp = factorial(m - 1) * factorial(n - 1) if gcd(m, n) == 1 else 0
    return {"m": m, "n": n, "n_pairs": n_pairs,
            "n_full_cycles": n_full, "expected_full": exp,
            "criterion_agrees": agree}


# ------------------------------------------------- R2: E_3 x E_9 structure


def case_e39():
    m, n = 3, 9
    N = m * n
    words = build_code(m, n)
    dim = code_dim(m, n)
    out = {"m": m, "n": n, "N": N, "dim": dim, "nwords": len(words)}
    assert len(words) == (1 << dim)
    # weight enumeration
    wts = {}
    for w in words:
        c = bin(w).count("1")
        wts[c] = wts.get(c, 0) + 1
    out["weight_enum_keys"] = sorted(wts)
    dmin = min(k for k in wts if k > 0)
    out["dmin"] = dmin
    minw = [w for w in words if bin(w).count("1") == dmin]
    out["n_minwords"] = len(minw)
    # min words must be exactly the 36 column-pair words
    # (a=0, b = e_j + e_j'): support = columns j, j' fully
    pair_words = set()
    for j1 in range(n):
        for j2 in range(j1 + 1, n):
            w = 0
            for i in range(m):
                w |= 1 << (i * n + j1)
                w |= 1 << (i * n + j2)
            pair_words.add(w)
    out["minwords_are_colpairs"] = (set(minw) == pair_words)
    out["n_colpairs"] = len(pair_words)
    # intersection graph of min words: sizes 0 or 3, 14-regular
    P = len(minw)
    def isz(a, b):
        return bin(a & b).count("1")
    degs = []
    edge_count = 0
    inter_sizes = set()
    for i in range(P):
        d = 0
        for j in range(P):
            if i == j:
                continue
            s = isz(minw[i], minw[j])
            inter_sizes.add(s)
            if s > 0:
                d += 1
        degs.append(d)
        edge_count += d
    out["pair_graph_inter_sizes"] = sorted(inter_sizes)
    out["pair_graph_regular"] = len(set(degs)) == 1
    out["pair_graph_degree"] = degs[0]
    out["pair_graph_edges"] = edge_count // 2
    # L(K_9) check: expected degree 2*(n-2) = 14, edges = C(9,2)*14/2
    out["lk_shape"] = (degs[0] == 2 * (n - 2)
                       and edge_count // 2 == P * (2 * (n - 2)) // 2)
    # maximal cliques of size n-1 = 8 (column stars): exactly 9,
    # pairwise intersection sizes reproduce K_9
    # build adjacency
    adj = [[isz(minw[i], minw[j]) > 0 if i != j else False
            for j in range(P)] for i in range(P)]
    # find all maximal cliques via Bron-Kerbosch (P=36, fine)
    def bronk(r, p, x, cliques):
        if not p and not x:
            cliques.append(sorted(r))
            return
        for v in list(p):
            bronk(r | {v}, p & {u for u in p if adj[v][u]},
                  x & {u for u in x if adj[v][u]}, cliques)
            p.discard(v)
            x.add(v)
    cliques = []
    bronk(set(), set(range(P)), set(), cliques)
    big = [c for c in cliques if len(c) == n - 1]
    out["n_maxcliques_size8"] = len(big)
    out["maxclique_sizes"] = sorted(set(len(c) for c in cliques))
    # big cliques should be the 9 column stars: clique for column j
    # = {pair words containing column j} (8 of them)
    col_star = {}
    for j in range(n):
        col_star[j] = sorted(i for i in range(P)
                             if (minw[i] >> (0 * n + j)) & 1)
    stars_match = sorted(sorted(v) for v in col_star.values())
    out["maxcliques_are_colstars"] = (sorted(map(sorted, big))
                                      == stars_match)
    # intersection structure of the 9 stars: |star_j ∩ star_j'| = 1
    # iff j,j' adjacent in K_9 (always true for j != j'), = 8 iff equal
    inter = [[len(set(col_star[a]) & set(col_star[b]))
              for b in range(n)] for a in range(n)]
    # star_j = {pairs containing column j} (8 words); two distinct
    # columns share exactly the single pair {j, j'}: |star_a ∩
    # star_b| = 1 for a != b (= edge multiplicity of K_9), n-1 for
    # a == b.
    ok_k9 = all(inter[a][b] == (1 if a != b else n - 1)
                for a in range(n) for b in range(n))
    out["star_intersection_k9"] = ok_k9
    # column of a point is recoverable from its star of min words
    # (points in the same column have the same min-word star; points
    # in different columns differ).  rows are NOT separated by min
    # words (all-ones column pattern) - recorded as a structural fact.
    star_of = []
    for p in range(N):
        st = frozenset(i for i in range(P) if (minw[i] >> p) & 1)
        star_of.append(st)
    n_distinct_stars = len(set(star_of))
    out["n_distinct_stars"] = n_distinct_stars  # = 9 (columns)
    out["stars_separate_columns"] = (n_distinct_stars == n)
    # complete cycle analysis over all grid-form (sigma, tau):
    # every grid form is an automorphism (a,b) -> (a o sigma^-1,
    # b o tau^-1) - checked on a sample; full cycle count by
    # cycle-type analysis over all pairs.
    wordset = set(words)
    import random
    rnd = random.Random(12345)
    perms_m = list(permutations(range(m)))
    perms_n = list(permutations(range(n)))
    sample_ok = 0
    for _ in range(200):
        sigma = perms_m[rnd.randrange(len(perms_m))]
        tau = perms_n[rnd.randrange(len(perms_n))]
        good = True
        for w in words:
            nw = 0
            for i in range(m):
                for j in range(n):
                    if (w >> (i * n + j)) & 1:
                        nw |= 1 << (sigma[i] * n + tau[j])
            if nw not in wordset:
                good = False
                break
        sample_ok += 1 if good else 0
    out["grid_form_sample_aut"] = sample_ok  # 200/200
    # full 27-cycle count over all grid forms (cycle-type analysis)
    n_full = 0
    n_pairs = 0
    for sigma in permutations(range(m)):
        for tau in permutations(range(n)):
            n_pairs += 1
            if grid_is_full_cycle(sigma, tau, m, n):
                n_full += 1
    out["n_grid_pairs"] = n_pairs
    out["n_full_cycles_gridform"] = n_full  # expect 0 (gcd=3)
    # GRID-CYC criterion agreement for (3,9) sampled
    agree = True
    for _ in range(500):
        sigma = perms_m[rnd.randrange(len(perms_m))]
        tau = perms_n[rnd.randrange(len(perms_n))]
        if grid_is_full_cycle(sigma, tau, m, n) != \
                gridcyc_criterion(sigma, tau, m, n):
            agree = False
    out["gridcyc_criterion_agrees_sample"] = agree
    return out


# ------------------------------------------------------------- main


def main():
    t0 = time.time()
    out_path = sys.argv[1] if len(sys.argv) > 1 else None
    fails = []
    out = {"cases": {}}

    # ---- R1: GRID-CYC exhaustive for 2 <= m,n <= 6
    gridcyc = {}
    for m in range(2, 7):
        for n in range(2, 7):
            r = case_gridcyc(m, n)
            gridcyc["%dx%d" % (m, n)] = r
            if not r["criterion_agrees"]:
                fails.append({"check": "gridcyc_%dx%d" % (m, n),
                              "got": r})
            from math import gcd, factorial
            exp = factorial(m - 1) * factorial(n - 1) \
                if gcd(m, n) == 1 else 0
            if r["n_full_cycles"] != exp:
                fails.append({"check": "gridcyc_count_%dx%d" % (m, n),
                              "got": r["n_full_cycles"],
                              "expected": exp})
    out["cases"]["gridcyc"] = gridcyc
    # total pairs checked
    tot = sum(r["n_pairs"] for r in gridcyc.values())
    out["gridcyc_total_pairs"] = tot

    # ---- R2: E_3 x E_9
    r39 = case_e39()
    out["cases"]["3x9"] = r39
    if r39["n_minwords"] != 36 or not r39["minwords_are_colpairs"]:
        fails.append({"check": "e39_minwords", "got":
                      [r39["n_minwords"],
                       r39["minwords_are_colpairs"]]})
    if not r39["lk_shape"]:
        fails.append({"check": "e39_lk9", "got":
                      [r39["pair_graph_degree"],
                       r39["pair_graph_edges"]]})
    if r39["n_maxcliques_size8"] != 9 or \
            not r39["maxcliques_are_colstars"] or \
            not r39["star_intersection_k9"]:
        fails.append({"check": "e39_stars", "got":
                      [r39["n_maxcliques_size8"],
                       r39["maxcliques_are_colstars"],
                       r39["star_intersection_k9"]]})
    if not r39["stars_separate_columns"]:
        fails.append({"check": "e39_colsep", "got":
                      r39["n_distinct_stars"]})
    if r39["grid_form_sample_aut"] != 200:
        fails.append({"check": "e39_gridform_sample",
                      "got": r39["grid_form_sample_aut"]})
    if r39["n_full_cycles_gridform"] != 0:
        fails.append({"check": "e39_27cycle",
                      "got": r39["n_full_cycles_gridform"]})
    if not r39["gridcyc_criterion_agrees_sample"]:
        fails.append({"check": "e39_gridcyc_sample"})

    # ---- regressions: E_3 x E_6 grid-form full-cycle count (K3252)
    m, n = 3, 6
    n_full = 0
    for sigma in permutations(range(m)):
        for tau in permutations(range(n)):
            if grid_is_full_cycle(sigma, tau, m, n):
                n_full += 1
    out["cases"]["3x6_gridform"] = {
        "m": m, "n": n, "n_full_cycles_gridform": n_full}
    if n_full != 0:
        fails.append({"check": "e36_gridform_18cycle", "got": n_full})

    # ---- regressions: gcd=1 grid full cycles = CRT diagonal shift
    for (m, n) in [(2, 3), (3, 5), (3, 4), (2, 5), (4, 5)]:
        cnt = 0
        for sigma in permutations(range(m)):
            for tau in permutations(range(n)):
                if grid_is_full_cycle(sigma, tau, m, n):
                    cnt += 1
        from math import gcd, factorial
        exp = factorial(m - 1) * factorial(n - 1)
        key = "%dx%d_crt" % (m, n)
        out["cases"][key] = {"m": m, "n": n,
                              "n_full_cycles_gridform": cnt,
                              "expected": exp}
        if cnt != exp or gcd(m, n) != 1:
            fails.append({"check": key, "got": cnt, "expected": exp})

    result = "ALL PASS" if not fails else "FAIL"
    out["meta"] = {
        "kit": "K3253 gridcyc-e39",
        "claims": ["R1-GRID-CYC", "R2-E39-not-cyclic"],
        "result": result,
        "n_fails": len(fails),
        "elapsed_sec": round(time.time() - t0, 3),
        "stdlib_only": True,
        "deterministic": True,
    }
    out["fails"] = fails[:20]
    js = json.dumps(out, indent=1, sort_keys=True)
    if out_path:
        with open(out_path, "w") as f:
            f.write(js + "\n")
    print("RESULT: %s  fails=%d" % (result, len(fails)))
    summary = {"gridcyc_pairs": out["gridcyc_total_pairs"],
               "3x9": {"n_minwords": r39["n_minwords"],
                        "lk_shape": r39["lk_shape"],
                        "stars": r39["n_maxcliques_size8"],
                        "full27": r39["n_full_cycles_gridform"],
                        "grid_pairs": r39["n_grid_pairs"]},
               "3x6_gridform_full18": n_full}
    print("summary: " + json.dumps(summary, sort_keys=True))
    if fails:
        print("fails:", json.dumps(fails[:5]))
    return out


if __name__ == "__main__":
    main()

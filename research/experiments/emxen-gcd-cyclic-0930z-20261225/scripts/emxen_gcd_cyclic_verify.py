#!/usr/bin/env python3
"""emxen_gcd_cyclic_verify.py -- K3254 kit verifier (renumbered from K3252 after a same-minute K-number collision with a parallel session).

Cyclic-equivalence decision for the two named gcd>1 grid product
codes left open in K3225 ("E_4 x E_4, E_3 x E_6 etc. are unresolved"):

  E_m x E_n := { (a_i + b_j)_{i<j} : a in E_m, b in E_n }  on the
  m x n grid (E_n = even-weight code, K3221-K3225 setting).

MAIN RESULTS (complete for each named case):
  R1  E_4 x E_4 = RM(1,4) (first-order Reed-Muller, length 16):
      explicit relabeling (i,j) in F2^2 x F2^2, word-by-word.
  R2  Aut(E_4 x E_4) = AGL(4,2), |Aut| = 322560, by complete
      enumeration (determining-set DFS + unique completion); every
      found automorphism is affine and |AGL(4,2)| = 16*20160 = 322560.
      No element is a 16-cycle (max element order 15), hence
      E_4 x E_4 is NOT cyclic-equivalent.
  R3  Aut(E_3 x E_6) = S_3 x S_6 (natural grid action), |Aut| = 4320,
      by complete structured enumeration through the 18 minimum
      words (15 column-pairs + 3 rows, separated by their
      intersection pattern; the pair graph is L(K_6), whose
      automorphisms are enumerated completely by backtracking).
      No element is an 18-cycle (max element order 15 =
      lcm(3,5) < 18), hence E_3 x E_6 is NOT cyclic-equivalent.

REGRESSIONS:
  E_3 x E_3: |Aut| = 72, no 9-cycle (K3223 anchor).
  E_2 x E_2: |Aut| = 24 = S_4, has a 4-cycle (repetition, cyclic).
  E_2 x E_4: |Aut| = 384 = S_2^4 semidirect S_4, has an 8-cycle
      (cyclic, K3225 E_2 x E_n anchor).
  E_2 x E_6: |Aut| = 46080 = S_2^6 semidirect S_6, has a 12-cycle
      (cyclic, K3225 anchor).
  E_2 x E_3, E_3 x E_5 (gcd = 1): the CRT diagonal shift
      (i,j) -> (i+1, j+1) is an N-cycle in Aut (K3222 anchor).

Aut enumeration algorithm (complete, exact):
  Fix a determining prefix S (the restriction of C to S is
  injective).  DFS over partial injections on S keeping the
  projection multiset {w|_S} equal on both sides at every depth
  (necessary for any automorphism).  At full depth the projection
  index is a bijection strings <-> words on both sides, giving a
  linear bijection phi: C -> C with phi(w)|_img = w|_dom.  Each
  point p is then matched to the unique q whose basis signature
  (phi(b_k)(q))_k equals (b_k(p))_k.  If this matching is a
  bijection, then phi(w) = w o pi^{-1} for the induced point map
  pi, hence pi(C) = phi(C) = C: pi is an automorphism.  Conversely
  every automorphism restricts to a surviving partial map and is
  reproduced by its unique completion, so the enumeration is exact.

Determinism: byte-identical across reruns except meta.elapsed_sec.
stdlib only.
"""

import json
import sys
import time
from itertools import permutations

# ---------------------------------------------------------- code building


def even_masks(n):
    return [a for a in range(1 << n) if bin(a).count("1") % 2 == 0]


def build_code(m, n):
    """C = {a_i + b_j} on the m x n grid, point (i,j) -> bit i*n+j."""
    words = set()
    for a in even_masks(m):
        for b in even_masks(n):
            w = 0
            for i in range(m):
                ai = (a >> i) & 1
                if ai:
                    row = ((1 << n) - 1) << (i * n)
                    w ^= row ^ (b << (i * n))
                else:
                    w ^= b << (i * n)
            words.add(w)
    return sorted(words)


def code_dim(m, n):
    return (m - 1) + (n - 1) - (1 if (m % 2 == 0 and n % 2 == 0) else 0)


def weight_enum(words, N):
    d = {}
    for w in words:
        d[bin(w).count("1")] = d.get(bin(w).count("1"), 0) + 1
    return d


# ------------------------------------------------------- generic aut enum


def aut_enum_completion(words, N, prefix):
    """Complete Aut enumeration by determining-set DFS + completion.

    prefix: ordered list of point indices forming a determining set
    (restriction of C to the prefix is injective).
    Returns the list of all automorphisms as tuples img of length N.
    """
    W = len(words)
    dim = W.bit_length() - 1
    assert 1 << dim == W, "code size not a power of 2"
    # basis of C (row-echelon)
    basis = []
    for w in words:
        cur = w
        for b in basis:
            piv = b.bit_length() - 1
            if (cur >> piv) & 1:
                cur ^= b
        if cur:
            basis.append(cur)
    assert len(basis) == dim
    # dom projection sets per depth and full-depth projection of words
    T = len(prefix)
    dom_sets = []
    cur_set = {0}
    dom_sets.append(cur_set)
    for t in range(1, T + 1):
        nxt = set()
        for v in cur_set:
            for w in words:
                nxt.add(v | (((w >> prefix[t - 1]) & 1) << (t - 1)))
        # faster: extend each string by both bits, keep those realized
        nxt = set()
        for v in cur_set:
            for bit in (0, 1):
                cand = v | (bit << (t - 1))
                # check realized
                for w in words:
                    pv = 0
                    ok = True
                    for s in range(t):
                        if ((cand >> s) & 1) != ((w >> prefix[s]) & 1):
                            ok = False
                            break
                    if ok:
                        nxt.add(cand)
                        break
        dom_sets.append(nxt)
        cur_set = nxt
    proj_dom = []
    for w in words:
        v = 0
        for s in range(T):
            v |= ((w >> prefix[s]) & 1) << s
        proj_dom.append(v)
    assert len(set(proj_dom)) == W, "prefix is not determining"
    # dom point signatures on the basis
    sig_dom = [tuple((b >> p) & 1 for b in basis) for p in range(N)]
    used = [False] * N
    img = [None] * T
    auts = []

    def complete(img_pat):
        # img_pat: full-depth string -> list of word indices
        # (determining prefix => singleton lists on both sides)
        phi_basis = []
        for b in basis:
            v = 0
            for s in range(T):
                v |= ((b >> prefix[s]) & 1) << s
            lst = img_pat[v]
            if len(lst) != 1:
                return  # not determining on the image side
            phi_basis.append(words[lst[0]])
        sig_img = {}
        for q in range(N):
            s = tuple((fb >> q) & 1 for fb in phi_basis)
            if s in sig_img:
                return  # ambiguous: not a well-defined point map
            sig_img[s] = q
        pi = [None] * N
        for p in range(N):
            q = sig_img.get(sig_dom[p])
            if q is None:
                return
            pi[p] = q
        if len(set(pi)) != N:
            return
        auts.append(tuple(pi))

    def dfs(t, img_pat):
        if t == T:
            complete(img_pat)
            return
        for q in range(N):
            if used[q]:
                continue
            new_pat = {}
            ok = True
            for v, ws in img_pat.items():
                for wi in ws:
                    bit = (words[wi] >> q) & 1
                    nv = v | (bit << t)
                    lst = new_pat.get(nv)
                    if lst is None:
                        new_pat[nv] = [wi]
                    else:
                        lst.append(wi)
            if set(new_pat.keys()) != dom_sets[t + 1]:
                continue
            used[q] = True
            img[t] = q
            dfs(t + 1, new_pat)
            used[q] = False

    dfs(0, {0: list(range(W))})
    return auts


def cycle_info(pi):
    N = len(pi)
    seen = [False] * N
    cycles = []
    for s in range(N):
        if not seen[s]:
            c = 0
            x = s
            while not seen[x]:
                seen[x] = True
                x = pi[x]
                c += 1
            cycles.append(c)
    order = 1
    from math import lcm
    for c in cycles:
        order = lcm(order, c)
    return sorted(cycles), order


# ---------------------------------------------------- (4,4): RM(1,4) etc.


def idx4(i, j):
    """(i,j) in Z_4 x Z_4 -> F2^4 index (u-bits low, v-bits high)."""
    return (i & 1) | (((i >> 1) & 1) << 1) | ((j & 1) << 2) | \
        (((j >> 1) & 1) << 3)


def rm14_words():
    """RM(1,4) as masks over F2^4 points (point = index)."""
    pts = list(range(16))
    words = set()
    for c0 in (0, 1):
        for c1 in (0, 1):
            for c2 in (0, 1):
                for c3 in (0, 1):
                    for c4 in (0, 1):
                        w = 0
                        for x in pts:
                            v = c0 ^ (c1 & (x & 1)) ^ \
                                (c2 & ((x >> 1) & 1)) ^ \
                                (c3 & ((x >> 2) & 1)) ^ \
                                (c4 & ((x >> 3) & 1))
                            if v:
                                w |= 1 << x
                        words.add(w)
    return sorted(words)


def case_44():
    m, n = 4, 4
    N = 16
    words = build_code(m, n)
    out = {"m": m, "n": n, "N": N, "dim": code_dim(m, n),
           "nwords": len(words),
           "weight_enum": weight_enum(words, N)}
    assert len(words) == (1 << code_dim(m, n))
    # R1: relabel to F2^4 and compare with RM(1,4)
    rm = rm14_words()
    relabeled = set()
    for w in words:
        nw = 0
        for i in range(4):
            for j in range(4):
                if (w >> (i * 4 + j)) & 1:
                    nw |= 1 << idx4(i, j)
        relabeled.add(nw)
    out["rm14_isomorphism"] = (relabeled == set(rm))
    # R2: full Aut enumeration
    prefix = [idx_point(i, j, n) for (i, j) in
               [(0, 0), (0, 1), (1, 0), (1, 1), (0, 2), (2, 0)]]
    t0 = time.time()
    auts = aut_enum_completion(words, N, prefix)
    # timing kept out of JSON output for byte-determinism
    out["n_auts"] = len(auts)
    # classify: affine?
    n_affine = 0
    max_order = 0
    n_full = 0
    for pi in auts:
        # pi in grid labels -> F2^4 labels
        y = [None] * 16
        for p in range(16):
            i, j = p // 4, p % 4
            q = pi[p]
            y[idx4(i, j)] = idx4(q // 4, q % 4)
        b = y[0]
        cols = [y[1 << k] ^ b for k in range(4)]
        ok = True
        for x in range(16):
            z = b
            for k in range(4):
                if (x >> k) & 1:
                    z ^= cols[k]
            if y[x] != z:
                ok = False
                break
        if ok:
            n_affine += 1
        cyc, order = cycle_info(pi)
        max_order = max(max_order, order)
        if cyc == [16]:
            n_full += 1
    out["n_affine"] = n_affine
    out["max_order"] = max_order
    out["n_full_cycles"] = n_full
    out["cyclic_equivalent"] = n_full > 0
    return out, auts


def idx_point(i, j, n):
    return i * n + j


# ---------------------------------------------------- (3,6): structured


def case_structured(m, n):
    """Complete Aut enumeration through the minimum-word structure
    (used for E_3 x E_6).  Returns facts + auts."""
    N = m * n
    words = build_code(m, n)
    dim = code_dim(m, n)
    out = {"m": m, "n": n, "N": N, "dim": dim, "nwords": len(words),
           "weight_enum": weight_enum(words, N)}
    assert len(words) == (1 << dim)
    wts = weight_enum(words, N)
    dmin = min(w for w in wts if w > 0)
    minw = [w for w in words if bin(w).count("1") == dmin]
    out["dmin"] = dmin
    out["n_minwords"] = len(minw)
    # intersection sizes among min words
    def isz(a, b):
        return bin(a & b).count("1")
    # signature of each min word: multiset of intersections with others
    sigs = []
    for a in minw:
        s = sorted(isz(a, b) for b in minw if b != a)
        sigs.append(tuple(s))
    nsig = len(set(sigs))
    out["n_minword_classes"] = nsig
    assert nsig == 2, "expected exactly two min-word classes"
    # the larger class = pairs (15), the smaller = rows (3)
    classes = {}
    for a, s in zip(minw, sigs):
        classes.setdefault(s, []).append(a)
    pair_cls = max(classes.values(), key=len)
    row_cls = min(classes.values(), key=len)
    out["n_pairs"] = len(pair_cls)
    out["n_rows"] = len(row_cls)
    # rows partition the points?
    pts_covered = 0
    acc = 0
    for r in row_cls:
        acc |= r
    out["rows_partition"] = (acc == (1 << N) - 1) and \
        all(isz(r1, r2) == 0 for r1 in row_cls for r2 in row_cls
            if r1 != r2)
    # pair adjacency graph (intersection 3): must be L(K_6)-shaped
    P = len(pair_cls)
    adj = [[isz(pair_cls[i], pair_cls[j]) == 3 if i != j else False
            for j in range(P)] for i in range(P)]
    degs = sorted(sum(1 for j in range(P) if adj[i][j])
                  for i in range(P))
    out["pair_graph_degrees"] = sorted(set(degs))
    out["pair_graph_regular"] = len(set(degs)) == 1
    out["pair_graph_edges"] = sum(degs) // 2
    # enumerate Aut(L(K_6)) by backtracking
    def lin_auts(adj, P):
        res = []
        used = [False] * P
        img = [None] * P
        # order vertices to prune: neighbor-heavy first (fixed order 0..)
        def dfs(t):
            if t == P:
                res.append(tuple(img))
                return
            for q in range(P):
                if used[q]:
                    continue
                ok = True
                for s in range(t):
                    a = adj[t][s]
                    b = adj[q][img[s]]
                    if a != b:
                        ok = False
                        break
                if ok:
                    used[q] = True
                    img[t] = q
                    dfs(t + 1)
                    used[q] = False
        dfs(0)
        return res
    t0 = time.time()
    rhos = lin_auts(adj, P)
    out["n_pair_graph_auts"] = len(rhos)
    # point structure: row(p), star(p)
    row_of = [None] * N
    for p in range(N):
        for ri, r in enumerate(row_cls):
            if (r >> p) & 1:
                assert row_of[p] is None
                row_of[p] = ri
    assert all(x is not None for x in row_of)
    star_of = [None] * N
    for p in range(N):
        st = frozenset(i for i, pw in enumerate(pair_cls)
                       if (pw >> p) & 1)
        star_of[p] = st
    stars = sorted(set(star_of))
    out["n_stars"] = len(stars)
    out["star_size"] = len(star_of[0])
    # (row, star) uniquely determines the point
    table = {}
    ok_pts = True
    for p in range(N):
        table.setdefault((row_of[p], star_of[p]), []).append(p)
    ok_pts = all(len(v) == 1 for v in table.values())
    out["row_star_determines_point"] = ok_pts
    # enumerate: sigma in S_3 x rho in Aut(L(K_6))
    auts = []
    wordset = set(words)
    for sigma in permutations(range(len(row_cls))):
        for rho in rhos:
            # induced point map
            pi = [None] * N
            ok = True
            for p in range(N):
                st = frozenset(rho[s] for s in star_of[p])
                key = (sigma[row_of[p]], st)
                v = table.get(key)
                if v is None:
                    ok = False
                    break
                pi[p] = v[0]
            if not ok or len(set(pi)) != N:
                continue
            # verify code preservation
            good = True
            for w in words:
                nw = 0
                for p in range(N):
                    if (w >> p) & 1:
                        nw |= 1 << pi[p]
                if nw not in wordset:
                    good = False
                    break
            if good:
                auts.append(tuple(pi))
    # timing kept out of JSON output for byte-determinism
    out["n_auts"] = len(auts)
    # grid-form classification and cycle facts
    n_grid = 0
    max_order = 0
    n_full = 0
    for pi in auts:
        # grid map check: pi[i*n+j] = sigma(i)*n + tau(j)
        sig = [None] * m
        tau = [None] * n
        ok = True
        for i in range(m):
            for j in range(n):
                q = pi[i * n + j]
                qi, qj = q // n, q % n
                if tau[j] is None:
                    tau[j] = qj
                elif tau[j] != qj:
                    ok = False
                    break
                if sig[i] is None:
                    sig[i] = qi
                elif sig[i] != qi:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            n_grid += 1
        cyc, order = cycle_info(pi)
        max_order = max(max_order, order)
        if cyc == [N]:
            n_full += 1
    out["n_grid_form"] = n_grid
    out["max_order"] = max_order
    out["n_full_cycles"] = n_full
    out["cyclic_equivalent"] = n_full > 0
    return out, auts


# ------------------------------------------------------------- main


def main():
    t0 = time.time()
    out_path = sys.argv[1] if len(sys.argv) > 1 else None
    fails = []
    out = {"cases": {}}

    # ---- (4,4)
    r44, auts44 = case_44()
    out["cases"]["4x4"] = r44
    if not r44["rm14_isomorphism"]:
        fails.append({"check": "rm14", "got": False})
    if r44["n_auts"] != 322560:
        fails.append({"check": "aut44_count", "got": r44["n_auts"]})
    if r44["n_affine"] != r44["n_auts"]:
        fails.append({"check": "aut44_affine", "got": r44["n_affine"]})
    if r44["n_full_cycles"] != 0:
        fails.append({"check": "aut44_16cycle", "got": r44["n_full_cycles"]})
    if r44["dim"] != 5 or r44["weight_enum"].get(8) != 30 or \
            r44["weight_enum"].get(16) != 1:
        fails.append({"check": "rm14_profile",
                      "got": r44["weight_enum"]})

    # ---- (3,6)
    r36, auts36 = case_structured(3, 6)
    out["cases"]["3x6"] = r36
    if r36["n_auts"] != 4320:
        fails.append({"check": "aut36_count", "got": r36["n_auts"]})
    if r36["n_grid_form"] != r36["n_auts"]:
        fails.append({"check": "aut36_grid", "got": r36["n_grid_form"]})
    if r36["n_full_cycles"] != 0:
        fails.append({"check": "aut36_18cycle", "got": r36["n_full_cycles"]})
    if r36["n_pairs"] != 15 or r36["n_rows"] != 3:
        fails.append({"check": "minwords36",
                      "got": [r36["n_pairs"], r36["n_rows"]]})

    # ---- regressions
    # (3,3): completion search (K3223 anchor: |Aut| = 72, no 9-cycle)
    words33 = build_code(3, 3)
    prefix = [idx_point(i, j, 3) for (i, j) in
              [(0, 0), (0, 1), (1, 0), (1, 1), (0, 2)]]
    auts = aut_enum_completion(words33, 9, prefix)
    n_full = sum(1 for pi in auts if cycle_info(pi)[0] == [9])
    max_order = max(cycle_info(pi)[1] for pi in auts) if auts else 0
    out["cases"]["3x3"] = {
        "N": 9, "dim": code_dim(3, 3), "nwords": len(words33),
        "weight_enum": weight_enum(words33, 9),
        "n_auts": len(auts), "n_full_cycles": n_full,
        "max_order": max_order,
    }
    if len(auts) != 72:
        fails.append({"check": "aut33_count", "got": len(auts)})
    if n_full != 0:
        fails.append({"check": "aut33_9cycle", "got": n_full})

    # (2,2): repetition {0, J}: Aut = S_4 by brute force
    def permute_word(w, pi):
        nw = 0
        for p in range(len(pi)):
            if (w >> p) & 1:
                nw |= 1 << pi[p]
        return nw

    words22 = build_code(2, 2)
    assert words22 == [0, (1 << 4) - 1]
    auts = [pi for pi in permutations(range(4))
            if set(words22) == set(permute_word(w, pi)
                                  for w in words22)]
    n_full = sum(1 for pi in auts if cycle_info(list(pi))[0] == [4])
    out["cases"]["2x2"] = {
        "N": 4, "dim": 1, "nwords": 2,
        "n_auts": len(auts), "n_full_cycles": n_full,
        "max_order": max(cycle_info(list(pi))[1] for pi in auts),
    }
    if len(auts) != 24:
        fails.append({"check": "aut22_count", "got": len(auts)})
    if n_full != 6:
        fails.append({"check": "aut22_4cycle", "got": n_full})

    # (2,4), (2,6): E_2 x E_n = {(u,u): u in E_n + span(1)}:
    # every automorphism permutes the min words (doubled weight-2 u,
    # supports = column pairs), hence the columns (atoms of the pair
    # system); the point map is (i,j) -> (i ^ eps_j, tau(j)).
    # Complete candidate space: tau in S_n, eps in F2^n.
    for n in (4, 6):
        N = 2 * n
        words = build_code(2, n)
        wordset = set(words)
        d = code_dim(2, n)
        wmin = min(bin(w).count("1") for w in words if w)
        minw = [w for w in words if bin(w).count("1") == wmin]
        # min words are exactly the doubled weight-2 words
        exp_minw = []
        for u in range(1 << n):
            if bin(u).count("1") == 2:
                w = 0
                for j in range(n):
                    if (u >> j) & 1:
                        w |= (1 << j) | (1 << (n + j))
                exp_minw.append(w)
        minw_ok = (sorted(minw) == sorted(set(exp_minw)))
        n_auts = 0
        n_full = 0
        max_order = 0
        for tau in permutations(range(n)):
            for eps in range(1 << n):
                pi = [((i ^ ((eps >> j) & 1)) * n + tau[j])
                      for i in (0, 1) for j in range(n)]
                good = True
                for w in words:
                    nw = 0
                    for p in range(N):
                        if (w >> p) & 1:
                            nw |= 1 << pi[p]
                    if nw not in wordset:
                        good = False
                        break
                if good:
                    n_auts += 1
                    cyc, order = cycle_info(pi)
                    max_order = max(max_order, order)
                    if cyc == [N]:
                        n_full += 1
        out["cases"]["2x%d" % n] = {
            "N": N, "dim": d, "nwords": len(words),
            "weight_enum": weight_enum(words, N),
            "minwords_are_column_pairs": minw_ok,
            "n_auts": n_auts, "n_full_cycles": n_full,
            "max_order": max_order,
        }
        if not minw_ok:
            fails.append({"check": "minw2x%d" % n})
        if n_auts != (1 << n) * len(list(permutations(range(n)))):
            fails.append({"check": "aut2x%d_count" % n, "got": n_auts})
        if n_full == 0:
            fails.append({"check": "aut2x%d_cyclic" % n, "got": n_full})

    # ---- gcd=1 regressions: CRT diagonal shift is an N-cycle in Aut
    for (m, n) in [(2, 3), (3, 5)]:
        N = m * n
        words = set(build_code(m, n))
        pi = [((i + 1) % m) * n + ((j + 1) % n)
              for i in range(m) for j in range(n)]
        # pi as point map: point (i,j) -> (i+1, j+1)
        good = True
        for w in words:
            nw = 0
            for p in range(N):
                if (w >> p) & 1:
                    nw |= 1 << pi[p]
            if nw not in words:
                good = False
                break
        cyc, order = cycle_info(pi)
        out["cases"]["%dx%d_diag" % (m, n)] = {
            "N": N, "diag_shift_preserves": good,
            "diag_cycles": cyc, "diag_order": order,
        }
        if not good or cyc != [N]:
            fails.append({"check": "diag%d%d" % (m, n), "got": cyc})

    result = "ALL PASS" if not fails else "FAIL"
    out["meta"] = {
        "kit": "K3254 emxen-gcd-cyclic",
        "claims": ["R1-RM14", "R2-AGL4-no-16cycle",
                   "R3-S3S6-no-18cycle"],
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
    summary = {}
    for key, c in out["cases"].items():
        if key.endswith("_diag"):
            summary[key] = {"diag_order": c["diag_order"],
                             "diag_shift_preserves": c["diag_shift_preserves"]}
        else:
            summary[key] = {"n_auts": c["n_auts"],
                            "n_full_cycles": c["n_full_cycles"],
                            "max_order": c["max_order"],
                            "cyclic_equivalent": c.get("cyclic_equivalent")}
    print("cases: " + json.dumps(summary, sort_keys=True))
    anchors = {
        "k3223_e33": "MATCH" if out["cases"]["3x3"]["n_auts"] == 72
                       and out["cases"]["3x3"]["n_full_cycles"] == 0 else "MISMATCH",
        "k3225_e2n_cyclic": "MATCH" if (
            out["cases"]["2x2"]["n_full_cycles"] > 0
            and out["cases"]["2x4"]["n_full_cycles"] > 0
            and out["cases"]["2x6"]["n_full_cycles"] > 0) else "MISMATCH",
        "k3222_crt_diag": "MATCH" if (
            out["cases"]["2x3_diag"]["diag_order"] == 6
            and out["cases"]["3x5_diag"]["diag_order"] == 15) else "MISMATCH",
        "rm14_weight_profile": "MATCH" if (
            out["cases"]["4x4"]["weight_enum"] == {"0": 1, "8": 30, "16": 1}
            or out["cases"]["4x4"]["weight_enum"] == {0: 1, 8: 30, 16: 1}
        ) else "MISMATCH",
    }
    print("anchors: " + json.dumps(anchors, sort_keys=True))
    if fails:
        print("fails:", json.dumps(fails[:5]))
    return out


if __name__ == "__main__":
    main()

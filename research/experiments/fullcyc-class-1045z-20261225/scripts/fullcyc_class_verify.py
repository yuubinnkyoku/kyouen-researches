#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fullcyc_class_verify.py — FULL-CYC-CLASS 補題の検証器
高速レーン 2026-12-25 1045z 継続・K3259 kit。stdlib のみ・決定的・単一ファイル。

主張 (全称・群論・紙証明 + 有限機械アンカー):
  FULL-CYC-CLASS: G を N 点上の置換群、c ∈ G を full N-cycle とすると
    (1) C_G(c) = <c> (位数 N)。
    (2) c の G-共役類は |G|/N 個の相異なる full N-cycle を含むので
        #full(G) >= |G|/N。
    (3) #full(G) = |G|/N ⟺ full N-cycle は単一共役類。
    (4) K3258 の観測「cyclic 積コードケースで #full = |Aut|/N」の正体は
        単一共役類性。一般の群には成り立たない (反例 C_6: 2 > 1・A_4: 0 で
        前提不成立)。
"""
import itertools, json, sys, time, math
from collections import defaultdict

T0 = time.time()
RESULTS = {}
LOG = []

def log(msg):
    LOG.append(msg)

def popcount(x):
    return bin(x).count('1')

def even_words(k):
    return [w for w in range(1 << k) if bin(w).count('1') % 2 == 0]

def code_words(m, n):
    full = (1 << n) - 1
    cw = set()
    ev_n = even_words(n)
    for u in even_words(m):
        bits = [(u >> i) & 1 for i in range(m)]
        for v in ev_n:
            nv = full ^ v
            mask = 0
            for i in range(m):
                mask |= (nv if bits[i] else v) << (i * n)
            cw.add(mask)
    return cw

def basis_words(m, n):
    basis = []
    for j in range(1, n):
        mask = 0
        for i in range(m):
            mask |= 1 << (i * n) | 1 << (i * n + j)
        basis.append(mask)
    for b in range(1, m):
        mask = 0
        for j in range(n):
            mask |= 1 << (0 * n + j) | 1 << (b * n + j)
        basis.append(mask)
    return basis

def apply_perm(perm, w):
    out = 0
    for p in range(len(perm)):
        if (w >> p) & 1:
            out |= 1 << perm[p]
    return out

def perm_of_grid(m, n, sigma, tau):
    perm = [0] * (m * n)
    for i in range(m):
        for j in range(n):
            perm[i * n + j] = sigma[i] * n + tau[j]
    return perm

def compose(p1, p2):
    """p1 ∘ p2 (先 p2)"""
    return [p1[p2[i]] for i in range(len(p1))]

def cycle_len_of(perm):
    x = perm[0]
    l = 1
    while x != 0:
        x = perm[x]
        l += 1
    return l

def is_full(perm):
    return cycle_len_of(perm) == len(perm)

def all_full(elems):
    return [p for p in elems if is_full(list(p))]

def conjugates(c, group):
    return {tuple(compose(compose(g, c), inv(g))) for g in group}

def inv(p):
    r = [0] * len(p)
    for i, q in enumerate(p):
        r[q] = i
    return r

def powers(p):
    out = []
    cur = list(range(len(p)))
    while True:
        out.append(tuple(cur))
        cur = compose(list(p), cur)
        if cur == list(range(len(p))):
            break
    return out

def centralizer(c, group):
    return [g for g in group if compose(list(g), list(c)) == compose(list(c), list(g))]

# ---------------- E_3×E_4 の stab (K3258 E34-RM と同一構成) ----------------
def stab_e34():
    import itertools as it
    p0 = 3
    i_x = [0, 1, 2]
    j_y = [0, 1, 2, 3]

    def fv(v, mat):
        out = 0
        for r in range(2):
            s = 0
            for c in range(2):
                if mat[r][c] and ((v >> c) & 1):
                    s ^= 1
            if s:
                out |= 1 << r
        return out

    GL22 = []
    for a0, a1, a2, a3 in it.product(range(2), repeat=4):
        c0 = a0 | (a2 << 1)
        c1 = a1 | (a3 << 1)
        if c0 and c1 and c0 != c1:
            GL22.append(((a0, a1), (a2, a3)))
    M22 = [((cc & 1, (cc >> 1) & 1), ((cc >> 2) & 1, (cc >> 3) & 1)) for cc in range(16)]
    stab = set()
    for A in GL22:
        t_x = p0 ^ fv(p0, A)
        for D in GL22:
            for Cc in M22:
                for t_y in range(4):
                    perm = []
                    for i in range(3):
                        x = i_x[i]
                        nx = fv(x, A) ^ t_x
                        for j in range(4):
                            y = j_y[j]
                            ny = fv(x, Cc) ^ fv(y, D) ^ t_y
                            perm.append(i_x.index(nx) * 4 + j_y.index(ny))
                    stab.add(tuple(perm))
    return sorted(stab)

# ---------------- 完了法 DFS (K3258 と同一・extra 明示) ----------------
def rowpair_sets(m, n):
    s = set()
    for a in range(m):
        for a2 in range(a + 1, m):
            mask = 0
            for j in range(n):
                mask |= 1 << (a * n + j) | 1 << (a2 * n + j)
            s.add(mask)
    return s

def family_rows(m, n):
    s = set()
    for a in range(m):
        mask = 0
        for j in range(n):
            mask |= 1 << (a * n + j)
        s.add(mask)
    return s

def aut_dfs(m, n, order='col', extra=None):
    N = m * n
    C = code_words(m, n)
    by_weight = {}
    for w in C:
        if w:
            by_weight.setdefault(popcount(w), []).append(w)
    basis = basis_words(m, n)
    if extra:
        for w in extra:
            assert w in C
        basis = basis + list(extra)
    pts = ([i * n + j for j in range(n) for i in range(m)] if order == 'col'
           else [i * n + j for i in range(m) for j in range(n)])
    pt_basis = [[] for _ in range(N)]
    for bi, b in enumerate(basis):
        for p in range(N):
            if (b >> p) & 1:
                pt_basis[p].append(bi)
    cands0 = [by_weight[popcount(b)] for b in basis]
    perm = [-1] * N
    used = 0
    count = 0
    fullc = 0
    A = [0] * len(basis)

    def rec(k, cands):
        nonlocal count, used, fullc
        if k == N:
            count += 1
            if is_full(perm):
                fullc += 1
            return
        p = pts[k]
        for q in range(N):
            bit = 1 << q
            if used & bit:
                continue
            perm[p] = q
            bl = pt_basis[p]
            if bl:
                ok = True
                newc = list(cands)
                for bi in bl:
                    A2 = A[bi] | bit
                    cl = [c for c in newc[bi] if (c & A2) == A2]
                    if not cl:
                        ok = False
                        break
                    newc[bi] = cl
                if ok:
                    for bi in bl:
                        A[bi] |= bit
                    used |= bit
                    rec(k + 1, newc)
                    used ^= bit
                    for bi in bl:
                        A[bi] ^= bit
            else:
                used |= bit
                rec(k + 1, cands)
                used ^= bit
        perm[p] = -1

    rec(0, cands0)
    return count, fullc

def grid_group(m, n):
    return [tuple(perm_of_grid(m, n, list(sg), list(tg)))
            for sg in itertools.permutations(range(m))
            for tg in itertools.permutations(range(n))]

# ============================ checks ============================
def check_stab_sanity():
    stab = stab_e34()
    C34 = code_words(3, 4)
    basis = basis_words(3, 4)
    in_aut = all(apply_perm(list(p), b) in C34 for p in stab for b in basis)
    return len(stab) == 2304 and in_aut, {'stab_size': len(stab), 'stab_in_aut': in_aut}

def check_centralizer_34():
    stab = stab_e34()
    fulls = all_full(stab)
    c = fulls[0]
    cent = centralizer(c, stab)
    cyc = powers(list(c))
    match = len(cent) == 12 and set(cent) == set(cyc) and len(set(cyc)) == 12
    return match, {'full_count': len(fulls), 'centralizer_size': len(cent),
                   'centralizer_eq_cyclic': set(cent) == set(cyc), 'match': match}

def check_class_34():
    stab = stab_e34()
    fulls = set(all_full(stab))
    c = sorted(fulls)[0]
    conj = conjugates(c, stab)
    match = conj == fulls and len(conj) == 192
    return match, {'n_full': len(fulls), 'n_conjugates': len(conj),
                   'single_class': conj == fulls,
                   'ratio_equals_G_over_N': len(stab) == len(conj) * 12, 'match': match}

def check_grid_formula():
    detail = {}
    ok = True
    # gcd=1: #full(grid) == (m-1)!(n-1)!・gcd>1: 0
    cases = [(3, 5), (3, 7), (5, 6), (3, 4), (3, 8)]
    for (m, n) in cases:
        G = grid_group(m, n)
        nf = sum(1 for g in G if is_full(list(g)))
        exp = (math.factorial(m - 1) * math.factorial(n - 1)) if math.gcd(m, n) == 1 else 0
        match = nf == exp
        ok &= match
        detail[f"{m}x{n}"] = {'grid_size': len(G), 'n_full': nf, 'expected': exp,
                              'gcd': math.gcd(m, n), 'match': match}
    return ok, detail

def check_grid_single_class():
    detail = {}
    ok = True
    for (m, n) in [(3, 5), (3, 7), (5, 6)]:
        G = grid_group(m, n)
        fulls = {g for g in G if is_full(list(g))}
        c = sorted(fulls)[0]
        conj = conjugates(c, G)
        match = conj == fulls and len(conj) * m * n == len(G)
        ok &= match
        detail[f"{m}x{n}"] = {'n_full': len(fulls), 'n_conjugates': len(conj),
                             'single_class': conj == fulls, 'match': match}
    return ok, detail

def check_counterexamples():
    detail = {}
    ok = True
    # C_6 正則表現 (位数 6): full 6-cycle は c, c^5 の 2 個・|G|/N = 1 ⟹ 等号不成立 (2>1)
    N = 6
    c6 = [1, 2, 3, 4, 5, 0]
    G = powers(c6)
    nf = sum(1 for g in G if is_full(list(g)))
    match = (nf == 2 and len(G) == N and nf > len(G) // N)
    ok &= match
    detail['C6_regular'] = {'order': len(G), 'n_full': nf, 'G_over_N': len(G) // N,
                            'equality_fails': nf != len(G) // N, 'match': match}
    # A_4 (4点・位数12): full 4-cycle なし (4-cycle は奇置換)・|G|/N = 3・前提が成立しない例
    A4 = []
    even_perms = [p for p in itertools.permutations(range(4)) if
                  sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2 == 0]
    for p in even_perms:
        for q in even_perms:
            r = tuple(compose(list(p), list(q)))
            if r not in A4:
                A4.append(r)
    A4 = sorted(set(A4))
    nf4 = sum(1 for g in A4 if is_full(list(g)))
    match = (len(A4) == 12 and nf4 == 0 and len(A4) // 4 == 3)
    ok &= match
    detail['A4_on4'] = {'order': len(A4), 'n_full': nf4, 'G_over_N': 3,
                        'premise_fails': nf4 == 0, 'match': match}
    # D_6 (位数12・6点): full 6-cycle は r, r^5 の 2 個 = |G|/N = 2 ⟹ 単一類 (等号成立例)
    r = [1, 2, 3, 4, 5, 0]
    s = [5, 4, 3, 2, 1, 0]  # 反転
    D6 = set()
    cur = list(range(6))
    for k in range(6):
        x = cur
        for t in (0, 1):
            elem = compose(list(s), x) if t else x
            D6.add(tuple(elem))
        cur = compose(r, cur)
    D6 = sorted(D6)
    nf6 = sum(1 for g in D6 if is_full(list(g)))
    c = next(g for g in D6 if is_full(list(g)))
    conj = conjugates(c, D6)
    fulls = {g for g in D6 if is_full(list(g))}
    match = (len(D6) == 12 and nf6 == 2 and conj == fulls)
    ok &= match
    detail['D6_on6'] = {'order': len(D6), 'n_full': nf6, 'G_over_N': 2,
                       'single_class': conj == fulls, 'match': match}
    # C_8: φ(8) = 4 ≠ 1 (等号不成立のもう一例)
    c8 = [1, 2, 3, 4, 5, 6, 7, 0]
    G8 = powers(c8)
    nf8 = sum(1 for g in G8 if is_full(list(g)))
    match = (nf8 == 4 and len(G8) == 8)
    ok &= match
    detail['C8_regular'] = {'order': 8, 'n_full': nf8, 'G_over_N': 1,
                           'equality_fails': nf8 != 1, 'match': match}
    return ok, detail

def check_lemma_bound():
    """#full >= |G|/N は full cycle を含む全ての検査群で成立 (補題 (2) の確認)。"""
    detail = {}
    ok = True
    groups = {}
    stab = stab_e34()
    groups['Aut(E_3xE_4)'] = (stab, 12)
    for (m, n) in [(3, 5), (3, 7), (5, 6)]:
        G = grid_group(m, n)
        groups[f'S_{m}xS_{n}'] = (G, m * n)
    c6 = [1, 2, 3, 4, 5, 0]
    groups['C_6'] = (powers(c6), 6)
    for name, (G, N) in sorted(groups.items()):
        nf = sum(1 for g in G if is_full(list(g)))
        has_full = nf > 0
        bound_ok = (not has_full) or (nf >= len(G) // N)
        eq = has_full and nf == len(G) // N
        ok &= bound_ok
        detail[name] = {'order': len(G), 'N': N, 'n_full': nf,
                        'G_over_N': len(G) // N, 'bound_holds': bound_ok,
                        'equality': eq}
    return ok, detail

def check_dfs_regression():
    """K3258 の DFS 値回帰 + (5,4)/(3,4) の等号 ⟹ 単一類 (補題 (3) による導出)。"""
    detail = {}
    ok = True
    c34, f34 = aut_dfs(3, 4)
    match = (c34 == 2304 and f34 == 192 and f34 == c34 // 12)
    ok &= match
    detail['3x4'] = {'aut': c34, 'full': f34, 'ratio_N': c34 // f34, 'match': match}
    c54, f54 = aut_dfs(5, 4, order='row', extra=sorted(family_rows(5, 4)))
    match = (c54 == 737280 and f54 == 36864 and f54 == c54 // 20)
    ok &= match
    detail['5x4'] = {'aut': c54, 'full': f54, 'ratio_N': c54 // f54, 'match': match,
                     'single_class_derived': f54 == c54 // 20}
    c35, f35 = aut_dfs(3, 5)
    match = (c35 == 720 and f35 == 48 and f35 == c35 // 15)
    ok &= match
    detail['3x5'] = {'aut': c35, 'full': f35, 'match': match}
    return ok, detail

def main():
    checks = [
        ('stab_sanity', check_stab_sanity),
        ('centralizer_34', check_centralizer_34),
        ('class_34', check_class_34),
        ('grid_formula', check_grid_formula),
        ('grid_single_class', check_grid_single_class),
        ('counterexamples', check_counterexamples),
        ('lemma_bound', check_lemma_bound),
        ('dfs_regression', check_dfs_regression),
    ]
    all_ok = True
    for name, fn in checks:
        t = time.time()
        ok, detail = fn()
        all_ok &= ok
        RESULTS[name] = {'pass': bool(ok), 'detail': detail}
        log(f"[{'PASS' if ok else 'FAIL'}] {name} ({time.time()-t:.2f}s)")
        print(LOG[-1], flush=True)
    RESULTS['meta'] = {'kit': 'fullcyc-class-1045z-20261225',
                       'k_number': 'K3259',
                       'all_pass': bool(all_ok),
                       'elapsed_sec': round(time.time() - T0, 2)}
    print(json.dumps({'all_pass': all_ok, 'n_checks': len(checks)}, sort_keys=True))
    return RESULTS, LOG, all_ok

if __name__ == '__main__':
    results, loglines, all_ok = main()
    out = json.dumps(results, sort_keys=True, indent=1, ensure_ascii=False)
    with open(sys.argv[1] if len(sys.argv) > 1 else 'outputs/fullcyc_class_verify.json', 'w') as f:
        f.write(out + '\n')
    with open(sys.argv[2] if len(sys.argv) > 2 else 'outputs/fullcyc_class_verify.log', 'w') as f:
        f.write('\n'.join(loglines) + '\n')
    sys.exit(0 if all_ok else 1)
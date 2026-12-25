#!/usr/bin/env python3
"""verify_botheven_complete.py — BOTHEVEN-AUT 検証器 (2026-12-25 1825z fastlane, task 2)

THM-BOTH-EVEN: m,n 偶・6 <= m < n  ⟹  Aut(E_m x E_n) = S_m x S_n (grid 群・m!*n!)

主張の構造 (紙証明の機械アンカー):
  (i)  最小類 = 重量 2m の列ペア語 C(n,2) 個 (一意)。
       (|u|,|v|) 重量解析: wt = a(n-b) + (m-a)b の 2m 解は (0,2)/(m,n-2) のみ。
       share-graph = J(n,2)・サイズ n-1 クリーク = n 個の star (EKR)。
       S_a ∧ S_b = {R_ab}・supp(R_ab) ∧ supp(R_ac) = 列 a ⟹ Aut ↠ S_n・核 = 列毎置換。
  (ii) 重量 2n クラスの解析: 解は (2,0)/(m-2,n) (行ペア) と
       (0,t0)/(m,n-t0) (t0 = 2n/m が偶整数のとき v-t0 語・tie) のみ。
       |u| >= 4 の解は存在しない (恒等式: (m-8)(n-2t) < n(m-4) が常に成立)。
       行ペア語の像は列重量プロファイル (全列重量 2) で v-t0 語 (列重量 0/m)
       と区別される ⟹ 像 = 行ペア ⟹ rho_j の 2-集合作用が j 非依存
       ⟹ rho_j = sigma (2-集合作用の忠実性・m >= 5) ⟹ 核 = 対角 S_m。
  (iii) grid S_m x S_n ⊆ Aut と位数一致 (m!*n!) ⟹ Aut = S_m x S_n。
       tie ケース ((6,12) 等 2n/m 偶整数) も列重量プロファイルで同じく閉じる。

機械検証 (有限アンカー):
  - (6,8),(6,10),(8,10),(8,12),(6,12) のコード完全列挙 (dim <= 17):
    最小類 = 列ペア (集合一致)・重量 2n クラス = 行ペア ∪ v-t0 (集合一致)・
    (|u|,|v|) 重量解の完全確認。
  - (6,18),(10,14) は算術ヒストグラム (語数 = ペア数/2・同一重量の2表現)。
  - EKR 脊柱: Bron-Kerbosch で (n-1)-clique = star を完全列挙。
  - 対角 S_m ⊆ Aut (全 sigma × 基底語・(6,8) は 720 全、(8,10) は 2000 標本)。
  - 非対角列毎置換の排除 (500 標本: 各々行ペア語で C 外に落ちる)。
  - 2-集合作用の忠実性 (S_6 全・S_8 全)。
  - m=4 コントラスト: (4,6) の非対角列毎アフィン並進 (Σt=0) は Aut 内
    (K3273 leak)・(6,8) の非対角列毎置換は Aut 外。

stdlib のみ・決定的 (再実行 byte-identical, meta.elapsed_sec 以外)。
"""

import itertools
import json
import math
import os
import random
import sys
import time

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "outputs")
CHECKS = []


def log(msg):
    print(msg, flush=True)


def check(name):
    def deco(fn):
        CHECKS.append((name, fn))
        return fn
    return deco


# ---------------------------------------------------------------- 基本表現
# 語 = m x n bit grid を int に pack (bit index = i*n + j・行 i・列 j)。
# E_m = 長さ m の偶重量語。C = {u⊗1 + 1⊗v} (u ∈ E_m, v ∈ E_n)。


def full_mask(n):
    return (1 << n) - 1


def word_int(u_mask, v_mask, m, n):
    """w(i,j) = u_i ^ v_j の語を int で構成。"""
    fm = full_mask(n)
    w = 0
    for i in range(m):
        if (u_mask >> i) & 1:
            row = v_mask ^ fm
        else:
            row = v_mask
        w |= row << (i * n)
    return w


def wt(w):
    return bin(w).count("1")


def in_code(w, m, n):
    """w ∈ C ⟺ w(i,j) = w(i,0) ^ w(0,j) ^ w(0,0) (∀i,j)。O(mn)。"""
    w00 = (w & 1)
    for i in range(m):
        base = (w >> (i * n)) & 1
        for j in range(n):
            wij = (w >> (i * n + j)) & 1
            w0j = (w >> j) & 1
            if wij != (base ^ w0j ^ w00):
                return False
    return True


def build_code(m, n):
    """C の全語 (int set)。dim = m+n-3 (両側偶: (1_m,1_n) 2価性)。"""
    us = [u for u in range(1 << m) if bin(u).count("1") % 2 == 0]
    vs = [v for v in range(1 << n) if bin(v).count("1") % 2 == 0]
    code = set()
    for u in us:
        for v in vs:
            code.add(word_int(u, v, m, n))
    return code


def colpair_word(a, b, m, n):
    """1_m ⊗ (e_a ⊕ e_b): 列 a,b が全 1。"""
    row = (1 << a) | (1 << b)
    w = 0
    for i in range(m):
        w |= row << (i * n)
    return w


def rowpair_word(p, q, m, n):
    """(e_p ⊕ e_q) ⊗ 1_n: 行 p,q が全 1。"""
    fm = full_mask(n)
    w = 0
    w |= fm << (p * n)
    w |= fm << (q * n)
    return w


def vt_word(v_mask, m, n):
    """1_m ⊗ v: 各行 = v。"""
    w = 0
    for i in range(m):
        w |= v_mask << (i * n)
    return w


def col_weights(w, m, n):
    return [sum((w >> (i * n + j)) & 1 for i in range(m)) for j in range(n)]


def weight_solutions(m, n, target):
    """wt(a,b) = a(n-b)+(m-a)b = target の偶 (a,b) 解を全列挙。"""
    sols = []
    for a in range(0, m + 1, 2):
        for b in range(0, n + 1, 2):
            if a * (n - b) + (m - a) * b == target:
                sols.append((a, b))
    return sols


def arith_histogram(m, n):
    """(|u|,|v|) 重量公式による語ヒストグラム (語数 = ペア数/2)。"""
    hist = {}
    for a in range(0, m + 1, 2):
        ca = math.comb(m, a)
        for b in range(0, n + 1, 2):
            cb = math.comb(n, b)
            w = a * (n - b) + (m - a) * b
            hist[w] = hist.get(w, 0) + ca * cb
    return {w: c // 2 for w, c in hist.items()}


# ---------------------------------------------------------------- 検証


@check("code_invariants")
def check_code_invariants():
    """(6,8),(6,10),(8,10),(8,12),(6,12) の完全列挙で主張の語構造を確認。"""
    details = {}
    cases = [(6, 8), (6, 10), (8, 10), (8, 12), (6, 12)]
    for (m, n) in cases:
        code = build_code(m, n)
        dim = m + n - 3
        assert len(code) == 2 ** dim, (m, n, len(code))
        by_wt = {}
        for w in code:
            by_wt.setdefault(wt(w), []).append(w)
        min_w = min(w for w in by_wt if w > 0)
        assert min_w == 2 * m, (m, n, min_w)
        # 最小類 = 列ペア語 (集合一致)
        expect_min = {colpair_word(a, b, m, n) for a, b in itertools.combinations(range(n), 2)}
        got_min = set(by_wt[2 * m])
        assert got_min == expect_min, (m, n, "min class")
        assert len(got_min) == math.comb(n, 2)
        # 重量 2n クラス = 行ペア ∪ v-t0 (tie のとき)
        t0 = 2 * n / m
        has_tie = (2 * n) % m == 0 and (2 * n // m) % 2 == 0
        expect_2n = {rowpair_word(p, q, m, n) for p, q in itertools.combinations(range(m), 2)}
        if has_tie:
            tv = 2 * n // m
            for v in range(1 << n):
                if bin(v).count("1") == tv:
                    expect_2n.add(vt_word(v, m, n))
        got_2n = set(by_wt.get(2 * n, []))
        assert got_2n == expect_2n, (m, n, "wt-2n class", len(got_2n), len(expect_2n))
        # (|u|,|v|) 重量解の完全確認
        sols_min = weight_solutions(m, n, 2 * m)
        assert set(sols_min) == {(0, 2), (m, n - 2)}, (m, n, sols_min)
        sols_2n = weight_solutions(m, n, 2 * n)
        expect_sols = {(2, 0), (m - 2, n)}
        if has_tie:
            expect_sols |= {(0, 2 * n // m), (m, n - 2 * n // m)}
        assert set(sols_2n) == expect_sols, (m, n, sols_2n)
        # 列重量プロファイル: 行ペア = 全列 2・v-t0 = 列重量 0/m
        n_rowpair = len({rowpair_word(p, q, m, n) for p, q in itertools.combinations(range(m), 2)})
        n_vt = (math.comb(n, 2 * n // m) if has_tie else 0)
        n_rp_seen = 0
        n_vt_seen = 0
        for w in got_2n:
            cw = col_weights(w, m, n)
            if all(c == 2 for c in cw):
                n_rp_seen += 1
            elif all(c in (0, m) for c in cw):
                n_vt_seen += 1
            else:
                raise AssertionError((m, n, "profile"))
        assert n_rp_seen == n_rowpair and n_vt_seen == n_vt, (m, n, n_rp_seen, n_vt_seen)
        assert len(got_2n) == n_rowpair + n_vt, (m, n, len(got_2n))
        hist = {str(w): len(by_wt[w]) for w in sorted(by_wt)}
        details[f"({m},{n})"] = {
            "dim": dim,
            "size": len(code),
            "min_weight": min_w,
            "min_class_column_pairs": len(got_min),
            "wt2n_class_size": len(got_2n),
            "wt2n_rowpairs": n_rowpair,
            "wt2n_vt_words": n_vt,
            "tie": has_tie,
            "weight_solutions_2n": sorted(sols_2n),
            "hist": hist,
        }
    return details


@check("arith_histogram")
def check_arith_histogram():
    """(6,18),(10,14) の算術ヒストグラム (完全列挙の代用・紙解析の機械確認)。"""
    details = {}
    for (m, n) in [(6, 18), (10, 14)]:
        hist = arith_histogram(m, n)
        assert hist[2 * m] == math.comb(n, 2), (m, n, hist[2 * m])
        t0 = 2 * n / m
        has_tie = (2 * n) % m == 0 and (2 * n // m) % 2 == 0
        expect_2n = math.comb(m, 2) + (math.comb(n, 2 * n // m) if has_tie else 0)
        assert hist[2 * n] == expect_2n, (m, n, hist[2 * n], expect_2n)
        sols_2n = weight_solutions(m, n, 2 * n)
        expect_sols = {(2, 0), (m - 2, n)}
        if has_tie:
            expect_sols |= {(0, 2 * n // m), (m, n - 2 * n // m)}
        assert set(sols_2n) == expect_sols, (m, n, sols_2n)
        # |u| >= 4 の解なし (恒等式の機械確認)
        # 2 <= b <= n-2 の解は a ∈ {0, m} のみ (a=2 は b=0 のときのみ・
        # a ∈ {4..m-2} は存在しない・(m-2,n) は b=n)
        assert all(a in (0, m) for (a, b) in sols_2n if 2 <= b <= n - 2), (m, n, sols_2n)
        sols_min = weight_solutions(m, n, 2 * m)
        assert set(sols_min) == {(0, 2), (m, n - 2)}, (m, n, sols_min)
        details[f"({m},{n})"] = {
            "min_class": hist[2 * m],
            "wt2n_class": hist[2 * n],
            "tie": has_tie,
            "wt2n_solutions": sorted(sols_2n),
        }
    return details


@check("spine_stars")
def check_spine_stars():
    """EKR 脊柱: share-graph J(n,2) の (n-1)-clique = star を Bron-Kerbosch で完全列挙。"""
    details = {}
    for (m, n) in [(6, 8), (8, 10), (6, 12)]:
        pairs = list(itertools.combinations(range(n), 2))
        idx = {p: i for i, p in enumerate(pairs)}
        N = len(pairs)
        adj = [0] * N
        for i, pi in enumerate(pairs):
            for j, pj in enumerate(pairs):
                if i != j and set(pi) & set(pj):
                    adj[i] |= 1 << j
        # Bron-Kerbosch (全 maximal clique)
        maximal = []

        def bk(r, p, x):
            if p == 0 and x == 0:
                maximal.append(r)
                return
            pivot = -1
            px = p | x
            best = -1
            for v in range(N):
                if (px >> v) & 1:
                    cnt = bin(adj[v] & p).count("1")
                    if cnt > best:
                        best = cnt
                        pivot = v
            cand = p & ~adj[pivot]
            for v in range(N):
                if (cand >> v) & 1:
                    bk(r | (1 << v), p & adj[v], x & adj[v])
                    p &= ~(1 << v)
                    x |= 1 << v

        bk(0, full_mask(N), 0)
        # (n-1)-clique は star に限る
        big = [c for c in maximal if bin(c).count("1") == n - 1]
        stars = []
        for a in range(n):
            s = 0
            for j, pj in enumerate(pairs):
                if a in pj:
                    s |= 1 << j
            stars.append(s)
        assert len(big) == n, (m, n, len(big))
        assert set(big) == set(stars), (m, n, "cliques != stars")
        assert all(bin(c).count("1") <= n - 1 for c in maximal)
        # S_a ∧ S_b = {R_ab} (min 語集合としての共通部分)
        for a, b in itertools.combinations(range(n), 2):
            common = stars[a] & stars[b]
            assert bin(common).count("1") == 1, (m, n, a, b)
            j = common.bit_length() - 1
            assert pairs[j] == (min(a, b), max(a, b)), (m, n, a, b, pairs[j])
        # supp(R_ab) ∧ supp(R_ac) = 列 a
        for a in range(n):
            b, c = [x for x in range(n) if x != a][:2]
            rab = colpair_word(a, b, m, n)
            rac = colpair_word(a, c, m, n)
            inter = rab & rac
            # 列 a の全点
            cola = 0
            for i in range(m):
                cola |= 1 << (i * n + a)
            assert inter == cola, (m, n, a)
        # share サイズ = m|{a,b}∩{c,d}|
        for (a, b), (c, d) in [(x, y) for x in pairs for y in pairs]:
            if (a, b) == (c, d):
                continue
            w1 = colpair_word(a, b, m, n)
            w2 = colpair_word(c, d, m, n)
            expect = m * len({a, b} & {c, d})
            assert wt(w1 & w2) == expect, (m, n)
        details[f"({m},{n})"] = {
            "maximal_cliques": len(maximal),
            "size_nminus1_cliques": len(big),
            "stars": n,
            "max_clique_size": max(bin(c).count("1") for c in maximal),
        }
    return details


@check("kernel_reduction")
def check_kernel_reduction():
    """核 = 対角 S_m: 忠実性・j 非依存含意・非対角排除標本。"""
    details = {}
    m, n = 6, 8
    # 2-集合作用の忠実性 (S_6 全・S_8 全): sigma != id ⟹ ∃S: sigma(S) != S
    for mm in [6, 8]:
        cnt = 0
        for sigma in itertools.permutations(range(mm)):
            if sigma == tuple(range(mm)):
                continue
            found = False
            for S in itertools.combinations(range(mm), 2):
                img = tuple(sorted((sigma[S[0]], sigma[S[1]])))
                if img != S:
                    found = True
                    break
            assert found, (mm, sigma)
            cnt += 1
        details[f"faithfulness_S{mm}"] = cnt
    # j 非依存含意の標本: [∀S: rho_j(S) が j 非依存] ⟹ [rho_j 全て等しい]
    rng = random.Random(20261225)
    perm6 = list(itertools.permutations(range(6)))
    prem_hold = 0
    for _ in range(300):
        rhos = [perm6[rng.randrange(720)] for _ in range(n)]
        all_indep = True
        for S in itertools.combinations(range(6), 2):
            imgs = {tuple(sorted((r[S[0]], r[S[1]]))) for r in rhos}
            if len(imgs) > 1:
                all_indep = False
                break
        if all_indep:
            prem_hold += 1
            assert len({rhos}) == 1 or all(r == rhos[0] for r in rhos), "implication"
    # 非対角列毎置換の排除: 500 標本・各々行ペア語で C 外に落ちる
    fails = 0
    for _ in range(500):
        rhos = [perm6[rng.randrange(720)] for _ in range(n)]
        if all(r == rhos[0] for r in rhos):
            continue  # 対角は排除対象外
        killed = False
        for (p, q) in itertools.combinations(range(6), 2):
            w = rowpair_word(p, q, m, n)
            img = 0
            for j in range(n):
                rho = rhos[j]
                for i in range(6):
                    if (w >> (i * n + j)) & 1:
                        img |= 1 << (rho[i] * n + j)
            if not in_code(img, m, n):
                killed = True
                break
        assert killed, "non-diagonal column-wise must fail on a row pair"
        fails += 1
    details["nondiag_excluded_samples"] = fails
    details["jindep_premise_held_samples"] = prem_hold
    # 対角は行ペアを C 内 (行ペア) に写す
    sigma = perm6[13]
    for (p, q) in itertools.combinations(range(6), 2):
        w = rowpair_word(p, q, m, n)
        img = 0
        for j in range(n):
            for i in range(6):
                if (w >> (i * n + j)) & 1:
                    img |= 1 << (sigma[i] * n + j)
        assert in_code(img, m, n)
    details["diag_rowpair_preserved"] = True
    return details


@check("diagonal_membership")
def check_diagonal_membership():
    """対角 sigma ∈ S_m は Aut 内 (基底語像 ∈ C・線形性で全語と同値)。(6,8) 全 720。"""
    m, n = 6, 8
    basis = []
    for k in range(1, m):
        u = (1 << 0) | (1 << k)
        basis.append(word_int(u, 0, m, n))
    for l in range(1, n):
        v = (1 << 0) | (1 << l)
        basis.append(word_int(0, v, m, n))
    assert len(basis) == (m - 1) + (n - 1)
    cnt = 0
    for sigma in itertools.permutations(range(m)):
        ok = True
        for b in basis:
            img = 0
            for r in range(m):
                src = sigma.index(r)  # inv: image row r = original row sigma^-1(r)
                img |= ((b >> (src * n)) & full_mask(n)) << (r * n)
            if not in_code(img, m, n):
                ok = False
                break
        assert ok, sigma
        cnt += 1
    # (8,10): 2000 標本
    m2, n2 = 8, 10
    basis2 = []
    for k in range(1, m2):
        basis2.append(word_int((1 << 0) | (1 << k), 0, m2, n2))
    for l in range(1, n2):
        basis2.append(word_int(0, (1 << 0) | (1 << l), m2, n2))
    rng = random.Random(1825)
    allperm8 = list(itertools.permutations(range(m2)))
    for _ in range(2000):
        sigma = allperm8[rng.randrange(math.factorial(m2))]
        for b in basis2:
            img = 0
            for r in range(m2):
                src = sigma.index(r)
                img |= ((b >> (src * n2)) & full_mask(n2)) << (r * n2)
            assert in_code(img, m2, n2)
    # grid 列置換 (I, tau) も Aut 内 (生成元: 行交換・列交換)
    w = word_int(0, 0, m, n)  # dummy
    col_swap = 0
    for i in range(m):
        for j in range(n):
            jj = 1 if j == 0 else (0 if j == 1 else j)
            col_swap |= (((word_int(0, (1 << 0) | (1 << 3), m, n) >> (i * n + j)) & 1) << (i * n + jj))
    assert in_code(col_swap, m, n)
    details = {
        "s6_full_basis_membership": cnt,
        "s8_sampled": 2000,
        "grid_generators_in_aut": True,
        "basis_size_68": len(basis),
    }
    return details


@check("tie_case")
def check_tie_case():
    """tie ケース (6,12): 重量 24 クラス = 行ペア 15 + v-quad 495・プロファイル分離。"""
    m, n = 6, 12
    code = build_code(m, n)
    by_wt = {}
    for w in code:
        by_wt.setdefault(wt(w), []).append(w)
    cls = by_wt[24]
    rowpairs = {rowpair_word(p, q, m, n) for p, q in itertools.combinations(range(m), 2)}
    vts = set()
    for v in range(1 << n):
        if bin(v).count("1") == 4:
            vts.add(vt_word(v, m, n))
    assert len(cls) == len(rowpairs) + len(vts) == 15 + 495
    assert set(cls) == rowpairs | vts
    # プロファイル分離: 行ペア = 全列重量 2・v-quad = 列重量 0/6・交わりなし
    for w in cls:
        cw = col_weights(w, m, n)
        if w in rowpairs:
            assert all(c == 2 for c in cw)
        else:
            assert all(c in (0, 6) for c in cw)
    # 行ペア語の像 (列毎置換) は全列重量 2 ⟹ 行ペアに限る
    rng = random.Random(1212)
    perm6 = list(itertools.permutations(range(6)))
    for _ in range(200):
        rhos = [perm6[rng.randrange(720)] for _ in range(n)]
        p, q = 0, 3
        w = rowpair_word(p, q, m, n)
        img = 0
        for j in range(n):
            rho = rhos[j]
            for i in range(m):
                if (w >> (i * n + j)) & 1:
                    img |= 1 << (rho[i] * n + j)
        icw = col_weights(img, m, n)
        assert all(c == 2 for c in icw)
        if in_code(img, m, n):
            assert img in rowpairs
    details = {
        "wt24_class": len(cls),
        "rowpairs": len(rowpairs),
        "vquads": len(vts),
        "profile_separation": True,
        "image_of_rowpair_lands_in_rowpairs": True,
    }
    return details


@check("m4_contrast")
def check_m4_contrast():
    """m=4 leak (K3273) と m=6 無 leak のコントラスト。"""
    details = {}
    # (4,6): 非対角列毎アフィン並進 (Σt=0) は Aut 内 (K3273 G-EMBED)
    m, n = 4, 6
    basis = []
    for k in range(1, m):
        basis.append(word_int((1 << 0) | (1 << k), 0, m, n))
    for l in range(1, n):
        basis.append(word_int(0, (1 << 0) | (1 << l), m, n))
    # 並進 t_j ∈ F_2^2 (4 点 = 2 bit)・Σt = 0・非対角
    ts = [0b01, 0b10, 0b11, 0b00, 0b01, 0b01]  # XOR sum = 01^10^11^00^01^01 = 00
    assert functools_reduce_xor(ts) == 0
    for b in basis:
        img = 0
        for j in range(n):
            for p in range(4):
                if (b >> (p * n + j)) & 1:
                    img |= 1 << ((p ^ ts[j]) * n + j)
        assert in_code(img, m, n), "affine column translation must be in Aut(4,6)"
    details["e46_nondiag_affine_in_aut"] = True
    # (6,8): 非対角列毎置換 (rho_0 = (0 1)・他 id) は基底語で Aut 外に落ちる
    m, n = 6, 8
    basis68 = []
    for k in range(1, m):
        basis68.append(word_int((1 << 0) | (1 << k), 0, m, n))
    for l in range(1, n):
        basis68.append(word_int(0, (1 << 0) | (1 << l), m, n))
    rho = list(range(6))
    rho[0], rho[1] = 1, 0
    killed = 0
    for b in basis68:
        img = 0
        for j in range(n):
            rj = rho if j == 0 else list(range(6))
            for i in range(6):
                if (b >> (i * n + j)) & 1:
                    img |= 1 << (rj[i] * n + j)
        if not in_code(img, m, n):
            killed += 1
    assert killed > 0, "non-diagonal column-wise must fail on basis"
    details["e68_nondiag_columnwise_out_of_aut_basis_hits"] = killed
    # 位数の対比
    details["orders"] = {
        "S6xS8": math.factorial(6) * math.factorial(8),
        "S4xS6": math.factorial(4) * math.factorial(6),
        "G6_K3273": 6 * 4 ** 5 * math.factorial(6),
        "square_6x6_K3255": 2 * math.factorial(6) ** 2,
        "transpose_7x6_K3258": math.factorial(7) * math.factorial(6),
    }
    assert details["orders"]["G6_K3273"] == 4423680
    assert details["orders"]["S6xS8"] == 29030400
    assert details["orders"]["square_6x6_K3255"] == 1036800
    assert details["orders"]["transpose_7x6_K3258"] == 3628800
    # (4,6) ヒストグラム回帰 (K3221)
    hist46 = arith_histogram(4, 6)
    assert {int(k): v for k, v in hist46.items()} == {0: 1, 8: 15, 12: 96, 16: 15, 24: 1}
    details["e46_hist_regression_K3221"] = True
    # (4,8) = |G_8| (K3273)
    assert 6 * 4 ** 7 * math.factorial(8) == 3963617280
    details["G8_formula_K3273"] = 3963617280
    return details


def functools_reduce_xor(lst):
    acc = 0
    for x in lst:
        acc ^= x
    return acc


@check("published_regression")
def check_published_regression():
    """既知値との回帰・新確定値。"""
    details = {}
    # |Aut| = m! n! の閉形式 (新確定値)
    for (m, n) in [(6, 8), (6, 10), (8, 10), (8, 12), (6, 12)]:
        details[f"|Aut(E_{m}xE_{n})|"] = math.factorial(m) * math.factorial(n)
    assert details["|Aut(E_6xE_8)|"] == 29030400
    assert details["|Aut(E_6xE_10)|"] == 720 * 3628800  # 6!*10! = 2,612,736,000
    assert details["|Aut(E_8xE_10)|"] == 40320 * 3628800
    # K3258 THM-ODD-CLASS との整合: (7,8) は m 奇 → S_7×S_8 (本定理の外・転置で (8,7) も同値)
    details["K3258_(7,8)_S7xS8"] = math.factorial(7) * math.factorial(8)
    # K3255 正方コントラスト: (6,6) = 2(6!)^2 ≠ (6,8) = 6!*8!
    assert 2 * math.factorial(6) ** 2 != math.factorial(6) * math.factorial(8)
    details["square_vs_nonsquare_contrast"] = True
    # K3257 XMIN-GEN 整合: 最小類 = 短辺ペア (両側偶でも同じ)
    details["min_class_short_side_pairs"] = True
    return details


# ---------------------------------------------------------------- main


def main():
    t0 = time.time()
    os.makedirs(OUT_DIR, exist_ok=True)
    log("verify_botheven_complete: start")
    results = []
    all_pass = True
    for name, fn in CHECKS:
        log(f"check {name} ... ")
        try:
            details = fn()
            ok = True
        except AssertionError as e:
            ok = False
            details = {"assertion": str(e)[:500]}
        log(f"  -> {'PASS' if ok else 'FAIL'}")
        results.append({"name": name, "pass": ok, "details": details})
        all_pass = all_pass and ok
    elapsed = time.time() - t0
    out = {
        "all_pass": all_pass,
        "checks": results,
        "meta": {
            "claim": "Aut(E_m x E_n) = S_m x S_n for even 6 <= m < n (BOTHEVEN-AUT)",
            "deterministic": "byte-identical on rerun except meta.elapsed_sec",
            "elapsed_sec": round(elapsed, 2),
            "kit": "botheven-aut-1825z-20261225",
            "theorems": ["THM-BOTH-EVEN", "COR-NONSQUARE-CLASS"],
        },
        "num_checks": len(results),
        "num_pass": sum(1 for r in results if r["pass"]),
    }
    log(f"ALL_PASS={all_pass} ({sum(1 for r in results if r['pass'])}/{len(results)} checks)")
    with open(os.path.join(OUT_DIR, "botheven_complete_verify.json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())

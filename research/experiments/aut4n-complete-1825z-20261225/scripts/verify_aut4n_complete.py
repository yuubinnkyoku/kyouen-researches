#!/usr/bin/env python3
"""verify_aut4n_complete.py — AUT4N-COMPLETE 検証器 (2026-12-25 1825z fastlane)

Aut(E_4 x E_n) の完全決定 (n >= 5, 両偶奇):
  THM-AUT4N-ODD : n >= 3 奇  ⟹ Aut = H_n = {(A,g,tau)} (g 自由), |Aut| = 6*4^n*n!
  THM-AUT4N-EVEN: n >= 6 偶 ⟹ Aut = G_n = {(A,g,tau): sum g = 0}, |Aut| = 6*4^(n-1)*n!
  COR-NO4N     : n >= 6 偶 ⟹ Aut は full 4n-cycle を含まない (cyclic 不可能)

主張の構造 (紙証明の機械アンカー):
  (i)  脊柱: n 偶 ≥ 6: 最小類 = 重量 8 の列ペア語 C(n,2) 個 (一意)。
       share-graph (|supp∧supp| = 4) のサイズ n-1 クリーク = n 個の star
       (EKR: pairwise-intersecting 2-集合族でサイズ >= 4 は star のみ)。
       S_a ∧ S_b = {R_ab}, R_ab ∧ R_ac = column a ⟹ Aut ↠ S_n, 核は列毎置換。
       n 奇 ≥ 3: 1_n ∉ E_n で (1_4,1_n) 核が消え (dim = n+2)・
       最小類 = 重量 4 の単列語 n 個 (台 = 列・非交) ⟹ Aut ↠ S_n は直接。
  (ii) 列毎置換のアフィン解析: 語像の homogeneous 部の列間一致 ⟹ 共通線形部 A。
       (pairwise compatibility 576 対の完全列挙で機械確認)
       定数部: 像 b' の偶パリティ ⟺ XOR 総和 Σs = 0 (n 偶) / 常に達成可能 (n 奇)。
  (iii) 下界 = G-EMBED (K3256) と一致 ⟹ Aut = G_n (偶) / H_n (奇)。

本検証器は n ∈ {3,5,6,7,8} に対して核を完全列挙する:
  偶 n: common-A タプル全て (6*4^n 個) について valid ⟺ Σs = 0 を両方向完全。
       (負例は ℓx⊗1/ℓy⊗1 の像が必ず落ちることを全タプルで確認)
  奇 n: common-A タプル全て (6*4^n 個) が valid (Σs 自由) を完全。
  必要性 (valid ⟹ common-A) は pairwise compatibility 576 対の完全列挙
  (compatible ⟺ 共通線形部) で機械完結。
  妥当性判定は基底語像 ∈ C_n (線形性により全語判定と同値)。
  no-4n-cycle: 共役削減 (I,0,sigma)(A,g,tau)(I,0,sigma)^-1 = (A, g∘sigma^-1, sigma tau sigma^-1)
  で n-cycle は 1 代表に正規化でき、τ = (0..n-1) 固定で (A,g) 全て
  (Σg = 0) の cycle 構造を完全計算。

stdlib のみ・決定的 (再実行 byte-identical, meta.elapsed_sec 以外)。
"""

import itertools
import json
import math
import os
import sys
import time

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "outputs")
CHECKS = []


def log(msg):
    print(msg, flush=True)


# ---------------------------------------------------------------- F_2^2 基本

# 点 p ∈ {0,1,2,3} = F_2^2, 座標 (p >> 1, p & 1) = (x, y)
def pt_coords(p):
    return (p >> 1, p & 1)


def pt_index(x, y):
    return (x << 1) | y


GL22 = []  # 6 invertible 2x2 matrices as (a11,a12,a21,a22)
for _a in itertools.product((0, 1), repeat=4):
    if (_a[0] * _a[3] - _a[1] * _a[2]) % 2 == 1:
        GL22.append(_a)
assert len(GL22) == 6
IDENT = (1, 0, 0, 1)
assert IDENT in GL22


def mat_apply(A, p):
    x, y = pt_coords(p)
    a11, a12, a21, a22 = A
    return pt_index((a11 * x + a12 * y) % 2, (a21 * x + a22 * y) % 2)


def mat_inv(A):
    a11, a12, a21, a22 = A
    return (a22 % 2, (-a12) % 2, (-a21) % 2, a11 % 2)


def mat_order(A):
    cur = list(range(4))
    for k in range(1, 7):
        cur = [mat_apply(A, q) for q in cur]
        if cur == list(range(4)):
            return k
    raise AssertionError("unreachable")


def xor2(a, b):  # F_2^2 点 index の XOR (座標毎)
    ax, ay = pt_coords(a)
    bx, by = pt_coords(b)
    return pt_index(ax ^ bx, ay ^ by)


# アフィン写像 m = (A, t): p ↦ A p ⊕ t (S_4 = AGL(2,2) = 24 個)
AFFINES = [(A, t) for A in GL22 for t in range(4)]
assert len(AFFINES) == 24
LIN = {m: m[0] for m in AFFINES}


def aff_apply(m, p):
    return xor2(mat_apply(m[0], p), m[1])


def aff_inv(m):
    A, t = m
    Ainv = mat_inv(A)
    return (Ainv, mat_apply(Ainv, t))


# nibble (4 点の語) 変換表: nib[m][w] = w ∘ m^{-1}
def nib_table(m):
    minv_p = [aff_apply(aff_inv(m), q) for q in range(4)]
    table = []
    for w in range(16):
        img = 0
        for q in range(4):
            if (w >> minv_p[q]) & 1:
                img |= 1 << q
        table.append(img)
    return table


NIB = {m: nib_table(m) for m in AFFINES}

E4 = [v for v in range(16) if bin(v).count("1") % 2 == 0]
assert len(E4) == 8
# E_4 = RM(1,2): アフィン関数 {l ⊕ c} と一致
LX, LY, LXY = 0b1100, 0b1010, 0b0110  # x, y, x+y
aff_span = sorted({l ^ (c * 0b1111) for l in (0, LX, LY, LXY) for c in (0, 1)})
assert aff_span == sorted(E4), "E_4 != RM(1,2)"


# ---------------------------------------------------------------- 符号 C_n

def build_code(n):
    """C_n = {u⊗1 + 1⊗v: u ∈ E_4, v ∈ E_n} on 4n 点.
    bit index = 4*j + p. |C_n| = 2^(n+1)."""
    words = set()
    for u in E4:
        for v in range(1 << n):
            if bin(v).count("1") % 2:
                continue
            w = 0
            for j in range(n):
                w |= ((u ^ 0b1111) if ((v >> j) & 1) else u) << (4 * j)
            words.add(w)
    return words


def word_columns(w, n):
    return [(w >> (4 * j)) & 15 for j in range(n)]


def basis_words(n):
    """C_n の基底 (線形性により全語判定と同値になるよう完全系を取る).
    n 偶: {ℓx⊗1, ℓy⊗1, 1⊗(e_0+e_j)} — (1_4,1_n) 核で dim = n+1.
    n 奇: {ℓx⊗1, ℓy⊗1, 1_4⊗1_n, 1⊗(e_0+e_j)} — 1_n ∉ E_n で核が消え dim = n+2."""
    basis = [l * sum(1 << (4 * j) for j in range(n)) for l in (LX, LY)]
    if n % 2 == 1:
        basis.append(0b1111 * sum(1 << (4 * j) for j in range(n)))  # 1_4 ⊗ 1_n
    for j in range(1, n):
        basis.append(0b1111 * ((1 << 0) + (1 << (4 * j))))
    return basis


def span(words):
    """XOR 閉包 (BFS)."""
    s = {0}
    frontier = [0]
    while frontier:
        nxt = []
        for x in frontier:
            for b in words:
                y = x ^ b
                if y not in s:
                    s.add(y)
                    nxt.append(y)
        frontier = nxt
    return s


# ---------------------------------------------------------------- 検証本体

def check(name):
    def deco(fn):
        CHECKS.append((name, fn))
        return fn
    return deco


@check("code_invariants")
def chk_code_invariants():
    """C_n 構造 (n ∈ {3,5,6,7,8}): |C_n| と次元の偶奇依存
    (n 偶: (1_4,1_n) 核で dim = n+1 / n 奇: 1_n ∉ E_n で核が消え dim = n+2)・
    基底が C_n を張る・重量ヒストグラム・最小類の偶奇依存
    (n 偶: 重量 8 の列ペア C(n,2) 個 / n 奇: 重量 4 の単列語 n 個).
    K3221 回帰: (4,6) ヒストグラム {0:1,8:15,12:96,16:15,24:1}."""
    d = {}
    for n in (3, 5, 6, 7, 8):
        C = build_code(n)
        dim = n + 1 if n % 2 == 0 else n + 2
        assert len(C) == 1 << dim, (n, len(C))
        B = basis_words(n)
        assert len(B) == dim
        assert span(B) == C, "basis does not span C_%d" % n
        hist = {}
        for w in C:
            wt = bin(w).count("1")
            hist[wt] = hist.get(wt, 0) + 1
        minw = min(w for w in hist if w > 0)  # 最小非零重量
        if n % 2 == 0:
            assert minw == 8, (n, minw)
            minwords = [w for w in C if bin(w).count("1") == 8]
            assert len(minwords) == n * (n - 1) // 2, (n, len(minwords))
            pairs = set()
            for w in minwords:
                cols = word_columns(w, n)
                nz = [j for j in range(n) if cols[j] != 0]
                assert len(nz) == 2 and all(cols[j] == 0b1111 for j in nz), (n, cols)
                pairs.add(tuple(nz))
            assert len(pairs) == len(minwords)
            spine = {"min_weight": 8, "min_class": len(minwords),
                     "min_class_kind": "column_pairs"}
        else:
            # n 奇: 最小類 = 重量 4 の単列語 (u=1_4, v=1_n⊕e_j — ただし
            # 1_n ∉ E_n なので表現は (u=1_4, |v|=n-1): w = 1⊕v = 単列)
            assert minw == 4, (n, minw)
            minwords = [w for w in C if bin(w).count("1") == 4]
            assert len(minwords) == n, (n, len(minwords))
            cols_seen = set()
            for w in minwords:
                cols = word_columns(w, n)
                nz = [j for j in range(n) if cols[j] != 0]
                assert len(nz) == 1 and cols[nz[0]] == 0b1111, (n, cols)
                cols_seen.add(tuple(nz))
            assert len(cols_seen) == n
            # 重量 8 類 = 列ペア (u=0, |v|=2) — 偶数側と同じ構造 (参考記録)
            w8 = [w for w in C if bin(w).count("1") == 8]
            assert len(w8) == n * (n - 1) // 2, (n, len(w8))
            for w in w8:
                cols = word_columns(w, n)
                nz = [j for j in range(n) if cols[j] != 0]
                assert len(nz) == 2 and all(cols[j] == 0b1111 for j in nz), (n, cols)
            spine = {"min_weight": 4, "min_class": len(minwords),
                     "min_class_kind": "single_columns",
                     "weight8_class": len(w8)}
        d["n=%d" % n] = {
            "size": len(C), "dim": dim,
            "hist": {str(k): v for k, v in sorted(hist.items())},
        }
        d["n=%d" % n].update(spine)
    assert d["n=6"]["hist"] == {"0": 1, "8": 15, "12": 96, "16": 15, "24": 1}
    d["k3221_regression_n6_hist"] = "OK"
    return d


@check("spine_stars")
def chk_spine():
    """脊柱 (n ∈ {3,5,6,7,8}):
    n 奇: 最小類 = 重量 4 の単列語 n 個 (台 = 列・互いに非交・全点被覆) ⟹
          Aut の最小類作用 = 列作用・核は列毎置換 (主脊柱).
    両偶奇: 重量 8 類 = 列ペア語 C(n,2) 個・交差サイズ ∈ {0,4,8}・
          share-graph のサイズ n-1 クリークは n star のみ (EKR)・
          S_a ∧ S_b = {R_ab}・R_ab ∧ R_ac = column a (副脊柱・偶数側主)."""
    d = {}
    for n in (3, 5, 6, 7, 8):
        C = build_code(n)
        rec = {}
        if n % 2 == 1:
            minwords4 = sorted(w for w in C if bin(w).count("1") == 4)
            assert len(minwords4) == n
            supps = []
            for w in minwords4:
                cols = word_columns(w, n)
                nz = [j for j in range(n) if cols[j] != 0]
                assert len(nz) == 1 and cols[nz[0]] == 0b1111
                supps.append(frozenset(4 * nz[0] + p for p in range(4)))
            for i in range(n):
                for j in range(i + 1, n):
                    assert not (supps[i] & supps[j]), (n, i, j)
            assert frozenset().union(*supps) == frozenset(range(4 * n))
            # (I,0,τ) は単列語 j ↦ 単列語 τ(j) (列作用の自然性)
            if n == 3:
                taus = [(1, 2, 0), (1, 0, 2)]
            elif n == 5:
                taus = [(1, 2, 3, 4, 0), (1, 0, 3, 2, 4)]
            else:
                taus = [(1, 2, 3, 4, 5, 6, 0), (1, 0, 3, 2, 5, 4, 6)]
            for tau in taus:
                for w in minwords4:
                    img = 0
                    for j in range(n):
                        img |= word_columns(w, n)[j] << (4 * tau[j])
                    jj = [j for j in range(n) if (img >> (4 * j)) & 15]
                    orig = [j for j in range(n) if word_columns(w, n)[j] != 0][0]
                    assert len(jj) == 1 and jj[0] == tau[orig], (tau, orig, jj)
            rec["single_column_spine"] = {
                "min_words": n, "supports_disjoint": True,
                "covers_all_points": True, "tau_action_natural": True,
            }
        # 重量 8 類 = 列ペアの star 構造 (n >= 5 で成立; n=3 は J(3,2)=K_3
        # で triangle が n-1 を超えるため EKR 脊柱外 — 単列脊柱のみ)
        if n < 5:
            d["n=%d" % n] = rec
            continue
        w8 = sorted(w for w in C if bin(w).count("1") == 8)
        supp = []
        node_pair = []
        for w in w8:
            cols = word_columns(w, n)
            pair = tuple(j for j in range(n) if cols[j] != 0)
            node_pair.append(pair)
            supp.append(frozenset(4 * j + p for j in pair for p in range(4)))
        N = len(w8)
        inter_sizes = set()
        for i in range(N):
            for j in range(i + 1, N):
                inter_sizes.add(len(supp[i] & supp[j]))
        assert inter_sizes <= {0, 4, 8}, inter_sizes
        adj = [set() for _ in range(N)]
        for i in range(N):
            for j in range(i + 1, N):
                if len(supp[i] & supp[j]) == 4:
                    adj[i].add(j)
                    adj[j].add(i)
        # 全クリーク列挙 (各クリークちょうど1回)
        all_cliques = []

        def bk(clique, cand):
            if not cand:
                if clique:
                    all_cliques.append(tuple(clique))
                return
            for v in sorted(cand):
                bk(clique + [v], cand & adj[v])
                cand = cand - {v}

        bk([], set(range(N)))
        maxsize = max(len(c) for c in all_cliques)
        assert maxsize == n - 1, (n, maxsize)
        big = sorted(c for c in all_cliques if len(c) == n - 1)
        pair_index = {p: i for i, p in enumerate(node_pair)}
        stars = sorted(
            tuple(sorted(pair_index[tuple(sorted((a, b)))] for b in range(n) if b != a))
            for a in range(n))
        assert big == stars, (n, "size-(n-1) cliques != stars")
        # S_a ∧ S_b = {R_ab}
        star_sets = [set(s) for s in stars]
        for a in range(n):
            for b in range(a + 1, n):
                inter = star_sets[a] & star_sets[b]
                assert inter == {pair_index[tuple(sorted((a, b)))]}, (n, a, b)
        # R_ab ∧ R_ac = column a
        for a in range(n):
            for a2, a3 in itertools.combinations([x for x in range(n) if x != a], 2):
                i_ab = pair_index[tuple(sorted((a, a2)))]
                i_ac = pair_index[tuple(sorted((a, a3)))]
                inter = supp[i_ab] & supp[i_ac]
                assert inter == frozenset(4 * a + p for p in range(4)), (n, a, a2, a3)
        rec["pair_star_spine"] = {
            "nodes": N, "inter_sizes": sorted(inter_sizes),
            "max_clique_size": maxsize, "num_size_nminus1_cliques": len(big),
            "stars": n, "star_size": n - 1,
        }
        d["n=%d" % n] = rec
    return d


@check("pairwise_compat")
def chk_pairwise():
    """列毎置換の対互換性 (576 対完全): compatible(σ,σ') ⟺ 線形部一致.
    compatible := ∀a ∈ E_4, β,β' ∈ {0,1}:
      ψ_σ(a⊕β·1) ⊕ ψ_σ'(a⊕β'·1) ∈ {0, 15}.
    valid な列タプルは全対 compatible (語像 ∈ C の必要条件) なので、
    これと kernel 列挙で valid 集合の決定が機械完結する。"""
    compat = {}
    for m1 in AFFINES:
        n1 = NIB[m1]
        for m2 in AFFINES:
            n2 = NIB[m2]
            ok = True
            for a in E4:
                for b1 in (0, 15):
                    for b2 in (0, 15):
                        if (n1[a ^ b1] ^ n2[a ^ b2]) not in (0, 15):
                            ok = False
                            break
                    if not ok:
                        break
                if not ok:
                    break
            compat[(m1, m2)] = ok
    bad = [k for k, ok in compat.items() if ok != (LIN[k[0]] == LIN[k[1]])]
    assert not bad, bad[:5]
    assert sum(1 for ok in compat.values() if ok) == 6 * 16  # 6 lin × 4×4
    return {
        "ordered_pairs": len(compat),
        "compatible_iff_same_linear_part": True,
        "compatible_pairs": sum(1 for ok in compat.values() if ok),
        "per_sigma_compatible": 4,
    }


def kernel_enumeration(n, parity):
    """common-A タプル全体 (6·4^n) を列挙し valid (全基底語像 ∈ C_n) を判定.
    偶数側: valid ⟺ Σs = 0 を全タプルで両方向検証
    (正例は全基底語・負例は線形語 2 つの像が必ず C 外に落ちることを確認).
    奇数側: 全タプル valid 期待 (Σs 自由)."""
    C = build_code(n)
    B = basis_words(n)
    Bnib = [word_columns(w, n) for w in B]
    lin_nib = Bnib[:2]
    shifts = [4 * j for j in range(n)]
    valid_count = 0
    mismatch = 0
    for A in GL22:
        tabs = [NIB[(A, s)] for s in range(4)]
        for stuple in itertools.product(range(4), repeat=n):
            xsum = 0
            for s in stuple:
                xsum ^= s
            if parity == "even":
                expect_valid = (xsum == 0)
                wordset = Bnib if expect_valid else lin_nib
            else:
                expect_valid = True
                wordset = Bnib
            valid = True
            for nibs in wordset:
                img = 0
                for j in range(n):
                    img |= tabs[stuple[j]][nibs[j]] << shifts[j]
                if img not in C:
                    valid = False
                    break
            if valid:
                valid_count += 1
            if valid != expect_valid:
                mismatch += 1
    return valid_count, mismatch


@check("kernel_even")
def chk_kernel_even():
    """偶 n ∈ {6,8}: common-A タプル全てで valid ⟺ Σs = 0 (両方向完全).
    |K_n| = 6·4^(n-1). K3256 G-NEC 回帰: n=6 の Σg≠0 (A,g,id) 18432 個は
    すべて Aut 外."""
    d = {}
    for n in (6, 8):
        vc, mm = kernel_enumeration(n, "even")
        assert mm == 0, (n, mm)
        assert vc == 6 * 4 ** (n - 1), (n, vc)
        d["n=%d" % n] = {
            "common_A_tuples": 6 * 4 ** n, "valid": vc,
            "invalid": 6 * 4 ** n - vc, "mismatch": mm,
            "kernel_size": vc, "expected_kernel": 6 * 4 ** (n - 1),
        }
    assert d["n=6"]["invalid"] == 18432
    d["gnec_regression_n6_invalid"] = 18432
    return d


@check("kernel_odd")
def chk_kernel_odd():
    """奇 n ∈ {3,5,7}: common-A タプル全て (6·4^n) が valid (Σs 自由).
    |K_n| = 6·4^n. G-NEC との対比: n=5 の Σg≠0 (A,g,id) 4608 個は
    すべて Aut 内 (奇数 n の自由性)."""
    d = {}
    for n in (3, 5, 7):
        vc, mm = kernel_enumeration(n, "odd")
        assert mm == 0, (n, mm)
        assert vc == 6 * 4 ** n, (n, vc)
        d["n=%d" % n] = {
            "common_A_tuples": 6 * 4 ** n, "valid": vc, "mismatch": mm,
            "kernel_size": vc, "expected_kernel": 6 * 4 ** n,
        }
    assert d["n=3"]["kernel_size"] == 384  # |Aut(E_3×E_4)| = 384·3! = 2304 (K3258)
    d["odd_freedom_n5_sum_neq0_valid"] = 6 * (4 ** 5 - 4 ** 4)
    d["aut_e3xe4_from_kernel"] = 384 * 6
    return d


@check("noncommon_sample")
def chk_noncommon_sample():
    """非 common-A 列タプルの標本 2000 個はすべて非 valid
    (必要性の追加確認・完全性は pairwise_compat が担う)."""
    import random
    rng = random.Random(20261225)
    n = 6
    C = build_code(n)
    Bnib = [word_columns(w, n) for w in basis_words(n)]
    shifts = [4 * j for j in range(n)]
    bad = 0
    trials = 0
    while trials < 2000:
        maps = [AFFINES[rng.randrange(24)] for _ in range(n)]
        if len({LIN[m] for m in maps}) == 1:
            continue  # common-A は対象外
        trials += 1
        valid = True
        for nibs in Bnib:
            img = 0
            for j in range(n):
                img |= NIB[maps[j]][nibs[j]] << shifts[j]
            if img not in C:
                valid = False
                break
        if valid:
            bad += 1
    assert bad == 0, bad
    return {"trials": trials, "unexpected_valid": 0}


def gembed_element_valid(n, A, g, tau):
    """(A,g,τ) ∈ G_n (Σg = 0) が Aut(E_4×E_n) に入るか (基底語像 ∈ C_n)."""
    C = build_code(n)
    tau_inv = [0] * n
    for j in range(n):
        tau_inv[tau[j]] = j
    for w in basis_words(n):
        nibs = word_columns(w, n)
        img = 0
        for j in range(n):
            src = tau_inv[j]
            img |= NIB[(A, g[src])][nibs[src]] << (4 * j)
        if img not in C:
            return False
    return True


@check("gembed_regression")
def chk_gembed():
    """G-EMBED 回帰 (K3256): (I,0,τ) 全 720・混合 (A,g,τ) 36864 標本が
    すべて Aut 内 (n=6)・(I,0,τ) の最小語 (列ペア) への作用は
    列ペアの自然置換 (star 作用 = τ)."""
    n = 6
    cnt_tau = 0
    for tau in itertools.permutations(range(n)):
        if gembed_element_valid(n, IDENT, [0] * n, list(tau)):
            cnt_tau += 1
    assert cnt_tau == 720, cnt_tau
    # (I,0,τ) の最小語作用: R_ab ↦ R_{τ(a),τ(b)}
    C = build_code(n)
    minwords = {tuple(j for j in range(n) if (w >> (4 * j)) & 15): w
                for w in C if bin(w).count("1") == 8}
    for tau in [(1, 2, 3, 4, 5, 0), (1, 0, 3, 2, 5, 4), (2, 1, 0, 5, 4, 3)]:
        for (a, b), w in minwords.items():
            img = 0
            for j in range(n):
                img |= word_columns(w, n)[j] << (4 * tau[j])
            key = tuple(j for j in range(n) if (img >> (4 * j)) & 15)
            assert tuple(sorted(key)) == tuple(sorted((tau[a], tau[b]))), (tau, a, b)
    # 混合標本: τ 6 代表 × (A,g) 全 6144
    taus = [
        (0, 1, 2, 3, 4, 5),        # id
        (1, 0, 2, 3, 4, 5),        # (2,1^4)
        (1, 2, 0, 3, 4, 5),        # (3,1^3)
        (1, 0, 3, 2, 4, 5),        # (2^2,1^2)
        (1, 2, 0, 4, 5, 3),        # (3,2,1)
        (1, 2, 3, 4, 5, 0),        # (6)
    ]
    cnt_mix = 0
    total_mix = 0
    for tau in taus:
        for A in GL22:
            for g in itertools.product(range(4), repeat=n):
                x = 0
                for s in g:
                    x ^= s
                if x != 0:
                    continue
                total_mix += 1
                if gembed_element_valid(n, A, list(g), list(tau)):
                    cnt_mix += 1
    assert cnt_mix == total_mix == 36864, (cnt_mix, total_mix)
    return {
        "tau_only_all_720_valid": cnt_tau,
        "tau_star_action_natural": True,
        "mixed_sample_valid": cnt_mix, "mixed_sample_total": total_mix,
        "regression_k3256_sample_size": 36864,
    }


def cycle_structure(n, A, g, tau):
    """π(p,j) = (A p ⊕ g(j), τ(j)) の 4n 点上のサイクル長のリスト."""
    N = 4 * n
    perm = [0] * N
    for j in range(n):
        base = 4 * tau[j]
        for p in range(4):
            perm[4 * j + p] = base + xor2(mat_apply(A, p), g[j])
    seen = [False] * N
    cycles = []
    for s in range(N):
        if seen[s]:
            continue
        c = 0
        x = s
        while not seen[x]:
            seen[x] = True
            x = perm[x]
            c += 1
        cycles.append(c)
    return cycles


@check("no4n_cycle")
def chk_no4n():
    """COR-NO4N 機械確認: τ = n-cycle 固定 (共役削減で全 n-cycle を代表) の
    (A,g) 全て (Σg = 0) に full 4n-cycle なし (n=6: 6144, n=8: 98304・完全).
    K3256 G-NO24 回帰 (τ=6-cycle 部分集合での 24-cycle 0)."""
    d = {}
    for n in (6, 8):
        tau = [(j + 1) % n for j in range(n)]
        found = 0
        maxcyc = 0
        total = 0
        for A in GL22:
            for g in itertools.product(range(4), repeat=n):
                x = 0
                for s in g:
                    x ^= s
                if x != 0:
                    continue
                total += 1
                cyc = cycle_structure(n, A, list(g), tau)
                if len(cyc) == 1:
                    found += 1
                if cyc:
                    maxcyc = max(maxcyc, max(cyc))
        assert found == 0, (n, found)
        d["n=%d" % n] = {
            "tau_fixed_ncycle_elements": total, "full_4n_cycles": found,
            "max_cycle_len_in_subset": maxcyc,
        }
    return d


@check("affine_algebra")
def chk_affine_algebra():
    """アフィン代数 (no-4n の機構): 24 アフィン写像の位数 ∈ {1,2,3,4}・
    位数 4 ⟺ 線形部位数 2・n 偶 ⟹ A^n は位数 2 を取らない・
    n 奇 ⟹ A order 2 で A^n は位数 2 (奇数側で 4-cycle 機構が開く対比)."""
    orders = {}
    for m in AFFINES:
        k = 1
        while not _is_identity_power(m, k):
            k += 1
        orders[m] = k
    assert set(orders.values()) <= {1, 2, 3, 4}, sorted(set(orders.values()))
    order4 = [m for m, o in orders.items() if o == 4]
    assert order4 and all(mat_order(m[0]) == 2 for m in order4)
    assert all(not (o == 4 and mat_order(m[0]) != 2) for m, o in orders.items())
    even_bad = []
    odd_ok = 0
    for A in GL22:
        ordA = mat_order(A)
        for n in range(5, 17):
            ordAn = ordA // math.gcd(ordA, n)
            if n % 2 == 0 and ordAn == 2:
                even_bad.append((A, n))
            if n % 2 == 1 and ordAn == 2:
                odd_ok += 1
    assert not even_bad, even_bad[:3]
    assert odd_ok > 0
    return {
        "affine_orders": sorted(set(orders.values())),
        "num_order4": len(order4), "order4_iff_linear_order2": True,
        "even_n_An_never_order2": True, "odd_n_An_order2_cases": odd_ok,
    }


def _pow_apply(m, k, p):
    q = p
    for _ in range(k):
        q = aff_apply(m, q)
    return q


def _is_identity_power(m, k):
    return all(_pow_apply(m, k, p) == p for p in range(4))


@check("published_regression")
def chk_published():
    """既知値回帰: |Aut(E_3×E_4)| = 2304 (K3258 DFS)・
    |Aut(E_5×E_4)| = 737280 (K3258 DFS) = 6·4^5·5!・
    |G_n| 公式 n=2..8 (K3256)・|Aut| 閉形式 (n=7 は新規確定値)."""
    assert 6 * (4 ** 3) * math.factorial(3) == 2304
    assert 6 * (4 ** 5) * math.factorial(5) == 737280
    expected = [48, 576, 9216, 184320, 4423680, 123863040, 3963617280]
    got = [6 * 4 ** (n - 1) * math.factorial(n) for n in range(2, 9)]
    assert got == expected, got
    aut = {}
    for n in (5, 6, 7, 8):
        if n % 2 == 1:
            aut[n] = 6 * 4 ** n * math.factorial(n)
        else:
            aut[n] = 6 * 4 ** (n - 1) * math.factorial(n)
    assert aut[5] == 737280  # K3258 DFS 値 (m=5 奇 = AUT-M4)
    assert aut[6] == 4423680  # K3256 |G_6|
    assert aut[7] == 495452160  # 新規確定値
    assert aut[8] == 3963617280  # K3256 |G_8| 公式
    return {
        "aut_e3xe4_2304": True, "aut_e5xe4_737280": True,
        "gn_formula_n2to8": True,
        "aut_sizes": {str(n): v for n, v in aut.items()},
        "new_value_n7": aut[7],
    }


def main():
    t0 = time.time()
    log("verify_aut4n_complete: start")
    results = []
    all_pass = True
    for name, fn in CHECKS:
        t1 = time.time()
        log("check %s ... " % name)
        try:
            details = fn()
            ok = True
        except AssertionError as e:
            ok = False
            details = {"error": "assertion: %s" % e}
            log("  FAIL: %s" % e)
        except Exception as e:  # noqa
            ok = False
            details = {"error": "%s: %s" % (type(e).__name__, e)}
            log("  ERROR: %s" % details["error"])
        log("  -> %s" % ("PASS" if ok else "FAIL"))
        results.append({"name": name, "pass": ok, "details": details})
        all_pass = all_pass and ok
    elapsed = time.time() - t0
    out = {
        "meta": {
            "kit": "aut4n-complete-1825z-20261225",
            "claim": "Aut(E_4 x E_n) complete determination, n >= 5 both parities",
            "theorems": ["THM-AUT4N-ODD", "THM-AUT4N-EVEN", "COR-NO4N", "COR-RATIO"],
            "elapsed_sec": round(elapsed, 2),
            "deterministic": "byte-identical on rerun except meta.elapsed_sec",
        },
        "checks": results,
        "all_pass": all_pass,
        "num_checks": len(results),
        "num_pass": sum(1 for r in results if r["pass"]),
    }
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "aut4n_complete_verify.json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")
    log("ALL_PASS=%s (%d/%d checks)"
        % (all_pass, out["num_pass"], out["num_checks"]))
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())

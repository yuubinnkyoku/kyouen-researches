---
id: K1555
title: "N₇^PSL(q): PSL(2,q) の 7 点部分集合軌道数の全称閉形式（q≡1 mod 4 で全軌道分裂）"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, k7-subsets, finite-geometry]
aliases: [n7-psl-closed-form, k7-psl-orbit-splitting]
relations:
  - type: depends_on
    target: K1554
    note: "PGL 側の k=7 安定化群完全分類（型 T1/C2/C3/C6/S3/D5/D14/F42）と型別軌道数閉形式に依存"
  - type: extends
    target: K1553
    note: "w80 の PSL 所属則（位数3常所属・対合 flavor×q mod 4）を全位数 d の一般判定（2d|q∓1）へ一般化して k=7 に適用"
  - type: related
    target: K1553
    note: "k=6 の N_exact^PSL と同じ L0 軌道分裂論法。k=6 側の D12/S4 分裂条件との整合は今後の再検証課題"
artifacts:
  - path: research/experiments/w82-n7-psl-20261203/proof.md
    role: proof
    note: "L0（軌道分裂）・L1（PSL 所属判定）・L2（偶数位数元の所属表）・L3（D14 反射は split 対合）から定理を導出"
  - path: research/experiments/w82-n7-psl-20261203/README.md
    role: summary
  - path: research/experiments/w82-n7-psl-20261203/w82.js
    role: verifier
    note: "B1 全数 PSL センサス + A 要素列挙（census / levelA 両モード）"
  - path: research/experiments/w82-n7-psl-20261203/witness_psl.js
    role: verifier
    note: "B2 witness 25 件（境界ケース、q≤83 は PSL 軌道サイズ全 BFS 照合）"
  - path: research/experiments/w82-n7-psl-20261203/levelA2_psl.py
    role: verifier
    note: "A extended 類和 Burnside（PSL 類 = unipotent 全部 + split 類 d|(q−1)/2 + nonsplit 類 d|(q+1)/2）"
  - path: research/experiments/w82-n7-psl-20261203/outputs/w82_census.json
    role: data
  - path: research/log/2026-12-03-w82-n7-psl.md
    role: log
scope: "全素数幂 q ≥ 7（N=q+1 ≥ 8）。PSL(2,q) の P¹(F_q) 上の 7 点部分集合への作用の軌道数"
evidence: "全称証明（proof.md）+ B1 直接 PSL センサス 14/14 + B2 witness 25/25 + A 要素列挙 40/40 + A extended 類和 9696 体 0 fail + 3 分岐形一致 9696 体"
---

# N₇^PSL(q) の全称閉形式

## 命題（proved、全素数幂 q ≥ 7）

G = PGL(2,q)、H = PSL(2,q) の P¹(F_q) への作用に対し、7 点部分集合上の H 軌道数は:

- **char 2**: N₇^PSL(q) = N₇(q)（H = G）。
- **q ≡ 1 mod 4（q 奇）**: **N₇^PSL(q) = 2N₇(q)**。全 PGL 軌道が 2 個の PSL 軌道に分裂する。
- **q ≡ 3 mod 4**: **N₇^PSL(q) = N₇(q) + N_T1(q) + N_C3(q)**。分裂するのは自明安定化群の軌道と C3 型（位数 3・split）の軌道のみ。

一般形（上と同値）: N₇^PSL = N₇ + N_T1 + [q≡1 mod 4](N_C2+N_D5+N_D14) + N_C3 + [12|q−1]N_C6 + [char3][q≡1 mod 4]N_S3 + [char7][12|q−1]N_F42。
型別軌道数 N_T1, N_C2, N_C3, N_C6, N_S3, N_D5, N_D14, N_F42 は K1554 の閉形式。

## 構造的系（proved）

**q ≡ 1 mod 4 ⟺ 「どの 7 点部分集合の PGL 安定化群も PSL(2,q) に含まれる」**。
q ≡ 3 mod 4 のとき、7 点集合の安定化群が PSL に含まれるのは K = 1 または K ≅ C3 のときに限る。

## 証明の骨子

1. **L0（軌道分裂）**: PGL 軌道（安定化群 K）は、K ≤ PSL なら 2 個の PSL 軌道に、K ≰ PSL なら 1 個のまま。
2. **L1（PSL 所属判定）**: 位数 d の semisimple 元（固有値比 ρ）の det-class は split では ρ、nonsplit では γ^{k(q+1)}（k ≡ (q+1)/d·j、gcd(j,d)=1）で、一括で PSL 所属 ⟺ **2d | q−1（split）/ 2d | q+1（nonsplit）**。奇数 d では常に所属（q∓1 偶）。unipotent は常に所属（det 1）。
3. **L3（D14 反射）**: split D14 の反射は ρt（t ∈ c²⟨λ⟩ ⊆ 平方）で fp=2、nonsplit D14 の反射は u ↦ u⁻¹w（w ∈ ⟨σ⟩ ⊆ T²）で u² = w が常に 2 解を持ち fp=2。**両フレーバーとも反射は split 対合**で det-class = −1、所属は q ≡ 1 mod 4。非分裂対合（非分裂 torus の中心元 z、fp=0）は 7 点集合を安定化しない（7 = fp_S + 2j 不可）。
4. 型別に K ≤ PSL 条件を確定: T1 は常に、C3 は常に（L1 系）、C2/D5/D14 は q≡1 mod 4（fp=2 対合と L3 反射）、C6 は 12|q−1、S3 (char3) は q≡1 mod 4（τ: x↦−x+d の det-class −1）、F42 (char7) は 12|q−1（F₇^× ⊆ 平方、f 偶）。
5. q ≡ 1 mod 4 は 4 の条件を自動的に満たす（6|q−1 ∧ 4|q−1 ⟹ 12|q−1、char3/char7 で f 偶）ため 3 分岐形が導かれる。

## 数値（抜粋、直接センサスと一致）

q: N₇ → N₇^PSL: 7: 1→1, 9: 1→2, 13: 5→10, 19: 18→26, 27: 73→124, 31: 132→233, 43: 519→974, 49: 897→1794, 81: (2N₇), 121: 38112→76224, 343: F42 witness 非分裂。
q ≡ 1 mod 4 の体では常に倍（9→2, 13→10, 17→20, 25→108, 29→194, 37→552, 49→1794, 121→76224）。

## 検証

- B1: q=7..32 の 14 体、C(N,7) 全 subset の直接 PSL orbit BFS と、PGL 軌道ごとの stab 全件 PSL 所属走査・分裂予測 2/1・閉形式の三重一致。14/14。
- B2: witness 25 件（char2・char3 f 偶奇・char7 f 偶奇・D14 両フレーバー × q≡1/3 mod 4・C6 両側）。q ≤ 83 は PSL 軌道サイズを全 BFS で |G|/(2|K|) または |G|/|K| と照合。25/25。
- A: 正規化行列全列挙・PSL のみ Burnside。全素数幂 7 ≤ q ≤ 128（40 体）40/40。
- A extended: PSL 類和 Burnside と閉形式。全素数幂 7 ≤ q ≤ 100000（9696 体）0 fail。3 分岐形と一般式の一致も 9696 体。
- **w85 k7 モード（2026-12-03・独立再検証 + erratum）**: k=7 類和 Burnside の
  独立実装（w85.js・BFS 不使用）で全素数冪 q ≤ 10⁶（78,734 体）:
  q≡1(4) 39,373 体すべて N₇^PSL = 2N₇・q≡3(4) 39,342 体すべて
  N₇ > 0 なら N₇^PSL < 2N₇・char 2 で PGL=PSL。census 27 体とも一致。
  **erratum**: 本項の README/log 本文の census 表で q=127 は
  「46165→92327」と転写されていたが正しくは **46479→92327**
  （収録済み levelA_101_128.json は最初から正しく 46479。
  w85 類和・bf_k7.js 全 2,048,256 元直接列挙の三方一致で確定。
  N₇^PSL(127) = 92327 は不変）。w85 で両ファイルを訂正。
- **w85 k7types モード（型別分裂条件の全数検証）**: 本項の型別分裂条件
  （T1/C3 常に分裂、C2/D5/D14/S3 は q≡1(4)、C6/F42 は 12|q−1、
  char 2 は無分裂）から組み立てた N₇^PSL = Σ_c splitfactor_c·N_c
  （N_c は K1554 の型別式・N_T1 は E0 独立閉形式）が、独立類和
  Burnside の N₇^PSL と全素数冪 q ≤ 10⁶（78,734 体）で全一致。

## 限界・今後

- 全称性は構造論証明による。9696 体の A extended は有限検証。
- k=5（K1545）・k=6（K1553 周辺）への L1–L3 の再適用で N₅^PSL・k=6 型別^PSL がすぐ閉形式化できる見込み（次候補）。
- k=8 への拡張は位数 4/8/9 元のパターン制約から型分類が必要（重い、別件）。
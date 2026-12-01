# 2026-12-01 w47 — G0 = P0（ベクトル安定化群）特定 kit（K1511）

高速レーン。K1507（w46、同日出版）が仮定していた群 G0 自体を特定し、
K1507 次候補 (b)（q=23,25,27 の key 軌道表）を消費した。

## 実施内容

1. **定理 D''（奇素数冪 q の全称証明）**: G0 = P0、|G0| = q⁴(q²−1)。
   - (a) canonical W 方向 transvection（q+1 方向）が SL(2,q) を生成
     （sl2gen: q=2..49 BFS 全一致）。
   - (b) Heis ⊆ G0: H(w) = τ_canon(p0+w)·τ_canon(w)⁻¹ = h2(w)^{1/w_f²}。
     素数 q は直接冪、q = p^e (e≥2) は平方差分解 X = H(μw)H(νw)⁻¹
     （decomp: 奇 q=3..49、独立サンプルの因子分解が行列完全一致）。
   - (c) 中心元語 τ_{p0,λ} = [h_A·H(e2)·h_A⁻¹, H(e0)]、
     A = [[0,1],[−1,λ/2]]（comm: 奇 q=3..49 全λ 行列一致）。
     標数 3 では交換子公式が偶然旧い B(w,v) 型に退化するため、
     旧 probe4（q=9）の一致は無意味だった点を明示し全 q で再検証した。
   - 位数: |Sp(W) ⋉ Heis| = q⁴(q²−1) = |P0| → G0 = P0。
2. **perm 核は自明**: λI·p0 = λp0 ≠ p0（λ≠1）より P0 に非自明スカラーなし。
   |perm(G0)| = q⁴(q²−1)（z=1）。旧 K1505 流の /z 期待値は誤りと確定。
   SS 実装のバグ 2 件（Schreier 生成子の合成順序、レベル挿入時の base
   切り下げ）を修正し、q=2..13 全一致。enum（brute-force）q ≤ 5 一致
   （q=4: 3840 全列挙）。
3. **trace 障害（標数 2）**: Heisenberg 交換子が消え、ψ-canceling H-語の
   中心値は trace-0 に留まる。中心元語は混合方向 transvection を含む必要。
   q=4 で depth-6 語 witness を MITM で発見。偶数 q の構成的証明は今後課題。
4. **keycensus q = 5,9,13,23,25,27**: K1507 classifyPair verbatim 再実装で
   全ペア census。q=27 は 2.1 億ペア完全列挙。全閉形式
   （per-pattern 計数、collinear 総計、t-class 数、per-tclass coll/nc、
   distinct keys = q+4）が厳密一致。per-key BFS は q≤13 全 key
   FULL-SINGLE-ORBIT、q=23,25,27 は小 key FULL・大 key 30k 純度サンプル、
   全 key impure=0。P1/P2 単一軌道も q≤27 で orbits=1/1（p12 拡張）。
5. **stab q = 3..13**: 点軌道閉形式（e2 系: q(q+1)、e1: q³、p0: 1）、
   |Stab(e2)| = q³(q−1)、|Stab(e1)| = q(q²−1)。K1507 補題1（点軌道 3 個）と整合。
   これは K1507 次候補 (a)（P3–P6 key 内推移性）への道具データ。
6. **q=27 modpoly バグ修正**: [1,2,1] は DEG=3 で長さ不足、x³+2x+1 = [1,2,0,1]。
   兄弟 w46 kit にも同バグがあるが彼らは q ≤ 19 のみで無害（w46 には触れず）。

## 出版

- kit: research/experiments/w47-g0-equals-p0-stabilizer-20261201/
  （w47.js、w47-PROOF.md、README.md、outputs/ 98 ファイル）
- item: research/knowledge/items/K1511-g0-is-p0-vector-stabilizer.md
- K1507 item に extended_by K1511 の relation を追記。

## 開示

- 本項は W(3,q) の構造理論で 11×11 レーンの k-chain 測定を含まない
  （新規 WIN/LOSS 行なし、verdict 不消費）。
- 全称主張は奇素数冪 q のみ。偶数 q は SS/enum 実証 + trace 障害観察まで
  （有限実験と全称証明を区別して記載）。
- push 前に最新 main を再取得（HEAD 8018a92f、K1511/w47 空き確認済み）。

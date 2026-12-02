---
id: K1540
title: "AGL(1,q) の k-部分集合軌道数 N_k(q) の全称 Burnside 閉形式（任意の k ≥ 0・任意の素数冪 q・拡大体含む）と補対称性 N_k = N_{q−k}、および K1539 単一方向族の任意 k への一般化（Λ_k・Λ_k⁺ の Γ-軌道数 = N_k(q)）"
kind: proposition
status: proved
topics: [group-theory, combinatorics, verification]
aliases: [w68, agl-k-subset-burnside, Nk-closed-form, part-k-generalization]
relations:
  - {type: extends, target: K1539, note: "part4 分類定理の AGL 側 Burnside 個数 N₄/N₅ を任意の k に拡張。N_k(q) 閉形式は d = ord(α) のサイクル構造（不動点 1 + (q−1)/d 個の d-サイクル・β 非依存）と F_q^× の巡回性（φ(d) 計数）による初等的 Burnside 計算で全称証明。K1539 の補題A/B/C・分類定理は k 非依存に成立し、単一方向族 Λ_k（np0=0）・Λ_k⁺（np0=1）の Γ-軌道数が任意の k で N_k(q) と確定。"}
  - {type: extends, target: K1531, note: "三点族 F5 のアンハーモニック類数（= N₃(q)）が k = 3 の特別な場合として含まれることを機械照合（q=49 で N₃ = 9 = 出版値 N₅(49)）。"}
  - {type: related, target: K1538, note: "p0 避け直線族の PSL(2,q) 帰着と対比すると、単一方向族は AGL(1,q) 帰着で全 k が閉形式化された。p0 避け直線族の一般 k への拡張は本項の対応問題として残る。"}
artifacts:
  - {path: research/experiments/w68-agl-k-subset-burnside-20261202/proof.md, role: proof, note: "全称証明: 補題1（AGL 元の位数 = ord(α)・等比級数による位数計算・サイクル構造の β 非依存性）、補題2（固定 k-部分集合 = サイクル和集合の完全場合分け: 平行移動は [p|k]C(q/p,k/p)、α≠1 は fp あり/なしの [d|k] と [d|(k−1)] の 2 項）、N_k(q) の Burnside 閉形式、補対称性の系、k=2,3,4 の既知の場合との一致、K1539 補題A/B/C の k 非依存性による Γ 側系の証明。"}
  - {path: research/experiments/w68-agl-k-subset-burnside-20261202/README.md, role: manifest, note: "主張と根拠の区別・数値表（k=2..8 × q≤121 の閉形式）・検証範囲（AGL 側全数 q≤49・Γ 側全数 q≤16）・再現方法・慣例的開示。"}
  - {path: research/experiments/w68-agl-k-subset-burnside-20261202/w68.js, role: verifier, note: "AGL 側: q∈{2..49 の 21 体} × k=2..min(8,q)（C(q,k)≤4·10⁶・超過は SKIP 明示）で 2 生成元 BFS 全数軌道分解 vs 閉形式 + |orbit|·stabAGL = q(q−1) 全 PASS。Γ 側: q∈{2,...,13}（k=2..6 両族）+ q=16（k=2..5）で軌道数 = N_k・κ purity/injectivity・方向バランス・|軌道|·q²·stabAGL = q³(q²−1)・AGL ミニセンサスの軌道サイズ完全一致 全 PASS。"}
  - {path: research/experiments/w68-agl-k-subset-burnside-20261202/outputs/w68_nk_table.txt, role: output, note: "閉形式 N_k(q) 表（k=2..8 × q∈{2,...,121}・BigInt・q(q−1) 割り切り毎回検査）と w67 N₄ 出版表 17 値の全一致照合。"}
  - {path: research/experiments/w68-agl-k-subset-burnside-20261202/outputs/w68_gamma_q13.txt, role: output, note: "Γ 側最大ケース（q=13・k=2..6 両族・全数）: N₅=10・N₆=14。k=6 に stabAGL=6 の S₃ 型特別軌道 {0,1,3,5,7,8} を観測。"}
  - {path: research/experiments/w68-agl-k-subset-burnside-20261202/outputs/w68_gamma_q11.txt, role: output, note: "k=5 に stabAGL=5 の特別軌道 {0,1,2,4,7}（巡回型安定化群）を観測。"}
  - {path: research/experiments/w68-agl-k-subset-burnside-20261202/outputs/w68_agl_q49.txt, role: output, note: "AGL 側最大ケース（q=49・k=2..4・w67 の k=4 未完了を 2 生成元 BFS で回収: N₄(49)=97）。"}
---

## 命題・範囲

任意の素数冪 q（p = 標数）と 0 ≤ k ≤ q に対し、AGL(1,q) =
{x ↦ αx + β}（位数 q(q−1)）の F_q の k-部分集合への作用の軌道数は

**N_k(q) = [ C(q,k)
  + (q−1)·[p | k]·C(q/p, k/p)
  + q·Σ_{d | q−1, d ≥ 2} φ(d)·( [d | k]·C((q−1)/d, k/d)
                              + [d | (k−1)]·C((q−1)/d, (k−1)/d) ) ]
  / (q(q−1))**

（[·] は 1/0 指示関数・φ は Euler 関数）。さらに:

1. **補対称性**: N_k(q) = N_{q−k}(q)。
2. **Γ 側系（K1539 の一般化）**: 単一方向族
   Λ_k（np0=0）・Λ_k⁺（np0=1）の Γ-軌道は高さ集合の AGL 軌道と一対一対応し、
   軌道数は N_k(q)、|Stab_Γ| = q²·|Stab_AGL|、完全不変量は κ（k 非依存）。
   k = 1・k = q も両側 1 軌道で整合。
3. 特別場合: k = 2 は 1（2 重推移性）、k = 3 は K1531 F5 のアンハーモニック
   類数、k = 4 は K1539 の N₄(q) に一致（出版表 17 値全一致を機械照合）。

## 現在の根拠と限界

- 証明は proof.md に全称記述。補題1（位数・サイクル構造の β 非依存性）・
  補題2（固定部分集合の完全場合分け）・Burnside は初等的で独立に完結。
  Γ 側系は K1539 の補題A/B/C が k 非依用であることの指摘のみで得られる。
- 有限検証は独立検証: AGL 側全数 21 体（q ≤ 49）・Γ 側全数 10 体（q ≤ 16）。
  N_k 表の q ≥ 64 行と k ≥ 5 の大 q（q ≥ 29）は閉形式のみで
  全数センサスの対象外（定理は全称なので限界ではないが明示する）。
- Γ 側系は H 内の単一方向族のみを対象とする。H 外点を含む族・
  p0 避け直線族の一般 k（PSL(2,q) 側）は未着手（次候補）。

## 観測（有限側・主張せず）

- k = 5, 6 の特別軌道に巡回型安定化群（stabAGL = 5: q=11 {0,1,2,4,7}、
  stabAGL = 6: q=13 {0,1,3,5,7,8}）が出現。κ による機械列挙が可能に。
- q ≤ 8 では全 k を Γ 側全数で検証。q=8, k=8（全直線族）は単一軌道で
  N₈(8) = 1 と整合（stabAGL = q(q−1) = 56 = 直線全体の点安定化に一致）。

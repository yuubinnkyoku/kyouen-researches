---
id: K8333
title: "CAPS クロス除数問題 m=4 行: 定理STAIRCASE — (t,k) 平面の階段構造の全称確定。d_k(t,v) = 0 がゼロ三角形 {t ≥ 4, k ≥ 0, t+k ≤ M} で成立し (Z-ROW の全行展開)、反対角線 t+k = M+1 上では d_k(t,v) = NumL_a(M+1,v) > 0 が t によらず定数 (BFP の全行展開)。各行 t₀ ∈ [4,M] のゼロ前面は丁度 {0..M−t₀} (深度 M−t₀+1 レベル) で境界値が全行共通 — K8331 スコープ外だった「d_1 以降の前面深化の t ≥ 5 での構造」を閉じる"
kind: proposition
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, staircase-structure, zero-triangle, constant-anti-diagonal, row-generalized-front, z-row-extension, bfp-extension, front-depth-generalization, tk-plane-structure]
relations:
  - extends K8331
artifacts:
  - research/experiments/caps-m4row-seed-theorem-20261231/README.md
  - research/experiments/caps-m4row-seed-theorem-20261231/scripts/verify_seed_theorem.py
  - research/experiments/caps-m4row-seed-theorem-20261231/output/seed_theorem_verification.json
  - research/experiments/caps-m4row-seed-theorem-20261231/MANIFEST.sha256
scope: |
  全称 (grade: universal theorem、手証明 + 機械対照)。**定理STAIRCASE — 全 v ≥ 2・
  a ≥ 6 で M := ⌊(a−1)/(v+1)⌋ ≥ 4 のとき、(t,k) 差分平面で**:

  (i) **ゼロ三角形**: 全整数 t ∈ [4, M]・k ≥ 0 で t+k ≤ M ならば
      d_k(t, v) = ΔᵏNumL_a(t, v) = 0。
  (ii) **定数反対角線**: t+k = M+1 (t ∈ [4, M+1]) 上で
      d_k(t, v) = NumL_a(M+1, v) > 0 — 値は t によらず定数。

  **系1 (各行の前面深度)**: 各行 t₀ ∈ [4, M] のゼロ前面は丁度 {0, …, M−t₀}
  (深度 M−t₀+1 レベル)、境界 d_{M+1−t₀}(t₀, v) は全行で同一値 NumL_a(M+1,v)。
  t=4 列が定理FRONT-DEPTH (K8331)、t₀ = M+1 は前面なしで d_0 = Num(M+1) > 0。
  **K8331 スコープ外リストの「d_1 以降の前面深化の t ≥ 5 での構造」を閉じる**
  (t ≥ 5 行のゼロ構造は同じ Z-ROW 窓の行シフト)。

  証明 (Z-ROW + BFP (K8331) から各行2行):
  (i) ΔᵏNum(t₀) = Σⱼ(−1)^{k−j}C(k,j)Num(t₀+j) の各項は t₀+j ∈ [t₀, t₀+k] ⊆ [4, M]
  (t₀ ≥ 4・t₀+k ≤ M) で Z-ROW 窓内 → 全項ゼロ。
  (ii) t+k = M+1: j < k では t₀+j ≤ M → ゼロ (Z-ROW)、j = k のみ残り
  d_k(t₀) = Num(t₀+k) = Num(M+1) (係数 (−1)⁰ = +1)。BFP で正。t への依存性は
  消える (反対角線上の全点が同じ1項に崩壊)。

  スコープ外: t+k ≥ M+2 の非消滅・符号 (FRONT 則の残る本体・単一交叉構造との
  接続)、t ≤ 3 行、行内位置、11×11 判定、ゲーム勝敗、他次元・多人数一般化。
evidence: |
  検証器 verify_seed_theorem.py G13 (1810z 追加、標準ライブラリのみ・厳密整数・
  fail-closed): ゼロ三角形 (t₀ ∈ [4,M] × k ≤ M−t₀ の全 (t₀,k) で有限差分 d_k を
  構成子から直接計算し 0 を照合) + 反対角線定数性 (t₀ ∈ [4, M+1] で
  d_{M+1−t₀}(t₀,v) == Num(M+1,v) を照合) + 境界正値、a=6..60 × v=2..20 (M ≥ 4)、
  **6,886 チェック 0 失敗**。単体グリッド (積形式直接評価、a=6..70 × v=2..25):
  11,938 チェック 0 失敗 (ゼロ三角 11,297 + 反対角線 633 + 境界 8)。
  検証器全体 (G1..G13): **ALL GATES PASS 884,107 チェック・65.1秒**。
  t=4 列の G12 (FRONT-DEPTH end-to-end 4,729 チェック) は G13 の t₀=4 部分と
  独立に一致。check.py / build.py は未実行 (PC 到達不可)。
---

# K8333: CAPS m=4 行 定理STAIRCASE — (t,k) 平面の階段構造 (ゼロ三角形 + 定数反対角線)

**定理STAIRCASE (全称)**: 全 v ≥ 2・a ≥ 6 で M := ⌊(a−1)/(v+1)⌋ ≥ 4 のとき、(i) d_k(t,v) = 0 がゼロ三角形 {t ∈ [4,M], k ≥ 0, t+k ≤ M} 全体で成立し、(ii) 反対角線 t+k = M+1 上では d_k(t,v) = NumL_a(M+1,v) > 0 が **t によらず定数**。各行 t₀ のゼロ前面は丁度 {0..M−t₀} (深度 M−t₀+1 レベル) で、境界値は全行共通。

証明は K8331 の Z-ROW + 定理BFP から各行2行: (i) ΔᵏNum(t₀) の全項が Z-ROW 窓 [4,M] 内で消滅、(ii) t+k = M+1 では j = k の1項のみが残り Num(M+1) に崩壊 (t 依存が消える)。t=4 列が定理FRONT-DEPTH で、**K8331 スコープ外だった「t ≥ 5 での前面深化構造」を閉じる** — t ≥ 5 行のゼロ構造は同じ窓の行シフトにすぎない。

検証: G13 (a ≤ 60 × v ≤ 20) 6,886 チェック + 単体グリッド (a ≤ 70 × v ≤ 25) 11,938 チェック、いずれも 0 失敗。検証器全体 ALL GATES PASS 884,107 チェック (13ゲート)。

次標的: t+k ≥ M+2 の構造 (FRONT 則の完全化・単一交叉構造との接続)、L3 停滞則 m(2)(a) = a−5−⌊(a−22)/8⌋ の全称証明 (a=38 が次の停滞判定点)、退化域成長の a−2 素因数分解則の全称化、e(2) グリッチの対 (60,61)、v*(a) = v_A(a)。

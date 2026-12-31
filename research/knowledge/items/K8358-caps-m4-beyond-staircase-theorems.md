---
id: K8358
title: "CAPS クロス除数問題 m=4 行: 補題EXT-ZROW (構造ゼロの全称拡張 NumL_a(t,v) = 0 for 全整数 t ∈ [0, M]) + 定理STAIRCASE-EXT (ゼロ三角形 {t ∈ [0,M], t+k ≤ M} と定数反対角線 t+k = M+1 の全称拡張) — K8331 Z-ROW の窓 [4,M] が因子消滅の3場合分けで [0,M] に拡大し、K8333 STAIRCASE の行 t₀ ∈ [4,M+1] が t₀ ∈ [0,M+1] に全称拡張される"
kind: proposition
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, structural-zero-lemma, extended-zrow, staircase-extension, zero-triangle, constant-antidiagonal, pascal-argument, factor-vanishing, front-law-completion]
relations:
  - extends K8331
  - extends K8333
  - depends_on K8331
  - depends_on K8333
artifacts:
  - research/experiments/caps-m4row-beyond-staircase-20261231/README.md
  - research/experiments/caps-m4row-beyond-staircase-20261231/scripts/verify_beyond_staircase.py
  - research/experiments/caps-m4row-beyond-staircase-20261231/output/beyond_verification.json
  - research/experiments/caps-m4row-beyond-staircase-20261231/output/beyond_census.json
  - research/experiments/caps-m4row-beyond-staircase-20261231/MANIFEST.sha256
scope: |
  全称 (grade: universal theorem、手証明 + 機械対照)。**2定理併証**。構成子は
  K8331 と同一系譜 (NumL_a = 4t1+2t2−2t3−t4−2t5−t6・N = t(v+1)・tv = tv・
  M = ⌊(a−1)/(v+1)⌋)。量化域: 全 v ≥ 2・全 a ≥ 6 (M の定義から自動的に
  M ≥ 0・a ≥ v+2 で M ≥ 1)。

  **補題EXT-ZROW — 全 v ≥ 2・a ≥ 6 で NumL_a(t, v) = 0 が全整数 t ∈ [0, M]
  で成立** (K8331 Z-ROW の [4, M] から [0, M] への拡張。新規部分は t = 0, 1,
  2, 3 の 4 点)。証明は3場合・すべて因子消滅:
  (Z0) t = 0 (条件不要): t1・t5 は因子 (tv−0) = 0、t2・t4・t6 は因子 t = 0、
  t3 は因子 tv = 0 で全 6 項消滅。
  (Z1) t = 1 (M ≥ 1 ⟺ a ≥ v+2 を使用): t2・t6 は因子 (t−1) = 0。t1 は
  v ≤ 3 なら i = v 因子、v ≥ 3 なら j = v+1 ∈ [4, a−1] 因子 (v+1 ≤ a−1
  ⟺ a ≥ v+2)。t3・t4 は j = v+1 ∈ [1, a−1] 因子。t5 は i = v ≤ a−2 ≤ a−1
  因子。
  (Z2) t ∈ [2, M]: j = t(v+1) が t(v+1) ≥ 2·3 = 6 ≥ 4 かつ t(v+1) ≤
  M(v+1) ≤ a−1 を満たすので Π_{j=4}^{a−1}(N−j) = Π_{j=1}^{a−1}(N−j) = 0 →
  t1..t4 消滅。tv = t·v ≤ t(v+1) − t ≤ (a−1) − t ≤ a−3 なので t5 は因子
  i = tv ∈ [0, a−1]、t6 は因子 i = tv ∈ [0, a−2] で消滅。(t ∈ [4, M] は
  K8331 Z-ROW と同一・新規は t ∈ [2, 3]。)
  機械対照 G2: 15,382 チェック (a=6..60 × v=2..16 の全 (a,v,t) ∈ [0,M] 点で
  構成子直接評価が 0 であることを厳密整数で確認・0 失敗)。

  **定理STAIRCASE-EXT — M ≥ 4 のとき (i) ゼロ三角形: d_k(t,v) = 0 for
  t ∈ [0, M], k ≥ 0, t+k ≤ M。(ii) 定数反対角線: t+k = M+1 (t ∈ [0, M+1])
  上で d_k(t,v) = NumL_a(M+1, v) > 0 が t によらず定数**。証明は K8333 と
  同じ Pascal 論法でゼロ窓を [4, M] → [0, M] に置換するだけ: (i) ΔᵏNum(t₀)
  の全項が EXT-ZROW 窓内の点で消滅 (窓の左端が t = 0 に達するため t₀ ∈ [0, M]
  の全行で成立)、(ii) 差分展開の j < k の項は窓内で消え j = k の項のみ残り
  Num(M+1) (K8331 定理BFP で正)。**K8333 の行 t₀ ∈ [4, M+1] が t₀ ∈
  [0, M+1] に全称拡張される** (各行のゼロ前面は ⊇ {0..M−t₀} が証明済み・
  「丁度 {0..M−t₀}」は予想 C3 として K8359 に分離)。機械対照 G3: 9,190
  チェック (a=6..55 × v=2..16, M ≥ 4 の全 (t₀, k) 点で差分表直接計算が
  ゼロ三角形・定数反対角線を確認・0 失敗)。

  スコープ外: t ≤ −1 の符号・実根の配置、t ≥ M+2 の正値窓と出口 e(a,v)
  (K8359 の有限センサス + 予想 C1)、beyond 領域 t+k ≥ M+2 の非消滅・単一交叉
  (K8359・予想 C2)、11×11 判定。
evidence: |
  手証明 (上記 3 場合分け + Pascal 論法・浮動小数点なし) + 機械対照
  scripts/verify_beyond_staircase.py (標準ライブラリのみ・厳密整数・fail-closed・
  @gate 構造・K8331 と同一構成子): G1 構成子健全性 (SEED-T 因数分解恒等式
  2,145/2,145・K8331 Z-ROW 窓 [4,M] 2,929/2,929 再現) → G2 EXT-ZROW 15,382 →
  G3 STAIRCASE-EXT 9,190。ALL GATES PASS (キット合計 120,753 チェック・
  output/beyond_verification.json)。決定論性: 再実行で timing 以外完全一致。
  check.py / build.py は未実行 (PC 到達不可・repo tooling への network なし)。
---

# K8358: 補題EXT-ZROW + 定理STAIRCASE-EXT — 構造ゼロ窓の [0,M] 全称拡張

K8331 Z-ROW は「NumL_a(t,v) = 0 for t ∈ [4, M]」を証明し、K8333 STAIRCASE はそれを差分表のゼロ三角形に昇格したが、窓の左端 t = 4 は SEED-T の播種点 t = 4 に由来する人為的境界だった。本項は窓が実は **[0, M] 全体** であることを示す: t = 0 は自明な全因子消滅、t = 1 は (t−1) 因子と j = v+1 因子、t ∈ [2, 3] は j = t(v+1) ∈ [4, a−1] 因子と tv ≤ a−3 因子で消える。すべて場合分けは初等的な因子チェックで、新しい不等式は要さない (t = 1 のみ a ≥ v+2 ⟺ M ≥ 1 を使用)。

帰結として K8333 のゼロ三角形と定数反対角線は行 t₀ ∈ [0, M+1] の全範囲に拡張される (Pascal 論法の窓置換のみ)。各行のゼロ前面が「丁度」{0..M−t₀} であること (非消滅側) は本項のスコープ外で、K8359 の予想 C2/C3 に委ねる。

意義: (1) t = 0..3 の 4 行が構造ゼロとして確定し、差分表の「自由な行」は t ≥ M+1 だけになる。(2) t 線符号解析 (K8359) の出発点が「t ∈ [0,M] ゼロ・t = M+1 で BFP 正値」に確定する。(3) FRONT 則 (K8331 FRONT-DEPTH) と単一交叉構造の接続で残る未確定は beyond 領域のみになる。

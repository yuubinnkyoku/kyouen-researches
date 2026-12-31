---
id: K8361
title: "CAPS クロス除数問題 m=4 行: 浅い M (0 ≤ M ≤ 3) の beyond 領域完全センサス (513 対・v=2..16・a=6..60) — C2 (i) 非消滅・(ii) 行単一交叉・(iii) 尾部符号 = sign(A) が M ≥ 0 全域で 0 違反・交差 ⟺ A < 0 の完全対応 (66/66 + 447/447)・反対角線正値の経験的 M ≤ 3 拡張 (新予想 C4: BFP は全 M ≥ 0)・s* 二重度句の全称反例 (a=6,v=3,M=1 で 3 行共有・交叉は反対角線 t+k = a 上に整列)"
kind: computation
status: verified
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, finite-computation, shallow-m-census, c2-evidence-extension, crossing-signA-dichotomy, bfp-extension-conjecture-c4, sstar-sharing-refuted, antidiagonal-crossing-alignment]
relations:
  - extends K8359
  - related K8360
  - related K8331
  - related K8358
artifacts:
  - research/experiments/caps-m4row-shallow-m-census-20261231/README.md
  - research/experiments/caps-m4row-shallow-m-census-20261231/scripts/sweep_shallow_m.py
  - research/experiments/caps-m4row-shallow-m-census-20261231/output/shallow_census.json
  - research/experiments/caps-m4row-shallow-m-census-20261231/MANIFEST.sha256
scope: |
  有限計算 (grade: established finite range・厳密整数・決定論的)。K8359 の
  beyond センサス (G5) は M ≥ 4 が対象 (STAIRCASE-EXT/BFP の前提に由来)。
  本項は残る全領域 **M = ⌊(a−1)/(v+1)⌋ ∈ [0, 3]** (v=2..16・a=6..60・
  513 対・うち M=0 は 78 対) を掃引し、同一の beyond 性質
  (行 t₀ ∈ [0,M+1]・k ≤ a+1・t₀+k ≥ M+2) を検査した。

  (1) **C2 (i)–(iii) は M ≥ 0 全域で 0 違反**: (i) 非消滅 (beyond ゼロ 0 件)・
  (ii) 行単一交叉 (符号列は +…+−…− 200 行・全 + 1,687 行のみで all−・−…+・
  multi は 0 行)・(iii) 尾部符号 = sign(A_a(v)) (0 違反・全称恒等式
  d_{a+1} = (a+1)!·A の再確認)。K8359 の M ≥ 4 センサス (253 対) と合わせて
  **C2 の証拠範囲は掃引可能な全 M ≥ 0 をカバー** (v ≤ 16・a ≤ 60)。

  (2) **交差 ⟺ A < 0 の完全対応**: A_a(v) < 0 の 66 対はすべて交差あり・
  A > 0 の 447 対はすべて全 + (不一致 0)。K8360 の交差二分法 (M ≥ 4 で
  全称証明) が M ∈ [0,3] でも経験的に成立。交差対の内訳: v=2 (a=6..12)・
  v=3 (a=6..16)・v=4 (a=6..17)・v=5..7 (a ≤ 9..7 のみ)。

  (3) **反対角線 t+k = M+1 は全 513 対で定数かつ正** → K8331 定理BFP
  (M ≥ 4 で証明済み・Num(M+1,v) > 0) の M ∈ [0,3] への経験的拡張。
  **新予想 C4 (全称)**: NumL_a(M+1, v) > 0 は全 v ≥ 2・a ≥ 6 で成立
  (M ≥ 4 は K8331 証明済み・残りは M ≤ 3)。C4 + K8358 STAIRCASE-EXT で
  ゼロ三角形と定数正反対角線が全 M ≥ 0 に拡張される。

  (4) **ゼロ三角形 {t ∈ [0,M], t+k ≤ M}**: M ∈ [0,3] で 0 違反 (EXT-ZROW
  窓の機械確認)。k*(t₀) の単調非増加も 0 違反。

  (5) **s* 二重度句の全称反例 (grade: refutation of a universal reading)**:
  (a=6, v=3, M=1) で s* = t₀+k* = 6 が 3 行 (t₀=0,1,2・k* = 6,5,4) に共有
  される。**すべての行がちょうど反対角線 t+k = 6 = a 上で交叉**。K8359
  観測 (iv) の後半「s* は各値高々 2 行が共有」は M ≥ 4 の観測であり全称
  でない。観測 (iv) は「k* 単調非増加 (全 M ≥ 0 で無違反)」+「s* 二重度
  (M ≥ 4 現象)」に分解して格付けし直す。浅い M では交叉反対角線が全行
  で一致する (s*-share = M+2) 場合がある。

  スコープ外: C4 の証明 (K8331 の 3 サブケース証明の M ≤ 3 適用)、
  v ≥ 17・a ≥ 61 の浅い M、11×11 判定 (11×11 空盤は UNKNOWN のまま・
  verdicts 不消費・全行 adoption-pending scratch)。
evidence: |
  scripts/sweep_shallow_m.py (標準ライブラリのみ・厳密整数・K8331 系譜の
  構成子・偏差は記録方式): 513 対 (M ∈ [0,3]) の差分三角形を t = 0 ..
  (M+1)+(a+1) で構築し、B1 非消滅・B2 行パターン分類・B3 尾部符号・
  B4 k* 単調性と s* 共有・B5 ゼロ三角形・B6 反対角線の定数性と符号を検査。
  結果: B1/B2/B3/B5 0 違反・B6 全 513 対で定数正・交差 ⟺ A < 0 完全対応
  (66/66 + 447/447)・B4 は s* 共有の 1 件のみ ((6,3,1)・k* 単調性は無違反)。
  output/shallow_census.json (統計・対リスト・交差記録・偏差リスト)。
  決定論的 (タイミング情報なし・再実行で完全一致)。check.py / build.py は
  未実行 (PC 到達不可・repo tooling への network なし)。
---

# K8361: 浅い M (0 ≤ M ≤ 3) の beyond センサス — C2 の全 M 拡張と s* 二重度句の反例

K8359 の beyond センサスは STAIRCASE-EXT / BFP の前提 (M ≥ 4) により浅い M を対象外にしていた。本項は M ∈ [0,3] の全 513 対を掃引し、C2 (i)–(iii) が M ≥ 0 全域で無違反であることを確定した。K8359 の M ≥ 4 データ (253 対) と合わせ、C2 の証拠は v ≤ 16・a ≤ 60 で掃引可能な全 M をカバーする。

副産物が 2 つある。第一に、反対角線 t+k = M+1 が全 513 対で定数かつ正であり、K8331 定理BFP の M ≤ 3 拡張が予想 C4 として立つ (M ≥ 4 は証明済み)。第二に、K8359 観測 (iv) の「s* は各値高々 2 行が共有」の全称読みが (a=6, v=3, M=1) で反例となる: 3 行すべてがちょうど反対角線 t+k = a 上で交叉する (k* = 6,5,4・s* = 6)。これは反例というより**より正則な極小構造**で、s* 二重度が M ≥ 4 現象であることを示す。観測 (iv) は単調性 (全 M) と二重度 (M ≥ 4) に分解して格付けし直す。

次標的: (1) C4 の証明 (K8331 の BFP 証明の M ≤ 3 適用)、(2) v ∈ {2,3} の k*(t₀) 閉形式 (K8359 次標的の続き)、(3) 浅い M での交叉反対角線の整列条件 (s*-share = M+2 となる一般条件)。

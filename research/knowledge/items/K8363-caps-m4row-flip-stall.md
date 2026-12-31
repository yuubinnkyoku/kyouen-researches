---
id: K8363
title: "CAPS クロス除数問題 m=4 行: 行 0..4 反転点の停滞年構造 — L3 停滞法の反例確定 (a=85 で m(2)=72≠73・[22,84] 限定)・v=3 擬周期 (35i+30)//2 の破綻 (i=23 で 418≠417)・v=2 行 0 の 2125z 公式は [13,49] 限定・補題 ROW0-NEWTON (d_k(0,v) = k!·Δ^{k−M−1}g(M+1)/(k−M−1)!・g = NumL_a(t,v)/t^{(M+1)}) による行 0 符号構造の Newton 係数帰着 — C2-ii 単一交叉は v=2 a≤400・v=3 a≤430・行 0..4 全再計算で違反 0"
kind: computation
status: verified
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, flip-point, stall-year, l3-law-refuted, sturmionic-structure, row0-newton-lemma, newton-coefficients, single-crossing-c2-ii, conjecture-c2-evidence, quasi-period-transient, finite-census]
relations:
  - extends K8361
  - related K8359
  - related K8358
  - related K8331
  - related K8362
artifacts:
  - research/experiments/caps-m4row-flip-stall-20261231/README.md
  - research/experiments/caps-m4row-flip-stall-20261231/scripts/row_census.py
  - research/experiments/caps-m4row-flip-stall-20261231/scripts/verify_row_flip.py
  - research/experiments/caps-m4row-flip-stall-20261231/output/row_census_v2.json
  - research/experiments/caps-m4row-flip-stall-20261231/output/row_census_v3.json
  - research/experiments/caps-m4row-flip-stall-20261231/output/row_flip_verification.json
  - research/experiments/caps-m4row-flip-stall-20261231/MANIFEST.sha256
scope: |
  3つの等級を明確に区別する。

  **補題 ROW0-NEWTON (全称・手証明 + 機械対照)**: M = ⌊(a−1)/(v+1)⌋ とする。
  EXT-ZROW (K8358) より NumL_a(t,v) は t ∈ [0,M] ∩ ℤ で消えるので
  t^{(M+1)} | NumL_a(t,v) であり、g(t) := NumL_a(t,v)/t^{(M+1)} (次数 a−M)
  は多項式。このとき (i) d_k(0,v) = 0 (k ≤ M)、(ii) M+1 ≤ k ≤ a+1 に対し
  **d_k(0,v) = k!·Δ^{k−M−1}g(M+1)/(k−M−1)!**。証明は落下階乗の恒等式
  t^{(M+1)}(t−M−1)^{(j)} = t^{(M+1+j)} と二項基底 Newton 展開の一意性の
  3 行 (手証明)。機械対照は v ∈ [2,10] × a ∈ [6,60] の 495 ケース・
  17,325 チェック (厳密 Fraction・0 失敗)。**帰結**: 行 0 の符号構造は
  g の点 M+1 における Newton 係数列 (Δ^j g(M+1))_{j=0..a−M} の符号
  パターンに完全に帰着し、C2-ii (行 0) は「g の Newton 係数列は高々
  1 回符号変化する」と言い換えられる (Newton 不等式・実根性の古典的
  領域と接続。g の根が全て実とは限らないことは K8359 の有限観測と整合)。

  **有限完全列挙 (census 範囲内での全称)**: 対象 v=2 a ∈ [6,400]・
  v=3 a ∈ [6,430]・行 t₀ ∈ [0,4]。検証器が全範囲をゼロから再計算。
  1. C2-ii 単一交叉: 全 (a,v,t₀) で違反 0 (K8361 観測 a≤120 を拡張)。
  2. **L3 停滞法の反例**: m(2)(a) = k*(4)(a)−1 の出版停滞法
     m(2)(a) = a−5−⌊(a−22)/8⌋ は a ∈ [22,84] で厳密、**a=85 で失敗**
     (m(2)(85) = 72 = 出版値・法の予測 73)。[85,400] で 221 失敗。
     K8331 スコープ外リストの「L3 全称証明」ターゲットは否定的に解決。
     行 4 の停滞年は 22, 30, …, 78 の純 8 周期の後 78→85 が最初の
     7-ギャップ (真の構造は Sturmian 的)。
  3. **v=3 行 0 擬周期の破綻**: 停滞年は s_i = (35i+30)//2 (18/17 交互)
     に i ≤ 22 まで厳密一致 (停滞 32..400) するが **i=23 で 418 ≠ 417**。
     18 年周期は長い過渡 (真の平均ギャップ α₃ ≈ 17.55)。2125z 公式
     a−⌊(a−14)/18⌋ は a=67 から失敗。
  4. **v=2 行 0 の 2125z 公式の適用範囲**: k*(0)(a) = a−⌊(a−3)/8⌋ は
     a ∈ [13,49] で厳密、a=50 から失敗 ([13,400] で 259 失敗)。
     停滞年 50 個 (19..398)・ギャップ多重度 {8:36, 7:13}。

  **観測 (法としては未提出)**: v=2 の行 0..4 はすべてギャップ集合
  {7,8,9}・平均 α ∈ [7.7, 7.8] を共有 (行 0 は α ≈ 7.735)、v=3 の行 0..4 は
  {17,18,19,20}・α ∈ [17.5, 17.7]。m(2) 出版値 11 点 (22:17 … 85:72) は
  census で全て再現。

  スコープ外: 停滞年列の全称法 (Sturmian 構造の証明・α の閉形式)、
  C2-i/C2-iii/C3 の全称証明、行 ≥ 5、v ≥ 4、t=3・行内位置、11×11 判定
  (11×11 空盤は UNKNOWN のまま・verdicts 不消費・全行 adoption-pending scratch)。
evidence: |
  検証器 verify_row_flip.py (標準ライブラリのみ・厳密整数/Fraction・
  浮動小数点なし・fail-closed・@gate 構成・決定論的・外部 JSON 非依存・
  census 全範囲をゼロから再計算): 7ゲート **21,458 チェック・0 失敗・
  ALL GATES PASS** (29.9秒・再実行で完全一致)。B1 補題 ROW0-NEWTON
  恒等式 + ゼロ三角 (Fraction 厳密・v ∈ [2,10] × a ∈ [6,60]) 17,325 /
  B2 単一交叉 (v=2 a≤400・v=3 a≤430・行 0..4 全再計算・None なし) 4,087 /
  B3 v=2 行 0 停滞表 50 件の完全一致 + ギャップ多重度 {8:36, 7:13} /
  B4 v=3 行 0 停滞表 23 件 + (35i+30)//2 一致 22/23 + 破綻値 (23, 418, 417) /
  B5 m(2) 出版値 11 点 + L3 法 [22,84] 厳密 + a=85 失敗 (72 vs 73) +
  [85,400] 221 失敗 + 行 4 停滞頭部 16 件 + 最初の 7-ギャップ 78→85 /
  B6 2125z 公式 [13,49] 厳密 + a=50 初失敗 + 259 失敗 / B7 行 0..4 の
  ギャップ集合・平均ギャップ範囲 20。census 生データは
  row_census_v2.json (36,150 chars) + row_census_v3.json (38,883 chars)
  (単一ファイルは push 側で 64,000 文字 truncation により破損したため
  分割・再結合検証済み)。check.py / build.py は未実行 (PC 到達不可・
  repo tooling への network なし)。
---

# K8363: 行 0..4 反転点の停滞年構造 — L3 法の反例と Newton 帰着

K8361 が予想として残した行単一交叉 (C2-ii) の観測範囲を a ≤ 400/430 まで拡張し、2125z レーンが立てた停滞年列の3つの法 (L3 停滞法・v=3 の 18 年周期・v=2 の 8 年周期公式) が**いずれも有限の過渡にすぎないこと**を確定した。どの法も「最初の破綻点」が明確に特定された:

- **L3 法** (m(2) 列): a=85 で初失敗。22..78 の純 8 周期の後、78→85 に最初の 7-ギャップが現れる。K8331 スコープ外リストの「L3 全称証明」は否定的に解決し、以後のターゲットから外してよい。
- **v=3 の (35i+30)//2**: 22 停滞 (a=400) まで厳密一致という強い擬周期を見せて i=23 で 418≠417 と破れる。18/17 交互は長い過渡で、真の α₃ ≈ 17.55。
- **v=2 の a−⌊(a−3)/8⌋**: a=50 まで。真の構造は Sturmian 的 (8-ギャップに散発的 7-ギャップ)。

一方で、行 0 の構造そのものを扱う新しい道具として**補題 ROW0-NEWTON** を証明した (手証明 3 行 + 機械対照 17,325 チェック)。EXT-ZROW の M+1 個の整数根で割った多項式 g = Num/t^{(M+1)} を取ると、行 0 の差分列は d_k(0,v) = k!·Δ^{k−M−1}g(M+1)/(k−M−1)! と g の点 M+1 における Newton 係数で書き切れる。これにより C2-ii (行 0) は「g の Newton 係数列は高々 1 回符号変化」という古典的解析の言明に帰着し、Newton 不等式・実根性の文献と接続できる道が開けた。停滞年列の Sturmian 構造も、この座標系 (Δ^j g(M+1) の符号変化位置の j* の a 依存) で再定式化するのが次の自然な一手になる。

次標的: (1) Newton 座標系での j*(a, v) の再解析と Sturmian 構造の正当化、(2) g の根の実性の有限調査 (実根なら Newton 係数の符号パターンは古典的に決まる)、(3) C2-i (beyond 非消滅) の全称証明。

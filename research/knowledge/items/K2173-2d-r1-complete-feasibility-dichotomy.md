---
id: K2173
title: "R1/R2 完全可行性二分法（全称・構成的紙証明）: 列満杯ペア和緩和 R1(a,b) と R2(a,b) が非feasibleになるのは ①3a>2b−3（値域不足・補題S）と ②3a=2b−3 かつ b≡0 mod 6（K2166和パリティ）のみ。それ以外の全 (a,b)（slack≥0の全域）で両緩和ともfeasible——単調性（(a,b)解は(a,b+1)解）+ K2172アンカー + 場合分け基底構成（a奇数k奇数: A(3k)+{3k−4,3k+2,3k+3}+{3k,3k+1,3k+2}@b=3k+4、a偶数: A(3k)+{3k−1,3k,3k+1} または A(3k−3)+C1+C2+C3@b=3k+2）により R2互換（z使用≤3）構成。機械検証96盤面・fail 0・既知記録と7盤交叉一致"
kind: proposition
status: proved
topics: [circle-4, 2d-grid, column-full, pair-sum, relaxation, dichotomy, construction, monotonicity, universal]
aliases: [complete R1 feasibility dichotomy, R2 universal feasibility, pairsum relaxation full characterization]
relations:
- type: extends
  target: K2172
  note: K2172 は境界族（slack 0）の奇数 b 側のみ。本項は単調性+場合分け構成で slack ≥ 1 の全域を加え、R1/R2 非feasible の完全特徴付けを与える。K2172 のアンカー構成を部品として使う。
- type: extends
  target: K2166
  note: 例外族 ② は K2166 の和パリティ定理そのもの。本項は例外がこの族に限ること（逆側）を構成で示す。
- type: related
  target: K2171
  note: K2171 の計算表（slack≥1 全盤 feasible・境界奇数 b feasible・(7,13) 100+・(6,11) 13,902 等）は本定理の必然だった。7 盤で判定交叉一致。
- type: related
  target: K2159
  note: R1 の定義（補題Sのペア和緩和）と例外①の鳩の巣に依存。
- type: related
  target: K2170
  note: 緩和が無力な全域（例外族以外）の決着には幾何障害（2+1+1 円）が必要で、その判定の代数的基盤が K2170。
artifacts:
- path: research/experiments/2d-r1-complete-dichotomy-20261212/README.md
  role: proof
  note: 定理・場合分け構成の紙証明（和の直計・頂点境界・R2 の z 使用回数計数）・機械検証の一次記録
- path: research/experiments/2d-r1-complete-dichotomy-20261212/scripts/r1_dichotomy.js
  role: code
  note: 構成+独立検証器（96 盤面・出版述語 verbatim・決定的 2 回一致）
- path: research/experiments/2d-r1-complete-dichotomy-20261212/output/r1_dichotomy_report.json
  role: data
  note: a=1..24・96 盤面の検証レポート（例外 6・feasible 90・fail 0）
scope: >-
  曲線4点ゲーム（q=4）の2D格子 a×b 盤・列満杯設定（各列ちょうど3点・
  T=3a）におけるペア和緩和 R1（K2159）と R2（水平4点共線禁止追加）の
  可否の全称完全特徴付け。すべての a ≥ 1・b ≥ 1 に対する全称命題。
  ゲーム自体の SAT/UNSAT は決定しない（feasible は「緩和では否定できない」
  のみを意味する）。
---

# R1/R2 完全可行性二分法

## ステートメント

R1(a,b) = 0 ⟺ (i) 3a > 2b−3 または (ii) 3a = 2b−3 かつ b 偶数
（⟺ b ≡ 0 mod 6）。それ以外のすべての (a,b)（3a ≤ 2b−3 で
(ii) を除く）で R1(a,b) ≥ 1 かつ R2(a,b) ≥ 1。

**系**: 緩和ルート（R1/R2 の非feasibility ⟹ UNSAT(a,b)@3a）が
紙で成功する盤は K2166 族（3a=2b−3・b≡0 mod 6）に限る。
他の全列満杯盤では幾何障害（2+1+1 円・1+1+1+1 円・非軸直線）が
UNSAT 証明に必須。

## 証明の骨子（詳細はキット README）

- **例外側**: (i) は鳩の巣。(ii) は K2166（トリプル和は偶数 ⟹
  V(V+1)/2 偶数が必要 ⟹ b≡0 mod 6 で奇数となり矛盾）。
- **単調性**: (a,b) の解はそのまま (a,b+1) の解（値域・頂点範囲は
  緩むだけ・z 使用回数不変）。最小 b 盤のみ構成すればよい。
- **アンカー**: K2172 の境界構成 A(b)（b ≡ 3 mod 6）。
- **場合分け**（b_min: a=2k+1 で 3k+3・a=2k で 3k+2）:
  a 奇数 k 偶数 → A(3k+3)。a 奇数 k=1 → (3,7) 直構成。
  a 奇数 k 奇数≥3 → A(3k) + {3k−4,3k+2,3k+3} + {3k,3k+1,3k+2}
  （和 {6k−2,6k−1,6k+5} と {6k+1,6k+2,6k+3}・slack 2）。
  a 偶数 k 奇数 → A(3k) + {3k−1,3k,3k+1}（和 {6k−1,6k,6k+1}・slack 1）。
  a 偶数 k 偶数≥2 → A(3k−3) + C1+C2+C3（和 {6k−7,6k−6,6k−5}・
  {6k−1,6k,6k+1}・{6k−8,6k−4,6k−2}・slack 1）。
- **R2**: アンカーの z 使用 ≤ 3（K2172）に追加列の寄与を直計して
  全ケース ≤ 3。

## 機械検証

`r1_dichotomy.js`: a=1..24・b ∈ [b_min, b_min+3] の 96 盤面で
構成を独立検証（和の全数カウント・重複・範囲・頂点境界・
出版述語 validTriple ラウンドトリップ・z 使用）。**fail 0・
例外 6 盤は K2166 族と正確一致**（(3,6),(7,12),(11,18),(15,24),
(19,30),(23,36)）。既知記録（K2171 キット）との判定交叉 7 盤一致。
2 回実行 byte-identical。

## 派生未解決

1. 例外族以外での幾何決着: (9,15)@27 の 2+1+1 円普遍性
   （R2 解 4,081,964 × 列割当の幾何検査・K2170 エンジン）。
2. R1 計数の閉形式（1, 126, 11,072,803, …）。
3. 「2+1+1 円の普遍性」が成り立つ盤面クラスの特徴付け
   （(5,9)@15 は全 14,640 配置が 2+1+1 円を含む・K2171）。

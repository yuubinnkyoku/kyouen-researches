---
id: K1870
title: cap−1 プロファイル完全分類定理（全称）— 線形 cap の 1 つ下 T = 3b+m−3 における feasible 行プロファイルは（一般域 b+3 ≤ m ≤ 3b−3 で）ちょうど 5 つ P1 (m−b−3, 3b−m+3, 0, 0)・P2 (m−b−2, 3b−m+1, 1, 0)・P3 (m−b−1, 3b−m−1, 2, 0)・P4 (m−b−1, 3b−m, 0, 1)・P5 (m−b, 3b−m−3, 3, 0)（Sum2 使用 U−3・U−2・U−1・U・U・full-cover は P4 と P5 の 2 つ）・端点では n3 < 0 / n2 < 0 の候補が脱落・b=1..12 全 192 セル独立 brute-force 検証 PASS
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, budget-theorem, row-profile, sum2, necessary-conditions, warm-start]
aliases: [cap minus 1 profile classification, intermediate target profile theorem, 5-profile structure]
relations:
- type: depends_on
  target: K1759
  note: 行サイズ ≤ 3（プロファイル空間の定義に必要）
- type: depends_on
  target: K1848
  note: 全行 Sum2 pairwise disjoint ⊆ [1, 2m−3]（Sum2 予算 U = 2m−3 の根拠）
- type: depends_on
  target: K1755
  note: 行対和予算定理。中間ターゲット T = cap−1 のプロファイル空間を決定
- type: extends
  target: K1869
  note: cap の 2 分類定理の cap−1 版。round27 の中間列挙 (b=7 m=14..17 各 5 プロファイル)・round28 の (2,8,13) T=34 (5)・(2,8,12) T=33 (5) 観測を全称化
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/verify_capm1_profile_thm.py
  role: code
  note: 定理の独立機械検証器（定理予測 vs quadruple loop 全列挙・b=1..12 × m=b+2..3b+4 の 192 セル集合一致比較・端点の脱落も含む）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/verify_capm1_profile_thm.json
  role: verifier
  note: 検証結果 (cells_checked=192・mismatches=0・verdict=PASS)
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/profile_scan_r28.json
  role: data
  note: b=8 実例。(2,8,13) T=34 と (2,8,12) T=33 は定理どおり P1..P5
- path: research/log/2026-12-08-dimcirc-round28-cap-profile-theorem.md
  role: log
  note: 発見経緯（K1869 と同一ログに cap−1 セクション追記）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/README.md
  role: data
  note: round28 addendum 2（定理出版の記録）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における行プロファイル分類
  の全称定理（K1869 の cap−1 版）。中間ターゲット T = 3b+m−3 における
  必要条件 feasible プロファイルの完全決定。一般域ではちょうど 5
  プロファイルで Sum2 使用が U−3, U−2, U−1, U, U と刻み・
  full-cover（Sum2 = U）は P4（空行 1 つ・1 点行なし）と
  P5（1 点行 3 つ・空行なし）の 2 形態。
  cap・cap−1 の両ターゲットの witness 探索のプロファイル被覆戦略の
  全称根拠。
---

## 命題（cap−1 プロファイル完全分類定理）

b ≥ 1・m ≥ b+2 とし、T = 3b+m−3（K1755 線形 cap の 1 下）・
U = 2m−3・R = 2b。(i) 3n3+2n2+n1 = T・(ii) 3n3+n2 ≤ U・
(iii) n3+n2+n1+n0 = R・(iv) 非負、を満たす (n3,n2,n1,n0) の集合は
次の候補から n3 < 0 または n2 < 0 のものを除いたものに等しい:

| # | (n3, n2, n1, n0) | Sum2 使用 | 備考 |
|---|---|---|---|
| P1 | (m−b−3, 3b−m+3, 0, 0) | 2m−6 = U−3 | gen (n1=n0=0) |
| P2 | (m−b−2, 3b−m+1, 1, 0) | 2m−5 = U−2 | |
| P3 | (m−b−1, 3b−m−1, 2, 0) | 2m−4 = U−1 | |
| P4 | (m−b−1, 3b−m, 0, 1) | 2m−3 = U | full-cover・空行 1 つ |
| P5 | (m−b, 3b−m−3, 3, 0) | 2m−3 = U | full-cover・1 点行 3 つ |

特に **b+3 ≤ m ≤ 3b−3 では 5 つとも feasible でちょうど 5 プロファイル**。
端点では脱落（b=8 で機械検証済みの個数）: m = b+2 は P1 脱落 (4)・
m = 3b−2, 3b−1 は P5 脱落 (4)・m = 3b は P3, P5 脱落 (3)・
m = 3b+1 は P3, P4, P5 脱落 (2)・m = 3b+2, 3b+3 は P1 のみ (1)・
m ≥ 3b+4 は 0 個。

## 証明

(i)–(iii) より n1 = T−3n3−2n2・n0 = 2n3+n2−b−m+3。非負性は
(A') 2n3+n2 ≥ b+m−3・(B') 3n3+2n2 ≤ 3b+m−3・(C) 3n3+n2 ≤ 2m−3。
2(A')−(B') で n3 ≥ m−b−3、(A') の n2 下界を (C) に代入で
n3 ≤ m−b。よって **n3 ∈ {m−b−3, m−b−2, m−b−1, m−b}**。

- n3 = m−b−3: (A') と (B') が挟んで n2 = 3b−m+3 → P1。
- n3 = m−b−2: (A') と (B') で n2 = 3b−m+1 → P2。
- n3 = m−b−1: (A') と (C) で n2 ∈ {3b−m−1, 3b−m} → P3, P4。
- n3 = m−b: (A') と (C) で n2 = 3b−m−3 → P5。

各ケースで n1・n0 は代入で確定し、表の値になる。∎

## 独立機械検証

verify_capm1_profile_thm.py（quadruple loop 全列挙 vs 定理予測・
b=1..12 × m=b+2..3b+4 の 192 セル）: **mismatches = 0・PASS**
(verify_capm1_profile_thm.json)。端点の脱落パターンも含めて全一致。

整合性: (2,8,13) T=34・(2,8,12) T=33 [profile_scan_r28.json]・
b=7 m=14..17 の中間列挙 [round27 profile_scan27_inter.json] は
すべて P1..P5 に一致。

## 帰結

1. **中間ターゲットの探索戦略（全称）**: cap−1 の witness は
   P1..P5 のいずれか。cold any2 は P1..P3 に到達しやすく、full-cover の
   P4（空行 1 つ）・P5（1 点行 3 つ）は warm start が要る。
   cap−1 が広範陰性の b=7 m=10..15 では P1..P5 の cold+warm 被覆で
   陰性の意味が確定する。
2. **full-cover 構造の cap との対比**: cap では full-cover は
   1 点行ちょうど 1 つ (K1869)・cap−1 では空行 1 つ (P4) または
   1 点行 3 つ (P5) の 2 形態。Sum2 予算をちょうど使い切る witness の
   行構造の候補が T から完全に決まる。
3. **開放問題**: cap−k でのプロファイル数の一般公式（cap: 2・
   cap−1: 5 の次は列挙で 9 が観測済み ((2,8,13) T=33)）。成長様式
   （k に対する多項式か・構造式があるか）は未解決。

## 訂正履歴

- 2026-12-08 15:1xZ: 初版で P4 の Sum2 を 2m−4 (U−1) と誤記し
  「full-cover は P5 のみ」としていた。P4 = (m−b−1, 3b−m, 0, 1) の
  Sum2 は 3n3+n2 = 2m−3 = U で **P4 も full-cover**（空行 1 つ・
  1 点行なしの形態）。profile_scan_r28.json の (2,8,12) T=33・
  (2,8,13) T=34 の full-cover 2 種 ((3,12,0,1)/(4,9,3,0)・
  (4,11,0,1)/(5,8,3,0)) と整合するように修正。プロファイル集合の
  分類（機械検証 192/192 PASS の本体）は無影響。

## エピステミック整理

必要条件空間の分類であり witness の存在には言及しない。K1759/K1848
（証明済み）を前提とする。11×11 空盤・19 roots は全時点 UNKNOWN・
verdict 不消費。check.py/build.py 未実行（sandbox に repo checkout
なし・慣例開示）。

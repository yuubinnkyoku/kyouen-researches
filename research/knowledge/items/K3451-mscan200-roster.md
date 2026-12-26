---
id: K3451
title: "ROSTER-200-EXACT（完全 witness 名簿の h ∈ {4..200} 拡大: 出版済み ksolve.js v2 mscan を無変更で h ∈ {121..200} に適用し 2822 witness・80 帯・欠落帯 0。定理回帰 K-PARAM・K-2ADIC・K-DIV-H・J-PARITY-NEC 全件違反 0・j ≤ 8 スライス 195 が族走査と (h,t,b,k) 双方向完全一致・最小 k = 128 = 127+1 は Family A 帯 h=127 に構造どおり出現）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- divisor-function
- parity
- search-procedure
- j-family-parametrization
- complete-enumeration
aliases:
- ROSTER-200-EXACT (theorem-backed finite complete enumeration): applying the published, unchanged ksolve.js v2 mscan (BCAP=0; per-band completeness rests on the K3432 CASEA-WINDOW theorem: the m-scan is complete for m < 2h^2*t/(t+h) at any b) to the 80 bands h=121..200 yields exactly 2822 witnesses with nHits >= 1 in every band (0 missing bands; h=2,3 stay empty, consistent with DMIN-DICHOTOMY). Together with the published 1831 at h=4..120, the complete kernel-D=h k=3 witness roster is h in {4..200} with 4653 witnesses (1831 + 2822).
- THEOREM-REGRESSION (all 2822 new witnesses, BigInt, 0 violations): K-PARAM/kInt (k integral); K-2ADIC (K3447: h odd iff k = 0 mod 4, h even iff k = 1 mod 4); K-DIV-H (K3448: h | k-1, j = (k-1)/h); J-PARITY-NEC (K3449: h odd => j odd with jh = 3 mod 4; j even => h even). j-distribution of the new witnesses: j=1:33, j=2:29, j=3:34, j=4:46, j=5:11, j=6:11, j=7:10, j=8:21, j>8:2627.
- J8-CROSS-EXACT (independent bidirectional validation): the j <= 8 slice of the new roster (195 witnesses) matches the K3449 J-COVERAGE family witnesses at h in {121..200} exactly in (h,t,b,k), 0 mismatches in both directions, and per-j counts agree individually (33/29/34/46/11/11/10/21). Three independent routes (roster mscan / j-family divisor equation / K3449 cross ladder) now agree on the full j <= 8 range up to h=200. The j=1 slice regresses FAMA-COVERAGE's 33 new witnesses exactly.
- EXTREMES-200: max M = 321821882956205708688030607063140516516865 (~3.22e41) and max k = 7694514514082305 (~7.69e15), both at h=192 (t,b) = (14155589, 40075582272115); min M = 8855457119041; min k = 128 = 127+1 at h=127, j=1, (t,b) = (360, 8400) - the Family A band predicted structurally: K3448 K-LOW-UNIVERSAL pins the global min k=12 at h=11, and FAMA-STRUCT forces k=h+1 at j=1 bands, so the first roster extension band with h = 3 mod 4 above 120 (h=127) realizes k=128.
relations:
- type: depends_on
  target: K3432
  note: mscan と CASEA-WINDOW 完全性定理が本項の列挙基盤。名簿 h ∈ {4..120}・1831 witness が拡張元
- type: depends_on
  target: K3447
  note: K-2ADIC が回帰検査の一つ。1831 + 2822 全 witness で双対性違反 0
- type: depends_on
  target: K3448
  note: K-DIV-H が回帰検査の一つ。未解決 3（h ∈ {121..200} の witness 完全性・mscan 延長）を本項で解決
- type: depends_on
  target: K3449
  note: J-PARITY-NEC が回帰検査の一つ。未解決 3（全 j を尽くす mscan 延長）と未解決 4（新 witness 195 個の独立再検証）を本項で解決
artifacts:
- path: research/experiments/mscan200-1213z-20261226/README.md
  note: 概要・再現手順・検証内容・再生成の経緯
- path: research/experiments/mscan200-1213z-20261226/scripts/mscan200-verify.js
  note: compact 名簿生成 + 全検証器（定理回帰・j 分布・極値・族交叉・サマリ出力）
- path: research/experiments/mscan200-1213z-20261226/outputs/mscan200-121-160.json
  note: compact 名簿 h ∈ {121..160}（1265 witness）
- path: research/experiments/mscan200-1213z-20261226/outputs/mscan200-161-200.json
  note: compact 名簿 h ∈ {161..200}（1557 witness）
- path: research/experiments/mscan200-1213z-20261226/outputs/mscan200-summary.json
  note: 検証サマリ（違反 0・j 分布・極値・族交叉 195/195）
scope: h ∈ {121..200} の有限完全列挙（完全性は K3432 CASEA-WINDOW 定理 + 出版済み ksolve.js v2 無変更に基づく）。h > 200 の帯・j > 8 の族の全体像・(h,j) 平面の一般被覆理論は OPEN。各 witness の幾何検証は ksolve.js 内蔵の素因数分解検証器による（生出力は kit README の手順で再生成可能）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 出版済み ksolve.js v2（sha256 照合済み・無変更）の mscan 再実行で h ∈ {121..200} の 80 帯を走査し 2822 witness・欠落帯 0 + 全 witness で 4 定理回帰違反 0（BigInt）+ j ≤ 8 スライス 195 が出版済み族走査出力と (h,t,b,k) 双方向完全一致（j 別計数も一致）+ j=1 スライス 33 が FAMA-COVERAGE と一致 + 最小 k = 128 が K3448 の構造予測どおり h=127 に出現 + 決定性（乱数不使用）。実行環境リセット後の再生成で全数値が初回実行と完全一致したことも確認済み
---

## 概要

K3433 ROSTER-EXACT は名簿を h ∈ {4..120}（1831 witness）まで完全列挙した。
本項は同じ出版済み ksolve.js v2（無変更）の mscan を h ∈ {121..200} に
適用し、**完全名簿を h ∈ {4..200}・4653 witness に拡大する**。
mscan の各帯での完全性は K3432 CASEA-WINDOW（m < 2h²t/(t+h) の
m-scan は b について完全）により定理保証されるため、有限範囲では
あるが「完全列挙」の主張は証明付きである。

新規 2822 witness の全体が、出版済み全称定理 4 本
（K-PARAM・K-2ADIC・K-DIV-H・J-PARITY-NEC）を BigInt で違反 0 で満たし、
j ≤ 8 スライス 195 個は K3449 の族走査（独立経路）と (h,t,b,k) 双方向
完全一致する。j=1 の 33 個は FAMA-COVERAGE の h ∈ {121..200} 新
witness と完全一致する。

## 検証

- mscan: 80 帯・2822 witness・各帯 nHits ≥ 1（欠落帯 0）。
  h ∈ {2,3} は従来どおり空（DMIN-DICHOTOMY）。
- 定理回帰: nonIntK = 0・dualViol = 0（K-2ADIC）・hdivViol = 0
  （K-DIV-H）・necViol = 0（J-PARITY-NEC）。
- j 分布（新 2822）: j=1:33・j=2:29・j=3:34・j=4:46・j=5:11・j=6:11・
  j=7:10・j=8:21・j>8:2627。j 別計数は族走査の h ∈ {121..200} 帯計数
  と 1 個単位で一致。
- 族交叉: familyWitnesses = 195・mscanJ8Slice = 195・
  mscanNotInFamily = 0・familyNotInMscan = 0（双方向完全一致）。
- 極値: 最大 M ≈ 3.22e41・最大 k ≈ 7.69e15（ともに h=192）・
  最小 M = 8855457119041・最小 k = 128 = 127+1（h=127・j=1・
  (t,b) = (360, 8400)・Family A）。

## 未解決（次課題）

1. h > 200 の mscan 延長（完全名簿の継続拡大。帯あたり計算量は
   緩増）。
   → K3460 で進展: h ∈ {201..240} を完全走査し 1843 witness・欠落帯 0。
   名簿は h ∈ {4..240}・6496 witness に拡大。h > 240 が残課題。
2. j > 8・h > 200 の族構造と (h,j) 平面の被覆密度の漸近則
   （K3449 未解決 1・2 の続き）。
3. 新 witness 2822 個のうち j > 8 の 2627 個の族方程式による独立再現
   （J8-CROSS-EXACT の j > 8 版）。
4. 11×11 への接続の有無の記録（ witness 幾何と 11×11 探索の橋は
   依然 OPEN・verdicts 不消費）。

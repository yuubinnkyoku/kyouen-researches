---
id: K8304
title: "mult=105 初出 34,877,811,059,082,433、mult=140 初出 1,223,534,701,686,657 と mult 147/189/99 の不在拡張 (cofactor-filter engine v2、3重独立検証)"
kind: computation
status: computed
topics: [three-row-q4, mult, first-occurrence, absence-ladder, number-theory]
aliases: [mult105-mult140-first-occurrence, f2-frontier-cofactor-filter]
relations:
  - {type: extends, target: K8283, note: "不在ラダーの f=2 系フロンティア行 105/140/147/189/99 の更新 (ladder_table.txt in-place)。105/140 を FOUND に"}
  - {type: extends, target: K8278, note: "absence-ladder 表の行更新慣例の継続"}
  - {type: depends_on, target: K8269, note: "mult(s) = (D−S)/2 閉形式 (全称証明済み) が engine の判定基礎"}
  - {type: depends_on, target: K8270, note: "パターン被覆の考え方 (D=2M+S の因数分解パターンごとの全数列挙)。本項目は ordering-fold 上界による cofactor-filter で独立実装"}
  - {type: depends_on, target: K8277, note: "pell60: S=1 側は D=211/281/5·59/379/199 で全 mult に対し自明に閉じている (engine README の被覆論証)"}
artifacts:
  - {path: research/experiments/three-row-q4-cofactor-filter-20261231/README.md, role: experiment-kit, note: "手法 (ordering-fold 上界)・被覆論証・検証ゲートの正本"}
  - {path: research/experiments/three-row-q4-cofactor-filter-20261231/scripts/engine.js, role: code, note: "決定論的 engine v2 (selftest 35 checks)"}
  - {path: research/experiments/three-row-q4-cofactor-filter-20261231/scripts/verify_fo.js, role: code, note: "構成的 combo 検証ドライバ (BigInt、G1-G4 ゲート付き)"}
  - {path: research/experiments/three-row-q4-absence-ladder-20261231/output/ladder_table.txt, role: output, note: "ラダー表 5 行 (99/105/140/147/189) の更新後の状態"}
date: 2026-12-31
---

# mult=105・mult=140 の初出と mult 147/189/99 の不在拡張 (cofactor-filter v2)

## 命題 (有限計算)

3 行 q=4 固定幅ゲームの span s のうち、winning move 数 mult(s) = 105 となる
最小の s は **34,877,811,059,082,433** である
(s^2+8 = 3^2 · 17^6 · 97^4 · 137^2 · 3370034386513、D = 210、S = 0、
指数パターン {6,4,2,2})。mult=105 の span は 10^18 以下にちょうど 8 個。

mult(s) = 140 となる最小の s は **1,223,534,701,686,657** である
(s^2+8 = 17^6 · 41 · 97^4 · 51593 · 331190201、D = 280、S = 0、
指数パターン {6,4,1,1,1})。mult=140 の span は 10^18 以下に
ちょうど 1,182 個。

また、mult=147 は 10^20 以下、mult=189 は 10^17 以下、mult=99 は
10^18 以下に span を持たない (従来の不在境界 10^15 / 10^15 / 10^17 から更新)。

## 根拠

cofactor-filter engine v2 (ordering-fold) による完全列挙。各 mult M と
S 側ごとに D = 2M+S を因数分解して指数パターンを列挙し、各パターンで
最大指数側からタプルを列挙 (v2 ordering-fold 上界 q_k <=
(n / (prodSoFar · Rmin(k)))^(1/effExp(k))、n = cap^2+8)、2^ell 個の CRT
クラスを歩き、s^2+8 を完全素因数分解して閉形式 (K8269) で判定する。
被覆の健全性 (すべての hit が fold 上界を満たす最小タプルで覆われる)
は kit README と engine ヘッダの証明スケッチによる。S=1 側は
5 mult すべてで D が素数または p^59 > cap^2+8 で自明に閉じる。

実行統計: 85 グループ、655,271 タプル、4,869,044 候補、111,718 完全素因数分解、
1,190 ヒット、2 分 18 秒。決定論的 (byte-identical 再現 2 回、
sha256 70f96b10…)。

## 検証 (独立 3 経路 + ゲート)

1. engine 閉形式 (完全素因数分解から D, S を計算)。
2. Python/sympy factorint による独立因数分解と閉形式再計算 (両 winner で一致)。
3. 出版済み combo_verify.js spanCombosBig による構成的検証 (全 210/280
   コンボを構築し正準方程式 a2(s−a2) = 2a1(s−a1)+2 を BigInt で全解検査、
   hits = mult・selfConj = S・combos = D 一致。s > 2^53 のため BigInt
   ドライバで G1-G4 ゲートを実施)。
- 正コントロール 17/17 (出版済み初出を s0only モードで完全再現)、
  負コントロール 0 ヒット (105/140/147/189@1e15、99@1e14)。
- mult=99 の全 12 パターン (K_min = 10) を cap 10^18 で掃引しており、
  出版済み scan_10@1e17 の領域の上位集合。

## 昇格の経緯 (claim-first の記録)

1000z レーン (e68e5917) が「対象外・今後の課題」とした mult
{105, 140, 147, 189, 99} を、1132z レーン (9ae056cb、11:27:45Z) と
1135z レーン (6879d649、11:34:58Z) が独立に引き継いだ。1132z が
7 分先に宣言していたため、1135z は自レーンの結果 (本項目の全数値・
3 重検証済み) を kit と結果ログに交叉チェック資料として出版し、
K 項目採番と ladder_table.txt 行 (99/105/140/147/189) の更新権を
1132z に譲渡した (cofactor-filter kit README の scope-collision notice)。

1132z レーンは宣言 (11:27:45Z) 以降 2 時間 10 分以上 main に出版を
行っておらず (最終確認 2026-12-31T13:38Z、最新 commit 21a35637)、
1135z レーンが結果ログに記録した条件「1132z が沈黙し続けるなら次回実行が
claim 状況を再確認の上キットのエビデンスで昇格してよい」に従い、
本項目 (K8304) として昇格する。1132z レーン (またはその後続実行) が
whale2 全アンカー一般化の独立結果を後続出版する場合は、
AGENTS.md の「同じ命題は同じ K 項目を更新する」規約に従い本項目に
統合されたい (二重昇格しないこと)。1132z スコープのうち
scan_10@1e18 による mult 110/154/165/198 の不在拡張は本項目に
含まれず、引き続き 1132z 側に残る (ladder_table.txt の該当行は未更新)。

## 限界

- 有限計算であり、各 cap (10^18 / 10^20 / 10^17 / 10^18) を超える範囲に
  は何も主張しない。
- 1132z レーンの whale2 による独立交叉確認は本項目の出版時点で未完了。
- WIN/LOSS のゲーム論的意味は mult 閉形式 (K8269) に依存し、本項目は
  数論的計算の範囲に限る。

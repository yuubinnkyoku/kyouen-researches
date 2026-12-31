---
id: K8270
title: "3xM q=4 comp2: 強制mult値の初出マップ（f≤5達成可能性判定 2m 5-smooth ∨ 2m+1=3^a5^b、全強制multのp^6候補集合による網羅的初出探索 ≤1e13、21/28/42/44/56/63/84/168 を新規認定、51値 ≤1e13 不在証明）"
kind: proposition
status: proved
date: 2026-12-31
lanes: [fast-lane]
topics: [three-row-q4, comp2, mult-distribution, quadratic-field-zsqrt2, hensel-lifting, pollard-rho]
aliases: [forced mult first occurrence, mult achievability classification]
relations:
  - {type: depends_on, target: K8269, note: "mult(s)=(D−S)/2 閉形式とパターン分解 (D,S)=(2m,0)/(2m+1,1) を利用"}
  - {type: extends, target: K8269, note: "9e7 センサスで不在だった mult=11/14 の初出を 0130z 続きレーンが確定、本項は全強制multへ一般化"}
artifacts:
  - {path: research/experiments/three-row-q4-mult-first-occurrence-20261231/README.md, role: kit-readme-results}
  - {path: research/experiments/three-row-q4-mult-first-occurrence-20261231/scripts/first_occurrence.js, role: classifier-search-engine}
  - {path: research/experiments/three-row-q4-mult-first-occurrence-20261231/scripts/combo_verify.js, role: constructive-bigint-verifier}
  - {path: research/experiments/three-row-q4-mult-first-occurrence-20261231/scripts/crosscheck.js, role: cross-engine-gate}
  - {path: research/experiments/three-row-q4-mult-first-occurrence-20261231/output/results_summary.txt, role: consolidated-results}
  - {path: research/experiments/three-row-q4-mult-first-occurrence-20261231/output/forced_mults_200.txt, role: classification-m200}
  - {path: research/experiments/three-row-q4-mult-first-occurrence-20261231/output/search6_1e13_report.txt, role: search6-report}
  - {path: research/experiments/three-row-q4-mult-first-occurrence-20261231/output/search11_1e15_report.txt, role: search11-report}
  - {path: research/experiments/three-row-q4-mult-first-occurrence-20261231/output/winners_constructive.txt, role: winner-verification}
---

# K8270: 強制 mult 値の初出マップ（0200z fast lane）

## 主張（すべて有限完全列挙に基づく厳密結果; 全称文は列挙の網羅性証明込み）

**(1) 達成可能性判定（厳密・探索不要）** mult 値 m が「すべての split 指数
f ≤ 5」で実現可能 ⟺ (2m が 5-smooth) または (2m+1 = 3^a·5^b, a+b ≥ 1)。
理由: パターン {f_i} は因数 (f_i+1) ∈ {2,3,4,5,6} の積で D を与え、S=1 は
全 f_i 偶数（因数 ∈ {3,5}）と同値。D=2m が {2,3,4,5,6} の積 ⟺ 2m に 5 超
の素因数なし。D=2m+1 が {3,5} の積 ⟺ 2m+1 = 3^a 5^b。1..100 で 60 個、
1..200 で 145 個が強制（何らかの split 指数 f ≥ 6 を必要とする）。

**(2) 網羅的初出探索の原理** 強制 mult 値をもつ span s は必ずある split 素数
p ≡ 1 (8) の p^6 | s²+8 を持つ（パターンの max f ≥ 6）。ゆえに
p ≤ (Smax²+8)^{1/6} の全 split 素数について Hensel 根 r（r² ≡ −8 mod p^6）
から等差数列 s ≡ ±r (mod p^6) を列挙し、各候補の s²+8 を BigInt 完全因数
分解（1e5 まで試除 + Pollard-Brent rho + Miller-Rabin、積検証・残留類検証
込み）して K8269 閉形式で mult を計算すれば、Smax 以下の強制 mult span
全体の完全列挙になる（標本でない）。

**(3) 初出（構成的検証済み）** Smax = 1e13（split p ≤ 10^4、295 素数、
833003 候補、172831 span）で:

| mult | 初出 s | s²+8 の split 部分 | パターン |
|------|--------|--------------------|----------|
| 11 | 2,176,072,747,695 | 17^10 · 2348862564617 | {1,10} |
| 14 | 146,335,776 | 2^3·17^6·73·1519129 | {1,1,6} |
| 21 | 14,749,565,021 | 3^2·17^6·97^2·106433641 | {1,2,6} |
| 28 | 1,953,632,727 | 17^6·1153·2153·63697 | {1,1,1,6} |
| 42 | 158,512,925,985 | 17^6·41^2·569·1088318113 | {1,1,2,6} |
| 44 | 4,192,066,648,144 | 2^3·3^2·17^10·241·1049·478897 | {1,1,1,10} |
| 56 | 9,098,353,151 | 3^4·17^6·41·73·881·16057 | {1,1,1,1,6} |
| 63 | 1,065,169,016,901 | 17^2·41^6·137^2·44034689 | {1,2,2,6} |
| 84 | 90,831,182,509 | 3^2·17^6·193^2·409·641·3889 | {1,1,1,2,6} |
| 168 | 8,082,200,976,753 | 17^6·41·73^2·761·3257·4997281 | {1,1,1,1,2,6} |

mult=11 と 14 は 0130z 続きレーン（commit 25673f04）が先に認定（11 は
1e16 まで、14 は 1e11 まで完全）。本レーンは独立エンジンで両者を再現
（11 の公表 8 ヒット全てが本レーンの search11 dump と因数分解まで一致、
14 は 1e11 で 368 span 完全一致）し、残る 8 値（21,28,42,44,56,63,84,168）
を新規認定した。全勝者で構成的検証（Z[√2] コンボ窓システム、BigInt
ネイティブ化）: combos = D、hits = mult = (D−S)/2、selfConj = S、正準方程式
a2(s−a2) = 2a1(s−a1)+2 を各解で BigInt 直接検証、解はすべて相異なる。

**(4) 不在証明** 強制 mult 値のうち 1e13 まで現れないもの: 51 個 (≤100)、
135 個 (≤200)。最小の未出現 mult は引き続き 17（不在 bound が 9e7 の
非対抗から 1e13 の認定済みに強化）。

**(5) 構造観察（有限データからの、全称主張なし）** 初出勝者 10 個中 9 個が
17^6 または 17^10 を含む（63 は 41^6）。17 は最小 split 素数 (17^6 = 2.4e7)
で進行密度が他より 1 桁以上高いため。mult=11 は 1e15 以下では 17^10 の
2 つの等差数列上にほぼ全て乗る（p^10 ≤ 1e15 となる split 素数は 17 のみ）。

## 検証ゲート（すべて PASS）

- G1: 独立系（K8269 ルート篩センサスエンジン）と s ≤ 1e5 全数で因数分解
  リスト完全一致、[1e5,1e6] のランダム 3000 点で mult 一致、1e6 センサス
  集計 (T=247880, N=130262) 一致。
- G2: Hensel 進行集合 vs 直接スキャン (p,k)=(17,3),(41,3),(17,4),(89,2)
  3e6 以下で集合として完全一致; 根の検証 8 素数 × k ∈ {1,2,3,6,10}。
- G3: 既知 9 span（3, 63, 915, 48, 309, 14487, 2248083, 73923069,
  63977712）で構成系が公表解集合（915 → (58,126),(72,161),(128,369) 等）
  を再現。
- G4: 勝者 10 個の構成的検証（上記）。

## エラータム

- census_9e7.txt の mult=14 パターン誤り（p²q⁶ → 正しくは {1,13},{3,6},
  {1,1,6},{27},{28}）は 0130z 続きレーンが修正済み（本レーンも分類器で
  独立確認）。
- 0200z 宣言ファイル scope (d) 中の「10@2248083 がまさに {2,6} パターン」
  は誤り: 2248083²+8 = 17⁴·113·535489（パターン {4,1,1}, D=20, S=0,
  mult=10）。{2,6}（D=21, S=1, mult=10）は別の s で初出。宣言ファイルは
  慣例により編集せず本 item で訂正記録とする。

## 未解決（次の課題）

- mult=17 の初出（K_min=6、パターン {4,6} が最有力: p^6·q^4 | s²+8）。
  1e13 まで不在。1e14 以上は survivors が ~1.7M 件となり本エンジンでは
  ~15 分強、1e15 は ~2.5 時間で到達可能（rho コスト直線的）。
- 残り 51 強制値 (≤100) の初出、および非強制値の真の初出（センサス
  延長別レーン）。
- 宣言 scope (e)（s 側双対ルートの C_G 閉形式と E[D|span] 計装）は本
  セッションでは未着手（次ラウンド候補）。
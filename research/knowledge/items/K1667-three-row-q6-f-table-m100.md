---
id: K1667
title: "3×m・q=6 行フル極大個数 F(m) の m=17..100 拡張(全84点・BigInt 厳密・IE クラスター展開) — m≥9 は全極大総数(K0070)。代表値 F(20)=3.69×10¹²・F(50)=9.51×10¹⁸・F(100)=4.267×10²³。欠損率は第1次項 N·8000/(m³(m−1)³) で m=100 に 99.999%(δ=Θ(m⁻⁴) 観測)、|T|≥5 の IE 項は m ≤ 100 で不在"
kind: computation
date: 2026-12-04
experiment: research/experiments/three-row-q6-f-table-20261204/
topics: [rectangles, maximal-safe, variants]
aliases: [3xm q6 F table, 行フル計数拡張, IE クラスター展開, 欠損率第1次一致]
relations:
- type: extends
  target: K1658
  note: "K1658 の 3×m q=6 行フル計数 m=5..16 を m=100 まで拡張(全12点を再現)。漸近 F ~ C(m,5)³ の欠損率を定量化し、census 由来の円数 N(m) ~ 0.47m² により一般上界 O(m⁻³) を δ=Θ(m⁻⁴) に精密化(観測)"
- type: depends_on
  target: K0070
  note: "m ≥ 9 の全極大=行フル15石(証明済)により新規84点は全極大総数"
- type: depends_on
  target: K1664
  note: "円カタログはコードタプル定理による生成(w=3 タイプリスト C ≤ 250 完全)"
- type: supports
  target: K1665
  note: "w=3 census タイプリストの m ≤ 100 での応用(新タイプ到着 m=20,22,25,34,... が N(m) の段差として F に反映)"
artifacts:
- path: research/experiments/three-row-q6-f-table-20261204/README.md
  role: source
  note: "方法(IE クラスター展開・プール完備性)・検証スタック・代表値表・欠損率表・範囲限界"
- path: research/experiments/three-row-q6-f-table-20261204/scripts/count_ie_3xm_q6.js
  role: verifier
  note: "本計算(プール完備 IE DFS・BigInt)。m=100 で 25.5 秒"
- path: research/experiments/three-row-q6-f-table-20261204/scripts/count_ie_naive.js
  role: verifier
  note: "プールなし自明完備実装(m=17..40 の交叉検証で全一致)"
- path: research/experiments/three-row-q6-f-table-20261204/scripts/brute_3xm_q6.js
  role: verifier
  note: "配置空間直接全列挙(m=5..9 の対照)"
- path: research/experiments/three-row-q6-f-table-20261204/output/f3xm_q6_m5_100.json
  role: data
  note: "全96点(m=5..100)の F・N・欠損率・対照結果の統合 JSON"
- path: research/experiments/three-row-q6-f-table-20261204/output/crosscheck_naive_m17_40.json
  role: data
  note: "素朴 IE との交叉検証(24点全一致・レベル計数も一致)"
- path: research/experiments/three-row-q6-f-table-20261204/output/brute_3xm_q6_m5_9.json
  role: data
  note: "総当たり対照(5点全一致)"
status: computed
---

# 3×m・q=6 行フル極大個数 F(m) の m=17..100 拡張

## 主張(有限計算)

1. **F(3,6,m) を m=5..100 の全 96 点で厳密決定**(BigInt)。m=17..100 の
   84 点が新規。m ≥ 9 は K0070(証明済)により全極大が行フル 15 石なので、
   **新規84点は全て 3×m・q=6 の極大安全配置の総数**。
   代表値: F(17)=232,452,116,670、F(20)=3,689,928,940,928、
   F(25)=149,320,722,376,813、F(30)=2,887,752,713,837,340、
   F(40)=284,703,836,884,149,668、F(50)=9,508,769,749,949,576,760、
   F(60)=162,884,273,004,183,304,024、F(80)=13,892,645,723,678,776,382,272、
   F(100)=426,737,713,083,672,371,926,032。
2. **欠損率の定量化**: δ(m) = 1 − F/C(m,5)³ は第1次 IE 項
   δ₁(m) = N(m)·[20/(m(m−1))]³ で支配され、比 δ/δ₁ は
   m=16: 0.99258、m=30: 0.99923、m=60: 0.99994、**m=100: 0.999992**。
   2次以上(ペア・トリプル・クアッド)の寄与はほぼ相殺。
   タイプ密度 0.47/B(線形、K1665)より N(m) ~ 0.47m² と観測され、
   δ(m) = Θ(m⁻⁴): K1658 の一般上界 O(m^{3−q}) = O(m⁻³) を一桁改善。
3. **IE 構造**: 寄与する円部分集合は |T| ≤ 4(m ≤ 100)。|T|=5 は
   m ≤ 40 では素朴全走査でも不在、m=41..100 はプール版による。
   m=100 で N=2220 円・ノード約 680万(単 2220・対 2,463,090・
   triple 4,321,196・quad 768)。

## 方法(IE クラスター展開)

F(m) = Σ_T (−1)^|T| Π_r C(m−u_r(T), 5−u_r(T))、u_r(T) ≤ 5 の T のみ寄与。
円をインデックス昇順に加える DFS で、budget_r = 5−u_r の最小行について
接触リスト(budget 1)/内接リスト(budget 0)から候補プールを生成(完備性は
「有効な次円は当該行で U_r に必ず触れる/内接する」による)。
K1658 の行ごとカウントベクトル法(C(m,5) 列挙)は m=20 で既に
pair ループが支配的となりスケールしないため、円側 IE に転換した。

## 根拠(検証スタック、全 PASS)

- **公開値対照**: m=5..16 全12点が K1658 と厳密一致。
- **素朴 IE 対照**: プールなし全候補走査(自明に完備)が m=17..40 全24点で
  F 値・レベル計数とも一致。プール論理は m 非依存。
- **総当たり対照**: 配置空間直接全列挙(C(m,5)³)が m=5..9 全5点で一致。
- **カタログ**: コードタプル生成カタログは from-scratch 幾何列挙と
  集合レベルで一致済み(K1665 の検証スタック、m ≤ 16)+ タイプリストは
  C ≤ 250 で完全(m ≤ 251 まで有効)。

## 範囲と限界

- m ≤ 100。タイプリストの有効範囲は m ≤ 251 で、計算時間は m=100 の
  25.5 秒から m² 程度で増加するため m=200 程度まで拡張可能(未実施)。
- δ = Θ(m⁻⁴) の指数はタイプ密度の線形性(観測)に依存し、全称主張ではない。
- q=4・q=5 の 3×m 拡張は本方法では直接扱えない(安全条件が
  |C∩E| ≥ n_C−(q−1) の多値閾値になり IE の積構造が壊れる)。
- 11×11 への直接の影響なし。

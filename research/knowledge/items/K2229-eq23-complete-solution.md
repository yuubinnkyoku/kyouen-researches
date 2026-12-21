---
id: K2229
title: "一般化 Ramanujan–Nagell 方程式 x²+7 = 23·2^c の完全解（全称・紙証明+有限完全機械走査）: 整数解は (x, c) ∈ {(±4, 0), (±19, 4), (±27, 5)} のみ。Q(√−7) の UFD（h(−7)=1・O_K=Z[ω]・2=ωω̄・23=ρρ̄・ρ=4+√−7）で c ≥ 3 の解を y=(x+√−7)/2（ω-係数ちょうど1）の因数分解に還元すると、パリティ補題（min(v_ω, v_ω̄)=0・2の部分は純冪）により解は2つの線形漸化式列 q_d（ρω^d の ω-係数）・t_d（ρω̄^d）の ±1 ヒットに特徴付けられる（d=c−2）。mod 2^K（K=26・28）の有限完全走査でヒット位置は「d=2 または奇数類 δ=530211 (mod 2^{K−2})」（q族）・「d=3 または 1-mod-4 類 η=12664569」（t族）に絞られ、奇素数 m=11（q族 pass {2,8} 全て偶数・周期10）と m=29（t族 pass {3}・3 mod 4・周期28）の合同で類が全killされ d=2・d=3 のみが残る。2実装（JS前方走査・Python行列累乗）交叉・K2223 の survivor 候補 D=2^a·23 は k∈{12,16} のみ（両方 budget-0 族外）で、K2223 の budget-0 kill が全 k で無条件に閉じた"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-eq23-complete-0300z-20261213/
topics: [counting-bounds, verification, parabola]
aliases:
- complete solution of the generalized Ramanujan-Nagell equation x^2+7 = 23*2^c
- UFD reduction in Q(sqrt(-7)): solutions biject with +-1 hits of the omega-coefficient sequences q_d and t_d
- parity lemma min(v_omega, v_omegabar) = 0 forces a pure 2-power times rho or rhobar
- two-adic plus odd-prime kill of both hit families (m=11 for q, m=29 for t)
relations:
- type: extends
  target: K2223
  note: "K2223 の明示的残課題「k > 2^200 の全称には x²+7 = 23·2^c の完全解が必要」を閉じた。survivor 方程式 D = 2^a·23 ⟺ (2k−5)²+7 = 23·2^{a+2} の解は k ∈ {12, 16} のみ（2k−5 奇 ⟹ 2k−5 ∈ {±19, ±27}）で、いずれも k ≢ 1 (mod 4) = budget-0 族外。よって K2223 の budget-0 kill は全 k ≥ 9 で無条件（0200z survivor_scan 10⁸・eq23_scan c≤400 の数値結果の厳密版）"
artifacts:
- path: research/experiments/parabola-eq23-complete-0300z-20261213/README.md
  role: proof
  note: "主定理の完全証明: §2 UFD還元（単元・ノルム・付値・パリティ補題・共役対称性で F1/F2 両族に帰着）・§3 2進構造+奇素数kill（m=11・m=29）・§4 budget-0 への帰結・§6 エピステミクス"
- path: research/experiments/parabola-eq23-complete-0300z-20261213/scripts/certificate.mjs
  role: verifier
  note: "主証明書（JS・スカラー漸化式+Z[ω] 元表現の双方・正規化済み）: K=26 全20 check PASS。v1 の JS % 負符号バグは修正・開示済み"
- path: research/experiments/parabola-eq23-complete-0300z-20261213/scripts/cert28_fast.mjs
  role: verifier
  note: "K=28 追試（第3系統・行列累乗 BigInt + 窓走査）: 核心12 check PASS。δ₂₈ = 530211（K 非依存）・η₂₈ = 62996217 ≡ η₂₆ (mod 2^24)（2進一貫性）。v1 の Number 精度バグ（行列積が 2^56 > 2^53）は BigInt 化で修正・開示済み"
- path: research/experiments/parabola-eq23-complete-0300z-20261213/scripts/indep_certificate.py
  role: verifier
  note: "独立系統（Python・行列累乗で状態を直接計算・native int・記号 Z[ω] 演算で閉形式・x 復元・還元全単射 c≤600・exact scan d≤20000）: 全30 check PASS・δ・η・pass 集合が JS と完全一致"
- path: research/experiments/parabola-eq23-complete-0300z-20261213/scripts/twoadic.mjs
  role: analysis
  note: "2進構造の先行探索（k=3..22 両族）: preperiod σ=k・周期 2^{k−2}・窓内ヒット1個・preperiod ヒットは真の解のみ。観察として記録（本項の証明は任意固定 K で閉じるためこの一般則に依存しない）"
- path: research/experiments/parabola-eq23-complete-0300z-20261213/scripts/passsets.mjs
  role: analysis
  note: "61 奇素数 × 2族の pass 集合走査: m=11（q）・m=29（t）の選択根拠と代替 kill 素数（q: 43, 53, 67, 113）の記録"
- path: research/experiments/parabola-eq23-complete-0300z-20261213/scripts/seqs.mjs
  role: analysis
  note: "q/t 列の BigInt 基本ライブラリ（閉形式・厳密解・二分平方根）"
- path: research/experiments/parabola-eq23-complete-0300z-20261213/scripts/reduce_check.mjs
  role: verifier
  note: "還元全単射（c ≤ 600 双方向）・Lucas 恒等式（q_d=3U_d+2U_{d+1}・t_d=−(3U_d+4U_{d−1})）・ヒットからの x 復元の直接検証"
- path: research/experiments/parabola-eq23-complete-0300z-thirdparty-xcheck-0434z-20261213/README.md
  role: verifier
  note: "第4系統第三者検証（0434z・出版テキストのみから独立実装・キットコード不使用）: 全37 check PASS（XCHECK-0434Z-EQ23）。偽アラーム2件（naive純周期性・検証側ノルム形式バグ）の解消経緯も開示。preperiod構成（det=2でd=0からの純周期は偽・state(K)基準が正しい）を独立確認"
scope: "指数ディオファントス方程式 x²+7 = 23·2^c（c ≥ 0・x 整数）の完全解（全称・証明）。帰結として放物線零和盤の budget-0 盤（k ≡ 1 mod 4）の survivor 候補 D = 2^a·23 が全 k で不存在となり、K2223 の budget-0 kill の量化範囲から k ≲ 2^200 の上限が撤廃される"
evidence: "紙証明: (1) x 偶 ⟹ c=0 ⟹ x=±4（mod 4）。(2) c ≥ 3 ⟹ x 奇 ⟹ y=(x+√−7)/2 ∈ O_K=Z[ω]（ω-係数 1・N(y)=23·2^{c−2}）。UFD（h(−7)=1）と付値追跡（π₇ 不在・v_ρ+v_ρ̄=1・v_ω+v_ω̄=c−2）で y=±ω^{a'}ω̄^{b'}ρ^{ε}ρ̄^{1−ε}、パリティ補題（m=min(a',b')≥1 なら ω-係数が偶数になり矛盾）で m=0 ⟹ 2の部分は純冪。共役対称性（x↔−x・ρ↔ρ̄・ω↔ω̄）で F1: q_d=±1（ρω^d=p_d+q_dω・x=±(2p_d+q_d)）か F2: t_d=±1（ρω̄^d・x=±(2s_d+t_d)）に帰着（d=c−2）。(3) 機械（有限完全・2実装）: mod 2^K（K=26・28）で q_d≡±1 ⟹ d∈{2}∪{δ mod 2^{K−2}}（δ=530211 奇）・t_d≡±1 ⟹ d∈{3}∪{η mod 2^{K−2}}（η=12664569≡1 mod 4）。mod 11（周期10・pass {2,8} 全て偶数）で q_d=±1 ⟹ d 偶 → δ類（奇）矛盾 → d=2 → x=±19・c=4。mod 29（周期28・pass {3}≡3 mod 4）で t_d=±1 ⟹ d≡3 mod 4 → η類（1 mod 4）矛盾 → d=3 → x=±27・c=5。c=1,2 は直接非解。機械部分の全称還元は前方決定性で厳密"
solution:
  board: 指数ディオファントス方程式 x²+7 = 23·2^c（放物線零和盤 budget-0 survivor 方程式の母体）
  level: strong
  outcome: proved
  classification: [counting-bounds]
  coverage: "全 (x, c) ∈ Z × Z_{≥0}（上限なし）。解は (±4,0), (±19,4), (±27,5) の6点"
  conditions: 標準の整数解定義。UFD 還元は古典的 h(−7)=1（Heegner 数 7）に依存
  verification: [mathematical-proof, machine-check]
  certificate: §2 UFD還元+パリティ補題（紙）・§3 2^K 構造+奇素数kill（有限完全走査・前方決定性）・3実装（JS前方走査・JS行列累乗・Python 行列累乗）交叉・K=26/28 二重確認（δ₂₈=530211・η₂₈=62996217≡η₂₆ mod 2^24）
  independent_check: "Python indep_certificate.py（行列累乗・記号 Z[ω]・native int）が JS certificate.mjs と全数値一致。q_d/t_d の exact scan（d≤20000）でも |値|=1 は d=2/3 のみ。0200z survivor_scan（k≤10⁸・0件）・eq23_scan（c≤400）と整合。第4系統（0434z xcheck_eq23.py・出版キットコード不使用の独立再実装: 行列累乗+2^24+26直接走査+Z[ω]ペア演算）全37 check PASS（XCHECK-0434Z-EQ23）: preperiod [0,K)={2}/{3}・state(K)=state(K+2^{K−2})（K=26/28両族）・cycle窓ヒット1個（δ=530211/η=12664569・η₂₈=62996217≡η₂₆ mod 2^24）・mod 11 pass {2,8}全偶数(周期10)・mod 29 pass {3}≡3 mod 4(周期28)・パリティ補題中核（ω^aω̄^bρ^ερ̄^{1−ε}のω係数偶数・ノルム2^{a+b}·23）・c≤200総当たり6解・exact d≤2000・state(28)=[6469,268360583]アンカー一致。naive純周期性（d=0から）はdet=2で偽・出版のpreperiod構成を第4系統からも確認"
  note: "K2223 budget-0 kill の k 上限（≲2^200）が撤廃され全 k ≥ 9（k ≡ 1 mod 4）で無条件に。k=5 n=7 は K2223 の完全列挙で既に処理済み。2進構造（preperiod=k・周期 2^{k−2}）の一般則は有限kの観察として記録（証明は任意固定 K で完結するため非依存）"
---

# K2229: x² + 7 = 23·2^c の完全解

## 1. 主定理

x² + 7 = 23·2^c（c ≥ 0）の整数解は (x, c) ∈ {(±4, 0), (±19, 4), (±27, 5)}
にちょうど一致する。

## 2. 証明の構成

1. **x 偶 ⟹ c = 0 ⟹ x = ±4**（23·2^c ≡ 3 mod 4 ⟺ c = 0）。
2. **c ≥ 3 ⟹ x 奇**（x² ≡ 1 mod 8）。Q(√−7) の UFD（h(−7) = 1・
   O_K = Z[ω]・ωω̄ = 2・23 = ρρ̄・単元 ±1）で y = (x+√−7)/2
   （ω-係数ちょうど 1・N(y) = 23·2^{c−2}）を因数分解:
   付値追跡（v_{π₇}(y) = 0・v_ρ(y)+v_ρ̄(y) = 1・v_ω(y)+v_ω̄(y) = c−2）と
   **パリティ補題**（min(v_ω, v_ω̄) ≥ 1 なら ω-係数が偶数になり矛盾 ⟹
   min = 0・2の部分は純冪）により、解は共役対称性（x ↔ −x）を除き
   **F1: q_d = ±1**（ρω^d = p_d + q_dω・x = ±(2p_d+q_d)）または
   **F2: t_d = ±1**（ρω̄^d = s_d + t_dω・x = ±(2s_d+t_d)）（d = c−2）に
   特徴付けられる。q: 2, 5, 1, −9, −11, 7, …・t: 2, −3, −7, −1, 13, …
   （u_{d+2} = u_{d+1} − 2u_d）。
3. **機械（有限完全）**: mod 2^K（K=26・28・2実装）で
   q_d ≡ ±1 ⟹ d ∈ {2} ∪ {δ = 530211 (mod 2^{K−2})}（類は全て奇数）、
   t_d ≡ ±1 ⟹ d ∈ {3} ∪ {η = 12664569 (mod 2^{K−2})}（類は全て ≡ 1 mod 4）。
   mod 11（pass 剰余 {2, 8}・全て偶数・周期 10）で q_d = ±1 ⟹ d 偶 →
   δ 類は矛盾 → d = 2 → x = ±19・c = 4。
   mod 29（pass 剰余 {3}・≡ 3 mod 4・周期 28）で t_d = ±1 ⟹ d ≡ 3 mod 4 →
   η 類は矛盾 → d = 3 → x = ±27・c = 5。
4. c = 1, 2 は直接非解。∎

還元の全単射性・閉形式・x 復元は c ≤ 600（双方向）・d ≤ 300（閉形式）・
d ≤ 20000（exact）で機械確認済み（主張の担保は証明側）。

## 3. budget-0 盤への帰結

D = k²−5k+8 = 2^a·23 ⟺ (2k−5)² + 7 = 23·2^{a+2}。2k−5 奇 ⟹
2k−5 ∈ {±19, ±27} ⟹ **k ∈ {12, 16}**（いずれも k ≢ 1 mod 4 = budget-0
族外）。よって **budget-0 survivor は全 k で存在せず、K2223 の kill は
k ≡ 1 (mod 4)、k ≥ 9 について上限なしで無条件**。

## 4. エピステミクス

- §2 は紙証明（初等・古典的 h(−7)=1 を使用）。
- §3 の mod 2^K / 奇素数走査は有限完全機械走査（前方決定性により全称 d
  への還元は厳密）。2実装（JS前方走査+正規化・Python 行列累乗+native int）
  交叉・K=26/28 二重確認・δ の K 非依存性（2進一貫性）確認済み。
- 第4系統（0434z xcheck_eq23.py・行列累乗+直接走査+Z[ω]ペア演算・出版キット
  コード不使用）: 全37 check PASS（XCHECK-0434Z-EQ23）。state(28)=[6469,
  268360583] アンカー一致。naive な「d=0からの純周期 2^{K−2}」は det=2 ゆえ
  偽であり、preperiod [0,K) + state(K) 基準の周期性が正しい構成であることを
  独立実装からも確認（初回パスの偽アラーム2件は検証側の誤りと特定・開示）。
- twoadic.mjs の一般則（σ = k・周期 2^{k−2}）は k ≤ 22 の観察として記録。
  証明は任意の固定 K で閉じるため非依存。
- 開示: certificate.mjs v1 の JS `%` 負符号表現バグ（偽 FAIL 3件・
  正規化で修正）。詳細はキット README §6。

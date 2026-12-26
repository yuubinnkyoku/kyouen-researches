---
id: K3453
title: "TB-EXACT（全称・p 進精確恒等式: h | m なる MN-解で v_p(tb) = v_p(h) + v_p(σ) − v_p(2h−σ) + v_p(t+b−σ+h)・(C) 恒等式 g·tb = σh(t+b−σ+h) の p 進読み）+ EXACT-FAIL（全称・p^a ∥ h で p^a ∤ tb ⟺ v_p(2h−σ) > v_p(σ) + v_p(t+b−σ+h)）+ FAIL-LOCUS（全称・h | tb の失敗は p 奇なら p^a | σ・p=2 なら 2^(a+1) | σ を要求）+ AUTO-DIV（全称・locus 空なら d = h が自動・GCD-SIGMA より強い強制例 (h,σ)=(8,12) で d=8 ちょうど）+ DOMINANCE-DECOMP（有限・h=2..200: d=h 支配 93.64% = 100% − 19.0% × 33.5% の完全局所化・K3450 open 1『e≥2 でも h₁=1 が 94.0%』に回答）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- gcd
- p-adic-valuation
- divisor-function
aliases:
- TB-EXACT (proved, universal): h | m（m = hσ・Case A で g = 2h−σ ≥ 1）を満たす任意の MN-解（正準・den<0・積分性・原始性を問わない）に対し、任意の素数 p で v_p(tb) = v_p(h) + v_p(σ) − v_p(2h−σ) + v_p(t+b−σ+h) が成立する。(C) 恒等式 g·tb = σh(t+b−σ+h) の両辺の p 進付値。t+b−σ+h ≠ 0 は g·tb > 0 から自動。機械検証: 正準 h=2..200 の 45,634 解・h=2..500 の 241,382 解・PNEG h≤500 の 312 解・h≤1000 の 1,079 解すべてで違反 0（全行 BigInt MN 再検証）。
- EXACT-FAIL (proved, universal): p^a ∥ h のとき p^a ∤ tb ⟺ v_p(2h−σ) > v_p(σ) + v_p(t+b−σ+h)。h | tb の失敗は「σ が 2h を超える p 濃度で合同（v_p(2h−σ) > v_p(σ)）かつ補償項 t+b−σ+h がその差を埋めない」場合に限る。機械検証: 両方向とも全母集団で違反 0。
- FAIL-LOCUS (proved, universal): p^a ∥ h で p^a ∤ tb なら、p 奇のとき p^a | σ、p = 2 のとき 2^(a+1) | σ。すなわち h | tb の失敗には h のその素数の全べき割り切り（p=2 はさらに 1 べき多い）が必須。証明: p 奇・v_p(σ) < a なら v_p(2h) = a > v_p(σ) ⟹ v_p(2h−σ) = v_p(σ) で EXACT-FAIL 不成立。p=2・v_2(σ) ≤ a なら v_2(2h−σ) = a ≤ v_2(σ) + v_2(t+b−σ+h) が常に成立（v_2(σ)=a のとき 2h−σ = 2^a(2u−s)・s 奇 ⟹ v_2 = a）。機械検証: d < h の全例外（h=2..200 で 2,903・h=2..500 で 19,923）で違反 0。正準母集団では S = t+b−σ+h が偶数（t ≡ b・σ 偶・h 偶）のため p=2 の失敗はさらに v_2(g) − v_2(σ) ≥ 2 を要求する（実測 1,537/1,537・分布 {2:926, 3:470, 4:115, 5:25, 6:1}）。
- AUTO-DIV (proved, universal corollary): どの p | h も FAIL-LOCUS の条件を満たさないなら h | tb（gcd(tb,h) = h）が自動。GCD-SIGMA (K3450) の系 (a)（gcd(σ,h)=1 ⟹ d=h）と σ=h 族の M-H2-EXACT（v_p(2h−σ) = v_p(σ) で自動）を構造的に復元し、GCD-SIGMA より強い: GCD-SIGMA は d ∈ {(h/e)j : j | e} しか絞らないが、AUTO-DIV は (h,σ)=(8,12)（e=4・GCD-SIGMA は d ∈ {2,4,8} を許す）で d=8 ちょうど、(4,6)・(6,10)（e=2・d ∈ {2,h} を許す）で d=h を強制する（実測: 8+4+4 解すべて一致）。h=2..120 で e ≥ 2 かつ locus 空の解は 6,599 個（e=1 経路では到達できない AUTO-DIV 適用例）。
- DOMINANCE-DECOMP (computed, h=2..200): K3450 open 1（e ≥ 2 でも h₁ = 1 が 94.0%）への定量回答。失敗（d < h・2,903 個）はすべて合同可能類 M = {∃p: locus ∧ v_p(2h−σ) > v_p(σ)}（8,665 個・19.0%）内で、類内失敗率 33.5%（残り 5,762 個は補償項が救う）。locus 空類 19,036 個（41.7%）は 0/19,036 で失敗なし。全体失敗率 6.36% = 19.0% × 33.5%。失敗素数分布: 2 (1,537)・3 (978)・5 (288)・7 (107)・11 (3)。(h,σ) ペア単位: 解を持つ 5,117 ペア中 locus 非空 2,390・合同可能 984・実際に失敗するのは 539 ペア。h=2..500 拡張でも同一構造（T=241,382・locus 空 86,710 で失敗 0・M=53,878・Mfail=19,923）。
relations:
- type: resolves
  target: K3450
  note: K3450 open question 1（e ≥ 2 でも h₁ = 1 が 94.0% を占める理由の理論化）に回答。失敗には (i) p^a | σ（p 奇）/ 2^(a+1) | σ（p=2）の全べき割り切り、(ii) v_p(2h−σ) > v_p(σ) の高次合同、(iii) 解が補償類 v_p(t+b−σ+h) ≥ v_p(2h−σ) − v_p(σ) を外れることの 3 条件の積が必要で、e ≥ 2（p | σ）は (i) の必要条件に過ぎない
- type: extends
  target: K3443
  note: GCD-REFINE（h/gcd(tb,h) | σ）は TB-EXACT から導出できる（失敗素数 p では p^a | σ なので h/gcd(tb,h) = ∏ p^{min(a,δ_p)} | e | σ）。(C) 恒等式の p 進精確版として GCD-REFINE/GCD-SIGMA チェーン全体を一本化
- type: related
  target: K3439
  note: σ=h 族（547 解・h=2..200）は v_p(2h−σ) = v_p(σ) で AUTO-DIV の自動側に入り M-H2-EXACT（gcd(tb,h)=h ちょうど）を構造的に復元
artifacts:
- path: research/experiments/r2div-census-1115z-20261226/README.md
  role: experiment-report
  note: TB-EXACT セクション（証明・定量分解・検証）を追記
- path: research/experiments/r2div-census-1115z-20261226/scripts/tbexact.js
  role: verification
  note: TB-EXACT/EXACT-FAIL/FAIL-LOCUS/AUTO-DIV 検証器（正準 census を約数・合同ステップ列挙・全行 BigInt MN 再検証・PNEG 行検証込み・決定的）
- path: research/experiments/r2div-census-1115z-20261226/outputs/tbexact-2-200.json
  role: data
  note: h=2..200 正準 45,634 解（K3440 出版値と一致）+ PNEG 312 解の全違反 0 と定量分解
- path: research/experiments/r2div-census-1115z-20261226/outputs/tbexact-2-500.json
  role: data
  note: h=2..500 正準 241,382 解 + PNEG h≤1000 の 1,079 解の拡張検証（全違反 0）
- path: research/experiments/r2div-census-1115z-20261226/MANIFEST-sha256
  role: manifest
  note: K3453 追加分 4 ファイルを含む更新版
scope: TB-EXACT/EXACT-FAIL/FAIL-LOCUS/AUTO-DIV は手証明（全称・(C) 恒等式の p 進読みと初等付値論議論のみ・CASEB-EMPTY に依存しない・母集団は h | m かつ Case A（g ≥ 1）の MN-解全般）。DOMINANCE-DECOMP の統計は有限計算（h=2..200・h=2..500）であって支配率の漸近論ではない（失敗の完全局所化という構造主張は全称）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は repo checkout なしのため未実施
evidence: 手証明 4 本（TB-EXACT・EXACT-FAIL・FAIL-LOCUS・AUTO-DIV・すべて全称・p 進付値の初等計算）+ 機械検証（正準 h=2..200 の 45,634 解 = K3440 r2count-2-200 出版値・h=2..500 の 241,382 解・PNEG h≤500 の 312 解・h≤1000 の 1,079 解で恒等式・⟺・locus・AUTO-DIV の違反すべて 0・全行 BigInt MN 再検証・(h/d) | e も違反 0・決定的・byte-identical 再現）
---

# K3453: TB-EXACT（p 進精確恒等式）と h | tb 失敗の完全局所化

## 概要

K3450 GCD-DOMINANCE が残した未解決（gcd(tb,h) = h が 93.6% を
占める理由・e ≥ 2 でも h₁ = 1 が 94.0%）を (C) 恒等式
g·tb = σh(t+b−σ+h) の p 進読みで完全に解決した。
h | tb が失敗するのは「σ が h の素数べき構造を丸ごと割り切り
（p 奇: p^a | σ / p=2: 2^{a+1} | σ）」「2h ≡ σ (mod p^{v_p(σ)+1})」
「解が補償類を外れる」の 3 条件が同時に成立する場合のみで、
各条件が母集団を順に 58.3% → 19.0% → 6.36% に絞り込む。

## 意義

- GCD-REFINE (K3443)・GCD-SIGMA (K3450) チェーンが一本の
  精確恒等式から導出できるようになり、gcd 構造の理論が完結した。
- AUTO-DIV は GCD-SIGMA より強い予測（d の値を一意に強制する
  (h,σ) が存在）を与え、実測で確認された。
- 失敗素数の分布（2・3・5・7・11 に集中）が locus 条件の
  構造的帰結として説明される。

## 未解決（次課題）

1. 合同可能類内の失敗率 33.5%（補償項 v_p(t+b−σ+h) の分布）の
   更なる理論化。
2. PNEG 側の失敗（h≤1000 で 353/1,079）の素数構造の詳細。

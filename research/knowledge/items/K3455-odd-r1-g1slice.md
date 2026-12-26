---
id: K3455
title: "ODD-R1-EXCLUSION（全称・奇数σ の root-2 積分 MN-解は root-1 積分になり得ない: 2h ∤ tb+h²−m の v₂ 論証・v₂(tb) = v₂(h)+v₂(S) ≥ v₂(h)+1 > v₂(h) = v₂(hk) で付値不等 ⟹ v₂(tb−hk) = v₂(h)）+ ODD-R2ONLY（全称系・奇数σ 母集団はすべて root-2-only・witness 側への二重排除が全称的に確定）+ G1-SLICE（全称・σ=2h−1 スライス den>0 解数の完全閉形式 N(h) = 0（h 奇）/ d(h/2^v₂(h))·d(2h−1)·d(2h²−2h+1)（h 偶）・奇数メンバー計数・floor(d(C)/2) の過大計数は 2 冪分割によるものと特定）+ G1-NONEMPTY（全称系・すべての偶数 h ≥ 2 がこのスライスだけで ≥ 4 解）+ 検証（3 方式一致 h ≤ 1000 全 500 偶数帯・総 38,486 解・root-1 ヒット 0/313,092+0/214）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- divisor-function
- parity
- p-adic-valuation
- census
aliases:
- ODD-R1-EXCLUSION (proved, universal): 奇数 σ の root-2 積分 MN-解（h 偶が ODD-H-EXCLUSION で強制）は root-1 積分（2h | tb+h²−m = tb−hk・k = σ−h）を満たさない。証明: t+b 奇（root-2）・k 奇 ⟹ S = t+b−k 偶。(C) g·tb = σhS で g・σ 奇 ⟹ v₂(tb) = v₂(h)+v₂(S) ≥ v₂(h)+1。v₂(hk) = v₂(h)。付値不等 ⟹ v₂(tb−hk) = v₂(h) < v₂(h)+1。∎ 実測: den>0 313,092 解・den<0 214 解（h ≤ 1000）で root-1 積分ヒット 0（oddr1.js・全ヒット行 BigInt MN 再検証・ヒット数は pnegoddp/pnegodd の出版値と完全一致の独立再計数）。
- ODD-R2ONLY (proved, universal corollary): 奇数 σ 母集団の解はすべて root-2-only。witness 条件（正準 ∧ Case A ∧ root-1 積分 ∧ 原始）に対して (i) 正準母集団の定義外（K3454）・(ii) root-1 積分性の不成立（本項目）の二重排除となり、奇数 σ 母集団が witness 側に一切寄与しないことが全称的に確定。K3434 R2ONLY-STRUCTURE の奇数 σ 側の完結。
- G1-SLICE (proved, universal): σ = 2h−1（g=1）スライスの den>0 解数: h 奇なら 0（C 奇 ⟹ X+Y 偶）。h 偶なら N(h) = d(ho)·d(2h−1)·d(W)（ho = h/2^v₂(h)・W = 2h²−2h+1・3 因子は互いに素）。g=1 では R2-ODD-CENSUS の合同条件が自明化し解 ⟺ C の約数対 (X,Y)（X<Y・X+Y 奇）。X+Y 奇 ⟺ ペアの奇数メンバーで数える（各ペアちょうど 1 回）。素朴な floor(d(C)/2) は過大計数: v₂(C) = v₂(h) の 2 冪は X・Y 間で分割可能（h=4・C=700 で X=10・Y=70 は両偶で排除）で、h ≤ 1000 で両偶ペア 16,029 個 vs 有効 38,486 個。手照合: h=2・C=30 ⟹ N=4 = (7,36),(8,21),(9,16),(11,12)。K3441/K3442（σ=2h−2・2h−4・偶数 σ スライス）の奇数 σ 側対応物。
- G1-NONEMPTY (proved, universal corollary): すべての偶数 h ≥ 2 が σ=2h−1 スライスだけで ≥ 4 個の奇数 σ den>0 解を持つ（d(2h−1) ≥ 2・d(W) ≥ 2・d(ho) ≥ 1）。実測 min N = 4（h = 2^a 型で達成）・h ≤ 1000 で max N = 576。
- G1-VERIFY (computed, h<=1000): 3 方式一致検証。h ≤ 1000 の 500 偶数帯すべてで (a) 閉形式（3 因子の素因数分解と約数関数の積）・(b) 約数対列挙（全ヒット BigInt で MN 系・root-2・Case A・den>0・b>t 再検証）・(c) 独立 t-走査（pnegoddp と同一のループ形状）が一致。総 38,486 解 = den>0 census 313,092 の 12.3%。
relations:
- type: extends
  target: K3454
  note: R2-ODD-CENSUS（g=1 での合同条件の自明化）と ODD-H-EXCLUSION（h 偶強制・k 奇）を直接使用。K3454 の「witness 定義への影響なし」注記を ODD-R2ONLY で全称的に強化
- type: extends
  target: K3441
  note: σ=2h−2 スライス閉形式（偶数 σ・g=2）の奇数 σ 側対応物として σ=2h−1 スライス（g=1）を解決。K3442（σ=2h−4）と合わせスライス閉形式は g ∈ {1,2,4} に
- type: related
  target: K3434
  note: R2ONLY-STRUCTURE（root-2 積分 ⟺ h|m・σ ≡ t+b mod 2）の母集団で root-2-only が構造的に保証されるのは奇数 σ 側。K3434 の root-2-only witness 議論の外側の母集団の位置づけを確定
- type: validates
  target: K3453
  note: TB-EXACT の p=2 恒等式（v₂(tb) = v₂(h)+v₂(σ)−v₂(g)+v₂(S)）が奇数 σ（v₂(σ)=v₂(g)=0）で v₂(tb) = v₂(h)+v₂(S) と簡約され、ODD-R1-EXCLUSION の証明の中核として機能
artifacts:
- path: research/experiments/r2div-census-1115z-20261226/README.md
  role: experiment-report
  note: ODD-R1-EXCLUSION・G1-SLICE セクション（証明・閉形式の罠の注記・3 方式検証）を追記
- path: research/experiments/r2div-census-1115z-20261226/scripts/g1slice.js
  role: verification
  note: G1-SLICE 3 方式検証器（閉形式・約数対列挙・独立 t-走査・全ヒット BigInt MN 再検証・ODD-R1 違反チェック内蔵・決定的）
- path: research/experiments/r2div-census-1115z-20261226/scripts/oddr1.js
  role: verification
  note: ODD-R1-EXCLUSION 全領域検証器（denpos/denneg 両モード・全ヒット行 BigInt MN 再検証・pnegoddp/pnegodd との独立再計数を兼ねる）
- path: research/experiments/r2div-census-1115z-20261226/outputs/g1-2-1000.json
  role: data
  note: σ=2h−1 スライス per-h 3 方式一致（h ≤ 1000・総 38,486 解・両偶ペア 16,029・r1Hits 0）
- path: research/experiments/r2div-census-1115z-20261226/outputs/oddr1-denpos-2-1000.json
  role: data
  note: den>0 全領域 root-1 検証（hits 313,092 = 出版値・r1Hits 0）
- path: research/experiments/r2div-census-1115z-20261226/outputs/oddr1-denneg-2-1000.json
  role: data
  note: den<0 全領域 root-1 検証（hits 214 = 出版値・r1Hits 0）
- path: research/experiments/r2div-census-1115z-20261226/MANIFEST-sha256
  role: manifest
  note: K3455 追加分 5 ファイルを含む更新版（30 エントリ）
scope: ODD-R1-EXCLUSION・ODD-R2ONLY・G1-SLICE・G1-NONEMPTY は手証明（全称・(C) 恒等式の v₂ 読みと約数対の奇数メンバー計数のみ・CASEB-EMPTY に依存しない）。G1-VERIFY の数値は有限計算（h ≤ 1000）。閉形式の導出で最初に floor(d(C)/2) を立てて過大計数を検出・奇数メンバー計数に修正した経緯は README の注記に明記（誤った閉形式の出版を回避）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は repo checkout なしのため未実施
evidence: 手証明 2 本（ODD-R1-EXCLUSION・G1-SLICE・ともに全称・v₂ 付値の初等計算と互いに素 3 因子の約数関数）+ 機械検証（g1slice 3 方式一致 500/500 偶数帯・総 38,486・全ヒット BigInt MN 再検証・oddr1 両モード root-1 ヒット 0/313,092+0/214・ヒット数は K3454 出版値と完全一致の独立再計数・決定的・全出力 2 回実行で byte-identical）
---

# K3455: 奇数σ 母集団の root-2-only 性と σ=2h−1 スライス閉形式

## 概要

K3454 で発見した奇数 σ 母集団（214 + 313,092 解・h ≤ 1000）の
構造を 2 本の全称定理で確定した:

1. **ODD-R1-EXCLUSION**: 奇数 σ 解は root-1 積分になり得ない
   （v₂ 論証 3 行）。奇数 σ 母集団は全解が root-2-only で、
   witness 側への二重排除（正準外 + root-1 不成立）が全称的に確定。
2. **G1-SLICE**: σ = 2h−1 スライスの den>0 解数の完全閉形式
   N(h) = d(h/2^v₂(h))·d(2h−1)·d(2h²−2h+1)（h 偶）・0（h 奇）。
   K3441/K3442 の偶数 σ スライスの奇数側対応物。

## 意義

- 奇数 σ 母集団の witness 側への無関係性が定義論から構造論へ
  昇格した（root-1 積分性は決して成立しない）。
- g=1 スライスで「約数対の奇数メンバー」という簡明な計数原理が
  確立し、floor(d(C)/2) の過大計数（2 冪の分割）を実験が検出
  した before 出版（epistemic な検出例として記録）。
- すべての偶数 h ≥ 2 が少なくとも 4 個の奇数 σ 解を持つ
  （G1-NONEMPTY）ため、den>0 側奇数 σ 母集団の「普遍存在」が確定。

## 未解決（次課題）

1. g ≥ 3 の奇数 σ スライス（合同条件 X ≡ −σh (mod g) が残り
   単純な約数計数に落ちない。g=3 は X ≡ h² (mod 3) に還元）。
2. den<0 側の g ≥ 17 必要性・17 | h（7/7）の理論化（K3454 から
   継続）。
3. den>0 側の密度・漸近（g=1 スライスだけでも平均 ~77 解/帯）。

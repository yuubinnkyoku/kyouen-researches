---
id: K8269
title: "3xM q=4 comp2: mult(s) の閉形式 mult(s) = ⌈∏_{p≡1(8)}(f_p+1)/2⌉ − [s=4y_Pell]（機械検証: 全スパン s ≤ 1e6、2独立系）"
kind: proposition
status: computed
date: 2026-12-31
lanes: [fast-lane]
topics: [three-row-q4, comp2, mult-distribution, quadratic-field-zsqrt2, pell-equation]
aliases: [mult closed form, Z[sqrt2] conjugate class formula]
relations:
  - {type: depends_on, target: K8268, note: "Pell正規形の窓 s<X<2s, X−s≤W<X/2 とセンサス定義・μρ∞文脈を利用"}
  - {type: extends, target: K8268, note: "mult分布の2冪優位の観察を閉形式に定式化し宣言スコープ(c)を完了"}
artifacts:
  - {path: research/experiments/three-row-q4-comp2-mult-theory-20261231/scripts/mult_closed_form.js, role: mult-closed-form-verifier}
  - {path: research/experiments/three-row-q4-comp2-mult-theory-20261231/scripts/zsqrt2_verify.js, role: zsqrt2-combo-window-verifier}
  - {path: research/experiments/three-row-q4-comp2-mult-theory-20261231/output/mult_closed_form_1e6.txt, role: closed-form-verification-output}
  - {path: research/experiments/three-row-q4-comp2-mult-theory-20261231/output/zsqrt2_window_verify_1e5.txt, role: zsqrt2-verification-output}
---

# K8269: mult(s) の閉形式（ℤ[√2] 共役類公式）

K8268 宣言スコープ(c)「ℤ[√2] コンボ全数検証」を完了した結果、mult(s) が
s²+8 の素因数分解のみから書ける閉形式であったことが判明した。

## 命題（量化範囲: 機械検証は全スパン s ≤ 1e6）

正準方程式 a₂(s−a₂) = 2a₁(s−a₁)+2（0 ≤ a₁, a₂ < s/2〔後述の通り窓は strict〕、
s ≥ 3）の解数 mult(s) について:

**mult(s) = ⌈ ∏_{p ≡ 1 (mod 8), p^f ∥ s²+8} (f+1) / 2 ⌉ − pell(s)**

ただし pell(s) = 1 ⟺ s = 4y かつ整数 w が w² − 2y² = 1（Pell方程式）を満たす
（s ≤ 1e6 では s ∈ {8, 48, 280, 1632, 9512, 55440, 323128}）。
積は s²+8 の素因数のうち p ≡ 1 (mod 8) のものだけに渡る（p ≡ 3 (mod 8) は
偶数指数で mult に寄与しない、p ≡ 5,7 (mod 8) は出現しない）。

**包括的窓版（補正なし）:** 境界解 a₂ = s/2 を数える窓（W ≤ X/2）では
pell 補正が消えて

**mult⁺(s) = ⌈ ∏_{p≡1(8)} (f+1) / 2 ⌉（inert偶指数フィルタを通る全ての s に対し）**

となり、この規約では s = 8, 280, 9512 も mult⁺ = 1 のスパンになる。

## 証明済みの構成要素（本文中の証明は実験キット README §6 にも同じ内容）

1. **素因子法則（初等的QR）**: (−8/p) = (−1/p)(2/p) より p ≡ 5, 7 (mod 8) は
   s²+8 を一切割らない（任意の s で）。よって奇素因数は ≡ 1, 3 (mod 8) のみ。
2. **inert偶指数フィルタ（ℤ[√2] イデアル論、類数1）**: x²−2W² = s²+8 が
   整数解を持つ ⟺ 全ての p ≡ 3 (mod 8) が s²+8 で偶数指数。非スパンの
   うちフィルタを通るのは s ≤ 1e5 で 85,630 中 3 件のみ（いずれも s = 4·Pell_y）。
3. **類当たり窓ヒットの一意性（証明付き計算）**: A²−2B² = N、
   A ∈ [√N, √2N) のとき ε^{±1} = 3±2√2 隣接要素の |A′| は √2N 超過
   （下向き隣接 |3A−4B| = √N·(3√(1+2β²)−4β) > √2√N for β < 1/√2、
   等号は境界点 B = A/2、つまり W = X/2 のみ）。よって各共役類は
   半開窓 [√N, √2N) を高々1点で通る。
4. **境界構造（証明）**: a₂ = s/2 の解が存在する ⟺ s = 4y かつ w²−2y² = 1。
   このとき正準境界解は恰好1個（s=48: (7,24)、s=1632: (239,816)、
   s=55440: (8119,27720)）。境界要素 2B+B√2 は ε⁻¹ で −共役に移る
   （middle類の不動点構造）。
5. **解とコンボの対応**: 解 (X,W) の全体は、ノルム方程式の基底コンボ
   α = (√2)^{v₂}·∏_{inert} q^{f/2}·∏_{split p≡1(8)} π^j·π̄^{f−j}
   （v₂ 奇数のときノルム符号修正として (1+√2) を1回乗じる）の
   単元軌道 (3+2√2)^k の窓ヒットに一致。α と ᾱ は同じ (X,W) 集合を
   与える（k の符号反転）ので、mult は共役類の個数に等しい。

**未証明の部分:** 非 middle 类が窓を必ず通ること（類の窓ヒット存在性）。
経験的には 130,262/130,262 スパンで成立（下記検証）だが、一般証明は
N = s²+8 の特殊構造（√N が s に極めて近い）を使う必要があり残課題。
よって本項目の status は全称命題としては computed（機械検証）。

## 機械検証（2つの独立系、いずれも完全一致）

1. **ℤ[√2] コンボ全数照合**（zsqrt2_verify.js、BigInt、第三独立系）:
   コンボ列挙→単元軌道→窓ヒット数とセンサス mult の照合。
   **14,368/14,368 スパン（s ≤ 1e5）で一致、0不一致**。
   mult = ∏(f+1) の上限は0スパンで達成されない（共役で常に半減）。
2. **閉形式直接照合**（mult_closed_form.js、Miller–Rabin + Pollard–ρ、
   センサスエンジンと独立な因数分解系）: **130,262 スパン（s ≤ 1e6）で
   0不一致**。うち 115,894 スパンは公式フィッティングに未使用の
   新規ゾーン 1e5–1e6。新Pellスパン 323128 (= 4·80782, x = 114243) も
   −1 補正で一致。

## 帰結

- **mult分布の2冪優位の構造説明**: 典型的な s²+8 では split 素数はすべて
  1乗なので mult(s) = 2^{ω₁−1}（ω₁ = p≡1(8) 素因数の個数）。奇数の mult
  は高次の split 冪（mult 3 には p² か p⁴、mult 6 には p²·q など）が必要で、
  K8268 のセンサス分布（1e7 で 1:480553, 2:503338, 4:176036, 8:25360,
  16:1427, 32:20 対 3:6359, 6:4865, 9:22 など）を定量的に説明する。
- **μρ∞ への s 側ルート**: T(S) = Σ_{スパン s≤S} mult(s) が
  s²+8 の split 素因数の除数問題になった。K8268 の u 側ディリクレ級数
  エンジン（F_o、留数 1/π、Wiener–Ikehara）との双対性が次課題。
  両ルートが同一定数 0.247973… を与えるかは理論的検証課題。

## 制限・限界

- 全称証明ではなく有限範囲（s ≤ 1e6）の完全検証＋部分証明。
- センサス規約（窓 strict: W < X/2、すなわち a₂ < s/2）に依存。
  a₂ = s/2 を含める場合は mult⁺ の公式を使う（pell 補正不要）。
- mult 上限 ∏(f+1) と mult の比が常にほぼ1/2であることの理論的説明は
  類ヒット存在性（未証明部分）と同値。

## 慣例開示

verdicts 不消費・11×11 空盤 UNKNOWN 不変・全行 adoption-pending scratch・
WIN/LOSS 判定は chain-owner 専権・repo の check/build ツール未実行
（ローカル checkout なし、レーン慣例により開示）・PC 到達不可
（scheduled task 実行）。K8268 の実験値は再出版せず引用。

## 参照

- experiment: research/experiments/three-row-q4-comp2-mult-theory-20261231/
  （README §6 が本項目の英語版詳細）
- 宣言: commit 7f3a65f5（スコープ(c)）
- 前段: K8268（μρ∞、Pell 正規形、mult 分布 1e7）

---
id: K8269
title: "3xM q=4 comp2: mult(s) の閉形式 mult(s) = ⌈∏_{p≡1(8)}(f_p+1)/2⌉ − [s=4y_Pell]（全称証明: 全 s ≥ 3; 0130zレーンが窓ヒット存在性を証明）"
kind: proposition
status: proved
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
  - {path: research/experiments/three-row-q4-mult-factorization-20261231/README.md, role: proof-and-census}
  - {path: research/experiments/three-row-q4-mult-factorization-20261231/scripts/factor_mult.js, role: mult-closed-form-census-engine}
  - {path: research/experiments/three-row-q4-mult-factorization-20261231/scripts/combo_windows.js, role: zsqrt2-constructive-combo-system}
  - {path: research/experiments/three-row-q4-mult-factorization-20261231/scripts/verify_battery.js, role: verification-battery}
  - {path: research/experiments/three-row-q4-mult-factorization-20261231/output/census_9e7.txt, role: census-report}
  - {path: research/experiments/three-row-q4-mult-factorization-20261231/output/spot_frontier_9e7.txt, role: spot-verification-output}
  - {path: research/experiments/three-row-q4-mult-factorization-20261231/scripts/mult_first.js, role: certified-first-occurrence-scanner}
  - {path: research/experiments/three-row-q4-mult-factorization-20261231/output/mult_first_M11_M14.txt, role: first-occurrence-report}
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

## 0130z continuation (2026-12-31): 全称証明・エラータム・9e7センサス

0130z fast lane（宣言 c4fa28a2）が本項目の残課題を完了し、status を
computed から proved へ昇格した。証明の全文は
research/experiments/three-row-q4-mult-factorization-20261231/README.md
section 2。

### 全称証明（上記「未証明の部分」の解消）

1. 類数: ノルム n の要素の U+ = {±(3+2√2)^k} 軌道数は
   D = ∏_{p≡1(8)}(f+1)（UFD、split 素元のイデアル分解、
   π_p と π̄_p は相異なる素イデアルを生成）。
2. 共役は類の上の対合でインデックス j ↔ f−j。不動類（middle類）は
   全 split 指数が偶数のときちょうど1個（S ∈ {0,1}）。
3. 各非middle共役ペアは簡約要素（√n ≤ X < √2n, 0 ≤ W < X/2）を
   ちょうど1個持つ。存在: 降下（W<0 で共役、W≥X/2 で ε^{−2} 乗、
   X 広義減少、W=X/2 の停滞は middle類のみ）。一意性: ε^{±2}
   隣接要素の追い出し（q_k/p_k ≥ 2/3）、共役軌道への遷移は
   W₂ ≥ X₂/2 で不成立。
4. middle類の不動点は X=√(2n), W=X/2 で strict 窓の外
   （mult⁺ − mult の唯一の寄与）。
5. 窓条件は全て自動: √n > s、√2n < 2s（s≥3）、X≡s(2) と W 偶は
   mod 8 議論、下側カット W ≥ X−s は d = X−W ∈ (s, √n] が
   s≥4 で空（√n < s+1）、s=3 は e²=15 で不成立。
6. ゆえ mult(s) = 非middle共役ペア数 = (D−S)/2（全 s ≥ 3）。

**Theorem 3**: pell(s) = 1 ⟺ S = 1 ⟺ s²+8 の奇数部分が平方 ⟺
s = 4y かつ w²−2y² = 1（2進付帯）。したがって
⌈D/2⌉ − pell(s) = (D−S)/2 で両閉形式は同一の定理。
補足（協調記録）: 969c154d の「0130z の (D−S)/2 には pell 補正が
必要（反例 48/1632/55440）」は宣言文（c4fa28a2）の誤読。宣言式は
S 補正を最初から含み、挙げられた s は D=3, S=1（値 1、センサス
一致）、非スパン 8/280/9512 は D=1, S=1（値 0）で、いずれも
宣言式を満たす。反例なのは S 補正なしの ⌈D/2⌉ のみ。
なお帰結の「mult 3 には p² か p⁴」は正確には p·q² または p⁶
（p² 単体は mult 1、p⁴ は mult 2）。

### エラータム: mult = 3 は存在する

K8267/K8268 の初出表は mult=3 を欠落（mult_distribution.js の表
バグ）。mult(915) = 3（n = 837233 = 17²·2897, D=6, S=0）、解
(58,126), (72,161), (128,369)、3独立系（root-class センサス・
総当たり・構成的 ℤ[√2] コンボ系）完全一致（本セッションに
再検証済み）。mult=3 スパンは 1e7 に 6,359個、9e7 に 47,793個。
T(S)/N(S)/μρ・構造定理への影響なし（数式センサスは出版値を完全
再現）。慣例（K8154/K8159 前例）により K8267/K8268 は編集せず
本項目・キット README・ログに記録。

### 9e7 センサス（数式エンジン、32秒）

新初出: 15@21123829, 36@14323659, 48@20227929, 64@29624367
（max mult = 64、n = 17·41·113·137·241·281·1201 の7 split素因数）、
7@73923069（n = 17⁶·226394801）、13@63977712
（n = 2³·17²·241²·5521²）、40@64888833（n = 17⁴·41·113·857·12697）。
フロンティアは構成的 BigInt 系でスポット検証（全一致、per-hit
ノルム・窓チェック付き）。μρ(9e7) = 0.247969（μρ∞ = 0.2479734 の
周囲を振動: 0.247951 → 0.247986 → 0.247969、E(S) = o(S) と整合）。
N√lnS/S = 0.4814 → 0.4806 → 0.4798（0100z-cont LR ブラケット
[0.45966, 0.49742] 内、〜0.477 へ衰減中）。9e7 で不在の mult:
11, 14（10乗以上の素数べきが必要: 11 = p·q^10 | p^21 | p^22、
14 = p·q^13 | p²q⁶ | p^27 | p^28）。

### 検証とエピステミック区別

G1: 数式 vs root-class センサス s≤1e5: 0不一致。G2: 構成的第三系
s≤1e5: 14,368スパン・49,619コンボ・解集合完全一致・自動条件違反0。
G3: 総当たり vs 数式 s≤2e4: 0不一致。G4/G5: センサス 1e7/3e7/9e7
（出版値完全再現 + 3@915 エラータム）。区別: 閉形式は全称証明付き
命題（proved）。μρ 収束・LR 減衰は観察。11/14 の不在「説明」は
閉形式からのパターン帰結、不在そのものは 9e7 までの観察。

### 0130z 継続: mult = 11, 14 の初出決定（認証付き完全列挙）

9e7 センサスで不在だった2値の初出を、認証付き剰余類列挙
（mult_first.js、レポート output/mult_first_M11_M14.txt）で決定した。

- **mult = 11 初出: s = 2,176,072,747,695**（n = 17^10 · 2348862564617、
  D = 22, S = 0）。1e16 まで完全（342スパン）。
- **mult = 14 初出: s = 146,335,776**（n = 2³ · 17⁶ · 73 · 1519129、
  D = 28, S = 0）。1e11 まで完全（368スパン）。

認証: mult = M の admissible な split 指数ベクトルはすべて
最大指数 ≥ emin(M) を持つ（11: emin = 10、14: emin = 6）ので、
任意の解 s はある split 素数 p の Hensel 根類
s ≡ ±r (mod p^emin) に属し、p^emin ≤ s²+8 ≤ S_cap²+8。全 split
素数 p ≤ (S_cap²+8)^(1/emin)（M=11: 56個、M=14: 149個）の両根類を
走査し各候補を因数分解して閉形式で mult を厳密計算するのは完全
列挙である（標本ではない）。両初出は三重検証（スキャナ + sympy
独立因数分解 + 構成的 ℤ[√2] コンボ系: 22→11解・28→14解、全解が
正準方程式を満たす）。全 342+368 ヒットを事後再検証（再因数分解 +
閉形式、0失敗）。ネガティブコントロール: mult 3@915, 4@309,
5@6984, 9@149365 を因数分解込みで正確に再現、9e7 以下の 11/14 は
0 ヒット（9e7 センサスと一致）。

エラータム（上記「9e7 センサス」段落の訂正。キット README
section 4 も同様、section 7 で訂正済み）: 「14 = p·q^13 | p²q⁶ |
p^27 | p^28」の p²q⁶ は誤り（D = 21 となり mult = 10。正しい
2素数パターンは p³q⁶、p·q⁶·r も可）。また「10乗以上の素数べきが
必要」は mult=11 には正しいが mult=14 には誤りで、p·q⁶·r（6乗）で
十分。実際 mult=14 の初出は 9e7 直上の 1.46e8（17⁶ 経由）、
mult=11 は 2.18e12（17^10 経由）。

これにより mult 1..16 の全値の初出が決定済みになった。初出未決定
の最小値は 17（emin = 8: D = 34/35 の分割、最小パターン p·q⁸）。

協調記録: 0200z fast-lane が同一課題を publish-then-execute 宣言
（9bbcc7d4、K8270 provisional）したが、本レーンの走査は宣言時刻
（02:10:51Z）より前に完了・検証済みだったため、結果を破棄せず出版
した。宣言スコープ (a)(b)(d) は本出版で解決。(c) forced-mult 分類、
(e) dual route 測定、mult=14 の 1e11→1e12 延長は 0200z レーンに残る
（0130z ログの Coordination event 2 セクションに同じ趣旨を記録）。

### 0130z 継続2: 構造の系（e+1型）と成長の観察

**系 8.1（証明済み、Theorem 1 から即ち）**: s ≥ 3、n = s²+8 =
2^a·p^e·q（p ≡ 1 (8) 素数、q 素数、q ≠ p、e ≥ 1、n の奇数部分
≡ 1 (8)）ならば mult(s) = e+1。mult = 3, 5, 7, 11 の初出はすべて
この型（915 = 17²·2897、6984: 2³·17⁴·73、73923069: 17⁶·226394801、
2176072747695: 17^10·2348862564617）。

**命題 8.2（証明済み下界）**: mult = M の e+1 型スパンは
s ≥ isqrt(17^(M−1)·41 − 8)。よって mult = 9（149365 < 534795）、
mult = 13（63977712 < 154555853）、mult = 15（21123829 <
2627449502）の初出は e+1 型では**あり得ないことが下界から厳密に従う**
（実際のパターンは {2,2,1}, {2,2,2}, {4,2,1}）。mult = 17 の e+1 型
下界は s ≥ 44,666,641,544。

**補題 8.3（証明済み）**: s²+8 は s ≥ 3 で決して平方数でない
（8 = (t−s)(t+s) は t−s=2, t+s=4、つまり s=1 のみ）。ゆえに
mult=17 の純粋な p⁴q⁶ 実現は不可能（s²+8 = (p²q³)² となるため）で、
{4,6} 型スパンは必ず奇数個の2の冪（s ≡ 0 (4)、2³∥n）か他の奇指数
因子を持つ。

**観察（全称主張ではない）**: mult=11 の 342スパンの 64% が 17^10·q
型（q 素数）、30% が追加の inert 平方持ち。mult=14 の 368スパンの
64% が 17⁶·q·r 型。計数関数 N_M(S) は線形成長に漸近（N_11 の局所
勾配 0.84-0.86、N_14 は 0.88-1.07、N/S はゆっくり減衰）。17^10 クラス
内の素数パターン命中率 2.2% は 1/ln(m) ~ 2.3% と整合（m ≡ 1 (8) が
自動のため AP 素密度と 1/8 条件が相殺）。

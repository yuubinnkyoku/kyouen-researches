---
id: K8156
title: 全 jk オフセット定理の完成 — 補題U (P の [jk,∞) 単一根の全称・初等証明: H 因子対比較 + N 多項式単調性) と δ_jk/ε_jk の鋭い閉形式囲い込み (δ = (jk+2)/(2jk−1) ± 178jk³/2^{jk−1} ∈ (1/2,2/3)・ε = 2(jk+2)/((2jk−3)(2jk−1)) ± 2R ∈ (0,1/3)・全 jk ≥ 4) により K8089 定理R の条件 (a)(b)(c) が全称成立 ⟹ ⌈r_n⌉−⌈r_c⌉ = 2^{jk−1} が全 jk ≥ 4 で定理級に + 漸近形確定 ((δ−1/2)jk → 5/4・K8089 の経験的 0.63 係数は 5/8)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: [caps-offset-universal, lemma-U]
relations:
- type: extends
  target: K8089
  note: 定理R (被約定理・証明済み) の条件 (a) 単一根 (根より下負)・(b) δ ∈ (1/2,2/3)・(c) ε ∈ (0,1/3) を全 jk ≥ 4 で解決。not_claimed だった「jk ≥ 61 の δ/ε 範囲証明」「(δ−1/2)jk → 5/4」を解決し、全 jk オフセット定理が定理級に。経験的フィット 0.63 は閉形式 5/8 = 0.625 に確定。一次公式 ε = hδ/r_c(1+O(1/r_c)) とも整合
- type: extends
  target: K8151
  note: 次回最優先候補「jk ≥ 61 の δ/ε 全称評価」(帯 23..60 閉鎖が残した最後のピース) を閉鎖。engine 級オフセット確認帯 jk=5..60 は有限交叉確認として維持 (U6 ゲートで回帰: アンカー 7 点・オフセット 57 行)
- type: related
  target: K8155
  note: 境界面直後の engine 閾値 q*_59, q*_60 (12:47Z 出版) と本定理の囲い込み二分法が完全一致: ⌈r_n(61)⌉ = t*_59 = 69751751028714242902・⌈r_n(62)⌉ = t*_60 = 141809345066642178932 (U6 アンカー・root 級から独立に予測なしで導出)。K8155 の cross(61..62) engine 検証は本定理で root 級裏付けを得る
- type: extends
  target: K8148
  note: Sturm 完全センサス (jk=2..40) の有限観察 above_jk = 1 を補題U で全称化 (両族・全 jk ≥ 4)。内部区間根構造・side rule C1・衝突条件 C2 には触れない (主張外)
- type: builds-on
  target: K8146
  note: 積形式 P = FF·quad + 2^half·B·O_n が全証明の基盤。Vieta 恒等式 σ−s = β+fl·half−fl/2−1 の全称代数導出も積形式から
- type: related
  target: K8145
  note: 系3 の engine 級読み替え (cross(jk) = q*_{jk−2} − 2^{jk−1}) は root↔engine 対応 (⌈r_n⌉ = t*_{jk−2}・⌈r_c⌉ = cross(jk)−1) が検証された jk ≤ 62 (K8145/K8151/K8155) でのみ従う
- type: related
  target: K8062
  note: jk ≥ 61 の engine 閾値の値は主張外。定理W* マシナリーの各 jk 適用が別途必要 (root 級予測は本キットで全 jk 与える)
artifacts:
- path: research/experiments/caps-offset-universal-20261230/README.md
  role: proof
  note: 補題U の初等証明 (H 因子分解・因子対比較 O_n(jk) > 2^fl·FF(jk)・|B(jk)| ≥ quad(jk)・対数微分分解と N 多項式単調性)・Vieta 全称導出・G 恒等式・ρ 分解・T1–T5 境界鎖 (C=69)・レジーム・点別マージン・系の導出・スコープ明記
- path: research/experiments/caps-offset-universal-20261230/scripts/verify_uac_alljk.py
  role: verifier
  note: U1–U6 fail-closed 機械検証 (31 ゲート・標準ライブラリのみ・全計算 Fraction/整数厳密・~25 秒単一実行)
- path: research/experiments/caps-offset-universal-20261230/output/uac_verification.json
  role: evidence
  note: all_pass: true・U4 帯行 (jk=61..500 の囲い込み)・U4b 二分法詳細 (jk=61..70 の δ/ε 実測と閉形式比較)
- path: research/experiments/caps-offset-universal-20261230/MANIFEST.sha256
  role: manifest
scope:
  claimed: "(定理1・補題U・全称・初等証明) 両族・全 jk ≥ 4 で P_{jk} は [jk,∞) に実根ちょうど 1 個・根より下で負。(定理2・全称・明示定数) δ_jk = (jk+2)/(2jk−1) + ρ (num) / (jk+2)/(2jk−3) + ρ (cross)、|ρ| ≤ R = 178jk³/2^{jk−1}、ε_jk = 2(jk+2)/((2jk−3)(2jk−1)) + ρ'、|ρ'| ≤ 2R。とくに δ ∈ (1/2,2/3)・ε ∈ (0,1/3) が全 jk ≥ 4。(系3) K8089 定理R より ⌈r_n⌉−⌈r_c⌉ = 2^{jk−1} が全 jk ≥ 4。(系4) (δ−1/2)jk → 5/4・δ = 1/2+5/(4jk)+O(1/jk²)・ε = 1/(2jk)+O(1/jk²)・K8089 の 0.63 係数は 5/8。検証分割: jk=4..60 出版 Sturm/二分法回帰、61..500 直接 bigint 符号、≥501 一般鎖 (h > 712jk⁴・多項式定数・点別マージン)。"
  not_claimed: "engine 閾値 q*_j (j ≥ 61) の値と engine 級検証 (j=59,60 は K8155・root↔engine 対応は jk ≤ 62 で検証済みとの条件付きでのみ engine 級読み替えが従う)、w ≥ 4、d=1/d=0 ティア、11×11 (verdicts 不消費)、ゲーム勝敗、P の内部区間根構造 (区間根数上界・side rule・twos 窓: K8148 レーン)、δ/ε の更高次漸近展開"
evidence: "U1–U6 ALL GATES PASS (~25 秒・単一実行・fail-closed)。U1 Vieta 恒等式 jk=3..500 両族 996 行。U2a 補題U 全称多項式条件 13 件 (B(jk)<0・quad(jk)>0・N(jk)>0・N'(t)>0 t≥jk・H(jk)<−1 因子境界)。U2b P(jk)<0 直接 jk=4..60。U2c Sturm 根数1 jk=4..25。U2d H 単調回帰 jk=4..40。U2e 対数微分分解恒等式 (商則独立 H' と一致) jk=3..30。U2f H(jk)<−1 普遍鎖 (因子対積 + |B(jk)|≥quad(jk) 多項式 + 直接 jk=4..200)。U3a-c G 恒等式・積剰余境界・ρ 分解。U4 帯 61..500 直接 bigint 符号 + δ/ε 範囲。U4b 二分法 61..70。U5a-f 一般鎖 jk≥501 (m(jk) 増加・h>712jk⁴・T 定数 7+3 件・レジーム・|ρ|≤69jk³/h<R・点別マージン 4 多項式)。U6 出版回帰 (アンカー 7 点: K8089/K8145/K8151 の 5 点 + K8155 の jk=61,62 2 点まで完全一致・オフセット 57 行・δ/ε スポット 6 点 K8089 出版値と一致)。検証器: caps-offset-universal-20261230"
---

# K8156: 全 jk オフセット定理の完成 — 補題U と δ/ε 閉形式囲い込み

## 定理1 (補題U・全称・初等証明)

両族・全 jk ≥ 4: P_{jk}(t) は [jk, ∞) に実根をちょうど 1 個持ち、
根より下で負、上で正。

**証明の骨子。** H := 2^half·B·O_n/(FF·quad) とおくと
P = FF·quad·(1+H)。

1. H < 0 on [jk,∞) (FF・O_n・quad > 0、B < 0)。
2. H(jk) < −1: 因子対比較 (2jk−2i−1) > 2(jk−half−i)
   (差 2half−1 > 0) で O_n(jk) > 2^fl·FF(jk)、
   |B(jk)| ≥ quad(jk) (num: jk²−jk−4 ≥ 0、cross: jk²−3jk−4 ≥ 0)
   より |H(jk)| > 2^{jk−2} ≥ 4。
3. H 狭義単調増加: 対数微分の因子対分解
   H'/H = b₁/B − (2t+1)/quad + Σ_i (1/2−half)/((t−i−1/2)(t−half−i))
   の第 3 項 (ペア和) は各項負、第 1−2 項 = N(t)/(B·quad) は
   N_num(t) = (2jk−1)t²−2(jk+2)t+(4jk²−7jk)、
   N_cross(t) = (2jk−3)t²−2(jk+2)t+(4jk²−11jk+4) が
   N(jk) > 0・N' > 0 (t ≥ jk) で正、B·quad < 0 で負。
4. H → 0 (次数差 1)。

1+H は狭義単調増加・1+H(jk) < 0・→ 1 で、交差はちょうど 1 回。∎

K8089 定理R の条件 (a) を全 jk ≥ 4 で解決 (K8148 の有限センサス
above_jk = 1 (jk=2..40) の全称化)。

## 定理2 (δ/ε 閉形式囲い込み・全称)

R := 178jk³/2^{jk−1} として、全 jk ≥ 4:

```
δ_jk = (jk+2)/(2jk−1) + ρ_n  (num)    |ρ_n| ≤ R
δ_jk = (jk+2)/(2jk−3) + ρ_c  (cross)  |ρ_c| ≤ R
ε_jk = 2(jk+2)/((2jk−3)(2jk−1)) + ρ_e  |ρ_e| ≤ 2R
```

とくに δ_jk ∈ (1/2, 2/3)・ε_jk ∈ (0, 1/3) (K8089 定理R の条件
(b)(c)) が全 jk ≥ 4 で成立。

**導出。** Vieta 恒等式 σ−s = β+fl·half−fl/2−1 (全称代数・U1) と
G := P/t^{fl+2} の厳密分解 t·G(t) = t+(1−S₁)−β+u+ρ(t) (U3c)。
根 r では r = μ−ρ(r) (μ = β+S₁−1−u) なので、レジーム
[β/4, 2β] 上の |ρ| ≤ 69jk³/h (T1–T5 境界鎖・C=69 < R/jk³·h = 178)
と t_± = μ±R の符号から r ∈ (μ−R, μ+R)。δ = σ−s−r = −b+ρ(r)、
ε = (r_n−r_c)−h = feps−(ρ_n−ρ_c) (μ_n−μ_c = h+feps)。

**検証分割。** jk = 4..60 は出版 Sturm/二分法 (K8089 X2-X7・
U2c/U6 回帰)、jk = 61..500 は P(t_±) の直接 bigint 符号 (U4・
ρ 鎖不要)、jk ≥ 501 は一般鎖 (U5a-f: m(jk) = 2^{jk−1}/jk⁴ 増加・
h > 712jk⁴ ⟹ R < 1/(4jk)・多項式定数・点別マージン
δ−1/2 ≥ 5/(4jk)−R > 0、2/3−δ ≥ 5/(4jk)−R > 0 (4jk²−62jk+15 ≥ 0)、
ε ≥ 1/(2jk)−2R > 0、1/3−ε ≥ 1/(2jk)−2R > 0
(8jk³−40jk²−18jk−9 ≥ 0))。

## 系3 (全 jk オフセット定理)

K8089 定理R ((a)+(b)+(c) ⟹ オフセット・証明済み) に定理1・2 を
代入: **⌈r_n(jk)⌉ − ⌈r_c(jk)⌉ = 2^{jk−1} (全 jk ≥ 4)**。
K8089 の計算定理 (jk=4..60) と K8151 の engine 級確認帯は有限
交叉確認として維持 (U6: アンカー 5 点・オフセット 57 行完全一致)。

engine 級では、root↔engine 対応 (⌈r_n⌉ = t*_{jk−2}・
⌈r_c⌉ = cross(jk)−1) が検証された jk ≤ 62 (K8155 含む) で
cross(jk) = q*_{jk−2} − 2^{jk−1} が従う。j ≥ 61 の engine 閾値は
主張外 (K8062 定理W* の各 jk 適用が別途必要)。

## 系4 (漸近形の確定・K8089 not_claimed の解決)

```
δ_jk − 1/2   = 5/(2(2jk−1)) + ρ            (|ρ| ≤ R: 指数小)
(δ_jk−1/2)jk = 5/4 + 5/(8jk−4) + jk·ρ  →  5/4
δ_jk = 1/2 + 5/(4jk) + O(1/jk²)・ε_jk = 1/(2jk) + O(1/jk²)
```

- K8089 が not_claimed した極限 (δ−1/2)jk → 5/4 が証明確定。
- K8089 の経験的フィット「5/4 + 0.63/jk (jk ≥ 20 で 0.005 以内)」
  の 0.63 は **5/8 = 0.625** (閉形式の 1/jk 係数、残り O(1/jk³)+ρ)。
- 実測: δ_60 = 0.521008 = 62/119 と小数 6 桁一致
  ((δ_60−1/2)·60 = 12.605 = 5/4 + 5/476)、ε_60 = 0.008906 =
  126/(119·121) と一致 (U4b/U6)。

## 検証 (U1–U6・fail-closed・ALL GATES PASS・~25 秒)

31 ゲート (本文の表参照)。全計算 Fraction/整数厳密、1 つでも
違反で即非零終了。標準ライブラリのみで単一実行可能。

[キット](../../experiments/caps-offset-universal-20261230/README.md)

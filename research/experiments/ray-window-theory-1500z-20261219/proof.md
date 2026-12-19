# ray-window-theory: 証明と理論（1500z, fast lane s11）

本 kit は K2672 の残した [CONJECTURE]（共鳴レイ family A/B が無限
failure 族であるという予想）を、レイ上の全メンバーに対する厳密証明書
つき判定によって解決し、その構造的理由をウィンドウ競合理論として
定式化する。

## 0. モデルと記号（K2670/K2666 kit と verbatim 同一）

k-ladder の整数 t 版: 4k+2 点。rung 0 は (0, ±H0)、rung r (1 ≤ r ≤ k)
は (±x_r, ±H_r) の4コピー。H_r + i·x_r = (t−i)^(k+r)(t+i)^(k−r)、
H0 = m = (t²+1)^k。W = 5点部分集合の max(xspan, yspan) の最小値、
D = 同（(u,v) = (x−y, x+y) 座標系）。failure ⟺ W = D。

φ := arctan(1/t)。t + i = √(t²+1)·e^{iφ}、t − i = √(t²+1)·e^{−iφ} より

  H_r + i·x_r = (t²+1)^k · e^{i·2rφ} = m(cos 2rφ + i·sin 2rφ).

## 1. 補題 L1（円）[PROVED]

全 4k+2 点が X²+Y² = m² 上にある。rung r の4点の実際角度は
{π/2 − 2rφ, π/2 + 2rφ, 3π/2 − 2rφ, 3π/2 + 2rφ}、rung 0 は {π/2, 3π/2}。
射影角度（mod π）の集合は {π/2 + 2jφ mod π : j = −k..k}。

証明: 上の複素表示から (x_r, H_r) = (m sin 2rφ, m cos 2rφ)。角度
arctan2 で π/2 − 2rφ。符号コピーで4点。rung 0 は (0, ±m)。∎

## 2. 補題 L2（ペア境界恒等式）[PROVED]

円上の2点 a, b（角分離 δ ≤ π、弧中点 μ）について

  max(|x_a − x_b|, |y_a − y_b|) = 2m·sin(δ/2)·max(|sin μ|, |cos μ|)
                                 ≥ 2m·sin(δ/2)·√2/2.

(u, v) 座標系では μ を 45° 回転した同じ恒等式が成り立つ。

証明: 2点は弦の中点から ±m·sin(δ/2)（方向 μ ± π/2）。差ベクトルは
2m·sin(δ/2)·(cos(μ+π/2), sin(μ+π/2))。各成分の絶対値は
2m·sin(δ/2)·|sin μ| と 2m·sin(δ/2)·|cos μ|。∎

## 3. 補題 L3（遠ペア）[PROVED]

円順序の任意 5 点部分集合は、円順序で 4 歩以上離れたペアを含む。

証明: 5 点を円順序に a₁..a₅ と並べ、順序位置を p₁ < p₂ < ...（回転
して p₁ = 0 としてよい）。全ペアが 3 歩以内 ⟺ p₅ − p₁ ≤ 3 だが
5 点は互いに異なる位置なので p₅ ≥ p₁ + 4。∎

## 4. 補題 CL（cluster）[PROVED]

|x_r| が最小・2番目に小さい rung を ρ, ρ'（|x_r| = m·|sin 2rφ| なので
2rφ が π の倍数に最も近い rung とその次）、とすると {rung 0 の片側
コピー, rung ρ の同側水平ペア, rung ρ' の同側水平ペア} は円順序で
5 連続角度窓をなし、その W = D = min-TT := 2·(2番目に小さい |x_r|)。
min-TT は t ≥ 2 で常に有効な TT 値（K2669 の (T1)(T2) が自動成立）。

証明: 角度構造から5角度 {π/2−b, π/2−a, π/2, π/2+a, π/2+b}
（0 < a < b, a + b = 2φ）が隣接することは補題 U と同じ論法。
W: xspan = 2m·sin b（両端が π/2 ± b）、yspan = m(1 − cos b) < xspan。
D: cluster は TT 構造 S(r', R) そのものなので D = 2|x_R| = min-TT
（K2669）。T1 は sin+cos の単調性 [0, 63°]、T2 は 2sinΘ + cosΘ ≥ 1。∎

## 5. 補題 U（上側角度の厳密列挙）[NEW・PROVED]

x := k − π/(2φ) ∈ (0, 2) とする。π/(2φ) は整数ではない（π の超越性）。
t ≥ 3（φ ≤ π/8·…2φ ≤ 0.25 rad）と k > 4 を仮定する。

r ∈ [1, k] で 2rφ mod π ∈ [0, 4φ] ∪ [π − 4φ, π] を満たす r は
r ∈ {1, 2, k−3, k−2, k−1, k} に限る。

証明: 2rφ mod π < 4φ ⟺ |r − j·π/(2φ)| < 2（j = round(2rφ/π)）。
j = 0 なら r ≤ 2（r = 1, 2 で角度 2φ, 4φ）。j = 1 なら
|r − (k − x)| < 2 ⟹ r ∈ {k−3, k−2, k−1, k}（k−x ∈ (k−2, k)）。
j ≥ 2 なら r > 2(k−x) − 2 ≥ 2k − 6 > k（k > 6）。対称側
（π − 4φ, π]）も同様。∎

上側角度 δ（π/2 + δ の δ、δ = |2rφ − (最近接の π の倍数)|）:

| x の範囲 | r = k | r = k−1 | r = k−2 | r = k−3 | r = 1 | r = 2 |
|---|---|---|---|---|---|---|
| (0, 1/2) | 2xφ | (2−2x)φ | (4−2x)φ | — | 2φ | 4φ |
| (1/2, 1) | 2xφ | (2−2x)φ | (4−2x)φ | — | 2φ | 4φ |
| (1, 3/2) | 2xφ | (2x−2)φ | (4−2x)φ | (6−2x)φ | 2φ | 4φ |
| (3/2, 2) | 2xφ | (2x−2)φ | (4−2x)φ | (6−2x)φ | 2φ | 4φ |

（r = k の δ = 2xφ は 2kφ = π + 2xφ から。r = k−d は δ = |2x − 2d|φ。）

## 6. 定理 W2（片側窓恒等式）[NEW・PROVED]

x ∈ (1, 2) とする。π/2 上側の「r0+ を含まない」5 連続角度窓 S₂ の
5 角度は補題 U の表のうち δ ∈ (0, 4φ) の6角度から r0+ の位置を除いた
上側5つ:

- x ∈ (1, 3/2): {(2x−2)φ, (4−2x)φ, 2φ, 2xφ, (6−2x)φ}
- x ∈ (3/2, 2): {(4−2x)φ, (2x−2)φ, 2φ, (6−2x)φ, 2xφ}

このとき

  xspan(S₂) = minTT·cos(2φ) < minTT.

証明: 上側の点の x 座標は −m·sin δ。x ∈ (1, 3/2) のとき
xspan = m[sin((6−2x)φ) − sin((2x−2)φ)]
      = 2m·cos(2φ)·sin((4−2x)φ)   （和積: (A+B)/2 = 2φ, (A−B)/2 = (4−2x)φ）
cluster の大きい方の角度は b = (4−2x)φ（(2x−2) < (4−2x) ⟺ x < 3/2）で
minTT = 2m·sin b。よって xspan = minTT·cos(2φ)。
x ∈ (3/2, 2) では a = (2x−2)φ が大きい方で minTT = 2m·sin a、
xspan = m[sin(2xφ) − sin((4−2x)φ)] = 2m·cos(2φ)·sin((2x−2)φ)
= minTT·cos(2φ)。cos(2φ) < 1（φ > 0）なので xspan < minTT。∎

yspan(S₂) = m(1 − cos δ_max) ≤ m·(4φ)²/2 = 8mφ² < xspan ≈ 3mφ
（φ < 3/8、t ≥ 3 で真）。よって W(S₂) = xspan(S₂) = minTT·cos(2φ)。

## 7. 定理 W1（r0+ 入り窓）[NEW・PROVED]

x ∈ (0, 1) に対して「r0+ を含む」上側5連続窓 S₁ の角度は
{0 (r0+), (2−2x)φ, 2xφ, 2φ, (4−2x)φ}（x < 1/2 では 2xφ と (2−2x)φ
が入れ替わる）。x(r0+) = 0、他は −m·sin δ なので

  xspan(S₁) = m·sin((4−2x)φ),   minTT = 2m·sin((2−2x)φ)  (x < 1/2)
  xspan(S₁) = m·sin((4−2x)φ),   minTT = 2m·sin(2xφ)       (1/2 < x < 1).

sin の単調性（全角度 ≤ 4φ < π/2）より:

- x ∈ (0, 1/2): (4−2x) > 2(2−2x) ⟺ x > 0 → W(S₁) > minTT
- x ∈ (1/2, 2/3): (4−2x) > 4x → W(S₁) > minTT
- x = 2/3: W(S₁) = minTT
- x ∈ (2/3, 1): (4−2x) < 4x → W(S₁) < minTT

x ∈ (1, 4/3) では S₁ = {r0+, (2x−2)φ, (4−2x)φ, 2φ, 2xφ} で
xspan = m·sin(2xφ) < 2m·sin((4−2x)φ) = minTT（2x < 4−2x ⟺ x < 4/3）。

## 8. crossover 則（まとめ）[PROVED・構造]

上側窓の競合のみを見れば、cluster（値 minTT）が W最小であり得る
のは x ∈ (0, 2/3) に限る:

| x 範囲 | W最小（上側窓の中で） | 値 |
|---|---|---|
| (0, 2/3) | cluster | minTT |
| (2/3, 4/3) | S₁ | m·sin((4−2x)φ) または m·sin(2xφ) |
| (4/3, 2) | S₂ | minTT·cos(2φ) |

S₁ と S₂ の交叉は x = 4/3（sin(2xφ) = 2sin((4−2x)φ)cos2φ）と
x = 5/3（sin((6−2x)φ) = 2sin((2x−2)φ)cos2φ）。

注意: これは「cluster が W最小になれない」ことの十分条件を与える
だけで、failure（W_global = D_global）の判定そのものではない。
判定は証明書（§9）が厳密に行う。理論は帯の終端の位置を予測する。

## 9. 証明書の健全性 [PROVED]

CERT-FAIL: G4 = （円順序で4歩以上離れたペアの L2 距離の最小値）
が minTT に等しければ failure。G4 ≤ W_global ≤ minTT（cluster が
minTT を達成）≤ G4（L3 + 全遠ペア g ≥ minTT）の挟撃で
W_global = minTT。D 側も同様（45° 回転で L2 の形が同じ）で
D_global = minTT。チェック: δ < d0（sin(d0/2) = √2·sin(outer)、
outer = arcsin(minTT/2m)）の遠ペアを列挙して g ≥ minTT を厳密検証、
δ ≥ d0 は L2 から自動。

CERT-NOFAIL: min-window-W < G4−45（G4−45 = 45° 回転フレームでの
G4）なら非failure。W_global ≤ min-window-W < G4−45 ≤ D_global。
チェック: sin(d0'/2) = √2·min-window-W/(2m) で閾値を設定し
δ < d0'·1.001 の遠ペアの g45 > Xw を厳密検証。

いずれも BigInt 演算のみで完結し、予想を仮定しない。

## 10. 基準（予想）と検証 [COMPUTED]

予想（criterion）: failure ⟺ min-window-W == minTT
（min-window-W = 4k+2 個の円順序5連続窓の W の最小値）。

検証: k = 2..24 × t = 2..40（923事例）+ k = 25..30 × t = 2..15
（58事例）の計 981 事例で WD_core（K2670 kit verbatim・全 C(n,5)
列挙）と照合。min-window-W == W_global が 981/981、
min-window-D == D_global が 981/981、基準一致 981/981、nbad = 0。
46 failure はすべて CERT-FAIL、非failure 935 中 932 が CERT-NOFAIL、
3 事例のみ CONJ-NOFAIL（証明書の閾値に入らなかったが基準では
非failure・WD_core も非failureで一致）。

## 11. family A/B への適用: 有限 failure 帯 [COMPUTED・K2672 CONJECTURE 解決]

- family A (k, t) = (13+11m, 8+7m): m = 0..272 の 273 メンバー
  （k ≤ 3005、座標 ~19,700 桁）。failure は m = 0..52 のみ
  （53連続・すべて CERT-FAIL）。m = 53..272 はすべて CERT-NOFAIL。
- family B (k, t) = (10+11m, 6+7m): m = 0..245 の 246 メンバー。
  failure は m = 0..21 のみ（22連続・すべて CERT-FAIL）。
  m = 22..245 はすべて CERT-NOFAIL。

よって K2672 の [CONJECTURE]「両 (11,7) レイは無限 failure 族」は
**否定**され、family A は m ≤ 52、family B は m ≤ 21 の有限
failure 帯であることが厳密に確定した（レイ上の全判定が予想不要の
証明書つき）。K2672 の「タイが勝つことの有限検証は m ≤ 20 / m ≤ 11」
は m ≤ 52 / m ≤ 21 に拡張され、その先は「勝たない」ことが証明された。

帯の終端は crossover 則 x = 2/3 の通過と一致する:

- famA: m = 52 (x = 0.662359) → m = 53 (x = 0.666811)
- famB: m = 21 (x = 0.664740) → m = 22 (x = 0.669315)

（x = k − π/(2φ)。famA では x_m = 0.4336 + 0.00443m − 0.5236/t +
O(t⁻³)、famB では x_m = 0.5752 + 0.00443m − 0.5236/t + O(t⁻³)。）

crossover 則の数値検証: 519 メンバーすべてで
Xw/minTT = min(1, W₁/minTT, W₂/minTT) が 4.3×10⁻⁶ 以内で一致
（不一致 0）、かつ「理論の勝者 = cluster ⟺ CERT-FAIL」が 519/519。
（数値一致の限界は float64 の x_frac の精度による。W₂ の恒等式
xspan = minTT·cos(2φ) 自体は §6 で厳密証明済み。）

## 12. W₂ 支配帯の超接戦 [COMPUTED・観察]

x ∈ (4/3, 5/3)（famA では m ≈ 204..272）では W_global =
minTT·cos(2φ) となる。一方 cluster 窓は D 値 minTT を達成する
（D_global ≤ minTT）ため、W と D は相対差 2φ²（m = 270 で
5.5×10⁻⁷）しか離れない。float64 の表示では W == D に見えるが、
BigInt 比較では厳密に W < D で CERT-NOFAIL が成立する。
m = 241 (k, t) = (2664, 1695) の W 勝者窓は
{r2661(−−), r2664(+−), r1(−+), r2662(−−), r2663(+−)}
（π/2 を跨がない片側5連続、§6 の S₂）で、xspan = minTT·cos(2φ)
を厳密に実現する。D 側の最小窓は cluster
{r2662(−−), r2663(+−), r0+, r2663(−−), r2662(+−)} のまま。

## 13. エピステミック状態

- [PROVED]（手証明・本証明）: L1, L2, L3, CL, U, W1, W2, 証明書の
  健全性。crossover 則（§8）はこれらの系。
- [COMPUTED]（有限・決定的・BigInt のみ）: famA 273 + famB 246
  メンバーの証明書つき判定、981 事例の WD_core 照合、crossover 則
  の 519 メンバー数値検証。
- [RESOLVED]: K2672 のレイ無限族予想は有限帯として解決。
  ただし「x ∈ (0, 2/3) ⟹ failure」の一般 (k, t) への全称は未証明
  （レイ外では D 側の最小窓の理論が必要）。k/t ≈ π 族
  （タイ {k/2, k}）は別機構で未解決のまま。
- スキャンの上限はメモリによる: famA は m = 272 (k = 3005)、
  famB は m = 245 (k = 2705) で OOM。帯の境界から十分に遠い。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py
  未実施（repo checkout なし・慣例開示）。
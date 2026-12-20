---
id: K2751
title: "定理 F_j 右腕の死 k_ra_end の閉形式と k_death 高次構造 [COMPUTED・Taylor は機械確認]: (1) **k_ra_end 閉形式** [ASYMPTOTIC] — 右腕 r = k−(j+3) の ep− θ_lo 端値は h_ra(u) = 1.5u − (4j²+14j+81/8)u² − (4j²+14j+189/16)u³ + O(u⁴)（u = π/(4k−3)・Taylor 係数手計算+機械確認）より **k_ra_end(j) ~ π(4j²+14j+81/8)/6 + 3/4**。endpoint-sign 判定（K2750 系 E− で厳密）は実測 12/12 を完全再現し j=13..20 を新規決定: 455, 519, 587, 660, 736, 817, 902, 991。(2) **0.68 定数の正体** [PROVED as limit] — k_ra_end/k_death → 2/3（(2/3)·(4j²+14j+81/8)/(4j²+13j+8) → 2/3）。K2749 追補⑧の観測 0.68 は j≈12 での pre-asymptotic 値（漸近比 0.6798 = 観測 0.680）で、新定数ではない。(3) **k_death 3次項の正体** [COMPUTED] — h_{j+2}(θ_lo) = u − Au² − Du³ + O(u⁴)（A = 4j²+13j+8・D = 3j²+39j/4+175/24・機械確認）。u³ 項は実数交叉 k* を +πD/(4A²) ≤ 0.026（j=1 で最大・O(1/j²) で減少）しか動かさず、**実測との ±0.5 ずれの主因は u⁴ 以上の項 + floor 効果（実測整数 = floor(k*)・K2750 12/12）であり u³ ではない** — 前セッション（2145z）の「3次項がずれの主因」仮説の訂正。"
kind: proposition
status: computed
aliases: []
topics:
- famladder
- conditional-forms
- famdrift
relations:
- type: extends
  target: K2749
  note: 追補⑧の未解決「k_ra_end の閉形式（0.68 定数の導出）」をクローズ。0.68 は 2/3 への漸近の pre-asymptotic 値と特定
- type: depends_on
  target: K2750
  note: k_ra_end の決定に系 E−（endpoint-sign ⟺ 内部根・PROVED）を使用。bisection による実数交叉 k* と floor 構造も K2750
- type: related
  target: K2743
  note: famdrift atlas の右腕行（lifetime 観測）の閉形式化。k_ra_end は右腕 member の ep− 条件付きの最終 k
artifacts:
- path: research/experiments/mono-edgesign-2245z-20261220/README.md
  role: writeup
  note: (F)/(G) 節: k_ra_end Taylor・閉形式・0.68→2/3・k_death 3次項
- path: research/experiments/mono-edgesign-2245z-20261220/PROOF.md
  role: proof
  note: k_ra_end・k_death の u³ までの Taylor 手導出（2k·u = π/2+3u/2 の展開・g(π/2−x) = g(x)・f(π/2−x) = −f(x)）と u³ 補正 +πD/(4A²) の摂動計算
- path: research/experiments/mono-edgesign-2245z-20261220/mono.js
  role: verification-script
  note: モード [6]/[7]/[8]: Taylor 係数の数値確認（u⁴ 残差）・k_ra_end 決定 j=1..20・k_death u³ 補正の大きさ
- path: research/experiments/mono-edgesign-2245z-20261220/outputs/mono-results.txt
  role: verification-output
  note: 最終実行の出力（2 回実行で byte 一致・決定的）
---

## 概要

K2749 追補⑧の残課題「k_ra_end の閉形式（0.68 定数の正体）」と
「k_death の3次項」を閉じた。k_ra_end の漸近閉形式を導出し、
0.68 が 2/3 への漸近の pre-asymptotic 値であることを特定、
k_death の ±0.5 ずれの主因が u³ ではなく u⁴ 以上 + floor であることを
示した（前セッション仮説の訂正）。

## k_ra_end の Taylor 導出 [ASYMPTOTIC]

右腕 r = k−(j+3) の ep− θ_lo 評価。u = π/(4k−3) とすると
2k·u = π/2+3u/2 なので

- 2(k−j−3)u = π/2 − (2j+9/2)u ⟹ g 部は g((2j+9/2)u)
- fi·u = π/2 − (2j+5/2)u ⟹ f 部は −f((2j+5/2)u)
- box: −g(2u) − [cos(3u/2) − sin(3u/2)]

各因子を O(u³) まで展開して整理すると

    h_ra(u) = 1.5u − (4j²+14j+81/8)u² − (4j²+14j+189/16)u³ + O(u⁴)

（u・u²・u³ 係数とも手計算と機械確認で一致・u⁴ 残差は bounded）。
1.5u − C2u² の零点 u* ≈ 3/(2C2) から

    k_ra_end(j) ~ π(4j²+14j+81/8)/6 + 3/4。

## 決定値 [COMPUTED・判定自体は厳密]

endpoint-sign 判定（K2750 系 E− により内部根判定と同値・PROVED）で
k_ra_end を走査決定（cap = 漸近式+30・観測マージン ≥ 29）:

- j=1..12（実測と完全一致 12/12）: 16, 29, 47, 69, 95, 126, 160, 199,
  242, 289, 340, 396
- j=13..20（新規）: 455, 519, 587, 660, 736, 817, 902, 991

## 0.68 定数の正体 [PROVED as limit]

k_death ~ πA/4+3/4（A = 4j²+13j+8・K2749）との比は

    k_ra_end/k_death → (2/3)·(4j²+14j+81/8)/(4j²+13j+8) → 2/3

で、j=12 における漸近比は 0.6798 = 観測値 0.680。K2749 追補⑧の
「ra_end/k_death → 0.68」は 2/3 への収束の pre-asymptotic スナップ
ショットであり、独立した定数ではない。実測比列: 0.800, 0.725,
0.712, 0.704, 0.693, 0.696, 0.690, 0.686, 0.686, 0.683, 0.680, 0.680
（j=1..12・単調収束ではなく j=5..6 で微小な非単調）。

## k_death の3次項 [COMPUTED]

linger r = j+2 の同展開:

    h_{j+2}(u) = u − Au² − Du³ + O(u⁴),
    A = 4j²+13j+8,  D = 3j²+39j/4+175/24.

u = Au²+Du³ を摂動解くと u* = 1/A − D/A³ で、k* = (π/u*+3)/4 は
2次式の値から +πD/(4A²) だけずれる。この補正は j=1..12 で
最大 0.026（j=1）・O(1/j²) で減少。**よって k_death 漸近式と実測整数の
±0.5 ずれの主因は u³ ではなく u⁴ 以上の項 + floor 効果**
（実測整数 = floor(k*) は K2750 で 12/12）。2145z セッションの
「3次項がずれの系統的成分」という仮説は、u³ の係数導出により
否定された（係数の存在は正しいが大きさが不足）。

## エピステミック状態

- Taylor 展開（両式）: 係数は手計算+機械確認 [COMPUTED]。
  閉形式は [ASYMPTOTIC]（u³ 打ち切り・誤差項未評価の大 j 漸近）。
- k_ra_end 決定値: 判定は E− で厳密 [COMPUTED]、cap は観測マージン
  ≥ 29 のヒューリスティック。
- 0.68 → 2/3: 極限の評価は [PROVED as limit]（2つの漸近式の比の
  極限。漸近式自体は ASYMPTOTIC なので全体では COMPUTED 扱い）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。

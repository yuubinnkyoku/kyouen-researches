# PROOF.md — WITNESS-ABOVE (witness-above-1805z-20261220)

2026-12-20 1805z セッション (fast lane s11)。K2736 (RUNG-WITNESS) の未解決
「witness 値の below 分類の全称化」に回答する。ただし出版データと BigInt
直接比較の両方で、有限列挙で観測されている事実の方向は「witness 値は
常に box_q0 より**上** (never-below)」である (§0・§6 参照。K2736 本文の
「常に below」は方向の誤記)。本証明はこの補正された方向を全称化する。

## 0. 方向の有限検証 (動機)

- k=22 ep− spot 294/11 (出版 xcheck42.json: belowDistinct 530・rank 531):
  singleprobe.js (K2735 kit と verbatim) の全 C(90,5) = 43,949,268 列挙で
  達成単原子形式はちょうど 22 個 {+2g_2, …, +2g_42, +2f_44} (K2736 系1
  どおり・outputs/singleatom-achieved-2spots.json)。その 22 値の BigInt
  比較ですべて box_q0 = g2+g44 より真に大 (最小は +2g42・相対マージン
  0.28%)。すなわち単原子形式は below 集合 (530 形式) のどれでもない。
- witabove.js sweep モード: k=3..25 両窓の簡約有理 spot B ≤ 20 全列挙
  (1,885 spot・26,294 BigInt 検査) で違反 0 (すべて witness > box_q0)。

## 1. 設定と記法

- 整数 A, B > 0、N = A²+B²、z = A+Bi = √N·e^{iθ}、k ≥ 3。
- 窓 (K2685 定理 QG):
  ep− = (π/(4k−3), π/(4k−4))、ep+ = (π/(4k−4), π/(4k−5))。
- w := 2θ、g(x) := cos x + sin x、f(x) := sin x − cos x。
- 原子 (K2701 GEN-K-ATOMID / K2736 恒等式 1):
  g_{2r} = N^k·g(rw)、f_{2r} = N^k·f(rw)。
- box_q0 pin (K2685):
  - ep−: box_q0 = N^k·[g(w) + g(kw)] (= +g2+g_{2k})
  - ep+: box_q0 = N^k·[f(kw) + g(kw)] = 2N^k·sin(kw) (= +f_{2k}+g_{2k})
- witness 値 (K2736 定理 1): rung r の 6 点集合 S_r = {両極} ∪ rung_r の
  6 個の 5 点部分集合はすべて box5 = 2M_r = 2N^k·(|cos rw| + |sin rw|)
  を達成する。

## 2. 補題 W (窓内の象限位置・すべて開区間評価・機械不要)

k ≥ 3 に対し:

- (a) ep−: 0 < rw < π/2 (r ≤ k−1)・π/2 < kw < π。
- (b) ep+: 0 < rw < π/2 (r ≤ k−2)・π/2 < rw < π (r ∈ {k−1, k})・π/2 < kw < π。
- (c) ep−: w ∈ (w_lo, w_hi) := (2π/(4k−3), π/(2(k−1))) ⊂ (0, π/4]・
  kw ∈ (π/2, π/2·k/(k−1)) ⊆ (π/2, 3π/4)。

証明は各行 1 行の分数比較:
ep− で (k−1)w < (k−1)·π/(2(k−1)) = π/2・kw > k·2π/(4k−3) > π/2
⟺ 4k > 4k−3・kw < k·π/(2(k−1)) = π/2·k/(k−1) ≤ 3π/4 ⟺ k ≥ 3・
kw < π ⟺ k/(k−1) < 2。ep+ で rw ≤ (k−2)·2π/(4k−5) < π/2
⟺ 4k−8 < 4k−5・(k−1)w > (k−1)·π/(2(k−1)) = π/2 (開)・
kw < 2kπ/(4k−5) < π ⟺ 2k < 4k−5 ⟺ k ≥ 3。∎

## 3. ep+ 側の証明 (2 行)

すべての witness > 2N^k: r ≤ k−2 では rw ∈ (0, π/2) (開) より
g(rw) > 1 (cos x + sin x は (0, π/2) で > 1)。r ∈ {k−1, k} では
rw ∈ (π/2, π) (開) より f(rw) > 1 (f は (π/2, π) で凹
(f'' = −sin x + cos x < 0)・端点値 f(π/2) = f(π) = 1 ゆえ内部で > 1)。
よって witness = 2N^k·(>1) > 2N^k。

box_q0 < 2N^k: kw ∈ (π/2, π) (開) より sin(kw) < 1。

ゆえ witness > 2N^k > box_q0 (全 r)。∎

## 4. ep− 側の証明

box_q0 = N^k[g(w) + g(kw)]。まず g(w) > 1 > g(kw)
(w ∈ (0, π/4] ⊂ (0, π/2) より g(w) > 1・kw ∈ (π/2, π) より
cos kw < 0 ⟹ g(kw) < sin kw ≤ 1)。

**(I1) r = 1**: witness = 2g(w) > g(w) + g(kw) ⟺ g(w) > g(kw)。∎

**(I3) r = k−1 (バインディング)**: u := π/2 − (k−1)w とおく。
u ∈ (0, w): u > 0 ⟺ w < π/(2(k−1)) (窓上端・開)・
u < w ⟺ π/2 < kw (補題 W (a))。(k−1)w = π/2 − u より
g((k−1)w) = sin u + cos u・kw = π/2 + (w−u) より
g(kw) = cos(w−u) − sin(w−u)。主張は

  G(u) := 2(sin u + cos u) − g(w) − cos(w−u) + sin(w−u) > 0。

固定 w ∈ (0, π/2) に対し
G''(u) = −2 sin u − 2 cos u − cos(w−u) − sin(w−u) < 0
(u ∈ (0, w)・w−u ∈ (0, π/2) で sin + cos > 0) ゆえ G は u について
厳密凹。よって [0, w] 上の min は端点:

  G(0) = 2 − g(w) − (cos w − sin w) = 2 − 2 cos w > 0
  G(w) = 2g(w) − g(w) − (1 − 0) = g(w) − 1 > 0

ゆえ G(u) > 0 (u ∈ (0, w))。**この補題は k に依らず
(w, u) ∈ (0, π/2) × (0, w) で無条件に成立する** (機械検証不要の
閉形式証明)。∎

**(I2) r = k−2 (k ≥ 4)**: g(x) = √2·cos(x − π/4) は (0, π/2) で
|x − π/4| の厳密減少関数。(k−1)w > π/2 − w > π/4 ゆえ
|(k−1)w − π/4| = (k−1)w − π/4。
- (i) (k−2)w ≥ π/4 なら |(k−2)w − π/4| = (k−2)w − π/4 < (k−1)w − π/4。
- (ii) (k−2)w < π/4 なら π/4 − (k−2)w < (k−1)w − π/4
  ⟺ π/2 < (2k−3)w ⟺ w > π/(4k−6)。窓の左端
  w_lo = 2π/(4k−3) = π/(2k−1.5) > π/(4k−6) ⟺ 2k > 4.5 ✓ (k ≥ 3)。

いずれも g((k−2)w) > g((k−1)w) を与え、I3 と合わせて
2g((k−2)w) > 2g((k−1)w) > g(w) + g(kw)。∎

**(内点) r ∈ [2, k−3]**: r ↦ |rw − π/4| は凸 (線形関数の絶対値) なので
r ∈ [1, k−2] で |rw − π/4| ≤ max(|w − π/4|, |(k−2)w − π/4|)。ゆえ
g(rw) ≥ min(g(w), g((k−2)w)) (補題 W (a): rw ∈ (0, π/2)) となり
2g(rw) ≥ min(2g(w), 2g((k−2)w)) > g(w) + g(kw) (I1 ∪ I2)。∎

**(I4) r = k**: 主張 2f(kw) > g(w) + g(kw) は (f + g = 2 sin より)
2(sin kw − cos kw) > g(w) + (cos kw + sin kw) ⟺
Φ(w) := sin kw − 3 cos kw − g(w) > 0 と同値。

Φ'(w) = k(cos kw + 3 sin kw) + sin w − cos w。
kw ∈ (π/2, 3π/4) (補題 W (c)) で h(y) := cos y + 3 sin y は減少
(h'(y) = −sin y + 3 cos y < 0・sin y > 0 ∧ cos y < 0) ゆえ
h(kw) > h(3π/4) = −√2/2 + 3√2/2 = √2。また sin w − cos w > −1
(w ∈ (0, π/2))。よって Φ'(w) > k√2 − 1 ≥ 3√2 − 1 > 0 で Φ は厳密増加。

Φ(w_lo) を評価する。x := π/(4k−3) ∈ (0, π/9] (k ≥ 3) とおくと
w_lo = 2x・kw_lo = 2kπ/(4k−3) = π/2 + 3x/2 (直接計算) なので

  Φ(w_lo) = cos(3x/2) + 3 sin(3x/2) − cos 2x − sin 2x =: ψ(x)。

ψ(0) = 0。ψ'(x) = −(3/2)sin(3x/2) + (9/2)cos(3x/2) + 2 sin 2x − 2 cos 2x。
x ∈ (0, π/9] で 3x/2 ∈ (0, π/6] ゆえ sin(3x/2) ≤ 1/2・cos(3x/2) ≥ √3/2・
sin 2x ≥ 0・cos 2x ≤ 1 より
ψ'(x) ≥ −3/4 + (9/2)(√3/2) + 0 − 2 = (9√3 − 11)/4 > 0
(9√3 ≈ 15.588 > 11)。ゆえ ψ は (0, π/9] で増加・ψ(x) > ψ(0) = 0、
したがって Φ(w) > 0。∎

以上 (I1)・(I3)・(I2)・(内点)・(I4) で全 r ∈ {1, …, k} について
witness > box_q0 (ep−)。∎

## 5. 系 (never-below 分類の全称化)

K2736 定理 1 (各形式 6 witness の達成・全称) と合わせて:
**k ≥ 3・窓内の任意の有理 spot t = A/B (B 制限なし) で、k 個の窓パターン
単原子形式 (K2736 系1: ep− {+2g_2,…,+2g_{2k−2}, +2f_{2k}}・
ep+ {+2g_2,…,+2g_{2k−4}, +2f_{2k−2}, +2f_{2k}}) はすべて達成かつ
box_q0 より真に上**。ゆえ:

1. これら単原子形式の below 分類は窓内定数「never」である
   (prescan の always/conditional/never 3 分類で常に never 側)。
2. q0 rank の below 集合 (always + conditional) は単原子形式を含まない
   (全 k ≥ 3・全 spot)。
3. witness 値の最小は常に r = k−1 (ep−: +2g_{2k−2}・ep+: +2f_{2k−2})
   である:
   - ep−: r=k−1 の π/2 からの距離 u が r=k の距離 w−u より小さい
     ⟺ u < w/2 ⟺ π/2 < (k−1/2)w ⟺ w > π/(2k−1)・
     w_lo = π/(2k−1.5) > π/(2k−1) ✓。他の rung は I2/内点と同じ
     距離比較でより遠い。
   - ep+: r=k−1 の距離 (k−1)w−π/2 が r=k−2 の距離 π/2−(k−2)w
     より小さい ⟺ (2k−3)w < π ⟺ w < π/(2k−3)・
     w_hi = π/(2k−2.5) < π/(2k−3) ✓ (r=k 側は自明)。
   そして窓上端 θ → π/(4k−4) で witness(r=k−1) → 2N^k に漸近し、
   box_q0 は同じ点で 2N^k·cos(π/(2(k−1))) < 2N^k に漸近する
   (差の主項は 2N^k·π²/(8(k−1)²))・O(1/k²) 縮小は grid 検査の最小
   マージン 7.10e-4 (k=60) と整合する)。

スコープの明示: 「他の単原子形式が達成されない」(K2736 の n = k の
正確性・未解決 (1)) は本項の範囲外。達成されている k 形式の
below 分類が never であることのみを全称化する。

## 6. K2736 記述との整合 (corrigendum)

K2736 §限界は「窓内では witness 値 k 個が常に below であることが
有限列挙で観測されている」と記すが、出版データ (xcheck42.json の
belowDistinct/rank・prescan42 の belowForms) と BigInt 直接比較
(§0) の両方で方向は逆 (常に above / never-below) である。
本項は補正された方向を全称証明したものであり、K2736 の問い
「witness 値の below 分類の全称化」(同項 未解決 (2)) には回答する。
K2736 への追記は本項の relation に従う (項目本文は変更しない)。

## 7. 機械検証 (witabove.js・outputs/witabove-results.json)

- **sweep** (BigInt 完全): k=3..25 両窓・簡約有理 spot B ≤ 20 全列挙
  (窓端は相対 1e-9 マージンで skip・開示)。1,885 spot・26,294 検査・
  違反 0。最小相対マージン 0.222% (k=25 ep− spot 611/20・r=24 = +2g48)
  — バインディング rung は全窓で一貫して r = k−1 (§5.3 の理論と整合)。
- **grid** (float・実数主張): k=3..60 両窓・開区間 4001 点・違反 0。
  最小 (N^k で正規化した) マージン 7.10e-4 (k=60 ep−・r=59) — O(1/k²)
  縮小。
- **proofcheck**: 手証明の各ステップ (I1・I2・I3・I4・内点凸性・
  G の凹性・ψ の単調性) を k=3..60 × 2000 点で数値確認 (全 true)。
  worst は I3 の 7.12e-4 (バインディングであることと整合)。
- **singleatom-achieved-2spots.json**: singleprobe.js (K2735 kit と
  verbatim) で k=22 の ep− 294/11・ep+ 449/17 の全列挙
  (各 43,949,268 subset) を実行し、達成単原子形式 22 個が K2736 系1
  の閉形式と完全一致することを確認 (§0 の「達成」と「above」の
  両方の根拠)。
- **決定性**: witabove.js は 2 回実行で outputs byte 一致
  (sha256 970b372f…)。

## 7b. out-of-sample バッテリー (出版 prescan データ・ooscheck.js/pincheck.js)

K2741 より前に他セッションが生成・出版した prescan データ
(kits s12..s50・k=7..25・k=23 を除く 18 ファイル・1,419 spot) に対して:

- **never-below (本命)**: 全 spot の belowForms (完全リスト) に窓パターン形式が
  1 個も現れない。違反 0 (18 ファイル・両窓・1,419 spot)。k=25 (s50・83 spot)・
  k=24 (s48・77 spot) を含むため、本定理の予測は新しい k でも out-of-sample で
  完全成立。
- **達成整合**: singleAtomAchieved 計数 = k・singleIdents サンプル ⊆ パターン
  (全ファイル・全 spot)。
- **pin 整合 (pincheck.js)**: belowForms の全形式の BigInt 値が真の box_q0 pin
  (K2685 QG) 未満であることを直接検査し、全 18 ファイルで整合。
  副産物: prescan30 (k=16)・prescan32 (k=17) の boxq0 ラベル (+g2+g30) は
  真の pin (+g2+g32 / +g2+g34) と異なるが、データ自体は真の pin と整合
  (ラベルのみの誤り)。
- **決定性**: runbattery.js 2 回実行で両 battery 出力 byte 一致
  (oos-battery sha256 293ae79b…・pincheck-battery sha256 0f993f55…)。

## 8. エピステミック状態

- 定理 (ep+ 2 行証明)・定理 (ep−: I1/I3/I2/内点/I4)・補題 W・系は
  **[PROVED]** (手証明・閉形式・機械区間認証に依存しない)。
- sweep/grid/proofcheck/singleatom は独立確認 [COMPUTED]。
- out-of-sample バッテリー (出版 18 ファイル・1,419 spot) は独立確認
  [COMPUTED] (入力データは他セッション生成・本定理の事前知識なし)。
- 11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

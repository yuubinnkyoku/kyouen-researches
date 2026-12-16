---
id: K2524
title: "45 三接平面の 18+27 分解の正体と、Eckardt 性が 1 = −1 に還元される理由 — 18 は座標ペア型 {x_i = z x_j}（Dolgachev–Duncan §5 が既知）、残る 27 は μ₃⁴/μ₃ の単一軌道で、twist (z,z'),(e,e'),(t,t') の一致条件 t = z e', t' z' = e' に代表平面の s = −1 を代入すると s = s²、つまり標数 2 だけが残る。45/18/81 という個数と各直線 2 個・5 個という profile は Hirschfeld・Huybrechts §3.8・Dolgachev–Duncan・Kadyrsizova らが既発表で、本項はその理由の特定であって新しい数ではない"
kind: proposition
status: computed
topics: [geometry, verification]
aliases:
- the 27 non-edge tritangent planes of the Fermat cubic are one orbit of the diagonal cube-root group
- the twist criterion for three concurrent lines on the Fermat cubic
- the diagonal tritangent planes are Eckardt exactly when 1 = -1
- why the Fermat cubic has 45 Eckardt points in characteristic 2 and 18 otherwise
- 45 三接平面の 18+27 分解と twist criterion
- Eckardt 性が 1 = −1 に還元される
relations:
- type: depends_on
  target: K2523
  note: "K2523 が星 18・三角形 27（奇標数）と 45 すべて星（標数 2）という分裂を確定し、自己極性では説明できないと結論した。本項はその 18 と 27 の正体（covector の零係数）と、極性とは別の理由を与える。K2523 の K1867 への帰属は誤りで本項の監査で判明した（K1867 の 45 は H(3,4) と 13 点で交わる平面）"
- type: depends_on
  target: K2522
  note: "K2522 の 45/18・二重点 81・各直線 profile を 7 体で再現した。ただし 81 は独立な量ではなく 135 − 3T の恒等式（135 は交わる直線対の数）、27q−63 と 27q−90 も 27(q+1) − D − 2T の書き換えである。本項はその恒等式を証拠として数えない"
- type: related
  target: K2520
  note: "K2520 の 27 直線 = GQ(2,4) の点という辞典は保たれる。本項の 18 と 27 は同じ 45 三つ組の上の分割で、srg(27,10,1,5) からは見えない"
- type: related
  target: K2519
  note: "cap 多項式 1+27x+216x²+720x³+1080x⁴+648x⁵+72x⁶ は本項の 7 体すべてで同値（ゲート cap-polynomial-blind）。本項の層は cap 多項式の外にある"
artifacts:
- path: research/experiments/w3q-fermat-eckardt-char-20261216/theory.py
  role: solver
  note: "twist の読み出しと検証、交点の閉じた式 [z e' : e' : z' : 1]・[t : t' z' : z' : 1]、criterion t = z e' かつ t' z' = e'、18 edge の covector、27 diagonal の μ₃⁴ 軌道、代表平面 {x0+x1+x2+x3=0} の 3 頂点"
- path: research/experiments/w3q-fermat-eckardt-char-20261216/skeleton.py
  role: solver
  note: "covector の零係数による edge / diagonal 分類、共点・三角形の判定、点ごとの重複度。平面は 135 交差対の張る平面だけを候補にし、直線の平面への所属は 2 点で判定する"
- path: research/experiments/w3q-fermat-eckardt-char-20261216/run.py
  role: solver
  note: "159 ゲート。7 体 × 27 直線でスケルトンを測り、edge の集合一致・diagonal の軌道一致・全 27 平面での criterion 一致・81 個の対角写像が直線を置換することを検査する"
- path: research/experiments/w3q-fermat-eckardt-char-20261216/output/model.json
  role: data
  note: "digest e992426a。フィールドごとの 45 平面の (members, 零係数, 共点/三角形) 行と Eckardt/double/点数の総数"
- path: research/experiments/w3q-fermat-eckardt-char-20261216/test_skeleton.py
  role: verifier
  note: "18 テスト。体の公理、PG(3,q) の直線数 (q²+1)(q²+q+1)、閉形式と全探索の一致（q=4,7）、criterion の全 27 平面一致、交点公式と実際の交点の一致、cap 多項式の K1865/K1867 再現"
scope: "Fermat 三次 x0³+x1³+x2³+x3³ の 27 直線を 3|q−1 の 7 体 GF(4)・GF(7)・GF(13)・GF(16)・GF(19)・GF(25)・GF(64) で数え上げた。criterion は twist の間の恒等式なので一般の q に効くが、検証はこの 7 体。3∤q−1 の GF(5)・GF(8)・GF(11) では直線が 3 本になり、同じ criterion が共点（q=8）と三角形（q=5,11）を与えることを確認した。"
evidence: "先行: 45/18 の二分と標数 2 での 45 到達は Hirschfeld, Finite Projective Spaces of Three Dimensions (1985) と Huybrechts, The Geometry of Cubic Hypersurfaces (CUP 2023) §3.8（『標数 2 では最大 45 が到達され、他の標数では最大 18』）に既出。Dolgachev–Duncan arXiv:1712.01167 の Table 5 は行 C₁₈（p≠3, |ℰ|=18）と行 C₄₅（p=2, |ℰ|=45, G=PSU₄(2)）を持ち、『p≠2 なら各直線は ℰ の点をちょうど 2 個、p=2 なら 5 個』と本項の profile をそのまま述べ、Lemma 5.3 は F₄ で 45 Eckardt 点 = X の全点とする。§5 は 45 三接平面のうち 18 が x_i + εx_j = 0 型であることを述べる。標数 2 で全 45 平面が星になることは Kadyrsizova–Kenkel–Page–Singh–Smith–Vraciu–Witt（arXiv:2007.12018）Cor. 5.2 の triangle-free ⟺ 非 Frobenius 分裂（Fermat のみ）と同値。したがって本項は新しい個数を主張しない。本項が特定するのは (a) 残る 27 平面が μ₃⁴/μ₃ の単一軌道で、その 3 直線が 3 つの異なる pairing から来ること、(b) 共点の条件 t = z e' かつ t' z' = e' と、代表平面の s = −1 の代入で s = s² すなわち 1 = −1 に還元されること、(c) 27 平面への推移性の機械検証、の 3 点。(a) の片割れ（18 が座標ペア型）は Dolgachev–Duncan §5 が先で、本項は (b)(c) と (a) の軌道側を担う。計算: covector の零係数は 7 体すべてで {2: 18, 0: 27}、零 1・3・4 個は 0。零 2 個の集合は {x_i = z x_j}（6 対 × 3 根）と一致、零 0 個は μ₃⁴/μ₃ の 27 類と一致。edge 平面の 3 直線は同一 pairing で座標点（x_i = z, x_j = 1, 他 0）を通るので標数によらず共点。交点: A = {x0 = z x1, x2 = z' x3}, B = {x0 = e x2, x1 = e' x3}, C = {x0 = t x3, x1 = t' x2} に対し A∩B = [z e' : e' : z' : 1], A∩C = [t : t' z' : z' : 1]、一致条件は t = z e' かつ t' z' = e'。代表平面 {x0+x1+x2+x3=0} の 3 直線は {x_a + x_b = 0, x_c + x_d = 0} で twist はすべて s = −1、criterion は s = s²、つまり s = 1、つまり −1 = 1。よって diagonal 平面は標数 2 でのみ共点。全 27 diagonal 平面で criterion と実測が一致（7 体）。81 個の対角写像が 27 直線を置換することも機械検証した。会合グラフは 7 体すべて srg(27,10,1,5)、cap 多項式は 7 体すべて [1,27,216,720,1080,648,72]（K1865 の 648、K1867 の 216 を再現）。較正: q≤11 で閉形式の直線集合が PG(3,q) の全直線の全探索と一致。退化: q=2 は x³=x で零集合が平面（7 直線）、q=3,9 は (x0+x1+x2+x3)³ で三重平面（13/91 直線）。"
---

## 何が問題だったか

K2523 は「奇標数では 45 三接平面のうち 18 が共点な星、27 が真正の三角形。標数 2 では 45 すべてが星」という分裂を確定し、自己極性では説明できない（相関の解空間が 0 次元）と結論した。だが (1) その 18 と 27 が何か、(2) なぜ標数だけが効くのか、は未解決だった。本項はその 2 点を決める。

先に断っておく。**個数そのものは新しくない。** 標数 2 で 45 が到達され他の標数では 18 が上限であることは Hirschfeld (1985) と Huybrechts §3.8 にあり、Dolgachev–Duncan の Table 5 は行 C₁₈ と行 C₄₅ を持ち、「p≠2 なら各直線は ℰ の点をちょうど 2 個、p=2 なら 5 個」という profile まで述べている。標数 2 で全 45 平面が星になるのは Kadyrsizova らの Cor. 5.2（triangle-free ⟺ 非 Frobenius 分裂、Fermat のみ）と同値である。本項の寄与は理由と同定に限る。

## 18 と 27 の正体

三接平面の covector `u` を canonical 化して零係数を数えると、7 体すべてで

| 零係数 | 個数 | 形 | 先行 |
|---|---|---|---|
| 2 | 18 | `{x_i = z x_j}`、`z³ = −1`（6 対 × 3 根） | Dolgachev–Duncan §5 |
| 0 | 27 | `μ₃⁴/μ₃` の 27 類 | 本項 |
| 1, 3, 4 | 0 | 現れない | — |

零 0 個の族が 1 軌道なのは、`x_i → c_i x_i`（`c_i³ = 1`）が `F` を保って直線と三接平面を置換し、代表平面 `{x₀+x₁+x₂+x₃ = 0}` の固定群がスカラー倍だけだからである。軌道の元はすべて `c_i^{−1}` を係数に持つので零係数は現れない。**この軌道側と推移性の機械検証が本項の (a) で、18 が座標ペア型であることは Dolgachev–Duncan が先である。**

edge 平面は計算なしで共点: `{x_i = z x_j}` の断面は `x_k³ + x_l³ = 0` で、3 直線はどれも座標点（`x_i = z`, `x_j = 1`、他 0）を通る。だから標数によらず Eckardt。

## diagonal 平面が標数だけを見る理由

各直線を twist の対で書く: `{x₀ = z x₁, x₂ = z' x₃}`、`{x₀ = e x₂, x₁ = e' x₃}`、`{x₀ = t x₃, x₁ = t' x₂}`。diagonal 平面の 3 直線は 3 つの異なる pairing から来る（同一 pairing の 2 直線は交わらないので平面に載らない）。

連立を解くと

- 1 本目と 2 本目の交点 `[z e' : e' : z' : 1]`（存在条件 `z e' = z' e`）
- 1 本目と 3 本目の交点 `[t : t' z' : z' : 1]`（存在条件 `t = z t' z'`）

一致条件は

```
t = z e'   かつ   t' z' = e'
```

代表平面 `{x₀+x₁+x₂+x₃ = 0}` の断面は `{x_a + x_b = 0, x_c + x_d = 0}` の 3 直線で twist はすべて `s = −1`。代入すると `s = s²`、つまり `s = 1`、つまり **`−1 = 1`**。だから代表平面が Eckardt なのは標数 2 のときに限り、軌道が残り 26 平面へそれを運ぶ。

## 恒等式と、そうでないもの

監査で判明した区別を明記する。交わる直線対は 135 本で、どの対も 1 点に載るので `D + 3T = 135`。したがって

- `T = 18` から `D = 81` は**恒等式**であって測定ではない。
- `27q − 63` と `27q − 90` も `27(q+1) − D − 2T` の書き換えである。

測定として意味を持つのは「`T` が 18 か 45 か」と「各直線に `2` が 2 個か 5 個か」の 2 点だけで、その 2 点は文献が既に持っている。本項の計算はそれを 7 体で再現し、理由を与えた。

## 較正

- 閉形式の 27 直線は q ≤ 11 で PG(3,q) の全直線（`(q²+1)(q²+q+1)` 本）の全探索と一致する。
- 会合グラフは 7 体すべて `srg(27,10,1,5)`、cap 多項式は 7 体すべて `[1,27,216,720,1080,648,72]`（K1865 の 648、K1867 の 216 を再現）。**cap 多項式はこの層を見ない。**
- criterion は代表平面だけでなく全 27 diagonal 平面で実測と一致する。
- `q = 2` は `x³ = x` で零集合が平面（7 直線）、`q = 3, 9` は `(x₀+x₁+x₂+x₃)³` で三重平面（13 本 / 91 本）。

## 訂正（丸 128）

`K2526` が本項の二点を訂正する。

1. **27 は内在的な族ではない。** 標数 2 では `J − I`（`x -> (S + x_i)`）が `X` の自己同型で、45 平面のうち 24 個を 18 と 27 の間で移す。したがって「残る 27 平面」は対角座標の重み 2 か 4 かという座標依存の区別である。`μ₃⁴/μ₃` の単一軌道という記述自体は正しいが、それは対角トーラスという部分群についての軌道であって、曲面の内在的な区別ではない。
2. **効いているのは標数であって `q = 4` ではない。** `J − I` は `F_2` 成分しか持たないので `F_16` でも `F_64` でも同じように働く。`F_4` が特別なのは Hermitian 曲面 `H(3,4)` と一致して 45 平面が 45 点の極平面と全単射になる点だけで、分裂の崩壊とは別の話である。

本項の `1 = −1` という判定（代表平面の 3 直線が共点になる条件）は正しいままで、上の 2 点はその判定が「どの範囲で内在的か」を言い直したものである。あわせて本項の「8 体」は誤りで、挙げている体は 7 体（`GF(4)`・`GF(7)`・`GF(13)`・`GF(16)`・`GF(19)`・`GF(25)`・`GF(64)`）だったので `7 体` に直した。

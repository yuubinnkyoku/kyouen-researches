---
id: K2737
title: "交差方程式の二次漸近法則と生存判定基準・k=16..22 層法則延長 [COMPUTED k=8..2560 方程式レベル・k=16..22 層レベル]: K2734 の 6 交差方程式 F(θ) = C(θ) の差 D = F−C は t = 4k−4・正規化窓位置 w のもとで **D(w) = (√2/2)·[(π/t)·A(w) + (π·B(w)+π²·C(w))/t²] + O(t⁻³)** と展開され、A・B・C は厳密有理係数の低次式 (導出は有限 trig-Taylor・剰余の一様 O(t⁻³) 評価は初等的・残差の t⁻³ 減衰を k=8..160 全 6 方程式で機械検証)。**生存判定基準**: A が閉窓 [0,1] に零点を持つことが層の漸近生存の必要条件 (A≠0 なら |D| ≥ (√2/2)(π/t)·min|A| が O(t⁻²) を圧倒し有限 k* で窓内根が消滅・出口側 = A 零点の側)。3 生存方程式はちょうど零点が端点に載る境界型: eq1 (ep− +2g{X−2} vs f{X−2}+f{X}) A=−2w (零点 w=0)・eq4 (ep+ +2f{X−2} vs g{X−4}+g{X−2}) A=2(w−1) (w=1)・eq5 (ep+ +f{X−4}+f{X} vs g{X−6}+g{X}) A=2(w−1) (w=1)。3 絶滅方程式の零点はすべて窓外: eq2 (g₄+f{X−4}) w=−1/3・eq3 (g{X−6}+f{X−4}) w=−1・eq6 (g₄+g{X}) w=4/3。**B=0 補題** (eq1/eq4/eq5): 形式と companion が同字母対 (ff vs gg) なら 4 原子の (ε,η) 寄与符号が同一になり、Σd = 6 (ep−) / 10 (ep+) のとき η が恒等的に相殺して **B = 0**。よって交差 t·A + πC = 0 は二次精度で厳密に解けて**閉形式** w*(eq1) = π/(2t−π)・1−w*(eq4) = π/(2t−π)・1−w*(eq5) = 5π/(2t−π) を得る。極限は w*·t → π/2・(1−w*)·t → π/2・(1−w*)·t → 5π/2 (k=2560 で 1.570972 / 1.571586 / 7.857928)。閉形式と厳密根の誤差は O(t⁻²) (k=2560 で 6.4e−9 / 5.4e−8 / 2.7e−7)。**絶滅しきい値** (連続 k 二分法・原子の連続延長 f{X−d} = sin((2k−d)θ−π/4)・g{X−d} = sin((2k−d)θ+π/4) は整数 k で従来規約と bit 一致): eq3 k* = 8.510508 (出口 w=0)・eq2 k* = 12.120719 (w=0)・eq6 k* = 12.620719 (w=1)・k*±1e−4 で根の有無がちょうど反転。**生存の全数値検証**: eq1/eq4/eq5 は k=8..2560 の全整数 k で窓内根を持ち (missing 0)・境界距離は狭義単調減少 (non-monotone 0)。**層法則の k=16..22 延長** (inv3.js 1350z kit 未変更を INV3_KS=16..22 で再実行 + layerlaw-ext.js): K2731 機構 (allIdentity・other=0・grid/exact 一致・coreWhole・contamBoundary) は全 k・全窓・全 7 形式で不変。検出 16 層すべて companionOk = true・rootShared = true (maxDiff = 0)・eqAtRoot = true。companion は k 普遍 (eq1 → +f{X−2}+f{X}・eq4 → +g{X−4}+g{X−2}・eq5 → +g{X−6}+g{X}・3/3 グループ UNIVERSAL)。**絶滅方程式の層は k≥16 で 1 つも検出されず** (生存判定基準の予測どおり)。spot サンプリングは薄い層 (幅 ~π/(2t)) を取りこぼす (k=16/20/22 ep−・k=17/20 ep+ で contam=0 と記録されるが層は存在): k=16 ep− の eq1 層内部 spot (1377,71) (w≈0.0166) で +2g30 達成 5 部分集合 10 = コア 6 + 境界専属 4・後者の grid 達成区間 [0, 0.0267] は閉形式 w* = π/(2·60−π) = 0.026950 (厳密根 0.027134) と分解能内で一致・k=17/18/21 の 4 個と同数。grid 区間 ↔ 層根 ↔ 閉形式の三方一致 (k=22 eq4: 0.980833 / 0.980113 / 0.980944)。**wstar v2 の ep+ η バグ修正**: 旧二次展開の ep+ η に偽定数項 (2−d) が混入し eq4/eq5 の B = −2 (正 0)・eq6 の B = 2−0.5w (正 −0.5w) だった。η = πw(5/2−d)/t² に修正。根軌跡と K2734 出版値との xcheck (32/32) は不変"
kind: computation
status: computed
aliases: []
topics:
- contamination-layers
- companion-form
- crossing-equation
- asymptotics
- extinction-threshold
- survival-criterion
- closed-form-root
- k-universality
- layer-census
relations:
- type: extends
  target: K2734
  note: K2734 の次課題「全称化 (k≥16・全層検出)」と「w* の閉形式」に回答 (k=16..22 層センサス・二次閉形式・生存判定基準)。根の完全な代数的特徴付けは未解決のまま
- type: depends_on
  target: K2731
  note: 層の検出には inv3 パイプライン (branch identity + grid 達成区間) を k=16..22 で再実行
- type: depends_on
  target: K2729
  note: 窓規約 (ep−: w=0 外側 / w=1 θ₀・ep+: 逆) と原子 trig 正規化を継承
- type: related
  target: K2733
  note: 量子化 +4/+24/+40 の層構造の漸近運命 (3 生存・3 絶滅) を一次係数 A の零点位置で説明
artifacts:
- path: research/experiments/layerlaw-ext-1450z-20261220/README.md
  role: experiment-report
  note: 二次漸近法則・生存判定基準・k=16..22 延長・k16 probe の全体報告
- path: research/experiments/layerlaw-ext-1450z-20261220/serieslaw.js
  role: code
  note: 修正済み A/B/C 表・残差 t⁻³ 検証・閉形式誤差・k=2560 極限・連続 k 絶滅しきい値
- path: research/experiments/layerlaw-ext-1450z-20261220/wstar.js
  role: code
  note: 根軌跡 k=8..80・K2734 出版値 xcheck 32/32・eps/eta 検査 (ep+ η 修正済み)
- path: research/experiments/layerlaw-ext-1450z-20261220/survcheck.js
  role: code
  note: 3 生存方程式の全整数 k=8..2560 根存在と単調性
- path: research/experiments/layerlaw-ext-1450z-20261220/layerlaw-ext.js
  role: code
  note: layerlaw.js の入出力パス変更版 (k=16..22 層分析)
- path: research/experiments/layerlaw-ext-1450z-20261220/k16probe.js
  role: code
  note: 薄い層の内部 spot による層人口検証 (k=16 ep− eq1 層・境界専属 4 部分集合)
- path: research/experiments/layerlaw-ext-1450z-20261220/outputs/serieslaw-results.json
  role: data
  note: A/B/C 表・seriesCheck・closedForm・limits・extinction の機械可読出力
- path: research/experiments/layerlaw-ext-1450z-20261220/outputs/layerlaw-ext-results.json
  role: data
  note: k=16..22 の層ごとの検証結果 (16 層・companionOk/rootShared/eqAtRoot 全 true)
- path: research/experiments/layerlaw-ext-1450z-20261220/outputs/inv3-ext-results.json
  role: data
  note: inv3.js (1350z kit 未変更) の k=16..22 生データ
- path: research/experiments/layerlaw-ext-1450z-20261220/outputs/survcheck-results.json
  role: data
  note: 生存の全整数検証の出力
- path: research/experiments/layerlaw-ext-1450z-20261220/outputs/wstar-results.json
  role: data
  note: 根軌跡・xcheck・epsChecks
- path: research/experiments/layerlaw-ext-1450z-20261220/outputs/wstar-v2.json
  role: data
  note: 修正済み二次係数と二次予測軌跡
- path: research/experiments/layerlaw-ext-1450z-20261220/MANIFEST-sha256.txt
  role: manifest
  note: kit 全ファイルの sha256
---

## 概要

K2734 は汚染層の境界が形式レベルの交差方程式 F(θ) = C(θ) の窓内根である
ことを特定したが、根の k 依存・漸近挙動・k≥16 での全称性は未解決だった。
本項は (1) 6 方程式の差の**二次漸近展開** (厳密有理係数 A, B, C)、(2) それ
から導かれる**生存判定基準** (A の零点位置が層の漸近的運命を決める)、
(3) 生存 3 方程式の**閉形式根**、(4) 絶滅 3 方程式の**有限しきい値 k***、
(5) **k=16..22 の層センサス** (機構・companion・根共有の全検証)、
(6) 薄い層の spot サンプリング欠落を閉じる **k16 probe**、を確定した。

## 手法

1. **二次漸近展開** (serieslaw.js): t = 4k−4・窓パラメータ化のもとで各
   原子の位相を aθ = π/2 + ε + η + O(t⁻³) と展開し
   (ep−: ε = π(3−2d+w)/(2t)・η = π(1−w)(d−3/2)/t²・
   ep+: ε = π(4−2d+w)/(2t)・**η = πw(5/2−d)/t² (定数項なし)**)、
   f = s2(1+x−x²/2)・g = s2(1−x−x²/2) (x = ε+η)・
   g₄ = s2(1+4π/t+(4πc₄−8π²)/t²) を代入して D = F−C を t⁻¹, t⁻² で整理。
   係数は手計算で有理数として確定し、残差 max|D − series| の t⁻³ 減衰を
   k=8..160・401 点 w グリッドで機械検証 (k=160 で ~8e−7・
   比は (316/636)³ ≈ 0.123 と整合)。
2. **生存判定**: 交差は t·A(w) + B(w) + πC(w) = 0。A が [0,1] で
   零点を持たないなら min|A| = c > 0 より大きい k で D が窓全体で
   符号一定になり根が消える。零点が端点なら根は O(1/t) の境界距離を
   保つ。絶滅しきい値 k* は原子の連続 k 延長 (偶数 d に対し
   f{X−d} = sin((2k−d)θ−π/4)・g{X−d} = sin((2k−d)θ+π/4)・整数 k で
   従来規約と bit 一致) で出口境界の D の符号を二分。
3. **層センサス**: 1350z kit の inv3.js を未変更で INV3_KS=16..22 として
   再実行 (BigInt 全列挙・1200 grid 分類) し、layerlaw-ext.js で
   companion 一様性・根共有・eqAtRoot・k 普遍性を検証。
4. **k16 probe**: k=16 ep− の eq1 層 (幅 w* ≈ 0.027) 内部の有理 spot
   (1377,71) で +2g30 の達成部分集合を全列挙し、grid 分類で境界専屬
   部分集合の区間を確認。

## 結果

### 二次係数表 (厳密有理係数)

| eq | 窓 | F | C | A(w) | B(w) | C(w) | A 零点 | 運命 |
|----|----|---|---|------|------|------|--------|------|
| eq1 | ep− | +2g{X−2} | f{X−2}+f{X} | −2w | 0 | 1+w | 0 | 生存 |
| eq2 | ep− | +g{X−4}+g{X} | g₄+f{X−4} | −(3w+1)/2 | (1−w)/2 | (55−6w−w²)/8 | −1/3 | k*=12.120719 |
| eq3 | ep− | +g{X−4}+g{X} | g{X−6}+f{X−4} | −1−w | 1−w | 9−3w | −1 | k*=8.510508 |
| eq4 | ep+ | +2f{X−2} | g{X−4}+g{X−2} | 2(w−1) | 0 | 2−w | 1 | 生存 |
| eq5 | ep+ | +f{X−4}+f{X} | g{X−6}+g{X} | 2(w−1) | 0 | 6−w | 1 | 生存 |
| eq6 | ep+ | +f{X−4}+f{X} | g₄+g{X} | (3w−4)/2 | −w/2 | 6+w−w²/8 | 4/3 | k*=12.620719 |

### 生存 3 方程式の閉形式と極限

```
w*(eq1)   = π/(2t−π)          w*·t    → π/2   (k=2560: 1.570972)
1−w*(eq4) = π/(2t−π)          (1−w*)·t → π/2   (k=2560: 1.571586)
1−w*(eq5) = 5π/(2t−π)         (1−w*)·t → 5π/2  (k=2560: 7.857928)
```

閉形式と厳密根の誤差は O(t⁻²): k=8 で 7.7e−4 / 8.2e−3 / 4.3e−2 →
k=2560 で 6.4e−9 / 5.4e−8 / 2.7e−7。全整数 k=8..2560 で根存在
(missing 0)・境界距離は狭義単調減少 (survcheck.js)。

### 絶滅 3 方程式のしきい値

連続 k 二分法 (k*±1e−4 で根の有無がちょうど反転):
eq3 k* = 8.510508 (出口 w=0)・eq2 k* = 12.120719 (w=0)・
eq6 k* = 12.620719 (w=1)。出口側は A の零点の側と一致
(eq2/eq3 は w<0 側・eq6 は w>1 側)。k=12 での根 w* = 0.003594 (eq2)・
0.980072 (eq6) は出口直前の値で、k=8..15 の層センサス
(K2734: eq3 は k=8 のみ・eq2/eq6 は k=12 まで) と整合。

### k=16..22 層センサス

- K2731 機構は全 k・両窓・全 7 形式で不変 (allIdentity・other=0・
  mism=0・coreWhole・contamBoundary)。
- 検出 16 層すべて: companionOk = true・rootShared = true
  (maxDiff = 0.00e+0)・eqAtRoot = true。
- companion k 普遍: eq1 → +f{X−2}+f{X} (検出 k=17,18,19,21)・
  eq4 → +g{X−4}+g{X−2} (k=16,18,19,21,22)・eq5 → +g{X−6}+g{X}
  (k=16..22 全 7 点)。**絶滅方程式の層は k≥16 で 0 個**。
- spot サンプリングの取りこぼし: k=16/20/22 ep− (eq1 層) と
  k=17/20 ep+ (eq4 層) は contam=0 と記録されるが、層幅 ~π/(2t) が
  最外有理 spot (B≤20) の間隔より小さいだけ。k16 probe (spot
  (1377,71)・w≈0.0166) で k=16 ep− eq1 層の人口を確認: 達成 10 部分
  集合 = コア 6 + 境界専属 4 (grid 区間 [0, 0.0267]・閉形式 0.026950・
  厳密根 0.027134)。境界専属 4 個は k=17/18/21 と同数。

### wstar v2 の ep+ η 修正

旧展開の ep+ η は偽の定数項 (2−d) を含み、eq4/eq5 の B を −2・eq6 の
B を 2−0.5w と誤っていた (この結果旧二次予測の極限は (π−2)/2 等となり
k=80 の数値と合わなかった)。η = πw(5/2−d)/t² への修正で B = 0 (eq4/eq5)
が導け、閉形式と数値の一致が O(t⁻²) で揃う。根軌跡 (一次) と
K2734 出版値との xcheck (32/32) には影響しない。

## 解釈

層の運命は companion 形式の選択を通じて**一次係数 A の零点位置**に
還元される: 零点が窓の端点に載る companion (f{X−2}+f{X}・
g{X−4}+g{X−2}・g{X−6}+g{X}) だけが生き残り、g₄ や g{X−6}+f{X−4} を
含む companion は有限 k* で絶滅する。これが K2734 の「companion の候補
数 = 層の個数」観察の漸近的な正体である: k を大きくすると各窓の層数は
ep− で 1・ep+ で 2 に漸近する (eq1 のみ・eq4+eq5)。eq1 と eq4 は
w ↔ 1−w・ep− ↔ ep+ の鏡像で同じ閉形式 π/(2t−π) を持ち、eq5 は同じ
A・異なる C(1) = 5 で 5 倍の厚みを持つ。

## 限界・注意

- [COMPUTED] 方程式レベルの根軌跡は k=8..80 (xcheck 済み)・全整数生存
  検証は k=8..2560・層レベルの検証は k=16..22 の spot サンプル検出層。
- 二次漸近の剰余の一様 O(t⁻³) 評価は初等的だが本項では数値検証のみ。
  生存判定基準の「必要」方向はこの評価の下での証明、端点零点の「十分」
  方向は閉形式と全整数検証による (一般論としては符号条件つき)。
- 閉形式は O(t⁻²) の補正を含む近似で、根の完全な代数的特徴付け
  (K2734 の未解決課題) は残る。三次項の決定は次課題。
- k=16/20/22 ep−・k=17/20 ep+ の層は probe (k=16 のみ実施) と
  方程式レベル根で存在が裏付けられるが、部分集合レベルの census は
  k=16 のみ実施済み。
- companion がなぜこの 3 種 (+ 絶滅 3 種) に限られるかの機構
  (rung 構造からの導出) は次課題。生存判定基準はその特徴付けの
  必要条件を与える。

## 再現

```sh
INV3_KS=16,17,18,19,20,21,22 node inv3.js   # 1350z kit (未変更)・約4分
mv inv3-results.json outputs/inv3-ext-results.json
node layerlaw-ext.js && node wstar.js && node serieslaw.js && node survcheck.js && node k16probe.js
```

全スクリプト 2 回実行で outputs/*.json byte 一致 (md5 比較)。
check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 採番履歴

- 2026-12-20 15:07Z に id K2735 として出版されたが、14:51Z 出版の
  K2735-s42-prescan (s42 prescan・1355z セッション) が K2735 を先取して
  いたことが 1545z セッションの main 確認で発覚したため、AGENTS.md の
  再採番ルール (先取優先・後出版側が次の空き番号へ) により本項を
  K2737 へ再採番した (2026-12-20 1548Z・fast lane s11)。本文・relations は
  無変更 (relations の K2734/K2731/K2729/K2733 はいずれも本項を指す)。

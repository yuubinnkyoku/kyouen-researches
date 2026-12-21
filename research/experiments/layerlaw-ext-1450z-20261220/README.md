# layerlaw-ext-1450z-20261220 — 層法則の k≥16 延長と交差方程式の二次漸近法則 (fast lane s11)

K2734 (companion-crossing 法則・k=8..15) の次課題 3 点のうち 2 点を完了し、
残り 1 点 (companion 特徴付け) に部分的回答 (生存判定基準) を得た。

## 成果

### 1. 二次漸近法則 (serieslaw.js)

t = 4k−4 と窓パラメータ化 (ep−: w=0 外側 / w=1 θ₀・ep+: w=0 θ₀ / w=1 外側)
のもとで、6 交差方程式の差 D = F−C は

```
D(w) = (√2/2)·[ (π/t)·A(w) + (π·B(w) + π²·C(w))/t² ] + O(t⁻³)
```

と展開され、A, B, C は**厳密な有理係数**の 1〜2 次式である (導出は有限
trig-Taylor 展開・係数は自明に一様な O(t⁻³) 剰余)。残差の t⁻³ 減衰を機械検証
(k=8..160・401 点 w グリッド・全 6 方程式で ratio ≈ (28/636)³)。

| eq | 窓 | 形式 F | companion C | A(w) | B(w) | C(w) | A の零点 | 運命 |
|----|----|--------|-------------|------|------|------|----------|------|
| eq1 | ep− | +2g{X−2} | f{X−2}+f{X} | −2w | 0 | 1+w | w=0 | 生存 |
| eq2 | ep− | +g{X−4}+g{X} L1 | g₄+f{X−4} | −(3w+1)/2 | (1−w)/2 | (55−6w−w²)/8 | w=−1/3 | k*=12.120719 |
| eq3 | ep− | +g{X−4}+g{X} L2 | g{X−6}+f{X−4} | −1−w | 1−w | 9−3w | w=−1 | k*=8.510508 |
| eq4 | ep+ | +2f{X−2} | g{X−4}+g{X−2} | 2(w−1) | 0 | 2−w | w=1 | 生存 |
| eq5 | ep+ | +f{X−4}+f{X} L1 | g{X−6}+g{X} | 2(w−1) | 0 | 6−w | w=1 | 生存 |
| eq6 | ep+ | +f{X−4}+f{X} L2 | g₄+g{X} | (3w−4)/2 | −w/2 | 6+w−w²/8 | w=4/3 | k*=12.620719 |

- **B=0 補題** (eq1/eq4/eq5): 形式と companion が同字母 2 原子対 (ff vs gg)
  なので 4 原子すべてが同一の (ε,η) 寄与符号を持ち、かつ Σd = 6 (ep−) /
  10 (ep+) が成り立つため η (二次窓補正) が恒等的に相殺し B = 0。
- **閉形式** (B=0・A,C 一次なので t·A + πC = 0 を厳密に解ける):
  `w*(eq1) = π/(2t−π)`、`1−w*(eq4) = π/(2t−π)`、`1−w*(eq5) = 5π/(2t−π)`。
  極限: w*t → π/2・(1−w*)t → π/2・(1−w*)t → 5π/2 (k=2560 で 1.570972 /
  1.571586 / 7.857928)。閉形式と厳密根の誤差は O(t⁻²) (k=2560 で
  6.4e−9 / 5.4e−8 / 2.7e−7)。
- **生存判定基準**: A が閉窓 [0,1] に零点を持つこと。A ≠ 0 on [0,1] なら
  |D| ≥ (√2/2)(π/t)·min|A| > O(t⁻²) となり大きい k で窓内根が消える
  (有限 k* で絶滅・出口側 = A の零点の側)。3 生存方程式はちょうど零点が
  端点 (w=0/1) に載る境界型。3 絶滅方程式の零点はすべて窓外。
- **絶滅しきい値 k*** (連続 k 二分法・出口境界の D の符号変化): eq3
  8.510508・eq2 12.120719・eq6 12.620719。原子の連続 k 延長
  f{X−d} = sin((2k−d)θ−π/4)・g{X−d} = sin((2k−d)θ+π/4) は整数 k で
  従来規約と bit 一致 (max diff 0)。k*±1e−4 で根の有無がちょうど反転。
- **生存の全数値検証** (survcheck.js): eq1/eq4/eq5 は k=8..2560 の
  **全整数 k** で窓内根を持ち (missing 0)、境界距離は狭義単調減少
  (non-monotone 0)。

### 2. 層法則の k=16..22 延長 (inv3.js 再実行 + layerlaw-ext.js)

- K2731 機構 (allIdentity・other=0・grid/exact 一致・coreWhole・
  contamBoundary) は k=16..22 両窓 7 形式すべてで不変。
- 検出 16 層すべて companionOk = true・rootShared = true (maxDiff = 0)・
  eqAtRoot = true。companion の k 普遍性: eq1 → +f{X−2}+f{X}
  (k=17,18,19,21)・eq4 → +g{X−4}+g{X−2} (k=16,18,19,21,22)・
  eq5 → +g{X−6}+g{X} (k=16..22 全 7 点)。**絶滅方程式 (eq2/eq3/eq6)
  の層は k≥16 で 1 つも検出されず**、生存判定基準の予測と一致。
- spot サンプリング (mid + 最外有理 spot, B≤20) は薄い層 (幅 ~π/(2t))
  を取りこぼす: k=16/20/22 ep− (eq1 層) と k=17/20 ep+ (eq4 層) は
  contam=0 と記録されるが、これは層の不存在ではない (下記 probe)。
- **k16 probe** (k16probe.js・spot (1377,71) は窓内かつ eq1 層内・
  w ≈ 0.0166): +2g30 の達成 5 部分集合 10 個 = コア 6 + **境界専屬 4**、
  後者の grid 達成区間は [0, 0.0267] で閉形式 w* = π/(2·60−π) = 0.026950
  (厳密根 0.027134) と grid 分解能内で一致。k=17/18/21 の 4 個と同数。
- grid 区間 ↔ layerlaw 根 ↔ 閉形式の三方一致 (例: k=22 eq4 は
  0.980833 / 0.980113 / 0.980944・閉形式誤差 8.3e−4 = 三次項)。

### 3. wstar v2 の ep+ η バグ修正

旧 wstar.js の二次展開で ep+ の η に偽の定数項 (2−d) が混入しており、
eq4/eq5 の B が −2 (正しくは 0)・eq6 の B が 2−0.5w (正しくは −0.5w)
になっていた。η = πw(5/2−d)/t² (定数項なし) に修正。wstar-results.json
(根軌跡・K2734 出版値との xcheck 32/32) は不変。

## エピステミックな区別

- [COMPUTED] 有限 k: 根軌跡 k=8..80 (K2734 出版値と 32/32 一致)・
  生存は全整数 k=8..2560・絶滅 k* (連続 k 二分法)・層センサス k=16..22・
  k16 probe。
- 二次漸近展開は導出 + 機械検証 (残差の t⁻³ 減衰)。一様 O(t⁻³) 剰余評価は
  初等的なので、生存判定基準の「必要」方向 (A≠0 ⇒ 有限 k* で絶滅) は
  その評価に依存する証明。端点零点の場合の十分性は閉形式 + 全整数検証に
  よるもので、一般論としては符号条件つき。
- 閉形式は根の厳密な代数的特徴付けではない (O(t⁻²) の補正項を残す)。
  K2734 の「根の代数的特徴付けは未解決」は維持されるが、最初の 2 次まで
  は厳密に決定された。

## ファイル

- `wstar.js` — 根軌跡 k=8..80 (24001 点走査 + 二分法)・K2734 出版値との
  xcheck・一次・二次漸近の係数導出と epsCheck/etaCheck (v2 の ep+ η 修正済み)。
- `serieslaw.js` — 修正済み A/B/C 表の定義・残差 t⁻³ 検証・閉形式と厳密根の
  誤差・k=2560 極限・連続 k 絶滅しきい値。`outputs/serieslaw-results.json`。
- `survcheck.js` — 3 生存方程式の全整数 k=8..2560 根存在 + 単調性。
  `outputs/survcheck-results.json`。
- `layerlaw-ext.js` — layerlaw.js (1350z kit) の入出力パスだけを変更した
  もの (inv3-ext-results.json を読み layerlaw-ext-results.json を書く)。
- `k16probe.js` — 薄い層の内部 spot による層人口検証 (model.js 必須)。
- `model.js` — 1350z kit と同一の点集合モデル。
- `outputs/inv3-ext-results.json` — inv3.js (1350z kit・未変更) を
  `INV3_KS=16,17,18,19,20,21,22` で実行した生データ (663KB)。
- `outputs/wstar-results.json` / `outputs/wstar-v2.json` — wstar.js 出力。
- `outputs/layerlaw-ext-results.json` — k=16..22 の層分析。

## 再現

```sh
INV3_KS=16,17,18,19,20,21,22 node inv3.js   # 1350z kit の inv3.js (未変更)・約4分
mv inv3-results.json outputs/inv3-ext-results.json
node layerlaw-ext.js    # 数秒
node wstar.js           # 約30秒
node serieslaw.js       # 数秒
node survcheck.js       # 約10秒
node k16probe.js        # 約5秒
```

決定性: 全スクリプト 2 回実行で outputs/*.json は byte 一致 (md5 比較済み)。
check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

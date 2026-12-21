---
id: K2731
title: "達成集合の窓内 spot 不変性と汚染機構 [COMPUTED]: θ₀ 窓 (ep−/ep+) 内の達成形式集合 (2k²−5 形式) は窓内のどの既約 spot でも完全に同一 (k=8..15・各窓 5 spot C(4k+2,5) 完全列挙・within identical 全点) で、onlyM/onlyP 7 形式の達成部分集合族は純粋 spot 間では文字通り同一 index (family 関係 equal)・外側窓境界最近傍 spot (ep− は last・ep+ は first) でのみ単調入れ子 (j-sup-i)。コア計数 62 = 6+2+34+4+4+8+4 は (k, 窓) 非依存の定数 (K2729 successor 計数と同一)。境界近傍での増分 (汚染) は量子化ステップで増え、+2g{X−2} は 6→10 (+4)・+g{X−4}+g{X} は 34→58 (+24)→98 (+40)・窓合計 62→86 (+24)→130 (+68)。**汚染の機構 [COMPUTED k=8..15 両窓]**: mid spot と外側境界最近傍 spot で記録した全達成部分集合 (16 (k,窓)・最大 130/窓) はすべて branch identity、すなわち su(θ) = formTrig(θ) または sv(θ) = formTrig(θ) が θ の恒等式として成立。検証は 2 重独立で 0 不一致: (a) 厳密 = 恒等式 branch の符号付き原子表現 (mid spot の raw BigInt argmax/argmin から決定) と形式の符号付き原子表現を √2 スケール整数 Fourier 係数ベクトル (周波数→(sin,cos)) として比較して完全一致 (浮動小数点なし)・(b) grid = 1201 点で max|su−fv|, max|sv−fv| < 1e−9 (argmax/argmin tie 0)。コア部分集合は恒等式 branch が窓全域で支配 (達成区間 [[0,1]]) → 全 spot で達成。汚染部分集合も同一の branch identity だが支配区間は外側境界に隣接する真部分区間のみ (ep− は [0,w*] 形・ep+ は [w*,1] 形・k=8 ep− +g12+g16 は 2 層: 24 個が [0,0.1933]・40 個が [0,0.0558]) → 境界近傍 spot でのみ達成。spot 整合性 (記録部分集合全てで box_trig(θ_spot) = formTrig(θ_spot)) 全 PASS = 正規化 trig パイプラインと raw BigInt 達成の相互検証。K2729 open ③ (U/V spread flip の窓内発生) に回答: flip は汚染部分集合の恒等式 branch 支配区間の境界として窓内で発生するが達成形式集合・コア部分集合には影響しない。**successor map S1–S9 の k=16..22 延長 [COMPUTED]** (K2729 open ①): 部分集合レベル全列挙で全 7 点 onlyOk・linksOk・計数 6/2/34/4/4/4+4/2 保存・successor 対応は rung 記法で k 普遍。決定性: 両 results JSON 2 回実行 byte 一致"
kind: computation
status: computed
aliases: []
topics:
- spot-invariance
- contamination
- branch-identity
- spread-identity
- successor-map
- window-involution
- k-ladder
- conditional-forms
- rational-spot
relations:
- type: depends_on
  target: K2685
  note: 窓領域 (ep− = (π/(4k−3), π/(4k−4))・ep+ = (π/(4k−4), π/(4k−5)))・pin 形式・原子 trig 正規化 (N^k·√2 共通因子) は定理 QG の構成を使用
- type: depends_on
  target: K2701
  note: GEN-K-ATOMID の有限形式宇宙 (support≤2・係数 {±1,±2}) と box5 値 = 形式値の同一性。部分集合列挙は universeMiss 0・ambiguous 0
- type: extends
  target: K2729
  note: open ① successor map の k≥16 全列挙検証を k=16..22 で解決 (onlyOk・linksOk 全点・計数保存)。open ③ 達成集合の窓内 spot 依存性 (U/V flip) に回答: 達成集合は spot 不変・flip は汚染部分集合の支配区間境界として境界近傍でのみ発生し達成集合に影響なし。midSpot における K2729 の「部分集合数は定数」を純粋 spot 全体に精密化 (コア 62 定数)
- type: extends
  target: K2728
  note: FAMDEBUT ATLAS の 7 形式窓依存 involution の達成部分集合族について、窓内での spot 安定性 (コア 62 の全 spot 達成) と境界近傍の汚染構造 (+4/+24/+40 量子化) を確立
- type: related
  target: K2727
  note: s38 prescan (k=20) の達成構造は partE の k=20 行で successor レベル再現 (onlyOk・linksOk)
---

# 達成集合の窓内 spot 不変性と汚染機構

## 1. 設定

各点 (x, y) ∈ Z[i] 軌道の正規化座標 u = x−y, v = x+y は単一の符号付き
原子値: 点 0 は (u,v) = (−1, +1) ('1' 原子)・点 1 は (+1, −1)・
rung r の点 p=0..3 は (u,v) = (−g_{2r}, −f_{2r}), (−f_{2r}, −g_{2r}),
(+f_{2r}, +g_{2r}), (+g_{2r}, +f_{2r}) (raw BigInt で全点検証・5 spot)。
f_{2r}(θ) = sin(2rθ−π/4)・g_{2r}(θ) = sin(2rθ+π/4)・'1' = 1/√2、
正規化因子 N^k√2。5-部分集合 S について
su(θ) = max u − min u・sv(θ) = max v − min v・box(θ) = max(su, sv)
であり、形式 F が spot θ_s で達成される ⟺ box(θ_s) = formTrig(F, θ_s)
(raw BigInt 値の完全一致と同値)。

## 2. spot 不変性 [COMPUTED k=8..15]

inv2 partD: 各窓で B≤20 既約 spot を値順に 5 点 (first/q1/mid/q3/last)
サンプルし、各点で C(4k+2,5) 完全列挙 (合計 約 5.3M records/s)。

- **達成形式集合** (2k²−5 形式) は窓内全 spot で完全同一 (全 k・全窓)。
- **onlyM/onlyP 7 形式の達成部分集合族**は純粋 spot 間 (境界から離れた
  spot 同士) では同一 index の部分集合 (equal)。境界最近傍 spot
  (ep− は last・ep+ は first) のみ外側境界方向への単調入れ子 (j-sup-i)。
- **コア計数 62** (6+2+34+4+4+8+4) は全 (k, 窓, 純粋 spot) で定数。
- **汚染の量子化**: 境界最近傍 spot で +2g{X−2}: 6→10 (+4)・
  +g{X−4}+g{X}: 34→58 (+24)→98 (+40)・窓合計 62→86 (+24)→130 (+68)。
  第 2 近傍では +24 のみ。k=11 ep− (境界近傍の既約 spot が疎) では
  5 点サンプルで汚染検出なし = 汚染部分集合の支配区間 (下記) が
  サンプル spot を含まないだけで、機構は不変。

## 3. 汚染機構 [COMPUTED k=8..15 両窓]

inv3: mid spot (純粋) と外側境界最近傍 spot で達成部分集合を記録し
(16 (k,窓)・最大 130/窓・raw BigInt)、θ 正規化 trig で分類。

**主結果 (全 16 (k,窓) で機械検証)**:

1. 全達成部分集合は branch identity: su ≡ formTrig または
   sv ≡ formTrig (θ の恒等式)。
2. 検証は 2 重独立で全一致 (gridExactMismatch = 0):
   - 厳密: 恒等式 branch の符号付き原子表現 (mid spot の raw BigInt
     argmax/argmin) と形式表現を √2 スケール整数 Fourier 係数
     (周波数 → (sin, cos)) で比較。浮動小数点なし。tie = 0。
   - grid: 1201 点で max|su−fv|, max|sv−fv| < 1e−9。
3. コア部分集合: 恒等式 branch が窓全域で支配 (達成区間 [[0,1]])
   → 全 spot で達成。
4. 汚染部分集合: 同一の branch identity だが、支配区間は外側境界に
   隣接する真部分区間のみ (ep− は [0, w*] 形・ep+ は [w*, 1] 形)。
   k=8 ep− +g12+g16 は 2 層 (24 個が [0, 0.1933]・40 個が [0, 0.0558])。
5. spot 整合性: 記録部分集合全てで box_trig(θ_spot) = formTrig(θ_spot)
   (allSpotOk) = trig パイプラインと raw 達成の相互検証。

**解釈**: 達成 =「spread 恒等式 + 支配」。コアは窓全域で支配、汚染は
境界隣接の部分区間でのみ支配 (in-window U/V flip)。U/V flip は
K2729 の θ₀-degeneracy 補題と両立する: 補題は窓領域内の原子順序の
変化を θ₀ に局所化するが、su と sv の**比較** (形式-形式交差) は
窓内でも起こり得る。flip の位置は汚染部分集合の原子構成で決まり、
外側境界側に偏る (k=8 ep+ +2f14 の汚染 4 個の区間は [0.9325, 1] =
境界側 6.75%)。

## 4. successor map の k=16..22 延長 [COMPUTED]

inv2 partE: K2729 の S1–S9 (successor map) を k=16..22 の 7 点で
部分集合レベル全列挙検証。全点で onlyOk = true・linksOk = true・
計数 6/2/34/4/4/4+4/2 保存・successor 対応は rung 記法 X = 2K で
k 普遍。spot 例: k=16 ep− 250/13・ep+ 189/10、k=22 ep− 188/7・
ep+ 425/16。(K2729 open ① を k=22 まで解決。k≥23 は未検証のまま。)

## 5. 決定性・検証

- inv2-results.json (sha256 9ef71626…): 2 回実行で byte 一致。
- inv3-results.json (sha256 e93bebb0…): 2 回実行で byte 一致。
- pointUV 座標恒等式: 5 spot (k=8..11) で raw BigInt 全点検証。
- 実行キット: research/experiments/involution-spotdep-1350z-20261220/
  (inv2.js・inv3.js・model.js・README.md・MANIFEST-sha256.txt・
  outputs/)。check.py/build.py は repo checkout なしのため未実施
  (慣例に従い README に開示)。

## 6. 未解決・次課題

- branch identity の全称化: 「mid/outer 2 spot で記録された全達成
  部分集合が branch identity」は k=8..15 の有限計算。全 spot・全 k
  での全称は未証明 (ただし恒等式自体は部分集合ごとに厳密で全 θ 成立)。
- 汚染支配区間の境界 w* の閉形式 (k=8 ep− +g12+g16 の 2 層 0.1933/
  0.0558 など) と θ₀-degeneracy 族 (P/Q/R/E/A) との関係。
- successor map の k≥23 延長。
- コア 62 の定数性の組合せ論的説明 (K2729 から継続)。

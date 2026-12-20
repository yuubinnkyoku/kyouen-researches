---
id: K2723
title: "有限計算 S30-PRESCAN (s=30 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]: 66 点盤 (k=16) の C(66,5)=8,936,928 部分集合を両窓全既約有理 spot B<=20 (ep− 42 / ep+ 39・計 81 spot・7 億 1987 万評価) で BigInt 完全列挙。box_q0 pin (K2685 QG): ep− (t∈(cot(π/60),cot(π/61))) = +g2+g32、ep+ (t∈(cot(π/59),cot(π/60))) = +f32+g32 = 2Im(z^32)。q0count = 1822 (ep−・42/42) = 4·C(15,3)+2 / 2 (ep+・39/39) は窓内定数で k-ladder 第 12 点を全窓で確定。達成 distinct 値 = 507 = 2k²−5・507 形式が全 81 spot 不変 (K2701 2244 形式宇宙 (33 原子) で universeMiss 0・6 点目の拡張検証)。**MIN-FAMILY (K2714 R2) の全窓検証**: 全 81 spot で大域最小はちょうど 4 subset・ep− = −f28+f32 = f_{2K}−f_{2K−4}・ep+ = +g28−g32 = g_{2K−4}−g_{2K}・形式一意 (k=6..16 で不変・11 点)。**K2722 claim Notes 予測は核心的中・MISS 3 件はいずれも構造的発見**: (1) **famA コア法則の破綻 (8/9)**: コア第 2 メンバー +g24+f26 (g_{2K−8}+f_{2K−6}) が never-below に退出 (k=8..15 で 8/8 条件付きだった・always を経由しない直接 never 行き)・g6 は存続 (+g6+f26 12/42)。(2) **famE の ep+ 再参入**: k=15 の完全退避は 1 点で解消し低 index メンバー g8 で再参入 (+g8+f24 27/39・cross ∈ (18.8462,18.85)・famA g4 の k=14 再参入と同型)。(3) **−f6+g18 両窓条件付きの終了**: k=15 のみの 1 点イベントで k=16 では両窓 never (famF ep− は {g10,g18} → {g10 9/42} に単独化)。ep− 条件付きは 6 に減少 (系列 1/1/4/7/4/4/7/10/6・単調でない): always 269 + conditional 6 (高 t 単調) + never 232・rank(t) = 270 + #{below} (270..276) 全 spot 厳密 (t 単調)。famD (+f30+1) 33/42 (系列 24/29/30/26/33/31/33/31/33・12/12)・famE ep− {g10 27/42, g20 25/42 (新規), g12 5/42}・famG (−f8+gX) は条件付きデビューなし (全構成員 always・watch 継続)。ep+: always 264 + conditional 3 + never 240・**rank(t) = 265 + #{below} (266..268) は厳密だが t 非単調・新形状 (窓中央ピーク型・初観測)**: 266@最低 t 側 5 spot → 267 → **268@窓中央 8 spot (3 形式全部 below)** → 267@高 t 側 19 spot (上昇→下降・k=13..15 の dip 型と異なる)。famA g4 ep+ (+g4+f26 34/39) は cross が窓内に上昇 (k=14/15 は窓下端直上・below 系列 39/40→39/40→34/39)・famC (+g30+1) 低 t 側 20/39 (系列 1→7→5→15→16→20)。always 第 12 点: ep− 269・ep+ 264。C(66,5) = 8,936,928 の事前登録は正しかった (スリップなし)。独立実装 xcheck 4 spot exact 一致・決定性 2 回 stripped byte 一致"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- min-family
- rank-structure
- s30-special
- rational-spot
- prescan
- conditional-forms
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g32、ep+ = +f32+g32 = 2Im(z^{s+2})) は定理 QG の s≥6 両行から適用。q0count >= 1 の達成性を全 81 spot で確認
- type: depends_on
  target: K2701
  note: 達成値の形式同定に有限形式宇宙を使用。k=16 では 33 原子・2244 形式で universeMiss 0 (7 億 1987 万評価)・6 点目の拡張検証
- type: extends
  target: K2722
  note: S28-PRESCAN の直接継続 (k-ladder 表の k=16 行)。K2722 claim Notes の事前登録予測と突合 (核心的中・MISS 3 件は famA コア破綻・famE ep+ 再参入・両窓条件付き終了という構造的発見)
- type: extends
  target: K2719
  note: COND-MIGRATION (出版時 K2718) の family 枠組みで k=16 の条件付き 6+3 形式を分類。famA コア法則は k=16 で破綻 (8/9)・famA コア法則の有限版は k=8..15 の 8 点則として確定
- type: extends
  target: K2714
  note: MIN-FAMILY (minCount 4・2 原子差公式) の k=16 全窓確定。k=6..16 で不変 (11 点)
- type: extends
  target: K2710
  note: k-ladder 表の k=16 延長。ep− 条件付き +f_s+1 の出現 13/13
- type: related
  target: K2712
  note: ep− q0-subset 構造則の全窓 q0count 1822 定数としての確認 (4·C(15,3)+2)
- type: related
  target: K2713
  note: ep+ q0count = 2 の全窓確認 (k=16)
artifacts:
- path: research/experiments/s30-prescan-0830z-20261220/prescan30.js
  role: verification-script
  note: 66 点 C(66,5) 完全列挙・below 分類・2244 形式宇宙での形式同定・交差 bracket・MIN-FAMILY 検証・k-ladder 予測突合 + famE ep+ 空席 probe・−f6+g18 両窓 probe・famG watch probe (全 spot モードで 81 spot)
- path: research/experiments/s30-prescan-0830z-20261220/xcheck30.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + model.js box5) による 4 spot 完全再計算・exact 突合 (min 込み・totalSubsets guard)
- path: research/experiments/s30-prescan-0830z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim・同一 sha256 56eaf81d…)
- path: research/experiments/s30-prescan-0830z-20261220/outputs/prescan30.json
  role: verification-output
  note: allOK true・81 spot 全録・決定性 2 回 stripped byte 一致。pretty 形で出版
- path: research/experiments/s30-prescan-0830z-20261220/outputs/xcheck30.json
  role: verification-output
  note: 4 spot exact 一致・allOK true
- path: research/experiments/s30-prescan-0830z-20261220/outputs/determinism.txt
  role: verification-output
  note: 2 回実行の byte 一致記録 (elapsedMs 除く・stripped sha256 両 run 同一) + C(66,5) 事前登録値の正当性確認
- path: research/experiments/s30-prescan-0830z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s30-prescan-0830z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/claims/2026-12-20-0830z-s30-prescan-claim.md
  role: claim
- path: research/log/2026-12-20-q0struct-0830z.md
  role: session-log
---

# 有限計算 S30-PRESCAN (s=30 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]

## 主張の範囲

s = 30 (k = 16)。盤面 model_points(16,A,B) の 66 点、
C(66,5) = 8,936,928 部分集合。両窓の全既約有理 spot B ≤ 20
(ep− 42 / ep+ 39・計 81 spot・719,872,368 box 評価) での完全列挙による
**有限計算** ([COMPUTED])。全称主張は含まない。

## 設定

- 窓: ep− t ∈ (cot(π/60), cot(π/61))、ep+ t ∈ (cot(π/59), cot(π/60))。
  spot は B ≤ 20 の既約有理 t = A/B を昇順に全列挙 (NSPOTS=999 で
  81 spot 全数)。
- box_q0 pin (K2685 QG): ep− = +g2+g32、ep+ = +f32+g32 = 2Im(z^32)。
- 形式宇宙: 33 原子 (f2..f32, g2..g32, '1')・2244 形式で達成値を同定
  (universeMiss 0・全 81 spot)。

## 結果

1. **q0count 窓内定数 (k-ladder 第 12 点)**: ep− = **1822**
   = 4·C(15,3)+2 (42/42 spot)、ep+ = **2** (39/39 spot)。
2. **達成値不変**: 各 spot の達成 distinct 値 = **507** = 2k²−5・
   507 形式 (値→形式全単射) が全 81 spot 不変。2244 形式宇宙で
   universeMiss 0 (k=11..15 に続き 6 点目の拡張検証)。
   達成単原子形式は ±2 系のみで 16 個。
3. **MIN-FAMILY 全窓検証 (K2714 R2)**: 全 81 spot で大域最小は
   **ちょうど 4 subset**・minEqFormula 厳密一致・形式一意:
   ep− = **−f28+f32** (f_{2K}−f_{2K−4}) 42/42・
   ep+ = **+g28−g32** (g_{2K−4}−g_{2K}) 39/39。
   k=6..16 で不変 (11 点・全称化は [CONJECTURED])。
4. **ep− below 構造 (条件付き 10 → 6・famA コア法則の破綻)**:
   always **269** + conditional **6** + never 232 = 507。
   条件付き (すべて高 t 側・t 単調):
   | 形式 | below/42 | cross bracket | 系 |
   |---|---|---|---|
   | +f30+1 | 33/42 | (19.1429, 19.1500) | famD (系列 24/29/30/26/33/31/33/31/33) |
   | +g10+f24 | 27/42 | (19.1818, 19.1875) | famE |
   | +g20+f24 (新規) | 25/42 | (19.2000, 19.2105) | famE |
   | +g6+f26 | 12/42 | (19.3000, 19.3077) | famA コア g6 |
   | −f6+g10 | 9/42 | (19.3158, 19.3333) | famF (単独化) |
   | +g12+f24 | 5/42 | (19.3571, 19.3636) | famE |
   **famA コア法則の破綻 (8/9)**: コア第 2 メンバー +g24+f26
   (g_{2K−8}+f_{2K−6}) は never-below に退出 (k=8..15 では 8/8
   条件付き)・退出経路は always を経由しない直接 never 行き。
   g6 は存続。famA コア法則の有限版は「k=8..15 の 8 点則」として
   確定 (全称主張ではないため反例ではなく適用範囲の確定)。
   famE ep− 構成員交代: k=15 {g10,g18,g12,g16,g14} → k=16
   {g10 27/42, g20 25/42 (新規), g12 5/42} (g18/g16/g14 は never)。
   famF は {g10,g18} → {g10} に単独化 (−f6+g18 は両窓 never =
   両窓条件付き現象は k=15 のみの 1 点イベントとして終了)。
   famG (−f8+gX) は条件付きデビューなし (全構成員 always・
   watch 継続)。ep− 条件付き数系列 1/1/4/7/4/4/7/10/**6**
   (k=8..16・単調でない)。
   rank(t) = 270 + #{条件付き below} (270..276) が全 42 spot で
   厳密成立 (t 単調)。
5. **ep+ below 構造 (famE の ep+ 再参入・窓中央ピーク型 rank)**:
   always **264** + conditional 3 + never 240 = 507。条件付き:
   - **+g8+f24** (famE・高 t 側): 27/39・cross ∈ (18.8462, 18.8500)。
     famE の ep+ 再参入 (k=13 {g10,g12} → k=14 {g10,g16} →
     k=15 完全退避 → k=16 {g8})。空席は 1 点で解消・低 index
     メンバーでの再参入は famA g4 (k=14) と同型。
   - **+g4+f26** (famA g4・高 t 側): 34/39・cross ∈ (18.7895,
     18.8000) が窓内に上昇 (k=14/15 は窓下端直上・非 below は
     最低 1 spot のみ → k=16 では最低 t 側 5 spot が above)。
     below 数系列 39/40 → 39/40 → **34/39**。
   - **+g30+1** (= +g_{2K−2}+1・低 t 側): 20/39・below は最低 t 側
     20 spot (t ∈ [18.7647, 19.0769])。below 数系列 1 (k=11) →
     7 → 5 → 15 → 16 → **20**。
   **rank(t) = 265 + #{条件付き below} は全 39 spot で厳密成立
   (rank 266..268) するが t 非単調・新形状 (窓中央ピーック型・
   初観測)**: 266@最低 t 側 5 spot (+g30+1 のみ) → 267 (+g4
   追加) → **268@窓中央 8 spot (3 形式全部 below)** → 267@高 t 側
   19 spot (+g30+1 脱退)。上昇→下降のピーク型は k=13..15 の
   dip 型と異なる (低 t 側 1 形式 + 高 t 側 2 形式の重なり機構)。
6. **always 系列 (k-ladder 第 12 点)**:
   ep− 15/26/40/57/77/96/116/143/173/202/232/**269**・
   ep+ 11/22/37/52/70/90/113/140/168/196/228/**264**。
   多項式則なし (第 12 差分は ep− +37・ep+ +36)。
7. **事前登録予測との突合 (K2722 claim Notes)**:
   - 的中: q0count(ep−) 1822・q0count(ep+) 2・達成値 507・
     MIN-FAMILY g28−g32 / f32−f28 (minCount 4)・+f30+1 高 t 側
     (33/42)・+g30+1 低 t 側 (20/39)・famF ep− 構成員交代・
     famA g4 ep+ below 数観察 (34/39)・g2 ep+ 参入なし・
     rank 非単調の再発 (形状は多段 dip でなく窓中央ピーク)・
     C(66,5) = 8,936,928 (スリップなし・xcheck
     totalSubsets guard PASS)。
   - **MISS 3 件 (いずれも構造的発見)**:
     (1) famE ep+ 空席は継続せず **g8 で再参入** (空席 1 点)。
     (2) −f6+g18 の両窓条件付きは **k=16 で両窓 never に終了**
     (1 点イベント)。
     (3) **famA コア法則が破綻** (g_{2K−8} メンバーが never に
     退出・8/9)。

## 実行方法・検証

kit README (research/experiments/s30-prescan-0830z-20261220/) 参照。
独立実装 xcheck30.js (再帰組合列挙 + model.js box5・増分 min/max なし) が
4 spot (ep− 58/3・115/6、ep+ 319/17・248/13) で distinct・q0count・below・
rank・minVal・minCount・minEqFormula すべて exact 一致。
決定性 2 回実行 (NSPOTS=999) elapsedMs 除き byte 一致 (stripped sha256
両 run 同一 5a0a5c60…)。kit script は公開済み s28-prescan kit からの
k=16 パラメータ編集版 (編集箇所は kit README に開示)。

## エピステミック状態

[COMPUTED] (81 spot・k=16 有限)。MIN-FAMILY の全称化は K2714 と同じく
[CONJECTURED]。famA コア法則は k=8..15 の 8 点有限則として確定
(全称化はされない)。famE ep+ 再参入の機構 (空席 1 点) と famA g4
cross の窓内上昇傾向は次点 (k=17) での動向が watch item。
11×11 空盤 UNKNOWN (不変)。verdicts 不消費。check.py/build.py 未実施
(repo checkout なし・慣例開示)。

## 追記 (2026-12-20 1920z セッション・kit ラベル誤記の開示と訂正)

本項出版後の 1920z セッションで、kit の outputs/prescan30.json の
`windows.epminus.boxq0`・`windows.epplus.boxq0` **ラベル文字列が誤記**
(`+g2+g30` / `+f30+g30`・正しくは `+g2+g32` / `+f32+g32`) であることを
発見し、訂正版を出版した (kit README「訂正・開示」参照)。
**本項の全結果は影響を受けない**: 誤記は prescan30.js レポート部の
ラベル 1 行のみで、計算は最初から正しい QG pin (boxq0Form
{i:1,j:31} / {i:30,j:31} = +g2+g32 / +f32+g32) を使用していた。
修正版での全 81 spot 再実行が出版済み JSON と **boxq0 ラベル 2 件 +
elapsedMs 81 件以外の全フィールドで完全一致** (below/rank/q0count/
min/achieved 系の全数値が再現) したことで、計算の正しさも独立に
確認された。本項本文の記述 (ep− = +g2+g32・ep+ = +f32+g32 =
2Im(z^32)) が正しい。なおこのラベル行は s32-prescan kit (K2724) に
継承されていた誤記の起源でもある (s32 kit は同日別コミットで訂正済み)。

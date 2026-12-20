---
id: K2714
title: "有限計算 K11-ANCHOR + MIN-FAMILY (s=20 k-ladder 第 7 点 + 大域最小族の剛構造) [COMPUTED]: 46 点盤 (k=11) の C(46,5)=1,370,754 部分集合を両窓 4 有理 spot (ep+ 25/2・62/5、ep− 51/4・13/1) で BigInt 完全列挙。K2713 claim Notes が事前登録した予測が 4/4 的中: ①q0count(ep−) = 4·C(10,3)+2 = 482 (k-ladder 第 7 点・純 out-of-sample・2 回目) ②q0count(ep+) = 2・ep+ 達成 subset は予測 index の S± = {0,2,4,43,45}/{1,3,5,42,44} そのもの ③達成値総数 2k²−5 = 237 (第 7 点) ④R2 branch theorem (K2713) の K=11 成立 (box5(S±) = pin・4/4)。さらに k=6..11 両窓 16 spot の全列挙で大域最小 (rank-1) の剛族構造を初めて同定: 全 spot で最小 box はちょうど 4 subset で達成され、ep+ 窓では {rung K−2 (q0,q1), rung K−1 (q0,q1), rung K 単点} × 鏡像・box = g_{2K−4}−g_{2K} (U-span)、ep− 窓では {rung K−2 単点, rung K−1 (q0,q1), rung K (q0,q1)} × 鏡像・box = f_{2K}−f_{2K−4} (V-span) の 2 原子差公式が 16/16 spot で BigInt 厳密一致。倍数度 4 = 単点選択 2 × 鏡像 2。単点の所属 rung が窓境界 cot(π/(4K−4)) をまたいで rung K → rung K−2 へ変形する様式は S± ブリッジ (K2713) と同型。belowPinDistinct 観測: ep+ 22/37/53/72/90/113・ep− 27/41/57/77/96-99/117-123 (k=6..11・anchor spot)。k=8/9/10 の ep− anchor spot (9/1・41/4・23/2) は K2708/K2709/K2710 の always 数 57/77/96 と完全一致し、k=10 ep− 58/5 の 99 = 96+3 は K2710 の条件付き 3 形式と整合 (既刊 prescan との相互検証)。独立実装 xcheck 4 spot exact 一致・決定性 2 回 byte 一致"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- min-family
- rank-structure
- s20-special
- rational-spot
- anchor
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g_{2K}、ep+ = +f_{2K}+g_{2K}) は定理 QG の s≥6 両行から適用。pin 達成数 (q0count) の定義は pin 達成 subset 数
- type: depends_on
  target: K2701
  note: 原子 f_{2r}/g_{2r} と model_points 座標 (U(q0) = −g_{2r} 等の座標-原子辞書)。min family の 2 原子差公式の表現に使用
- type: extends
  target: K2709
  note: k-ladder 6 点表 (k=5..9) に k=11 を追加した第 7 点。q0count(ep−) = 4·C(s/2,3)+2 と達成値 2k²−5 の純 out-of-sample 的中 (2 回目・K2710 に続き)
- type: extends
  target: K2710
  note: s=18 prescan の k-ladder 表の直接延長。always 数 (57/77/96) と本計算の belowPinDistinct の一致で相互検証
- type: extends
  target: K2712
  note: ep− q0-subset 構造則 q0count(ep−) = 4·C(K−1,3)+2 の k=11 out-of-sample 的中 (482)
- type: extends
  target: K2713
  note: claim Notes 事前登録予測 (482・2・237・S± index) の検証を実施。R2 branch theorem の K=11 適用で box5(S±) = pin を確認。S± ブリッジと min family の窓境界変形の類似性を記録
- type: related
  target: K2693
  note: k=5 anchor (常時 15・q0count 18)。k-ladder 表の第 1 点
- type: related
  target: K2694
  note: k=5 ep+ anchor (q0count 2)。q0count(ep+) = 2 則は s=20 まで 7/7
artifacts:
- path: research/experiments/k11-anchor-0830z-20261220/k11-anchor-final.js
  role: verification-script
  note: k=6..11 両窓 16 spot の C(4K+2,5) 完全列挙。pin 達成数・S± 同定・大域最小 (minCount・minSubs・2 原子差公式)・達成値数・belowPinDistinct を 1 パスで計算し allOK 集約
- path: research/experiments/k11-anchor-0830z-20261220/xcheck11.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + model.js box5) による 4 spot (k=10 23/2・k=11 25/2・51/4・13/1) 完全再計算・exact 突合
- path: research/experiments/k11-anchor-0830z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim・同一 sha256 56eaf81d…)
- path: research/experiments/k11-anchor-0830z-20261220/outputs/k11-anchor-final.json
  role: verification-output
  note: allOK true・16 case 全録 (pinCount・S± 達成・min family・distinct・below)
- path: research/experiments/k11-anchor-0830z-20261220/outputs/xcheck11.json
  role: verification-output
  note: 4 spot exact 一致
- path: research/experiments/k11-anchor-0830z-20261220/outputs/determinism.txt
  role: verification-output
  note: 2 script × 2 回実行の byte 一致記録 (ms フィールド除く)
- path: research/experiments/k11-anchor-0830z-20261220/README.md
  role: experiment-readme
- path: research/experiments/k11-anchor-0830z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-q0struct-0830z.md
  role: session-log
---

# 有限計算 K11-ANCHOR + MIN-FAMILY (s=20 k-ladder 第 7 点 + 大域最小族) [COMPUTED]

## 主張の範囲

k = 6..11 (s = 10..20)。盤面 model_points(K,A,B) の 4K+2 点、
C(4K+2,5) 部分集合。両窓の有理 spot 計 16 spot (k=6..10 は各 1-2
spot、k=11 は 4 spot) での完全列挙による**有限計算** ([COMPUTED])。
全称主張は含まない (min family の全称化は予想として区別)。

## 設定

- 原子 (K2701): f_{2r} = at[2r−2] = N^{k−r}(Im−Re)(z^{2r})、
  g_{2r} = at[2r−1] = N^{k−r}(Im+Re)(z^{2r}) (r = 1..k)。
- 窓 (s = 2k−2): ep− t ∈ (cot(π/2s), cot(π/(2s+1)))、
  ep+ t ∈ (cot(π/(2s−1)), cot(π/2s))。
- box_q0 pin (K2685 定理 QG・[PROVED]): ep− = +g2+g_{2K}、
  ep+ = +f_{2K}+g_{2K}。
- q0count = **pin 達成 subset 数** (全 5-subset 中の box == pin の個数。
  大域最小の達成数ではない。大域最小 ≠ pin であることは
  K2709/K2710 の below 分類 (always 96 等) で既知)。

## 結果

1. **R1 [COMPUTED] k=11 anchor・事前登録予測 4/4 的中**:
   - q0count(ep−) = **482** = 4·C(10,3)+2 (2/2 spot)。
     k-ladder は 7 点 (18/42/82/142/226/338/482)。
   - q0count(ep+) = **2** (2/2 spot)、達成 subset は
     S+ = {0,2,4,43,45}・S− = {1,3,5,42,44} のみ
     (= K2713 R1 の index 公式 4K±1 系の k=11 値・事前予測と完全一致)。
   - 達成値総数 = **237** = 2·11²−5 (4/4 spot・両窓)。
     ladder は 7 点 (45/67/93/123/157/195/237)。
   - box5(S±) = pin (R2 の K=11 適用・4/4 spot)。
   - q0count(ep−) = 4·C(s/2,3)+2 と 2k²−5 は k=11 で fit 未使用の
     **純予測**として 2 回目の的中 (1 回目は K2710 の s=18)。
2. **R2 [COMPUTED] MIN-FAMILY (大域最小の剛族構造・新規)**:
   全 16 spot で大域最小 box は**ちょうど 4 subset**で達成
   (minCount = 4)、index タプルは剛:
   - ep+ 窓: {rung K−2 (q0,q1), rung K−1 (q0,q1), rung K 単点} × 鏡像。
     box = **g_{2K−4} − g_{2K}** (U-span が box を与える)。
   - ep− 窓: {rung K−2 単点, rung K−1 (q0,q1), rung K (q0,q1)} × 鏡像。
     box = **f_{2K} − f_{2K−4}** (V-span が box を与える)。
   - 2 原子差公式は 16/16 spot で BigInt 厳密一致
     (minFormulaOK・minFamilyExact・allOK true)。
   - 倍数度 4 = 単点選択 2 × 鏡像 2。
   - 達成値宇宙 (2k²−5 個) の rank-1 にあたり、pin family
     (極 + rung-1/rung-K の「広がり」型) と対になる
     **頂部 rung 隣接クラスタ型**。単点の所属 rung が窓境界
     cot(π/(4K−4)) をまたいで rung K (ep+) → rung K−2 (ep−) へ
     変形する様式は S± ブリッジ (K2713) と同型
     (窓境界での argmax/argmin 原子の交代)。
3. **R3 [COMPUTED] belowPinDistinct と既刊 prescan の相互検証**:
   ep+ 22/37/53/72/90/113・ep− 27/41/57/77/96・99/117・123 (k=6..11)。
   k=8/9/10 の ep− anchor spot (9/1・41/4・23/2) は K2708/K2709/K2710
   の always 数 57/77/96 と完全一致。k=10 ep− 58/5 の 99 = 96+3 は
   K2710 の条件付き 3 形式 (+f18+1・+g8+f14・+g10+f14) の
   cross < 11.6 と整合。k=11 ep+ の 113 は 2 spot 同値
   (always 数の候補・全窓 prescan で確定すべき)。

## 予想 (MIN-FAMILY・全称・未証明)

(i) 各族 member の box は窓内で恒等的に上記 2 原子差公式
(単調性機構で証明可能な見込み・K2711 T1–T7 / K2713 R2 と同型の
trig 帰着)、(ii) 他の 5-subset はこれ未満の box を取らない、
が証明できれば「ep± 窓の大域最小は 4 subset・2 原子差」は
全称定理になる。ep+/ep− 間の単点 rung 移動の機構は
f_{2K} = g_2 交差 (K2713 R2 の境界) と同じ原子順位交代に
よると予想される。

## 実行方法・検証

kit README (research/experiments/k11-anchor-0830z-20261220/) 参照。
独立実装 xcheck11.js (再帰組合列挙 + model.js box5) が 4 spot で
min・minCount・pinCount・distinct・minSubs すべて exact 一致。
両 script 2 回実行 ms 除き byte 一致。

## エピステミック状態

R1/R2/R3 は [COMPUTED] (k=6..11・16 spot・BigInt 完全一致)。
MIN-FAMILY の全称化は [CONJECTURED]。11×11 空盤 UNKNOWN (不変)。
verdicts 不消費。check.py/build.py 未実施 (repo checkout なし・慣例開示)。

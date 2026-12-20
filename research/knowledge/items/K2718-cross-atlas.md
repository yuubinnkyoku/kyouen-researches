---
id: K2718
title: "有限計算 CROSS-ATLAS (鏡像条件付き形式の交差の k=5..14 系統的局所化 + ピン横断非対称) [COMPUTED]: rank 階段を生む鏡像条件付き対 +f_{2K−2}+1 (ep−) / +g_{2K−2}+1 (ep+) の cross (form 値 = pin 値となる t) を BigInt 符号評価 + Stern-Brocot 二分法 (幅 < 1e-9) で正確局所化。**ep− 形式**: k=5..14 の全 10 点で cross は窓内で、窓内相対位置は 0.6460, 0.5371, 0.4593, 0.4011, 0.3559, 0.3198, 0.2904, 0.2659, 0.2452, 0.2274 と厳密単調減少 (k=10 の 11.532103 は K2710 の < 11.6 と・k=12 の 14.066593 は K2716 の bracket と整合)。**ep+ 形式**: k≤10 では窓内 cross なしで k=11 が初侵入 (12.395698・相対位置 0.0266) → 0.1636 (k=12) → 0.2655 (k=13) → 0.3446 (k=14) と厳密単調増加で窓の深部へ移動。K2717 の相対位置推定 0-4%→16-19%→19-35% は正確値 2.66%→16.36%→26.55% に精密化。**k=11 の ep+ 低 t 側条件付きは網羅漏れでなく本物の位相転移** (K2715 次課題 3 の遡及的問いに決着): k=6,7 は広域 [2, 窓上端] に cross なし (形式は全域で pin 上方)・k=8,9,10 は窓の下に below-pin バンド [c1, c2] = [6.69685, 8.20048] / [7.09080, 9.68016] / [7.59575, 11.05684] (k=10 の c2 は窓下端のわずか 0.054 下)・k=11..14 の c1 = 8.14435 / 8.71671 / 9.30395 / 9.90128 は単調増加するが常に窓の下。**ピン横断非対称 (k=12 両窓全 81 spot・otherPin 測定)**: ep+ 窓で ep− ピン +g2+g24 の達成者数は 480 = 4·C(10,3) で窓内定数・剛構造 (poleOne 72/極・poleNone 336 = 84 group × 4・全 group size 4・group key spot 不変)、ep− 窓で ep+ ピン +f24+g24 の達成者数は 0 (全 spot)。K2713 の S± ブリッジと合わせ、旧ピンの達成族は境界越えで 480 個生存・新ピンは他側窓に 0 という非対称が確定 (480 は K2712 則の ep− poleNone 成分数 4·C(K−2,3) と同値)。**k=14 (s=26) 事前登録** (S26-PRESCAN 用): ep+ 窓 (16.213266, 16.531971) 40 spot・ep− 窓 (16.531971, 16.850661) 44 spot、+g26+1 cross 16.323097 (below 15/40 spot・below 数系列 1→7→5→15)・+f26+1 cross 16.604456 (33/44 spot で below-pin)。決定性 2 回 byte 一致 (crossatlas・wideprobe・ext)・prescan22 v2 は elapsedMs 除き一致"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- rank-structure
- conditional-forms
- cross-localization
- phase-transition
- pin-asymmetry
- rational-spot
relations:
- type: extends
  target: K2710
  note: GEN-EPM-COND の条件付き cross 分析の系統化。k=10 の ep− cross 11.532103 は K2710 の「< 11.6」を精密化
- type: extends
  target: K2715
  note: S20-PRESCAN 次課題 3 の遡及的問い (ep+ 低 t 側条件付きは k≤11 で本物か) に決着: k≤10 は cross が窓外なので k=11 の出現は位相転移
- type: extends
  target: K2716
  note: S22-PRESCAN の +f22+1 bracket (14.0625, 14.0667) を 14.066593 に精密化。当セッションの独立 prescan22 v2 は K2716 と全集計値一致 (独立複製・kit README に記録)
- type: extends
  target: K2717
  note: S24-PRESCAN の cross 相対位置推定 (0-4%→16-19%→19-35%) を正確値に精密化・次課題 3 (ep+ 条件付きの遡及集計) の cross 部分を先取り・次課題 1 の k=14 事前登録に cross 側の追加登録
- type: related
  target: K2712
  note: ep− 構造則の poleNone 成分数 4·C(K−2,3) = 480 (K=12) が ep+ 窓での旧ピン達成者数と同値
- type: related
  target: K2713
  note: S± ブリッジ (ep+ ピン 2 達成・ep− 窓で ep− ピン達成) と本項の 480/0 非対称でピン横断の全貌: 旧ピン族は 480 生存・新ピンは他側 0
- type: related
  target: K2711
  note: GEN-EPM-COND の条件付き分類の cross 幾何の基礎
artifacts:
- path: research/experiments/cross-atlas-0930z-20261220/crossatlas.js
  role: verification-script
  note: 両窓の鏡像条件付き cross の Stern-Brocot 局所化 (BigInt 符号評価)。KMIN=5 KMAX=14 が正準。v1 の env 文字列比較バグ (KMIN/KMAX 指定時のみループ空回り) は parseInt 修正済み・README に開示
- path: research/experiments/cross-atlas-0930z-20261220/wideprobe.js
  role: verification-script
  note: ep+ 形式の広域走査 t ∈ [2, 窓上端] (B≤60・t 昇順・符号変化を Stern-Brocot 局所化)。k=6..14 の below-pin バンド [c1, c2] を同定
- path: research/experiments/cross-atlas-0930z-20261220/prescan22.js
  role: verification-script
  note: 当セッション独立作成の k=12 全窓 prescan (v2)。K2716 との完全重複は push 前に発覚し複製として記録。本 kit では K2716 にない otherPin 測定 (他側ピン達成者数・剛構造) の計測器として収録。v1 の side マッチングバグは開示済み
- path: research/experiments/cross-atlas-0930z-20261220/xcheck22.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + model.js box5) による 4 spot 完全再計算・exact 突合
- path: research/experiments/cross-atlas-0930z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim)
- path: research/experiments/cross-atlas-0930z-20261220/outputs/crossatlas.json
  role: verification-output
  note: k=5..14 両窓 20 case の cross 局所化 (bracket・窓内外判定)・決定性 2 回 byte 一致
- path: research/experiments/cross-atlas-0930z-20261220/outputs/crossatlas-ext.json
  role: verification-output
  note: k=6..12 の窓 1 幅下までの拡張走査 (k=6,7 は cross なし・k=8,9,10 は窓下 cross)
- path: research/experiments/cross-atlas-0930z-20261220/outputs/wideprobe.json
  role: verification-output
  note: k=6..14 の広域バンド同定 (c1/c2・窓内侵入判定)・決定性 2 回 byte 一致
- path: research/experiments/cross-atlas-0930z-20261220/outputs/otherpin22.json
  role: verification-output
  note: k=12 両窓の otherPin 測定抽出 (ep+ 480 定数・剛構造不変量 / ep− 0)
- path: research/experiments/cross-atlas-0930z-20261220/outputs/xcheck22.json
  role: verification-output
  note: 4 spot exact 一致・allOK true
- path: research/experiments/cross-atlas-0930z-20261220/outputs/determinism.txt
  role: verification-output
  note: 全決定性記録 (crossatlas/wideprobe/ext は byte 一致・prescan22 は elapsedMs 除き一致)
- path: research/experiments/cross-atlas-0930z-20261220/README.md
  role: experiment-readme
- path: research/experiments/cross-atlas-0930z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-crossatlas-0930z.md
  role: session-log
---

# 有限計算 CROSS-ATLAS (鏡像条件付き形式の交差の k=5..14 系統的局所化 + ピン横断非対称) [COMPUTED]

## 主張の範囲

k = 5..14 (s = 2k−2 = 8..26) の両窓 (ep−/ep+) における鏡像条件付き形式
**+f_{2K−2}+1** (ep− ピン +g2+g_{2K} に対する) と **+g_{2K−2}+1**
(ep+ ピン +f_{2K}+g_{2K} に対する) の交差 t* の正確な局所化と、
k=12 両窓での他側ピン達成者数の測定。すべて BigInt 正確符号評価に基づく
**有限計算** ([COMPUTED])。単調移動の系列は有限観察であり法則としては
未証明。全称主張は含まない。

## 方法

- 形式値とピン値の差の符号を有理 spot (A/B) で BigInt 正確評価
  (model.js cipow・N = A²+B² の冪)。float は窓端・相対位置の報告のみ。
- 窓内の符号変化を検出し Stern-Brocot 中間数二分法で幅 < 1e-9 の
  bracket に局所化 (crossatlas.js)。
- ep+ 形式は広域 t ∈ [2, 窓上端] (B≤60・t 昇順ソート) でも走査し、
  below-pin バンド [c1, c2] を同定 (wideprobe.js)。
- otherPin 測定 (prescan22.js v2): k=12 両窓全 81 spot で
  C(50,5) = 2,118,760 部分集合を完全列挙し、自側ピンに加えて他側ピンの
  達成者数・pole 構造分類を記録。

## 結果

1. **ep− 形式 +f_{2K−2}+1 の cross は k=5..14 の全点で窓内**。
   cross の t 値と窓内相対位置 (窓幅正規化):

   | k | cross t* | 相対位置 |
   |---|---|---|
   | 5 | 5.235481 | 0.6460 |
   | 6 | 6.486055 | 0.5371 |
   | 7 | 7.742759 | 0.4593 |
   | 8 | 9.003430 | 0.4011 |
   | 9 | 10.266806 | 0.3559 |
   | 10 | 11.532103 | 0.3198 |
   | 11 | 12.798814 | 0.2904 |
   | 12 | 14.066593 | 0.2659 |
   | 13 | 15.335198 | 0.2452 |
   | 14 | 16.604456 | 0.2274 |

   相対位置は 10 点で**厳密単調減少** (有限観察)。cross より高 t 側で
   形式はピン下方 = 条件付き below が発火 (K2710..K2717 の高 t 側
   条件付きと整合)。
2. **ep+ 形式 +g_{2K−2}+1 の cross の位相転移 (k=11 が本物)**:
   - k=6, 7: 広域 [2, 窓上端] に cross なし (B≤60 全 spot で形式は
     ピン上方)。条件付きは存在しない。
   - k=8, 9, 10: 窓の下に below-pin バンド [c1, c2]:
     [6.69685, 8.20048] / [7.09080, 9.68016] / [7.59575, 11.05684]。
     k=10 の c2 = 11.05684 は窓下端 cot(π/39) のわずか 0.054 下。
     バンド内 (窓外) でのみ形式がピン下方。
   - k=11: c2 = 12.395698 が窓内に侵入 (相対位置 0.0266 = 2.66%)。
     以後 0.1636 (k=12) → 0.2655 (k=13) → 0.3446 (k=14) と
     **厳密単調増加**で窓の深部へ。c1 = 8.14435 / 8.71671 / 9.30395 /
     9.90128 (k=11..14) は単調増加するが常に窓の下。
   - **帰結**: k=11 で初観測された ep+ 低 t 側条件付き (K2715) は
     B≤20 prescan の網羅漏れではなく、c2 の窓内侵入という本物の
     位相転移 (K2715 次課題 3 に決着)。
   - K2717 の相対位置推定 (0-4%→16-19%→19-35%) は正確値
     2.66%→16.36%→26.55% に精密化。
3. **ピン横断非対称 (k=12・81 spot・otherPin 測定)**:
   - ep+ 窓 (42 spot): ep− ピン **+g2+g24** の達成者数は
     **480 = 4·C(10,3)** で窓内定数。構造は剛: poleBoth 0・
     poleOne 72/極 (type D/E)・poleNone 336 = 84 group × 4
     (rung multiset {1,a,b,c,K} 系)・全 group size 4・group key は
     spot 不変。
   - ep− 窓 (39 spot): ep+ ピン **+f24+g24** の達成者数は **0**
     (全 spot)。
   - K2713 の S± ブリッジ (ep+ ピンは ep+ 窓でちょうど 2 達成 S±・
     S± は ep− 窓でも ep− ピンを達成) と合わせると、ピン切替境界を
     横断する達成族の全貌は非対称: **旧ピン (ep− ピン) の達成族は
     ep+ 窓でも 480 個が剛構造のまま生存するが、新ピン (ep+ ピン) は
     ep− 窓に達成者を持たない**。480 = 4·C(K−2,3) は K2712 則の
     ep− poleNone 成分数と同値 (数値一致・構造の関係は未解明)。
4. **k=14 (s=26) 事前登録** (次回 S26-PRESCAN 用・K2717 次課題 1 への
   cross 側追加):
   - ep+ 窓 (16.213266, 16.531971) に B≤20 既約 spot 40 個・
     ep− 窓 (16.531971, 16.850661) に 44 個。
   - +g26+1 cross = 16.323097 (相対位置 0.3446) →
     **below は 15/40 spot** (below 数系列 1→7→5→15)。
   - +f26+1 cross = 16.604456 (相対位置 0.2274) →
     **33/44 spot で below-pin** (高 t 側条件付き)。
   - K2717 Notes の登録値 (q0count(ep−) = 1458・ep+ 2・達成値 387・
     MIN-FAMILY −f24+f28 / +g24−g28・minCount 4) と整合。

## 独立複製 (K2716)

当セッションは 0930z 開始時点で K2715 の次課題 1 (k=12 prescan) を
独立実装 (prescan22.js) で実施したが、並走 0830z セッションの task 8
(コミット c0f26096・09:33:07Z) が同じ内容を K2716 として先に出版していた
(push 前の最新 main 再取得で発覚)。両者の集計値は全項目一致
(q0count 662/2・達成値 283・MIN-FAMILY −f20+f24 / +g20−g24・always
143/140・条件付き 4/1・rank 階段)。よって k=12 prescan 本体は K2716 が
正本であり、本項は複製を再出版しない (kit README に一致記録のみ)。
本項の独自成果は cross atlas・広域バンド・otherPin 非対称・k=14 登録。

## 実行方法・検証

kit README (research/experiments/cross-atlas-0930z-20261220/) 参照。
決定性: crossatlas (k=5..14) 2 回 byte 一致・crossatlas-ext 2 回 byte
一致・wideprobe (k=6..14) 2 回 byte 一致・prescan22 v2 は elapsedMs
除き構造完全一致。xcheck22.js (独立実装) は 4 spot で exact 一致。

## エピステミック状態

[COMPUTED] (k=5..14・有限有理 spot 走査。cross の単調系列は観察)。
cross 位置の漸近法則・480 と K2712 poleNone の構造関係は未解明
(次課題)。11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
check.py/build.py 未実施 (repo checkout なし・慣例開示)。

## 次課題 (K2718 時点)

1. **k=14 (s=26) prescan の実施** (K2717 次課題 1 + 本項の cross 側
   登記の突合): +g26+1 below 15/40・+f26+1 33/44 の検証。
2. 480 (ep+ 窓での旧ピン達成者) と K2712 poleNone 族の関係: 
   group key の直接比較で ep− 窓 poleNone 480 の部分族かどうか。
3. ep− cross 相対位置の漸近 (単調減少が続くと窓下端に達する k は
   あるか)・c1/c2 の閉形式 (trig 帰着・K2713 R2 と同型) の検討。
4. 他の条件付き形式 (+g6+f_{2K−6} 系など) の cross の atlas 化
   (K2717 次課題 3 の残り)。

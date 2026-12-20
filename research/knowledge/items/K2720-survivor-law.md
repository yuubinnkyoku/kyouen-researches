---
id: K2720
title: "有限計算 SURVIVOR-LAW (ピン横断サバイバー法則・k=6..13 の 8 点検証) [COMPUTED]: ep−/ep+ 窓境界を横断する旧ピン達成族の構造機構を完全同定。ep+ 窓 spot で ep− ピン +g2+g_{2K} の達成者数は **4·C(K−2,3)** (k=6..13 で 16/40/80/140/224/336/480/660・全点的中) で、その rung-multiset グループ構造は ep− 窓自族 (K2712 構造・4·C(K−1,3)+2 個) の**部分族**: 自族から (i) rung (K−2) を含む全グループ (poleNone {1,1,a,K−2,K}/{1,a,b,K−2,K} と poleOne {1,1,K−2,K}/{1,a,K−2,K}) と (ii) 特別 poleOne キー {1,1,K,K} が消滅し、残る**middle rungs ∈ 2..K−3 の部分族** (poleOne {1,1,x,K}/{1,a,b,K}・poleNone {1,1,a,b,K}/{1,a,b,c,K}・全グループちょうど 4) が剛構造のまま生存。数値 4·C(K−2,3) は Pascal 恒等式 (K−4)+2C(K−4,2)+C(K−4,3) = C(K−2,3) で説明され、K2712 則の ep− poleNone 成分数 4·C(K−2,3) との同値 (k=12 で 480) は偶然でないことが確定。逆方向は全 K で 0 (ep− 窓での新ピン +f_{2K}+g_{2K} 達成者なし)・ep+ 窓での自ピン達成は K2713 の S± ちょうど 2。**消滅 rung (K−2) は MIN-FAMILY (K2714・f_{2K}−f_{2K−4} / g_{2K−4}−g_{2K}) の相手 rung と一致** (構造的関連・機構は未解明)。検証は k=6..13 の各 K で ep+ 窓 1 spot + ep− 窓 1 spot (最初の B≤20 in-window 既約 spot) の C(4K+2,5) BigInt 完全列挙 (k=13 で 2×3,162,510 評価)・法則チェック 12 項目全 PASS・決定性 2 回 byte 一致"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- pin-asymmetry
- rank-structure
- min-family
- rational-spot
relations:
- type: extends
  target: K2718
  note: CROSS-ATLAS の otherPin 480/0 非対称 (k=12 単点観測) の構造機構を同定し、k=6..13 の 8 点で法則化。480 = 4·C(10,3) の「poleNone 成分数との同値」が Pascal 恒等式で説明された
- type: extends
  target: K2712
  note: ep− q0-STRUCT の族構造 (poleOne/poleNone・rung multiset グループ) が窓境界を越えてどう変形するかを同定: rung (K−2) 含有グループの全滅という単純則
- type: extends
  target: K2713
  note: S± ブリッジ (ep+ ピンの 2 達成) と本項のサバイバー族でピン横断の全貌が完成: 旧ピン族は 4·C(K−2,3) 生存・新ピンは他側 0・自ピンは S± のみ
- type: related
  target: K2714
  note: 消滅 rung K−2 は MIN-FAMILY の 2 原子差公式 f_{2K}−f_{2K−4} の相手 rung と一致。大域最小形式の原子が窓境界で達成族を殺す機構は未解明
- type: related
  target: K2717
  note: k=13 (S24-PRESCAN) の q0count 882 = 自族側の再確認と整合 (survivorcheck の own 882/882)"
artifacts:
- path: research/experiments/cross-atlas-0930z-20261220/survivorcheck.js
  role: verification-script
  note: k=6..13 各 K で ep+ 窓 1 spot + ep− 窓 1 spot の C(4K+2,5) 完全列挙。サバイバー数・グループ構造・部分族性・消滅キー則・逆方向 0・S± 2 の 12 項目法則チェック。初版には「ピン値を他 spot の atoms で計算する」バグがあり ep− 自族が 0 と出た (サバイバー側は無傷) — spot ごとにピン値を計算し修正・開示
- path: research/experiments/cross-atlas-0930z-20261220/outputs/survivorcheck.json
  role: verification-output
  note: k=6..13 の 8 case 全録 (サバイバー構造キー・自族構造キー・法則チェック)・決定性 2 回 byte 一致
- path: research/experiments/cross-atlas-0930z-20261220/README.md
  role: experiment-readme
  note: セクション 5 にサバイバー法則を追記
- path: research/experiments/cross-atlas-0930z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/experiments/cross-atlas-0930z-20261220/outputs/determinism.txt
  role: verification-output
  note: survivorcheck の決定性記録を追記
- path: research/log/2026-12-20-crossatlas-0930z.md
  role: session-log
---

# 有限計算 SURVIVOR-LAW (ピン横断サバイバー法則・k=6..13 の 8 点検証) [COMPUTED]

## 主張の範囲

k = 6..13 の各 K について、ep+ 窓の 1 spot・ep− 窓の 1 spot
(各窓で最初の B ≤ 20 in-window 既約有理 spot) での
C(4K+2,5) 完全 BigInt 列挙による**有限計算** ([COMPUTED])。
全称主張は含まない (法則の全称化は次課題)。

## 背景

K2718 の otherPin 測定 (k=12・81 spot) で、ep+ 窓において ep− ピン
+g2+g24 の達成者がちょうど 480 = 4·C(10,3) 個・剛構造・窓内定数である
こと、逆方向 (ep− 窓で ep+ ピン) が 0 個であることを観測した。
本項では (i) この 480 の構造が ep− 窓自族のどの部分族かを group key
の直接比較で同定し、(ii) k=6..13 の 8 点で法則として検証した。

## 法則 (SURVIVOR-LAW)

ep−/ep+ 窓境界 (t = cot(π/(4K−4))・K2685 のピン切替点) を越えると、
ep− ピン +g2+g_{2K} の達成族は:

1. **消滅**: rung (K−2) を含む全グループ
   (poleNone {1,1,a,K−2,K}・{1,a,b,K−2,K}、poleOne {1,1,K−2,K}・
   {1,a,K−2,K}) と特別 poleOne キー {1,1,K,K}。
2. **生存**: middle rungs ∈ 2..K−3 の部分族
   - poleOne: {1,1,x,K} (x = 2..K−3) と {1,a,b,K}
     (2 ≤ a < b ≤ K−3)・各キー 2 subset/極
   - poleNone: {1,1,a,b,K} と {1,a,b,c,K}
     (middle rungs は 2..K−3)・全グループちょうど 4 subset
3. **サバイバー数** = 4·C(K−2,3):
   4·[(K−4) + 2·C(K−4,2) + C(K−4,3)] = 4·C(K−2,3) (Pascal 恒等式)。
   実測: k=6..13 で **16, 40, 80, 140, 224, 336, 480, 660**
   (予測 4·C(K−2,3) = 16, 40, 80, 140, 224, 336, 480, 660・全点的中)。
   → K2718 で指摘した「480 = K2712 則の ep− poleNone 成分数 4·C(K−2,3)
   と同値」は** Pascal 恒等式による必然**であり偶然でない。
4. **逆方向は全滅**: ep− 窓で ep+ ピン +f_{2K}+g_{2K} の達成者は
   全 K (6..13) で **0**。ep+ 窓での自ピン達成は K2713 の S± の
   **ちょうど 2** (全 K で確認)。

## 検証

survivorcheck.js: 各 K で ep+ spot・ep− spot を完全列挙し、
12 項目の法則チェック (サバイバー数 = 4·C(K−2,3)・poleNone 全グループ
size 4・middle rung 範囲・自族キーへの部分集合性・消滅キーは rung (K−2)
含有 or {1,1,K,K}・自族数 = 4·C(K−1,3)+2・逆方向 0・S± 2) が
**k=6..13 の全 8 case で PASS**。決定性 2 回 byte 一致。

開示: 初版 survivorcheck.js には「ピン値を ep+ spot の atoms で計算して
ep− spot の box と比較する」バグがあり ep− 自族数が 0 と出た
(サバイバー側の測定は無傷)。spot ごとにピン値を計算するよう修正し、
修正版で全結果を再取得した。

## 解釈・次課題

- ピン横断の全貌 (K2713 + K2718 + 本項):
  - 旧ピン (ep− ピン) の達成族: ep− 窓で 4·C(K−1,3)+2 → ep+ 窓で
    4·C(K−2,3) が剛構造で生存 (rung (K−2) 含有グループ全滅)。
  - 新ピン (ep+ ピン) の達成族: ep+ 窓で S± の 2 のみ → ep− 窓で 0。
- **消滅 rung (K−2) = MIN-FAMILY の相手 rung**: 大域最小形式
  f_{2K}−f_{2K−4} / g_{2K−4}−g_{2K} (K2714) の原子は rung K と
  rung K−2。窓境界で達成族を殺すのがちょうど rung K−2 であることとの
  関係は未解明 (K2713 R2 の U/V 辞書と trig 帰着で説明できる可能性)。
- 次課題: (i) サバイバー法則の全称証明 (K2712 構造則の証明と同型の
  端点閉形式 + 単調性界)・(ii) 消滅機構の trig 帰着による説明・
  (iii) k=14 での 9 点目検証 (予測: サバイバー 4·C(12,3) = 880・
  自族 4·C(13,3)+2 = 1146)。

## エピステミック状態

[COMPUTED] (k=6..13・各 2 spot の有限完全列挙)。法則の全称化は
[CONJECTURED]。11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
check.py/build.py 未実施 (repo checkout なし・慣例開示)。

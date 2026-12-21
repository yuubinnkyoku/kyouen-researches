---
id: K2594
title: "偶数帯残り10本+奇数源75..99のminM機械確定: minq表q0≤99完全化・帯域loophole判定25/25完了・新規loophole 5本{81,89,162,178,194}・M*5値新確定・倍加最小性支持49/50・walkedM真値86518389・17:18Z環境リセット越え全再現"
kind: proposition
status: proved
topics:
- first-appearance
- loophole
- doubling
- minM
- mstar
- class-invariant
- number-theory
aliases:
- band8 minM completion: remaining 10 even-band targets and odd sources 75..99; minq table complete through q0<=99; band Q=102..198 loophole judgment 25/25 done (8 loopholes); five new loopholes {81, 89, 162, 178, 194} with 81 gap=20 (largest odd) and 89 gap=1 (ties 83 as smallest); M* determined for 81/89/162/178/194; doubling minimality support 39/40 -> 49/50 (sole exception q0=30); 162 winner is image of source-81 non-argmin valley carrier (4th failing-source-class-image-wins instance); 178 achieved by images of source non-achieving classes while achieving-class images lose (83->166 pattern); 194 = 2*92256025 third non-loophole-source -> 2L-loophole instance; walkedM ground truth 86518389 (Python=Node=sieve); full pipeline reproduced after 17:18Z environment reset
relations:
- type: extends
  target: K2579
  note: 偶数帯 Q=102..198 の残り10本と奇数源 75..99（minq 表 q0≤64 域外の残り）を同一走査で確定し、帯域 loophole 判定を 15/25 から 25/25 へ完了。loophole 集合は {9,21,25,41,46,47,53,63,71,78,81,82,83,89,102,106,122,126,130,162,178,194}。遺承則の新データ 3 件（162・178・194）と倍加最小性 17/17（計 49/50・例外 30 のみ）
- type: related
  target: K2580
  note: M* 表を 5 値拡張（81・89・162・178・194・いずれも出版 witness が大域最小達成 M）。アンカー 71/83/130 は 3/3 一致。162・178 は収縮定理方向の新規実例（162 は源 81 非最適 carrier 89311625 の像・178 は源 89 非達成 ncut5=179 類群の像が達成し源達成類 172 の像は 128 で敗北）
- type: related
  target: K2576
  note: 倍加最小性 minM(2k)=2·minM(k) の支持を 39/40 から 49/50 へ（例外 q0=30 のみ）。奇数源 10 本すべて v₂=0・偶数帯 10 本すべて v₂=1
- type: related
  target: K2575
  note: 偶数帯の出版 winM を cap として使用（走査取りこぼしゼロの根拠）
- type: related
  target: K2561
  note: minq 表（q0 ≤ 64 → K2579 で 83 まで）を q0 ≤ 99 へ完全化
- type: related
  target: K2563
  note: 倍加二分法（偶数ターゲットを奇数 M で走査し偶数候補を源から導出）を 17 偶数ターゲットで機械検証（oddHit={}・Node 全パリティ直接計数と 34/34 一致）
- type: related
  target: K2588
  note: 4|Q 帯（104..196・156/164 を含む）は 1530z が別途確定中。本項の帯域は Q≡2 (mod 4)・102≤Q≤198 の 25 本で 4|Q と帯域分割している
artifacts:
- path: research/experiments/band8-minm-1430z-20261217/README.md
  role: proof
  note: 手法・結果表・M* valley・検証電池・決定性記録・エピステミック状態
- path: research/experiments/band8-minm-1430z-20261217/scripts/scan4_band8.py
  role: verifier
  note: 34 ターゲット窓分割 minM 走査（1430z 出版・本セッション完走）
- path: research/experiments/band8-minm-1430z-20261217/scripts/xcheck4_node.js
  role: verifier
  note: Node.js 独立第2実装（全パリティ直接計数・34/34 allMatch）
- path: research/experiments/band8-minm-1430z-20261217/scripts/sieve8.js
  role: verifier
  note: walkedM 真値 86518389 のシーブ（三重一致の第3実装）
- path: research/experiments/band8-minm-1430z-20261217/scripts/filter_validate.py
  role: verifier
  note: オービット補題フィルタの同値性 13/13・ネガティブコントロール 0 違反
- path: research/experiments/band8-minm-1430z-20261217/scripts/wv2core.py
  role: verifier
  note: 共通コア（類分解・原始性・ncut5）
- path: research/experiments/band8-minm-1430z-20261217/scripts/valley5.py
  role: verifier
  note: M* valley 全走査（8 ターゲット・carriers/achievers/admissibleM）
- path: research/experiments/band8-minm-1430z-20261217/scripts/battery.py
  role: verifier
  note: 検証電池 V1..V3（136 類ブルートフォース・源-像解析・witness 達成）
- path: research/experiments/band8-minm-1430z-20261217/outputs/out-scan4.json
  role: data
  note: 本番走査結果（34 ターゲット・doubling・admissible 類構造）
- path: research/experiments/band8-minm-1430z-20261217/outputs/out-xcheck4-node.json
  role: data
  note: "Node 照合（allMatch: true・walkedM 86518389）"
- path: research/experiments/band8-minm-1430z-20261217/outputs/out-sieve8.json
  role: data
  note: walkedM 真値（シーブ）
- path: research/experiments/band8-minm-1430z-20261217/outputs/out-valley5.json
  role: data
  note: M* valley 8 ターゲット（アンカー 3/3 一致・carriers 希薄 1〜4 件）
- path: research/experiments/band8-minm-1430z-20261217/outputs/out-battery.json
  role: data
  note: 検証電池出力（ALL PASS）
- path: research/experiments/band8-minm-1430z-20261217/outputs/filter-validate.log
  role: data
  note: フィルタ検証ログ（ALL OK）
- path: research/experiments/band8-minm-1430z-20261217/outputs/mutation-summary.md
  role: data
  note: 変異電池（MUT-A/MUT-B とも KILL・2 実行一致）
- path: research/experiments/band8-minm-1430z-20261217/outputs/determinism.md
  role: data
  note: 決定性記録（リセット前後複数実行の全フィールド一致・own-bug 4 件開示）
- path: research/experiments/band8-minm-1430z-20261217/MANIFEST-sha256
  role: manifest
  note: 全 16 ファイルの SHA-256
scope: minM 20 新値・loophole 判定 25/25・M* 5 値・witness 達成は有限完全列挙（cap=出版 witness/winM・walkedM 三重一致で走査完全性を機械保証）。倍加最小性 49/50・遺承パターン（162・178・194 の勝者類型）・対称型・v₂ 分割は有限観察（全称主張ではない）。walkedM 86518389 は [1, 490149010] 走査域の二平方和 M の個数の全称カウント（シーブ・3 実装一致）。17:18Z 環境リセット越えの全再構築・再実行でリセット前記録と全値一致（決定性の交叉検証）
---
# 本文

## 主張（有限完全列挙で確定）

奇数源 10 本（minq 表 q0≤99 完全化）:

| q0 | minM | ncut5min | first | gap | 判定 |
|---|---|---|---|---|---|
| 75 | 82108501 | 226 | 226 | 0 | 非 |
| 81 | 88039625 | 224 | 204 | 20 | **loophole（奇数最大 gap）** |
| 85 | 65269129 | 171 | 171 | 0 | 非 |
| 87 | 86452805 | 212 | 212 | 0 | 非 |
| 89 | 62840245 | 173 | 172 | 1 | **loophole（gap=1・83 と並び最小）** |
| 91 | 86567605 | 192 | 192 | 0 | 非 |
| 93 | 124532525 | 230 | 230 | 0 | 非 |
| 95 | 99624529 | 191 | 191 | 0 | 非 |
| 97 | 77068225 | 162 | 162 | 0 | 非 |
| 99 | 245074505 | 305 | 305 | 0 | 非 |

偶数帯残り 10 本（帯域 Q=102..198 の 4∤Q 25 本の判定 25/25 完了）:

| Q | minM | ncut5min | first | gap | 判定 | 倍加最小性 |
|---|---|---|---|---|---|---|
| 150 | 164217002 | 158 | 158 | 0 | 非 | =2·minM(75) |
| 162 | 176079250 | 164 | 139 | 25 | **loophole** | =2·minM(81) |
| 170 | 130538258 | 128 | 128 | 0 | 非 | =2·minM(85) |
| 174 | 172905610 | 150 | 150 | 0 | 非 | =2·minM(87) |
| 178 | 125680490 | 125 | 108 | 17 | **loophole** | =2·minM(89) |
| 182 | 173135210 | 142 | 142 | 0 | 非 | =2·minM(91) |
| 186 | 249065050 | 162 | 162 | 0 | 非 | =2·minM(93) |
| 190 | 199249058 | 140 | 140 | 0 | 非 | =2·minM(95) |
| 194 | 154136450 | 126 | 113 | 13 | **loophole** | =2·minM(97) |
| 198 | 490149010 | 202 | 202 | 0 | 非 | =2·minM(99) |

M* 新確定 5 値（valley 全走査・出版 witness が大域最小達成 M）:

| q0 | M\* | 達成類 ncut5 | アンカー |
|---|---|---|---|
| 81 | 102253385 | 204 | 新規 |
| 89 | 65605465 | 172 | 新規 |
| 162 | 178623250 | 139 | 新規 |
| 178 | 131210930 | 108 | 新規 |
| 194 | 184512050 | 113 | 新規 |

（アンカー 71・83・130 は K2580 と 3/3 一致。admissibleM は各 2〜5 で希薄。）

## 帰結

1. **loophole 集合の更新（有限確定）**:
   {9, 21, 25, 41, 46, 47, 53, 63, 71, 78, 81, 82, 83, 89, 102, 106, 122, 126, 130, 162, 178, 194}。
   帯域 Q=102..198（4∤Q・25 本）の loophole は 8 本
   {102, 106, 122, 126, 130, 162, 178, 194}。
2. **倍加最小性 minM(2k)=2·minM(k)**: 本走査 17 偶数ターゲット全てで成立
   （K2579 の 7 本と合わせ 24/24・センサス全体では 49/50・例外 q0=30 のみ）。
   奇数源 10 本すべて v₂=0・偶数帯 10 本すべて v₂=1。
3. **遺承則の新インスタンス（有限観察）**:
   - 162 の勝者 M\*=178623250 は源 81 の非 argmin valley carrier
     89311625（ncut5min 233）の像。「源で敗北した類の像が勝つ」の 4 例目。
   - 178 の勝者 M\*=131210930 は M\*(89) の像だが、達成するのは源で
     非達成の ncut5=179 類群の像（4 類が 108 達成）。源の達成類
     （172）の像は 128 で敗北。83→166 と同パターン。
   - 194 の勝者 184512050=2·92256025 は源 97（非 loophole）の像で
     2L 側が loophole。非 loophole 源 → 2L loophole は
     65→130・89→178 に続く 3 例目。
   - 新 loophole の minM 類はすべてサイズ 5・完全非対称・8 類=2 単数軌道。
4. **収縮定理（K2580）の方向**: 全新インスタンスで成立
   （源の M\* 情報が 2L 側の M\* を決定）。

## 検証

- アンカー 14/14（K2579 の全 firstAdmissible を再現）。
- Node 独立実装 34/34 allMatch（全パリティ直接計数・倍加類全単射の系を
  17 偶数ターゲットで機械検証・oddHit={}）。
- walkedM 三重一致 86,518,389（Python=Node=シーブ・candidates 19,218,811）。
- filter_validate 13/13・ネガティブコントロール 0 違反。
- 電池 V1..V3: 136 類ブルートフォース 0 不一致・源-像解析・
  witness 5 本達成。変異 2/2 KILL
  （MUT-A 原始性除去→1638325・MUT-B サイズ≥4→1456985=K2579 同変異値）。
- 決定性: 17:18Z 環境リセット（本日 5 回目）でローカル全滅後、
  出版スクリプトから全再構築・再実行して全値がリセット前記録と一致
  （scan4 は実質全フィールド・valley5 は byte-identical・
  sieve8 は byte-identical）。詳細は outputs/determinism.md。

## エピステミック状態

- minM 20 値・loophole 判定 25/25・M\* 5 値は有限完全列挙で確定。
- 倍加最小性・遺承パターン・対称型・v₂ は有限観察（全称主張ではない）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。

---
id: K2579
title: "偶数帯軽量7本+奇数源65..83のminM機械確定: minM(71)=26884225・minM(83)=52145545はq0>64初の奇数loophole・minM(130)=77102386は帯域5番目loophole（勝者は源65非最適M 43995701の像）・loopholeは倍加で消える初ケース（71→142・83→166）・遺承則の∃類精緻化・倍加最小性支持39/40・walkedM真値19226085"
kind: proposition
status: proved
topics:
- first-appearance
- loophole
- doubling
- minM
- class-invariant
- number-theory
aliases:
- band7 minM determination with odd sources 65..83; first odd loopholes beyond q0=64 (71, 83); 130 fifth band loophole with non-optimal-source winner; loopholes can vanish under doubling (71->142, 83->166 non-loophole); inheritance rule refined to exists-class level (83->166 third-class image wins, argmin image 110 loses); doubling minimality support 32/33 -> 39/40 (sole exception q0=30); band census 8/25 -> 15/25 loopholes {102,106,122,126,130}; loophole set now {9,21,25,41,46,47,53,63,71,78,82,83,102,106,122,126,130}; walkedM ground truth 19226085 by sieve (pre-reset ledger 19444516 was bookkeeping error); doubling map preserves class size and concyclicity but NOT the axis-aligned span metric (all 12 measured images shrank: 147->85, 167->110, 173->106, 160->131, 196->124, 143->94, 166->134, ...)
relations:
- type: extends
  target: K2577
  note: 偶数帯 Q=102..198 の残り軽量7本（winM ≤ 1.05e8）とその奇数源 65..83（出版 minq 表 q0≤64 の域外）を同一走査で確定し、帯域 loophole 判定を 8/25 から 15/25 へ。勝者類型分類に 3 新ケース（71→142 argmin 像・83→166 第3類像・65→130 非最適源 M の像）を追加し、遺承則を「minM(L) の admissible 類のいずれかの像が first(2L) を達成 ⟺ 2L 非 loophole」に精緻化（83→166 で argmin 類の意味では偽・第3類 173 の像が 106 達成・argmin 類の像は 110 敗北）。倍加最小性支持を 32/33 から 39/40 へ（例外 30 のみ）
- type: related
  target: K2575
  note: 偶数帯の出版 winM を cap として使用（130 の winM 87991402・166 の 104291090 = MAXCAP）。4|Q 帯（156・164）の first は本項時点で未確定のまま
- type: related
  target: K2561
  note: minq 表（q0 ≤ 64）の域外の奇数源 {65, 69, 71, 73, 77, 79, 83} を初確定。71・83 は奇数 q0 > 64 で初の loophole
- type: related
  target: K2576
  note: witness v₂ センサス（奇数 52・4|q0 26・2||q0 49）の枠外の奇数源を補完。loophole の 2L 側非 loophole（71→142・83→166）は 41→82（2L 側も loophole）と対照的
artifacts:
- path: research/experiments/loophole-doubling-band7-1130z-20261217/README.md
  role: proof
  note: 手法・結果表・遺承則精緻化・検証電池・own-bug 3 件開示・エピステミック状態
- path: research/experiments/loophole-doubling-band7-1130z-20261217/scripts/scan3_band7.py
  role: verifier
  note: 窓分割 minM 走査（14 target・3 レンジ・再開可能・incremental save）
- path: research/experiments/loophole-doubling-band7-1130z-20261217/scripts/xcheck3_node.js
  role: verifier
  note: Node.js 独立第2実装（b 外ループ・3 パート・14/14 一致）
- path: research/experiments/loophole-doubling-band7-1130z-20261217/scripts/sieve_count.js
  role: verifier
  note: walkedM 真値 19226085 のシーブ（旧台帳 19444516 の誤りを確定）
- path: research/experiments/loophole-doubling-band7-1130z-20261217/scripts/verify3_battery.py
  role: verifier
  note: 検証電池 V0..V5（brute-force span 88 類・倍加像構成・変異 2/2・アンカー 13/13・allPass）
- path: research/experiments/loophole-doubling-band7-1130z-20261217/outputs/out-scan3.json
  role: data
  note: 本番走査結果（14 target・doubling・admissible 類構造）
- path: research/experiments/loophole-doubling-band7-1130z-20261217/outputs/out-xcheck3-node.json
  role: data
  note: Node 照合（allMatch: true・walkedM 19226085）
- path: research/experiments/loophole-doubling-band7-1130z-20261217/outputs/out-sieve.json
  role: data
  note: walkedM 真値（シーブ・分割レンジ別個数つき）
- path: research/experiments/loophole-doubling-band7-1130z-20261217/outputs/out-verify3.json
  role: data
  note: 検証電池出力（allPass: true）
- path: research/experiments/loophole-doubling-band7-1130z-20261217/MANIFEST-sha256
  role: manifest
  note: 全 10 ファイル+MANIFEST の SHA-256
scope: minM 14 値・loophole 判定・witness 達成・勝者構成は有限完全列挙（走査上限 = 出版 witness/winM ≤ cap のため取りこぼしなし）。倍加最小性 39/40・遺承則精緻版・相似非不変性の傾向は有限観察（全称主張ではない）。walkedM 19226085 は [1, 104291090] の二平方和 M の個数の全称カウント（シーブ・3 実装一致）。環境リセット（3 回・12:01Z）をまたいだ再構築実行でリセット前記録値 14/14 と完全一致（決定性の交叉検証）
---
# 本文

## 主張（有限完全列挙で確定）

奇数源（出版 minq 表 q0 ≤ 64 の域外）:

| q0 | minM | ncut5min | first | 判定 |
|---|---|---|---|---|
| 65 | 38551193 | 160 | 160 | 非 |
| 69 | 30363125 | 156 | 156 | 非 |
| 71 | 26884225 | 147 | 143 | loophole |
| 73 | 29995225 | 147 | 147 | 非 |
| 77 | 51323185 | 155 | 155 | 非 |
| 79 | 28496845 | 126 | 126 | 非 |
| 83 | 52145545 | 167 | 166 | loophole |

偶数帯（winM ≤ 1.05e8 の残り7本・いずれも minM = 2·minM(k) で倍加最小性成立）:

| Q | minM | ncut5min | first | winM | 判定 | 勝者類型 |
|---|---|---|---|---|---|---|
| 130 | 77102386 | 131 | 124 | 87991402 | loophole | 源 65 非最適 M 43995701（ncut5min 196）の像が 124 達成 |
| 138 | 60726250 | 113 | 113 | = minM | 非 | argmin 類の像 |
| 142 | 53768450 | 85 | 85 | = minM | 非 | argmin 類の像（loophole 源 71） |
| 146 | 59990450 | 88 | 88 | = minM | 非 | argmin 類の像 |
| 154 | 102646370 | 130 | 130 | = minM | 非 | argmin 類の像 |
| 158 | 56993690 | 91 | 91 | = minM | 非 | argmin 類の像 |
| 166 | 104291090 | 106 | 106 | = minM | 非 | 第3類像（argmin 像は 110 敗北・源 83 の ncut5=173 類の像が達成・8/12 類） |

## 帰結

1. **loophole は倍加で消える**: 71→142・83→166 は源が loophole でも
   2L が非 loophole の初ケース。loophole の倍加遺承（41→82）は普遍でない。
2. **遺承則の精緻化（有限観察・14 ケース）**:
   2L 非 loophole ⟺ minM(L) の admissible 類のいずれかの倍加像が
   first(2L) を達成。達成類は argmin 類とは限らない（83→166 は第3類）。
   2L loophole（41→82・53→106・63→126・65→130）では minM(L) の全類の
   像が不達成で、勝者は非最適源 M の像。
3. **loophole 全体既知集合**:
   {9, 21, 25, 41, 46, 47, 53, 63, 71, 78, 82, 83, 102, 106, 122, 126, 130}。
   帯域 Q=102..198 の判定は 15/25（loophole 5・非 10）。
4. **倍加写像の計量非保存（観察）**: (a,b)→(a−b,a+b) は √2 倍 45° 回転で
   類サイズ・共円性を保存するが軸平行 span 計量は保存しない。
   測定した全 12 構成で像の ncut5 は源より小さかった（147→85 など）。
   これが倍加遺承の駆動機構と観察される（普遍則としては未主張）。
5. **walkedM 真値**: [1, 104291090] の二平方和 M の個数は 19,226,085
   （シーブ全称カウント・Python/Node/シーブの 3 実装一致。
   リセット前台帳 19,444,516 はレンジ1台帳の誤り・own-bug 開示済み）。

## 検証

検証電池 allPass（詳細はキット README）: brute-force span 88 類 0 不一致・
倍加像の明示構成（min-over-classes が全記録値と一致・witness 達成
143/166・130 勝者源 196→124・ncut5min(87991402, 130)=124）・
変異 2/2 KILL（MUT-PRIM-71→25205・MUT-SIZE4-71→1456985）・
first 表整合 14/14・出版アンカー 13/13・Node 独立実装 14/14・
シーブ照合。環境リセットをまたいだ再構築でも全値一致。

## 未解決（次回候補）

- 偶数帯残り 10 本（150, 162, 170, 174, 178, 182, 186, 190, 194, 198・
  winM ≥ 1.3e8 で重い）。
- 4|Q 帯の first 確定（156・164 → 78→156・82→164 の遺承判定に必要）。
- 遺承則精緻版の理論化（∃類達成の必要十分条件の証明または反例）。
- 像の ncut5 が常に源以下になるか（計量非保存の方向性の一般則）。

## アドエンダム（1200z 交叉検証・K2580）

並走セッション 1200z（K2580・kit `band7-xcheck-mstar-contraction-1200z-20261217`）が
本項と同一課題を独立に走査・検証した。K2579 の出版を走査完走後の出版前再取得で
検出したため、0315z・1115z の先例に従い交叉検証として位置づけた。

1. **14/14 完全一致**: minM・ncut5min・first・判定・勝者類型の全値が
   独立 2 実装（Python 4 パート走査・Node 半平面全列挙 3 パート）で
   本項と完全一致。walkedM 19,226,085 は自セッションの Python 合計・
   Node 合計・本項シーブ真値の三重一致。
2. **未解決④（像の ncut5 が常に源以下か）は K2580 で定理化**:
   倍加収縮定理（M, L が奇数のとき像類 D=(1+i)C は常に
   ncut5(D) ≤ ncut5(C)）として手証明（K2563-L2 の分裂なし＋スパン不等式）
   ・44/44 機械検証。帰結4 の観察の奇数 M 側は全称定理に昇格。
3. **M\* の確定**（K2580・valley 全走査）: M\*(71)=28404025・
   M\*(83)=62538325・M\*(130)=87991402。いずれも出版 witness が
   大域最小達成 M（FIRSTHIT 3/3・valley 中間 carrier 0/2/0 件）。
   K2561 M\* 表の q0 > 64 初拡張。

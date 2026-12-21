# first-4q-120-172-1830z-20261217 — 4|Q 帯 first(172)=220 確定・168/176 は minM>4e8・1845z 出版 9 本の独立交叉検証（9/9 全フィールド一致）

高速レーン s11 (1830z)。1530z 第 2 弾（K2589: 104・108・112）と同一手法・
同一コード（scripts は 1530z kit と byte-identical・sha256 照合済み）で、
4|Q 帯 12 ターゲット q0=120,124,…,176 を走査した。

## 並走に関する位置づけ（重要）

本セッションの実行中に、並走する 1845z 高速レーンが同じ 9 本
（120..152）を先に出版した（commit c8108202 の kit +
`K2597`・`K2598`・commit aed785f2）。両セッションは同一手法を
**独立に**実行した（別々の走査ラン・別々のチャンク列挙ラン・別々の
merge）。0315z/1200z 慣例に従い、本 kit を「独立交叉検証 + 独自成果」
に位置づける:

1. **独自成果: first(172)=220・minM(172)=369,072,125**
   （両側全称確定・非 loophole）— 1845z の対象範囲（120..152）外。
2. **独自成果: 168・176 は minM>4e8**（走査域 [1,4e8] に原始≥5類が
   1 つもない・nPrimGe5=0）→ first 値は open（4e8 超えスラブ走査が先決）。
3. **独立交叉検験: 9 本（120..152）の first・minM・witness g/M・nPoints・
   span・witness 点列 subset・loophole 判定が 1845z 出版
   （K2597・`outputs/witness9.json`・README 主表）と全フィールドで一致
   （9/9）**。120 の loophole 判定（ncut5min(minM)=299 > 293・gap 6）と
   witness 点列（原点座標まで文字通り同一・x 対称配置）も含む
   （`outputs/xcheck-1845z.json`）。同一手法の 2 実行系が同じ有限全称値に
   独立到達した相互検証記録。
4. **倍加像 0/8 は K2598 のターゲット側交叉データ**: K2598 はソース
   勝者類の倍加像が admissible にならない機構（k≡0 mod 4 で像が 2+3 分裂・
   k≡2 mod 4 で像 v₂=2 全非原始）を証明済み。本 kit の
   「2·witnessM(k) の Q=2k における原始≥5類は 8/8 でゼロ」観察
   （`outputs/doubling-image-check.json`）は同じ現象の M レベル側からの
   一致データとして保存する。

## 主結果① 独自確定: q0=172

| q0 | first | minM | witness g | witness M（奇数） | span | loophole |
|----|-------|------|-----------|-------------------|------|----------|
| 172 | **220** | 369072125 | (-3662, 18859) | 369072125 = 5³·17·29·53·113 | 219 | 非 |

- witness config 点列は `outputs/results-10t.json`（q0=172 の `subset`）。
- 括弧: s=218 で NO_CONFIG（`outputs/bracket-q172-s218.json`）・
  main s=219 で minSpan5=219（`outputs/main-q172-s219.json`）・
  走査 best ncut5=220 と一致。
- 非 loophole: minM=witnessM・ncut5min(minM)=220=first
  （独立 Python 類解析 V6・`outputs/verify-4q.json`）。

## 主結果② 168・176 は minM>4e8（open）

- 走査域 [1,4e8] に原始≥5類が 1 つも存在しない（nPrimGe5=0・
  `outputs/scan-12t.json`）。よって minM(168), minM(176) > 4e8 で
  first 値の sizing には 4e8 超えのスラブ走査が必須（次回レジューム）。

## 主結果③ 交叉検証表（K2597 の 9 本・全フィールド一致）

| q0 | first | minM | witness g | witness M | span | loophole | 一致 |
|----|-------|------|-----------|------------|------|----------|------|
| 120 | 293 | 342529213 | (0, 19729) | 389233441 = 19729² | 292 | **loophole** | 9/9 フィールド |
| 124 | 136 | 76702925 | (-3155, 8170) | 76702925 | 135 | 非 | 〃 |
| 128 | 168 | 121355285 | (-3401, 10478) | 121355285 | 167 | 非 | 〃 |
| 132 | 231 | 250588925 | (-4603, 15146) | 250588925 | 230 | 非 | 〃 |
| 136 | 164 | 124002245 | (-1441, 11042) | 124002245 | 163 | 非 | 〃 |
| 140 | 281 | 398005309 | (-53, 19950) | 398005309 | 280 | 非 | 〃 |
| 144 | 226 | 267800065 | (-2529, 16168) | 267800065 | 225 | 非 | 〃 |
| 148 | 142 | 110395025 | (-3992, 9719) | 110395025 | 141 | 非 | 〃 |
| 152 | 176 | 182119925 | (-2455, 13270) | 182119925 | 175 | 非 | 〃 |

- 一致フィールド: first・minM・witness g・witness M・nPoints・span・
  subset 点列（原点平行移動後も同一座標）・loophole 判定。
- 120 witness: M=389,233,441=19729²=(109·181)²・中心 g=(0,19729) が軸上・
  subset=[[0,0],[127,60],[-127,60],[146,240],[-146,240]]（x 対称）。
  K2573 の平方 M・軸点構造との接続（あちらは failure 類・ここでは
  first 達成類）は K2597 が既に記載済み。
- 4|Q 帯の集計（本 kit 確定分を含む）: 16 本確定済み（92・104・108・
  112・120・124・128・132・136・140・144・148・152・156・164・172）うち
  loophole は 120・164 の **2/16**。

## 手法（K2588/K2589/K2597 と同一）

- FIRSTHIT 走査（`scripts/scan4q.js`, B=4e8, targets 12 本,
  visitedF=29,390,799〔1530z 出版走査と完全同一・ウォーク決定性〕,
  548.6s・corn キャッシュ 128,011,284B）で minM と witness span を取得
  → 構成列挙（`scripts/config_enum_chunk.js` + `scripts/merge_chunks.js`・
  `scripts/run_enum.sh` が幅 12 チャンク分割と merge を再現）を
  witness span で 1 回実行し minSpan5 から first を確定
  （1 回確定補題・D4 対称化・M 上界なし）。
- **走査 best ncut5 と列挙 first が 10/10 で一致**（2 手法の独立交叉）。

## 検証

- **括弧 10 組**: すべて s=first−2 で NO_CONFIG・minSpan5OverCircles は
  ちょうど first−1（境界ちょうど・`outputs/bracket-q*-s*.json`）。
- **アンカー 1 組**: q0=112（出版値 K2589 first(112)=142）を
  s=141 CONFIG_FOUND (minSpan5=141) / s=140 NO_CONFIG で再現
  （`outputs/anchor-main-q112-s141.json`・`anchor-bracket-q112-s140.json`）。
- **独立 Python 類解析 10/10**（`scripts/verify_4q.py`・JS とコード非共有・
  Fraction 外接円・C(n,5) 総当たり）: V1 分母正好・V2 Fraction on-circle・
  V3 勝利類 ncut5 == first・同 M の他原始類 ≥ first（列挙完全性の探針）・
  V5 スパン再計算・V6 minM 類解析（loophole 判定）・V7 witness M 奇数・
  素因数すべて 1 mod 4。allPass=true（`outputs/verify-4q.json`）。
- **1845z 出版との交叉検証 9/9**（`outputs/xcheck-1845z.json`・上記③）。
- **決定性**: チャンク 2 本の再実行 byte-identical
  （`outputs/determinism-chunks.md`・q124 c_1 は 3 回一致・q172 c_11 は
  本番 chunk と一致）。走査 visitedF は出版走査と完全同一。
- **変異電池**: scripts は 1530z kit と byte-identical（sha256:
  scan4q 88a2d108…・config_enum_chunk f230c4a9…・merge_chunks
  8ec56628…・MANIFEST 照合済み）で K2588 kit により 3/3 KILL 済み。
  本 kit では再実施せず（K2589/K2597 と同一の位置づけ）。
- 全 run coverageOK=true・dupConflicts=0・uvOnCircleFails=0。

## 構造的観察（有限・新規）

1. **偶数源の倍加像は 4|Q 帯で原始≥5類を全く生まない（0/8）**
   （k=60,64,66,68,70,72,74,76・witnessM(k) は出版表 K2554）:
   2·witnessM(k) の Q=2k における原始類を全列挙して 8/8 で 0 個
   （`outputs/doubling-image-check.json`）。K2598 がソース側機構を証明済み
   （k≡0 mod 4 で像が 2+3 分裂・k≡2 mod 4 で像 v₂=2 全非原始）なので、
   本観察はそのターゲット側（M レベル）交叉データ。
2. **4|q0 witness 奇数監査 26/26 → 36/36**（10 witness すべて奇数 M・
   素因数はすべて ≡ 1 mod 4・FIRSTHIT 族 K2560 と整合）。
   因数分解: 120: 109²·181²（完全平方）・124: 5²·13·53·61·73・
   128: 5·29·41·137·149・132: 5²·17·41·73·197・136: 5·41·53·101·113・
   140: 13²·17²·29·281・144: 5·13·17·29·61·137・148: 5²·13²·17·29·53・
   152: 5²·13·53·97·109・172: 5³·17·29·53·113。
3. **偶数側倍加二分法の 4|Q 帯拡張 10/10**: first(2k) > first(k) が
   k=60(125→293)・62(41→136)・64(72→168)・66(60→231)・68(88→164)・
   70(90→281)・72(117→226)・74(59→142)・76(114→176)・86(62→220) で
   すべて成立（K2557 の偶数側 25/25〔q0≤100〕の q0>100 側初の
   4|Q データ。120..152 側の first 値は K2597 と交叉検証済み・
   172 は本 kit の独自確定）。
4. **loophole の 2 例構造**: 120（gap 6）と 164（gap 3）はともに
   「minM 類が敗北して大きい M の奇数類が勝つ」164 型。120 では
   勝者 M が完全平方（軸中心）という追加構造。2/16 の頻度は
   ≡2 mod 4 帯（loophole 5/25・K2594）と同程度。
5. **キャリア希薄性**: nPrimGe5（4e8 以下の原始≥5類数）は
   120:12・124:748・128:464・132:32・136:108・140:8・144:24・148:88・
   152:32・172:16・168:0・176:0。168/176 は 0（minM>4e8）。

## エピステミック状態

first(172)=220 は有限完全列挙で両側全称確定（1 回確定補題 + 明示括弧 +
独立 Python 再検証 + 出版アンカー q112）。168/176 の「minM>4e8」は
[1,4e8] の F 網羅走査で確定した有限全称主張（minM 値自体は open）。
交叉検証 9/9 は 2 独立実行系の一致の記録（K2597 の値の追加検証）。
minM(172) は F 網羅走査で確定。loophole 判定（172 は非・120 は loophole）
は独立類解析で確定。構造的観察 1〜5 は有限観察。11×11 空盤は
UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout
なし・慣例開示）・PC 到達不可（scheduled task）。

## ファイル

- `scripts/` — scan4q.js・config_enum_chunk.js・merge_chunks.js
  （1530z kit と byte-identical）+ run_enum.sh（チャンク再現）+
  verify_4q.py（独立類解析）。
- `outputs/` — scan-12t.json（12 ターゲット走査）・main-q*-s*.json 10 本・
  bracket-q*-s*.json 10 本・anchor 2 本・verify-4q.json・
  doubling-image-check.json・xcheck-1845z.json（交叉検証記録）・
  determinism-chunks.md・results-10t.json。
  チャンクファイル（chunks/）は REGENERABLE（run_enum.sh で再現）のため
  kit 外参照。

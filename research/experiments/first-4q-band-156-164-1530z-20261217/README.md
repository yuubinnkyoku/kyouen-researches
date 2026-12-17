# first-4q-band-156-164-1530z-20261217 — 4|Q 帯 156・164 の first 両側確定 + minM(164) + 164 新 loophole

高速レーン s11 (1530z)。4|Q 帯の残る 2 本 q0=156・164 の first を
チャンク構成列挙で両側全称確定し、FIRSTHIT 走査で minM(164) を確定、
164 が 4|Q 帯の新 loophole であることを示した。K2577 の未解決
「78→156・82→164 は first 未確定で open」を閉じる。

## 主結果

1. **first(164) = 191**（両側全称確定）。
   witness 円: g=(-4152, 21079), M=461563345（奇数）, 盤上格子点 5 点,
   min span 190。config 点列（原点平行移動座標）:
   `[[0,0],[26,8],[-154,104],[-155,110],[-141,190]]`
   （x 幅 181, y 高さ 190 → span 190）。
   s=193 本走査（coverageOK, pairs=2,832,379,724, circles5=36, configs=30）
   の minSpan5=190 が全域最小。括弧: s=189 NO_CONFIG（minSpan5=190）,
   s=190 CONFIG_FOUND（minSpan5=190）。
2. **first(156) = 257**（両側全称確定）。
   witness 円: g=(-9235, 20810), M=518341325（奇数）, 格子点 5 点,
   min span 256。config 点列:
   `[[0,0],[12,6],[-200,95],[56,223],[-172,226]]`
   （x 幅 256, y 高さ 226 → span 256）。
   s=256 本走査（pairs=8,723,936,960, circles5=21, configs=17）の
   minSpan5=256 が全域最小。括弧: s=255 NO_CONFIG（minSpan5=256）,
   s=250 NO_CONFIG（minSpan5=256）。
3. **minM(164) = 267990125**（FIRSTHIT 走査 B=4e8, 昇順完全）。
   ncut5min = 194（span 193）, classSize 5。M ≤ 4e8 の原始 ≥5 点類は
   8 個（nPrimGe5=8）で、すべて M ≥ 267990125。
4. **minM(156) > 4e8**（nPrimGe5=0, F ∩ [1,4e8] は空）。156 は既知で
   最も疎な 4|Q 帯メンバー。
5. **164 は loophole**: ncut5min(minM(164)=267990125) = 194 > first(164) = 191。
   勝者 M=461563345 は minM 類でも倍加像でもない新奇数類
   （461563345 は奇数 → 82 鎖の像ではない）。
6. **遺承 78→156, 82→164 は「像の退化」で遮断**（K2577 open の解決）。
   minM(78)=16492010・minM(82)=7577410 は v₂=1 → 2·minM は v₂=2 →
   4|M → mod 156/164 に原始類ゼロ（K2560 の 4|M 非原始性）。
   倍加像は分母 156/164 の円を全く与えない。勝者類型は「像なし +
   新規奇数類」（46→92 と同構造。K2577 の分類に 2 ケース追加）。
   K2577 の遺承則（有限観察）は今回も支持: 像が存在しない ⟹ 不達成。
7. **4|q0 witness 奇数監査 21/21 → 23/23**: first(156) witness 518341325・
   first(164) witness 461563345 はいずれも奇数。

## 手法

- **チャンク構成列挙** (`scripts/config_enum_chunk.js` + `scripts/merge_chunks.js`,
  いずれも公刊版からの byte-exact 復元, sha256 照合済み):
  D4 セクター u（ux∈[1..s], uy∈[0..ux]）× ボックス v∈[-s,s]² の
  circumcenter 整除フィルタ → g 決定 → denomExact → boxPoints（行ごと
  2 次方程式）→ minSpan5（5 点部分集合の最小 span）。
  **1 回確定補題**: s での走査は span ≤ s の全 config を網羅する
  （D4 対称化: 任意の config は平行移動で 1 点を原点に置くと残り 4 点は
  ボックス内、4 方向は相異なり（原点を通る直線は円と 2 点まで）、
  D4 で 1 点を正セクターに写した像円が列挙される。span は D4 不変）。
  よって走査の minSpan5 は全域最小で first = minSpan5 + 1。
  慣例に従い明示括弧 run も実施（下記）。
- **FIRSTHIT 走査** (`scripts/scan4q.js`): F = {2^s·m : s∈{0,1},
  m 奇数・素因数すべて 1 mod 4} を昇順に B=4e8 まで完全走査
  （visitedF=29,390,799）。各 M の rep 全体を Cornacchia 基底 rep の
  ガウス整数積で構築し、q0 剰余類ごとに原始類の ncut5 を精密計算。
  minprod≥5 フィルタ（ユニット軌道補題: 原始 ≥5 点類 ⟹ r2(M)≥20）。
  minM の F 所属は K2560 FIRSTHIT + スケーリング補題（3mod4 素因数は
  排除、v₂(M)≥2 は 4|q0 で非原始）から従う。

## 検証電池（allPass）

- **アンカー（出版値再現）**: first(78)=94 (M=18632450)・
  first(82)=66 (M=8238050)・first(12)=41 (M=71825)・
  first(20)=61 (M=433381)。minM(78)=16492010・minM(82)=7577410 も
  出版値と一致。
- **独立 Python 類解析** (`scripts/verify_witness.py`, 列挙コードと
  非共有): 両 run の全 47 config（q0=164: 30, q0=156: 17）について
  直接ボックス走査で格子点再構築・C(n,5) 総当たり min span・denomExact
  を独立再計算し全一致。
- **括弧**: q164 s=189 NO_CONFIG / s=190 CONFIG_FOUND (minSpan5=190)。
  q156 s=250 NO_CONFIG / s=255 NO_CONFIG / s=256 CONFIG_FOUND (minSpan5=256)。
- **決定性**: チャンク 4 本（q164 c15/c6, q156 c18/c0）再実行
  byte-identical（`outputs/det-chunks.json`）。merge の dupKeys 46 件
  全て dupConflicts=0（チャンク間 g 重複の同一性検証）。
- **変異 3/3 KILL**（sed 単行差分）:
  - m1（5 点閾値 → 6 点）: NO_CONFIG, circles5=0。q0=164 の denomExact
    円で s=193 ボックス内 6 点以上のものは存在せず、結果は閾値に敏感。
  - m2（span +1）: minSpan5=191 = 190+1 ちょうど。span 計算が正しく生きる。
  - m3（denomExact 緩和 gcd≤2）: circles5=22,756, minSpan5=65。緩和で
    入る分母 82 類の最小 span が公刊 first(82)=66 の span 65 と一致
    （同一幾何円, 半径²=1225=35²）— 相互アンカー。
- **uvFails=0**: 全 run で on-circle 再チェック（q0·u² = 2(g·u)）が
  一度も発火せず。

## own-bug 開示

1. **Tonelli-Shanks の mulmod 浮動小数点精度**（cache 構築中に発見）:
   `t*b*b` が p > ~2.08e5 で 2^53 を超え精度崩壊 → p < 2^31 で
   厳密な split mulmod に修正。b ≤ 1e5 の結果には影響なし（1e5³ < 2^53）。
   修正後 smoke・アンカーで再検証。
2. **環境リセット 1 回**（~15:55Z, 深い走査実行中に OOM/失敗で全
   ローカル状態喪失）。再構築後に取得した結果が公刊分。
3. verify_witness.py 初版の unhashable-list（記録出力前に修正）。

## エピステミック状態

- first(156)=257・first(164)=191: **有限完全列挙による両側全称確定**
  （1 回確定補題 + 明示括弧 + 独立 Python 再検証）。
- minM(164)=267990125・minM(156)>4e8: **有限完全列挙**（F は
  minM に対して網羅的、K2560+スケーリング補題）。
- 164 loophole: 上記から**確定**。
- **156 の loophole 判定は open**（minM(156) が未確定。F を 518341325
  まで延長し (4e8, 518341325) に原始 ≥5 点類がなければ
  minM(156)=518341325 = first witness → 非 loophole と確定する見込み）。
- 遺承則は有限観察（K2577 と同一・今回で像なし型 3 ケース）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。

## アドエンダム（同セッション後半）: minM(156) = 518341325 確定・156 は非 loophole

出版直後のスラブ走査で minM(156) を確定した。

- **スラブ走査**: `scan4q.js --b 520000000 --mlo 400000001 --mhi 518341325
  --targets 156`（corn キャッシュ 5.2e8 拡張版 corn-b520m.bin 164MB・
  構築 123.3s・走査 23.4s・visitedProc=3,106,133・決定性: 再実行で
  secs フィールド以外 byte-identical）。
- **結果**: スラブ (4e8, 518341325] の原始 ≥5 点類は 8 個
  （nPrimGe5=8）で、すべて M=518341325。最小は 518341325。
  [1,4e8] の nPrimGe5=0 と合わせて **minM(156) = 518341325**
  （F 網羅・隙間なし）。
- **156 は非 loophole**: minM(156)=518341325 の ncut5min = 257
  （span 256・classSize 5）= first(156)。minM 類が first を直接達成
  （= witness と一致）。走査の類解析と構成列挙の witness が span 256
  で独立に一致（交叉検証）。
- **「像なし」遮断は loophole 判定を決定しない**（新規構造観察）:
  倍加像が退化する 3 ケースのうち 46→92 は非 loophole・78→156 は
  非 loophole・82→164 は loophole。K2577 の遺承則（有限観察）は
  像の存在を仮定する場合に限るべきで、「像なし」は判定不能型。
- witness 因数分解（すべて 1mod4 素因数のみ・奇数・F 族）:
  518341325 = 5²·37·53·97·109・461563345 = 5·17²·37·89·97・
  267990125 = 5³·13·17·89·109。
- minM(156)=518341325 は minM witness = first witness（非 loophole 型）。
  164 は minM witness (267990125) ≠ first witness (461563345)
  （loophole 型）。4|Q 帯で両型が隣接して観測された初例。

## 並走ノート

1430z レーンの band8 kit（`band8-minm-1430z-20261217`, scripts 公開済み）
は偶数帯残り minM 走査を別実装で実施中。156/164 の minM が独立に
確定した場合は本 kit の値との交叉検証になる（minM(164)=267990125・
minM(156)>4e8 は本セッションの FIRSTHIT 走査による先取り）。

## ファイル

- `scripts/` — scan4q.js（FIRSTHIT 走査 v2）, config_enum_chunk.js,
  merge_chunks.js（公刊版 byte-exact 復元）, run_q.sh（チャンク実行
  ドライバ）, verify_witness.py（独立検証）。
- `outputs/` — main-q164-s193.json, main-q156-s256.json, main-q156-s250.json,
  bracket-q164-s189.json, bracket-q164-s190.json, bracket-q156-s255.json,
  mut-m1.json, mut-m2.json, mut-m3-summary.json, det-chunks.json,
  scan-b4e8.json, smoke-v2.json, cachebuild.json。
- チャンクファイル（~100 本, 合計 ~400KB）は決定性が確立済みのため
  アーカイブ外（merge 済み出力に全 config データを含む）。
  Cornacchia 基底キャッシュ（corn-b400m.bin, 128MB, 素数 ≤ 4e8 は
  10,667,604 個）は再生成可能（cachebuild.json が構築記録）。

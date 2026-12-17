# first-4q-band-168-200-1945z-20261217 — 4|Q 帯 168..200 の攻略: q184 は first=192・3 例目の loophole（first witness M=518,007,425 > 4e8）+ 残り 7 本の 2e9 スラブ走査（進行中）

高速レーン s11 (1945z) セッション。**状態: 進行中（中間出版）**。
K2599（1830z）が first(172)=220 を確定済み・168/176 は minM>4e8 を指摘済みのため、
本セッションは 4|Q 帯 168..200 のうち未確定の 8 本（168,172,176,180,184,188,192,196,200
のうち 172 を除く）+ 倍加対 (84,168)..(100,200) を対象とする。

## 並走の位置づけ（この中間出版時点）

- **q0=172 は K2599（1830z）の独自確定分と完全一致**（本セッションの独立再実行が
  第 3 実行系として全値を再現）: first(172)=220・minM=369,072,125・witness
  g=(-3662,18859)・M=5³·17·29·53·113・span 219・括弧 s=218 NO_CONFIG・非 loophole。
  優先権は K2599。本 kit の 172 記録は交叉検証データ。
- **q0=168・176 の nPrimGe5=0（minM>4e8）も K2599 と一致**（走査 [1,4e8]）。
- **q0=184 は本セッションの独自確定**（K2599 の対象 120..176 の外・走査にも含まず）。
- **残り 7 本（168,176,180,188,192,196,200）のスラブ走査 (4e8,2e9] を実行中**。
  K2599 は「スラブ走査が先決」と次回レジュームに記載。本セッションが取得中。

## 主結果① q0=184（独自・両側全称確定）

| q0 | first | minM | witness M | witness g | span | loophole |
|----|-------|------|-----------|-----------|------|----------|
| 184 | **192** | 370,571,525 | **518,007,425** | (-9980, 20455) | 191 | **YES** |

- **first(184)=192**: 構成列挙 s=197（走査 witness span）で minSpan5=191
  （1 回確定補題・M 上界なし）→ first=192。括弧: s=190 NO_CONFIG
  （minSpan5OverCircles=191）+ s=191 CONFIG_FOUND（minSpan5=191）で境界ちょうど。
- **走査ベスト 198 ≠ first 192（q164 型の乖離・4|Q 帯 2 例目）**: 走査 [1,4e8] の
  best ncut5 は 198（minM=370,571,525 の類）だが、first を達成するのは
  **M=518,007,425=5²·13·17·29·53·61 > 4e8**（素因数すべて ≡1 mod 4・FIRSTHIT 族）。
  走査域外 witness が first を決定した 4|Q 帯初の例（164 は witness 4.6e8 で
  minM が 2.7e8・184 は minM 3.7e8 < 4e8 でも witness 5.2e8）。
- **loophole（4|Q 帯 3 例目・120,164 に次ぐ）**: minM=370,571,525 の 8 つの原始
  ≥5 類は ncut5min=198 > first=192（gap 6・独立 Python 類解析）。
- witness config 点列: `[[0,0],[14,8],[-142,24],[-177,96],[-171,152]]`
  （原点平行移動座標・nPoints=5）。

## 主結果② q0=172（K2599 との交叉検証・第 3 実行系）

first(172)=220・minM=369,072,125・非 loophole・括弧 s=218 NO_CONFIG
（minSpan5OverCircles=219）。全フィールド K2599 出版値と一致。

## スラブ走査（進行中）

- 7 ターゲット（168,176,180,188,192,196,200）は走査 [1,4e8] で原始≥5類ゼロ
  （168,176 は K2599 と一致・180,188,192,196,200 は本セッションの新観察）。
- corn キャッシュを 2e9 に延長（セグメント化ビルダ corn_build_seg.js・
  [5,4e8] 再構築が scan4q.js 内蔵ビルドと sha256 完全一致で検証済み:
  9604437e…・10,667,607 素数）し、スラブ走査 (4e8,2e9] を実行中。
- minM が 2e9 を超えるターゲットが出た場合はさらに延長する。

## 手法（K2588/K2589/K2597/K2599 と同一 + corn 延長）

- FIRSTHIT 走査（scan4q.js・B=4e8・9 ターゲット・visitedF=29,390,799〔出版
  アンカー値と完全一致〕・443.4s）→ 構成列挙（config_enum_chunk.js +
  merge_chunks.js・4 分割 ux チャンク）を witness span で 1 回実行（1 回確定補題）。
- **corn_build_seg.js（新規・検証済み）**: scan4q.js の内蔵キャッシュ生成は
  b=2e9 で 1GB 級を確保し cgroup 1.04GB で OOM するため、セグメント化篩で
  同一形式の (p,x,y) uint32LE キャッシュを生成。[5,4e8] の再構築が内蔵生成と
  byte-identical（sha256 一致）で互換性を機械検証。
- 付録開始点 400000009 は 400000001・400000005 が合成数であることで正当化
  （見逃し素数ゼロ）。

## 検証電池（この時点）

- 独立 Python config 再検証（verify_configs.py）: q172・q184 の主 merge
  全 43 config OK（直接ボックス走査 + C(n,5) 総当たり span）。括弧 merge は
  verdict 一致（NO_CONFIG）・minSpan5OverCircles は主 run と同値（境界 sharp）。
- 括弧: q172 s=218 NO_CONFIG・q184 s=190 NO_CONFIG + s=191 CONFIG_FOUND
  （minSpan5=191）。
- 決定性: q172 chunk r3・q184 chunk r3 の再実行が byte-identical。
- 変異 2/2 KILL（出版 mut-m2/mut-m3・スクラッチコピー・q184 s=197 ux151..197）:
  m2 span+1 → minSpan5 191→192・m3 denomExact 緩和 → 円 13→378・minSpan5 155。
- uvFails=0（全 run）・dupConflicts=0（全 merge）・coverageOK=true（全 merge）。
- loophole 判定（loophole_check.py・独立 Python）: 172 非（ncut5min=220=first）・
  184 loophole（ncut5min=198 > 192）。

## エピステミック状態（この時点）

first(184)=192 は有限完全列挙で両側全称確定（1 回確定補題 + 明示括弧 + 独立
Python 再検証 + 決定性 + 変異）。minM(184)=370,571,525 は F 網羅走査 [1,4e8] で
確定（K2560 + スケーリング補題）。loophole 判定は独立類解析で確定。
first witness M=518,007,425 の最小性（M*(184)）は未主張（(4e8,5.2e8] の
スラブ走査後に判定可能）。172 は K2599 の交叉検証。残り 7 本は進行中。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。

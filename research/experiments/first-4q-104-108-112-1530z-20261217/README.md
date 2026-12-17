# first-4q-104-108-112-1530z-20261217 — 4|Q 帯 104・108・112 の first・minM 両側確定（3 本とも非 loophole）

高速レーン s11 (1530z) 第 2 弾。同セッションの 156・164 kit
（`first-4q-band-156-164-1530z-20261217/`）と同一手法・同一コード
（scripts は byte-identical・変異電池 3/3 KILL は 156/164 kit で
実施済み）で、4|Q 帯の残る open 3 本 q0=104・108・112 を確定した。
いずれも既存主張なし（search_code で first(104)/first(108)/first(112)/
minM(104) の 0 hit を事前確認）。

## 主結果

| q0 | first | minM | witness g | witness M（奇数） | span | loophole |
|----|-------|------|-----------|-------------------|------|----------|
| 104 | **128** | **48381845** | (-2471, 6502) | 48381845 | 127 | 非 |
| 108 | **177** | **118536125** | (-2827, 10514) | 118536125 | 176 | 非 |
| 112 | **142** | **62856485** | (-593, 7906) | 62856485 | 141 | 非 |

- witness config 点列（原点平行移動座標）:
  - q0=104: `[[0,0],[-50,1],[12,6],[-86,87],[-6,127]]`
  - q0=108: `[[0,0],[36,18],[-124,73],[52,161],[-100,166]]`
  - q0=112: `[[0,0],[48,24],[-76,74],[-66,107],[2,141]]`
- **3 本とも minM 類が first を直接達成**（minM = witnessM・
  ncut5min(minM) = first）→ 非 loophole。164 型（minM witness ≠
  first witness・loophole）はこの 3 本には現れず、4|Q 帯では
  156 非・104 非・108 非・112 非・164 loophole（5 本中 1 本）。
- **4|q0 witness 奇数監査 23/23 → 26/26**（3 witness すべて奇数）。
- minM はすべて B=4e8 内（164 型の「4e8 超え witness」はなし）。

## 手法

- FIRSTHIT 走査（`scripts/scan4q.js`, B=4e8, targets 104,108,112,
  visitedF=29,390,799〔156/164 走査と同一 visitedF・決定性〕,
  133.6s）で minM と witness span を取得 → 構成列挙
  （`scripts/config_enum_chunk.js` + `scripts/merge_chunks.js`）を
  witness span で 1 回実行し minSpan5 から first を確定
  （1 回確定補題・詳細は 156/164 kit README）。
- 走査 best ncut5 と列挙 first が 3/3 で一致（独立交叉）。

## 検証

- **括弧 3 組**: q104 s=126 NO_CONFIG (minSpan5=127) / s=127
  CONFIG_FOUND (minSpan5=127)。q112 s=140 NO_CONFIG (141) / s=141
  CONFIG_FOUND (141)。q108 s=175 NO_CONFIG (176) / s=176
  CONFIG_FOUND (176)。すべて境界ちょうど。
- **独立 Python 類解析**: 3 run の全 50 config（16+17+17）を
  直接ボックス走査 + C(n,5) 総当たり span + denomExact で独立再検証、
  全一致（witness g・M・点数・span・点列含む）。
- **決定性**: チャンク 3 本（各ターゲット 1 本）再実行
  byte-identical（`outputs/det2-chunks.json`）。
- **変異電池**: 同一コードオブジェクトで 156/164 kit により 3/3 KILL
  済み（m1 閾値・m2 span+1・m3 denomExact 緩和）。本 kit では再実施
  せず（コード byte-identical・sha256 で同一性保証）。
- uvFails=0（全 run）・merge dupKeys すべて dupConflicts=0。

## エピステミック状態

first 3 値は有限完全列挙で両側全称確定（1 回確定補題 + 明示括弧 +
独立 Python 再検証）。minM 3 値は F 網羅走査で確定（K2560 +
スケーリング補題・[1,4e8] 昇順完全）。3 本の非 loophole 判定は
上記から確定。11×11 空盤は UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施（repo checkout なし・慣例開示）・
PC 到達不可（scheduled task）。

## ファイル

- `scripts/` — scan4q.js・config_enum_chunk.js・merge_chunks.js
  （156/164 kit と byte-identical・sha256 は MANIFEST 参照）。
- `outputs/` — scan-104-108-112.json・main-q104-s127.json・
  main-q108-s176.json・main-q112-s141.json・bracket-q104-s126.json・
  bracket-q108-s175.json・bracket-q112-s140.json・det2-chunks.json。

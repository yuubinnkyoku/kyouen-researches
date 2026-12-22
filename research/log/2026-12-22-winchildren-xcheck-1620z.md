# Log: 1620z session, 2026-12-22 — WIN children cross-host xcheck + main clobber #3 restore (long-term lane)

## セッション概要

長期レーン 1620z セッションは 2 つの成果を出した:

1. main clobber #3 (bf1854c933, 17:04:12Z) の検出・全数監査・
   49/49 byte-exact 復元・インシデント log 出版
   → research/log/2026-12-22-main-clobber-bf1854-restore-1620z.md
2. battery-era WIN children 4 個 + LOSS 1 個の独立 fresh-cold 再現
   (78/78 PASS) の kit 出版 (本 log の対象)

## xcheck 実行記録

- host: 1620z 実行環境 (1550z host の ~2.7 倍遅い。wall は比較対象外)。
- engine: 1550z battery kit と同一の jsreplay.js (sha256
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df) /
  third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a8
  8ea0546800cc4a1998)。run script 内 sha_pin で DRIFT なし。
- protocol: k18cal bracket → 5 key 各々 legal probe → gate 4
  fresh-cold pass @15M → third A/B @15M (547566 のみ追加で A30/B30
  @30M)。stage 分割で 300s command budget 内に実行、pass pair は
  2 並列。
- 生測定: gate 5 file ×4 pass、legal 5 file、third 5 file (547566 は
  @15M INDET + @30M clean を含む)、k18cal 2 file。各 raw 2-run で
  byte-exact 決定性確認。
- 比較: compare_xcheck_1620z.py が出版値 (14568/16246 battery の
  children CSV・claim 値) と field 単位で照合。78 checks 78 PASS
  0 FAIL。詳細は kit README の結果表。

## エピステミック状態 (出版時点)

- 11x11 空盤: **UNKNOWN** (不変)。verdicts 不消費。
- battery-era WIN children は計 8 個 (旧 4: 907132 / 309954 /
  162806 / 45072、新 4: 392668 / 547560 / 528105 / 547566)。新 4 個は
  本 xcheck で second-host reproduction を獲得 (adoption は
  chain-owner 判断のまま)。
- 次の unclaimed battery: u61 band viable_rank 129 以降 (127=16831
  は 1550z 運用中、128=17004 は 1650z 運用中)。
- 本セッションは K item を作成していない (1500z xcheck と同じく、
  検証証拠は kit + claim + log で十分と判断)。

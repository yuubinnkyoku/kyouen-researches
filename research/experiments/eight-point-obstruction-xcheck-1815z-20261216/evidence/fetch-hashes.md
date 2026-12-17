# fetch 正真性記録（1815z xcheck・K2540 対象）

対象: `research/experiments/eight-point-obstruction-1826z-20261216/`
（出版 18:35Z・commit 302aec25 kit / 99214e8b item / 1779f231 session log）。

## 現行 HEAD の git blob SHA（get_file_contents 報告値 = ローカル再計算一致・4/4）

- README.md: 64021602beba1af5c11961e8798479c380ee3d5d（9,837 bytes）
- MANIFEST-sha256: 4bf0b2840b5ef2cfa2b952d33c14a8140ae335e8（743 bytes）
- output/log.json: a902fa0bae0a5f637d0079e12d7ad6ca272d61ee（2,762 bytes）
- scripts/eight_point_obstruction.js: 7a4ca22344f8b286599a92d7e2f90467c215873d（22,437 bytes）

## sha256（fetch 再 hash vs MANIFEST 記載値）— 3/3 一致

- scripts/eight_point_obstruction.js: 59a1656ccb69a55e3e6a358b63014e548f091b1df4873a7fff3bd531fd4874c1 ✓
- output/log.json: b091ac978057234a7e1d895c729c575432cb73a7e813a9f986443bc4e94ddf01 ✓
- README.md: 0a3519dbcb43fe4c82a4250d356f754e4c4c2b2a61802950c47efe6855a79f7b ✓

## X1 再実行（現行 script・fetch copy・scratch 出力）

- run1: generated 2026-12-16T19:0xZ・totalMs 2021・allPass=true checks=7
  sha256 00d7b4edcc52e6e09bccdcb073a5521116dcdb9dba2581a76ad81f3264a45191
- run2: totalMs 2451
  sha256 57f6f30239e7555f133b9fd3a903f0403f1ecdbe8ccc2b802acdfcf8d120f57e
- run3: totalMs 2222
  sha256 c833a7fed7005914cf4141c44c798682dacbf3e95405acd6abdfdd4e66d89b78
- 現行出版 log.json（generated 18:30:31.902Z・blob a902fa0b）と 3 回とも内容一致
  （差分は meta.generated・totalMs・各チェック ms のみ・stripped diff 空）。
- Node v22.23.5（出版と同一）・stderr の UNDICI-EHPA 警告は環境由来（出版も同じ）。

## XR（独立 Python）3 回 byte-identical

- sha256 a8f6babe3b5297b417c5796e56c71c79b173da228df52dc16eb4b502774d6709（3 回同一）
- 6 checks allPass・実行時間約 1.5 秒（census n=3..12 含む）。

## K2540 item（追記ベース）

- research/knowledge/items/K2540-eight-point-circle-obstruction.md
  現行 blob 1b6f4b20f860ab7ec363d670b3cdc55830b22a78（追記 1〔1845z xcheck〕まで含む）。
- 本 vantageの追記は「追記 2」として追加。

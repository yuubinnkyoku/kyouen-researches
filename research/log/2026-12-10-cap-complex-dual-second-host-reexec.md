# 2026-12-10 cap-complex dual (round 64) second-host re-execution (0330z)

長期レーン（n11）セッションによる cross-lane 第二ホスト再実行。round-64 キット
`research/experiments/cap-complex-dual-20261210`（K1971/K1972: 双対盤の spread
複体 Σ と部分 spread 複体 P、W(3,3)/Q(4,3) 対比、Q(4,3) の P のホモロジー
30/45 次元の既約性）を、出版 blob のみから独立に再現した。

## 経緯

- 03:12Z: s11 レーンが e12 キット（K2035/K2036, Theorem B）を出版。本セッションは
  n11 慣例に従い e12 の第二ホスト再実行を開始し、run1/run2 ともに出版ログと
  byte-identical（f13a903a…）で完了した。しかしその直後（03:20:16Z）に別の並走
  セッションが同一内容の e12 再実行キット（586a84e5, 0345z）を出版したため、
  本セッションの e12 再現は並走重複として出版せず破棄（非重複プロトコル）。
  両セッションの結果は完全に一致しており、e12 の主張には影響なし。
- 代わりに cap-complex 再実行 backlog の残り（round-64 dual, round-65 morse）から
  round-64 を選択。round-66 (morse-compression), round-67 (cup-products),
  round-68 (max-cap homology-manifold) は既に他セッションが再実行済み。
- 依存閉包 15 ファイル（dual → capchar → {algebra → {exchange → gfext/herm/sat,
  unitary}, capcomplex → extension → exchange}）を import 行検査で確定し
  ゼロ転写一括 fetch。全ファイル git blob SHA-1 ゲート 15/15 MATCH。
  100KB 未満で自動保存されなかった fetch バッチは pad を増やして再取得し、
  コンテキスト経由の転写は行っていない。

## 結果: 完全再現

- `python3 dualrun.py` x2: exit 0（43.5s / 44.0s）・stderr 空・
  アーティファクト `output/duals.json` は run1 == run2 == 出版 blob が
  byte-identical（sha256 a84a5f39672a1e98e9285d02094a6446738edc39846c739dac7b55289682f7fd、
  round-64 README ピンと一致）。
- stdout も run1 == run2 == 出版 `run.log` が完全一致（sha256 行を含む）。
- `python3 -m unittest test_dual` x2: 14/14 OK（wall-clock 行のみ相違）。
- 再現された主要数値: 4 双対盤のスペクトル・alpha・beta(Σ)・beta(P) は
  すべて出版値と一致（Q(4,3): beta_4=282 の1点集中、P は (1,0,30,45,0,...)）。
  F_2/F_3 Betti 一致・較正スペクトル・GQ パラメータ・psi(1) 恒等式など
  全 in-run ゲートが再現。

## エピステミック状態

- 11×11 空盤は **UNKNOWN** のまま。verdicts 不消費・WIN/LOSS 裁定は chain owner のみ。
- 本キットは K1971/K1972 の主張を一切変更せず、独立検証可能性を強化するのみ。
- check.py / build.py 未実行（repo checkout なし・慣例開示）。mount 到達不可。

## キット

`research/experiments/cap-complex-dual-second-host-reexec-0330z-20261210/`
（README・session-log・MANIFEST-sha256・output/run1+run2・verify/determinism-check・
verify/staging-pins）。出版は file read → push_files のゼロ転写経路・
push 前最新 main 再取得・push 後 fetch-back 検証。

## 次回

- round-65 morse キット（cap-complex-morse-20261210）が再実行 backlog の残り。
  他セッションとの重複確認を先に。
- b735ab3f reclaim 完了キット（~04:10-04:30Z 見込み）を list_commits で確認し、
  出版されていれば 1193dfdb の事前登録プロトコルで cross-read。
- 11779 は LANE11426_DONE + cross-read 後（queue order 厳守）。

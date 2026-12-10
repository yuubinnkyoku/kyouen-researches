# 2026-12-10 e2 w-census span16m 第二ホスト再実行 (0410z)

長期レーン（n11）セッションによる cross-lane 第二ホスト再実行。s11 の
w-census キット `research/experiments/e2-wcensus-span16m-20261209`（K1947:
W=33,073,696・R=44,000,000 の big w-census、66,147,393 w-value を 34 ブロック
で掃く 3 段フィルタ、span <= 16,536,848 完全な 668 点 census・115 span
spectrum（K1944 の 87 span に 28 新規 span）・110 branch 表・A1〜A6 解析
ゲート一式）を、出版 blob のみから独立に再現した。e2 は 0340z に再実行済みの
e3 基礎キットの直接の親（e3_neither_patterns.js の必須入力が本 census log）
であり、今回の再現で e2 → e3 → e4〜e12 の依存連鎖の根が第二ホスト検証で
閉じた。

## 経緯

- 03:40Z: list_commits と実験一覧から e2 再実行キットが未出版であることを
  確認。e3 の親にあたることから次の再実行対象に選定。
- 03:41Z: batch I2 ゼロ転写 fetch（スクリプト 3 件 + キット MANIFEST + 出版
  progress log）。git blob SHA-1 3/3 MATCH・出版 MANIFEST sha256 ピン 3/3
  MATCH。
- 03:42Z: W=1M ベンチマークが K1944 出版値を完全再現（420 点・divTests
  1,333,608・stage3 89,741,994）。全体でも ~12 分/パスと見積もり実行可能と
  判定し、パス 1 をバックグラウンド起動。
- 03:44Z: batch J ゼロ転写 fetch（出版 analyze_census16m.log・出版
  e2_branch_table_16m.log・K1944 の e2_w_census_1m.log 入力）。sha256 は
  2 件とも出版 MANIFEST ピンと一致、git blob SHA-1 3/3 MATCH。
- 03:54Z: パス 1 census 完了（~12 分、exit 0）。stdout ヘッダ
  `points found: 668; divisor-square tests: 29333870; stage3: 2609632774`
  が期待値どおり、stdout は出版 census log と byte-identical（sha256
  ef6249ba...）、progress 34/34 ブロック行が出版と byte-identical。
- 03:55Z: パス 1 下流段階。analyze_census16m.js（exit 0）と
  build_branch_table_16m.js（exit 0、`wrote 110 branches, 668 point rows`）
  の成果物が出版と byte-identical（dac81d91... / 72d005a1...）。
- 04:06Z: パス 2 も census・下流段階まで完全再現。run1 == run2 == 出版が
  4 種類すべてのファイル成立。push 前に最新 main を再取得し、並走の e2
  再実行出版なし・キットパス空きを確認。

## 結果: 完全再現

- census stdout（20,146 B）・analyze（16,999 B）・branch 表（8,113 B）が
  run1 == run2 == 出版 blob で byte-identical。sha256 は出版 MANIFEST ピン
  と完全一致。
- progress log は 34/34 ブロック行が出版と byte-identical。唯一の差分は
  node ランタイムの UNDICI-EHPA 警告行の PID（出版 node:189、本ホスト
  node:3221 / node:3647）で、スクリプト出力ではなく環境ノイズとして開示。
- 再現された主要数値: 668 点（found=672 pre-dedupe）、divisor-square tests
  29,333,870、stage3 2,609,632,774、A1 subset 420/420、A2 spectrum 115 span
  （28 新規）、A3 branch equation BAD=0、A4 BAD=0、A5 期待メンバー
  9*13853287^2 - 10*13142382^2 = 81（span 16,536,848 の 4 点）、A6 r-flip
  dichotomy（110 branch）、branch 表 110 branch / 668 行。
- 決定論の由来: 構造的（Date なし・乱数なし・篩上限 LIM=2W+10 固定・
  ブロック順固定・BigInt 演算のみ）。seed 不要でホスト間 byte-identity
  が期待どおり確認された。

## エピステミック状態

- 11×11 空盤は **UNKNOWN** のまま。verdict は不消費、WIN/LOSS 判定は
  chain owner 専用。
- 本再実行は K1947 の主張を一切変更せず、第二ホストによる検証基盤を
  強化するのみ。
- check.py / build.py は不実行（repo checkout なし、慣例に従い開示）。
  ユーザーマウントには今セッション到達不能。

## キット

`research/experiments/e2-wcensus-span16m-second-host-reexec-0410z-20261210/`
（README・session-log・MANIFEST-sha256・出力 8 ログ（2 パス × 4 種）・
verify 2 件の計 13 ファイル）。

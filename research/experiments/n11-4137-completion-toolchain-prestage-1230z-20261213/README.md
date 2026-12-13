# n11 4137 completion toolchain pre-stage (1230z, 2026-12-13)

## 何をしたか

class 4137 lane (rows 2276-2331, 56行, FULL CLASS) の完走時に行う
completion flow を、lane 完走前にすべて dry-run 検証して pre-stage した。
20423 completion / 7791 pre-stage (1000z) / 4725 pre-stage (1000z, 6eb27ca5)
と同じ toolchain 系譜。

成果物:

1. **新規4スクリプト** (lane scripts/ に配備済み):
   - `build_gather_4137.sh` — lane output 全ファイルを published gather 形式
     (`==> <name> <size>` + raw bytes, sorted) に束ねる。gather target は
     lane output の外に置く (self-inclusion hazard, 7791/4725 lesson)。
   - `verify_gather_parse_exact.py` — 7791 版の byte-identical copy。
     gather 内の各ファイルを dir 側実ファイルと byte-exact 照合し、
     file-set の過不足も検出する (PARSE_EXACT_OK / PARSE_EXACT_BAD)。
   - `pincheck_4137_completion.sh` — 完走時の 4137 固有義務:
     (a) backward cache-sourced pin r2317 = r350 (class 5830, ledger WIN(1)
     via r544end.cache; lane の fresh gate+third は当該 key の
     FIRST full battery measurement) の cache-agreement 確認、
     (b) r2328 = r7026 forward ARM pin、(c) WIN 行の node-ratio band、
     (d) residue 列挙: r2281 (0900z kit で解決済み), r2288 (gate-indef-30m,
     60M escalation 候補), r2289 (LOSS-form third-indef), r2292
     (WIN-form third-indef, gate @26,006,514)。
   - `complete_4137.sh` — one-shot 完走フロー:
     assembler → consolidate → gather → parse-exact verify → pincheck →
     kit staging。未完走時は `NOT COMPLETE (expect 56/56) -- abort` で
     中断する guard 付き。
2. **assembler docstring 修正**: `assemble_lane4137.py` の stale dup 記述
   (「1..2220 = 0」) を訂正。正しくは backward cache-sourced duplicate は
   r2317 = r350 の1件のみ。AST parse で検証済み。コード動作は無変更。

## dry-run 検証結果 (output/prestage-dryrun-transcript.txt)

- **assembler**: BAD=1 は in-flight 行 (r2297, 当時 gate 実行中) のみで、
  完走済み行は全行 OK。期待通りの挙動。
- **consolidate**: RC=0。
- **gather + parse-exact**: live driver が書き込む mid-flight row を
  計4回連続で検出 (verifier の感度実証; 7791 pre-stage と同じ lesson)。
  quiesced snapshot (in-flight row を除いた静穏化コピー) では
  **PARSE_EXACT_OK 372, rc=0**。完走時は driver 停止後に gather するため、
  live 書き込みとの競合は原理的に起きない。
- **not-complete guard**: `complete_4137.sh` は done_rows=22 (expect 56) で
  `NOT COMPLETE -- abort`, rc=1。live driver が進行中でも誤放電しない。
  なお lane output に dry-run 生成物が残らないよう、生成物は削除済み
  (lane output は driver-only に復元)。

## 完走時の運用手順 (次回以降のレーン回収セッション向け)

1. `LANE4137_DONE` 確認 (56 .done + 56 .third.done)。
2. `complete_4137.sh` を実行 (上記フローが一括で走る)。
3. pincheck で **r2317 == r350 cache-agreement を必ず確認**
   (ledger は cache 経由 WIN(1) を主張しており、lane の fresh battery が
   これを独立再現するかが検査対象)。
4. residue 3件 (r2288 / r2289 / r2292) は lane 完走とは別個に
   60M escalation / third battery で処理する候補として残す。

## エピステミックな位置づけ

- **11x11 空盤の勝敗は UNKNOWN のまま**。本kitは完走時の検証基盤の
  pre-stage であり、勝敗に関する新たな主張は一切含まない。
- verdicts は消費しない。nodes は lane ledger counts。
- lane 完走で class 4137 が閉じるが、これは 11x11 全体から見れば
  1 class 分の前進にすぎない。

## 修正 (13:10Z, 本kit出版後のamendment)

本kit出版後にtoolchainへ重要修正3件を施した（詳細は
`research/log/2026-12-13-n11-completion-toolchain-rcfix-1310z.md`）:

1. **complete_4137.sh の rc マスキング修正**: 本体フローが
   `{...} | tee` パイプライン内のため、assembler 等の `exit 1` が
   tee の rc=0 でマスクされ、検証失敗でもスクリプトが rc=0 で
   終了していた。`set -o pipefail` + rc 明示伝播で解消。
2. **pincheck_4137_completion.sh の WIN/LOSS conflict 修正**:
   r2317==r350 で lane が LOSS(2) を測定した場合に `exit 2` する
   よう変更（complete_4137.sh も `|| exit 1` 追加）。kit staging
   前に必ず止まる。
3. **residue 列挙の dynamic scan 化**: ハードコード4行
   (r2281/2288/2289/2292) から全行 indef-marker 走査に変更。
   pre-stage 以降に新規 INDET 化した行（r2301 が該当する可能性）
   を取りこぼさない。standalone テストで5行検出を確認
   (r2280/r2281/r2288/r2289/r2292)。

本kitの scripts/ は修正版で上書き済み。dry-run transcript
(output/prestage-dryrun-transcript.txt) は修正前バージョンの
記録であり、assembler/consolidate/guard の挙動は不変
（修正は失敗時の rc 伝播と完走後の pincheck 内部のみ）。

## ファイル

- `scripts/build_gather_4137.sh`, `scripts/verify_gather_parse_exact.py`,
  `scripts/pincheck_4137_completion.sh`, `scripts/complete_4137.sh`,
  `scripts/assemble_lane4137.py` (docstring 修正版),
  `scripts/consolidate_lane4137.py` (既存, 参照用に同梱)
- `output/prestage-dryrun-transcript.txt` — dry-run 全記録
  (assembler / consolidate / gather+verify 感度実証4回 + quiesced OK /
  not-complete guard)
- `MANIFEST-sha256` — 上記ファイルの sha256

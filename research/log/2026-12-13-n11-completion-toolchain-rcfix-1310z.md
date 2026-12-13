# n11 completion toolchain rc-masking fix (1230z, 2026-12-13)

4137 / 20418 両 completion toolchain の重要修正 3件。**11x11 空盤の勝敗は
UNKNOWN のまま。本修正は検証基盤の品質向上であり、verdicts は消費しない。**

## 発見した問題

### F1. complete_4137.sh / complete_20418.sh の rc マスキング（重大）

両スクリプトの本体フローは `{ ... | exit 1 ... } 2>&1 | tee build.log`
というパイプライン内にある。パイプラインの exit status は最後のコマンド
(tee) の status (=0) になるため、**assembler / consolidate / gather /
parse-exact verify / pincheck のいずれが `exit 1` で失敗しても、
スクリプト自体は rc=0 で終了する**。完走時の運用が「rc を見て次の
出版ステップに進む」自動セッションである場合、検証失敗に気づかず
completion kit を出版してしまう運用リスクがあった。

修正: `set -o pipefail` を追加し、パイプライン後に `rc=$?` を明示伝播。
失敗時は `COMPLETE_<lane> FAILED rc=... (do NOT stage/publish)` を出力。

- complete_4137.sh: 61d85944a047faf8cf1838d190c0b517ce90bedd0a5b695119572fbef9fcc142
  → 23432836c3511567189fa6d97ddec8fed2283144ad9c300ceb2c114ca950000f
- complete_20418.sh (未出版・lane側): 54953d966b4c36977f8c24c5337289f5645ccf48e5f260c449dc51853cd3b422
  → ff7fec9366173fa4015fbe6c3b628cb4e729f0eab00633c5943db8ab3fd9ac25
  (旧版はfix適用前からの再構成でhash計算・4137側はkit-pinと一致確認済み)

### F2. pincheck_4137_completion.sh の WIN/LOSS conflict が rc に反映されない

r2317==r350 の cache-agreement 検査で、lane が LOSS(2) を測定した場合
（ledger の WIN(1) と衝突する場合）はメッセージを出力するだけで
rc=0 のままだった。complete_4137.sh はそのまま kit staging に進む。
修正: conflict 時に `exit 2`（complete_4137.sh 側も `|| exit 1` を追加）。

### F3. pincheck_4137_completion.sh の residue 列挙がハードコード

r2281/2288/2289/2292 の4行固定だったため、pre-stage 以降に新たに
INDET 化した行（r2301 がまさに 30M escalation 中）が完走時の
residue 列挙から取りこぼされる可能性があった。
修正: `.done` / `.third.done` の indef marker を全行走査する
**dynamic scan** に変更（既知行の注記は残す）。

standalone テスト (2026-12-13 13:12Z, 現在の output dir):

```
r2280: gate=[1 25791918 30000000] third=[0 30000001 30000000 indef]
r2281: gate=[0 30000000 30000000 indef] third=[0 30000001 30000000 indef]
r2288: gate=[0 30000000 30000000 indef] third=[0 30000001 30000000 indef]
r2289: gate=[2 26342630 30000000] third=[0 30000001 30000000 indef]
r2292: gate=[1 26006514 30000000] third=[0 30000001 30000000 indef]
dynamic scan found 5 residue row(s)
```

正しい5行を検出（r2280 は 0840z kit、r2281 は 0900z kit で side-60M
解決済みという注記を追加）。r2280 は旧ハードコードリストにも
含まれていなかったため、dynamic 化と注記追加で解消された。

## 検証

- 3スクリプトとも `bash -n` 構文検証 PASS。
- complete_4137.sh: done_rows=25 (expect 56) で `NOT COMPLETE -- abort`
  rc=1（修正前と同じguard挙動・pipefailの影響なし）。
- complete_20418.sh: done_rows=42 (expect 59) で rc=1。
- pincheck_4137_completion.sh: 56/56 guard で rc=1（変更部分は
  guard 通過後にのみ実行されるため、standalone テストで検証）。

## 反映先

- 4137 pre-stage kit
  `research/experiments/n11-4137-completion-toolchain-prestage-1230z-20261213/`
  の scripts 2本を修正版で上書き + README 修正セクション + MANIFEST repin。
- 20418 側 (complete_20418.sh) は lane scripts のみ修正
  （toolchainは未出版のため。完走時の completion kit に修正版が同梱される）。
- pincheck_4137_completion.sh 新sha256:
  6ca2bad5f60dab29239a7e805d0abb9454400b08d57c93b4ffab5d3419c4a603
  (旧: 9aa6c8a13496f8e5ccad165f288a55c4565629491604bc2b34f6bfdbb7dbea1f)

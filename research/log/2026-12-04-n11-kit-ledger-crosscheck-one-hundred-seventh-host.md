# 2026-12-04 n11 107th host: second-host re-run of the 106th scripts + full-backlog kit<->ledger cross-verification

Host: 107th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, network 403, python3 only, GitHub via the
connector API). Session-start HEAD 7bb25c38, pre-push re-fetch
016fe127 (both w143 fast-lane; no n11 paths moved). Experiment:
`research/experiments/n11-kit-ledger-crosscheck-one-hundred-seventh-host/`.

## 確定事実

1. **106番script群がsecond-host-verified**: 主要script
   `backlog-prediction-ledger-one-hundred-sixth-host.py`（blob
   `f729998b`）不改変再実行で175行台帳CSVが**byte-identical**・
   stdoutはhost依存の出力パス行（[E]1行）のみ差分・FAILURES: 0。
   `--score` デモもscore入力パス行のみ差分。addendum script（blob
   `54a10d0c`）は出力**byte-identical**・FAILURES: 0。
2. **全backlogのkit入力がHEAD状態でend-to-end検証**（新規・172行）:
   4 kit（99th: 529-544・102nd: 545-597/598-650・100th: 651-703）の
   計172入力CSVを出版commitのunified diffから再構成し、manifest/
   sha256照合で全件一致。**102nd kitの行端修復（61e47563）を再導出**:
   599f31fa時点の入力は末尾改行なし（r545は余分な空行あり）で自身の
   manifestと一時的に不整合だったが、manifestのsha256行は修復後bytes
   を最初から指しており、61e47563がfilesだけ直してmanifest不変だった
   ことを確定。r580==r628入力（blob `bfaa04c5`）は不変・決定性
   checkpoint維持。
3. **kit↔facts↔ledger同一性が全172行で成立**（新規）: 13758 kit 50行
   ==台帳の13758-battery行、14103 kit 53行 ==台帳598-650、全kit入力行
   が99th frontier行とbyte-equal、(lo,hi,legal)（manifestにs5がある
   kitはs5も）がkit==facts==ledgerで一致。**kit coverageは未測定の
   172行（175 - winrows 574/582/585）ちょうど**。測定hostは
   「kit入力→facts行→台帳予測」を全行で一本のwireとして扱える。
4. **台帳の全数値セルを独立再計算**（新規・構造違い実装）: 36 clean
   ペア再構成・fit 1.1229/-0.01657・LOO包絡0.0191・**922 numeric cells
   が0 mismatch**・dedup調整後backlog 606M gate/pass・昇格フラグ
   （robust 30M {608,611,617}・borderline {616,644}・13758全行15M）
   全部再現。
5. **score経路の検出力を実証**（新規）: r580決定性checkpointは
   実測2,208,019 vs 予測2,206,495（dev +0.07%）でLOO帯内IN。+10%
   改ざん（2,428,821）はLOO帯外OUTとして検出。negative control
   3件（kit sha256・facts同一性・台帳セル）すべて発火。

## 教訓

- この環境ではconnectorのinline file fetchが大きい/再取得のファイル
  をelideするため、**出版commitの`get_commit full_patch`からunified
  diffを取得し、ローカルのhunk parserで再構成してgit blob sha1照合**
  する経路が安定した（27ファイル+172入力で0 mismatch）。改行方向の
  読み間違いは「\ No newline at end of file」が-側にあるか+側にあるか
  で機械判定できる。
- 102nd kitのsha256 manifestは「修復後bytes」を最初から指していた
  （manifestが正しくfilesが一時的に壊れていた）。manifestを正本として
  file側を検証する方向が正解だったことを、61e47563の修復方向が裏付けた。

## エピステミック状態

標準11×11空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure
class（12643・13758・14103・16513含む）は**全時点UNKNOWN**。verdict不消費・
全行adoption-pending scratch・WIN行裁定はchain owner待ち・nodes/wall_sは
df-pn bookkeeping。次候補（測定host待ち・run order不変）: ①529-544測定
（12643完走）②13758 gate battery 50行（r580が決定性checkpoint）③14103
WIN 11行（30Mは608/611/617に事前確保・616/644は15Mで走らせcap時のみ昇格）
④14103 LOSS+fresh 648/650⑤16513 651-703。

## 追記（同セッション）: 104/105番scriptの4ホスト目/3ホスト目再実行

Section Aに無い6入力（gate-raws 3種・calibration-k18-gate・
premeasure-14103-raws・raw-passA-13758）を各自の出版コミットから
再構成し106番audit-logのblob shaと照合（6/6一致。ただし
gate-raws-520-528.txtは870f1702の96ファイル中2ページ目にあった）。
104番script現行版（fixup 8803d073）はfe02f056版にc1ba07dbの差分を
適用して再導出。再実行3本:

- 104番 `gate-cost-preview`: 出版出力（666bd29b）とbyte-identical。
  **4ホスト目検証**（104→105→106→107）。
- 105番 `independent-gate-cost-verification`: 出版出力（df39fe21）と
  byte-identical・FAILURES: 0。**3ホスト目検証**。
- 105番 `throughput-magnitude-addendum`: 出版出力（c1ac16d6）と
  byte-identical・FAILURES: 0。**3ホスト目検証**。

エピステミック状態は不変: 標準11×11空盤はUNKNOWN・verdict不消費・
全行adoption-pending。

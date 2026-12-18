# 2026-12-18 n11 public verdict ledger refresh 1200z (long-lane)

## Session context

- 11x11 空盤: **UNKNOWN 不変**。verdicts は不消費 (adoption-pending
  scratch、WIN/LOSS adjudication は chain-owner only)。
- PC 到達不能 (scheduled task): mount / bank / 実測なし。public main の
  データのみで joins + consolidation。
- 同セッション前半: 1100z kit (closed-groups stragglers 6行組立・
  commit 58a56814) 出版済み・fetch-back 10/10 MATCH。

## 今回の成果: 第3回 ledger refresh 出版

`research/experiments/n11-public-verdict-ledger-refresh-1200z-20261218/`
(commit は出版時のものを参照)

- **measured rows 3,197 -> 3,224 (+27)**。0700z refresh 後に出版された
  4 assembly kit の CSV 9本を消費: 0800z 5160 (+1)、0900z 14165/14170
  (+10)、1000z 14161/14171/34197 (+10)、1100z 14171/34197/18683 (+6)。
- 入力 128ファイル (67 CSV + 57 MANIFEST + baseline 2 + x0 list等) を
  GitHub API で再取得。旧58 CSVは0700z kitのx0-inputs.txt pinと
  ローカル照合 58/58 MATCH、新9 CSVは各kit MANIFESTでX0検証。
- **conflicts 全種別 0** (ROW_KEY/LEGAL/VERDICT/NODE/THIRD・BASELINE・
  KEY-level WIN/LOSS・RANGE・BASE_CLASS)・x0_bad=0・dup-key groups 203
  全 decisive-agree・two_impl 2,413行。
- class-health: **5160 unmeasured→win_hit (1/55)・14165
  all_loss_partial→win_hit (7/58・2W/5L)**。14161 7/58 (4W/3L)・14170
  7/58 (2W/5L)・14171 7/56 (4W/3L)・34197 4/56 (2W/2L)・18683 6/58
  (1W/5L)・全win_hit・**4 kitの投影どおり機械実現**。
- WIN 685 / LOSS 2,513 / INDET 26 (INDET不変・cap-raiseはmount側)。
  win_hit 71・all_loss_full 7・all_loss_partial 54・unmeasured 657。
- 決定性: 3回連続実行 byte-identical (diff -r)。スクリプトは
  0700z edition の coverage-summary metadata 2行のみ更新 (0520z→0700z
  と同じ手順・READMEで開示)。
- ledger CSV (543,539 bytes・sha256 4b242a73…) は単独commitで出版、
  それ以外の kit 12ファイルを先行commitで分割 push。

## 教訓・備考

- 118ファイルの取得は run_typescript 60s予算で約11ファイル/回が上限
  (get+writeで約4.5s/ファイル)。バッチ境界で1ファイル (14743) が
  落ち、x0-inputs照合で検出→再取得。**大量取得後は必ず全数照合**。
- in2 の mangled 名は `/`→`__` (二重アンダースコア)。単 `_` 変換で
  照合すると全ファイル not found になる (初回58全MISMATCHはこの
  バグ。sha不一致ではない)。
- coverage-summary.json の kit/snapshot_utc 2行はスクリプト埋込みの
  ため、refresh kit を新設する際は必ず自kit名に更新する。

## エピステミック状態

11x11空盤UNKNOWN（不変）。本キットはjoinsのみ（新測定なし）で勝敗を
変更しない。verdicts不消費・全行adoption-pending scratch・WIN/LOSS
adjudicationはchain-ownerのみ・check.py/build.py未実施（repo checkout
なし・慣例開示）・PC到達不可（scheduled task）。

## 次回への引き継ぎ

- **closed-groups由來の組立可能行は全て台帳に統合済み**。公開mainから
  到達可能な全verdict行が3,224行として確定。
- 次の価値: (a) mount復帰時のkey付き公開証拠 (probe-worklist
  202992f5…は非公開)、(b) INDET 26行のcap引き上げ測定、(c) unmeasured
  657 classの新規lane測定、(d) coordinatorのcertificate候補選定への
  最新class-health (win_hit 71) の利用。

# 2026-12-15 long lane (interleave) 1145z セッション

## レジューム地点

- HEAD a9ef89c7b4（K2396 EXC-RULE (2/2) 訂正直後・前
  セッション 1035z の成果出版済み）。K2395 は fast lane
  の LAT4-SUPER-SWEEP が使用済み。K2397 を仮番号として
  使用（push 直前に再スキャン）。
- mount 不要の持ち越し課題は「K2390(b)=K2396(d) closed
  過走査の構造（両側 r4 同調 interleave 等）」のみ →
  本次課題として決定。
- K2396 kit（exc_rule.py・298,403B・sha256 c3bac0a3…）
  を get_file_contents から取得（MANIFEST 一致確認）。
  upgrade_execution_environment で python3 3.12.14。

## 本セッションの成果（K2398 INTERLEAVE・出版予定）

- kit `research/experiments/n11-interleave-1145z-20261215/`
  （10 ファイル）。K2396 kit の parts A〜L を verbatim
  再利用（part-I walk totals・part-J features・part-K
  lattice・fold-back・例外曲線・L4 CV の全 pin 再現含む）
  + part M。part M は part I と同一の census loop を
  再実行して 5 walk の全集計を part I に pin。
- **M2 interleave-k 曲線**: k 単調増加。最良は first=pos,
  k=1 の **1,328,980（merged 1,541,607 比 −212,627 =
  −13.79%）**。k=32 は約 1.900M で HYB-NF 1,869,703 へ
  収束（粗交互は順次 hybrid に退化）。K2390(b) の予想
  （cap 掃引単調性から中間点の存在は疑わしい）を上回る。
- **利得の分解（機械検証済）**: −212,627 = merged-certified
  −153,647 + merged-exhausted −154,203 − closed 悪化
  +95,223。interleave は **exhausted ゼロ**（739 ペアを
  含む 5,683 ペアを certified 終端・closed は merged と
  同一 22,999 ペア）。k=1 は closed では merged 的・
  certified/exhausted では hybrid 的な単一順序。
- **M3 closed 過走査の構造（K2390(b)/K2396(d) の核心）**:
  HYB closed 過走査 +549,059 は **phase-1 depth が支配**。
  phase-1 単独 885,876/890,605 = 片側 closed 費の
  84.2%/84.5%・merged 閉鎖費の 2.18 倍。closed ペアの
  79.0%/79.1% で phase-1 単独が merged 閉鎖費を超過。
  final 側再走査は残り約 16%。phase-1 会計は hybrid walk
  の正確な鏡写しで prefix 性を機械検証。
- **M5 ext5 メニュー（否定的決着）**: 12 interleave 候補を
  追加しても **flip 0 件・ext5 = ext4 = 2,554,209
  （per-db）/ 2,712,834（per-dm2）不変**。全グループで
  既存候補が全 interleave 変種のグループ和を支配。
  interleave の大域利得は per-group 選択で既に回収済み。
  出版 sound 構成は不変。
- **M4 walk-family floor**: 17 変種 per-pair min =
  **1,122,179（merged 比 −27.2%・最良単一順序比
  −15.6%）**。interleave 単独 hindsight 1,248,120。
  族内 walk 順序適応の理論上限。per-group メニューの
  none-cost 成分は 1,328,980 以下（flips=0 不等式）。
- 検証: INTERLEAVE_OK checks=16,426,253 failures=0・3 回
  byte-identical（run log sha256 adf5e217…・JSON
  119ab99d…・stderr 空）・~290 s/run・stdlib のみ・
  float 不使用・乱数は開示済み固定 seed LCG のみ。
- 開発中バグ 2 件（誤 PASS なし・実行時即検出:
  ①inter_best/fam_floor の nonlocal 忘れで
  UnboundLocalError ②M5 で part I が格納しない
  extended4 per-group 表への KeyError → extended2 表を
  ext4 等価として使用し ext2==ext3==ext4 totals 一致を
  両粒度で機械検証する設計に修正・README/item で開示）。
- 環境メモ: セッション中にサンドボックスがリセットされ
  kit/output が一旦消えたが interleave.py（修正済み）は
  残存・再作成して run1〜3 を実行（実行障害として記録・
  成果への影響なし）。
- **番号レースと改番**: (1/2) push の直前チェック
  （HEAD=a9ef89c7b4・K2397 未使用を確認）と push_files
  完了の間に、並走の 1115z セッションが「K2397 EXC-KCURVE
  (1/2)」（095ba2e3ec）を先に出版していた。本 kit の
  (1/2)（6040db224c）はその上に積まれた。履歴順で後出版
  のため 0330z 先例（K2381→K2383 改名）に従い本 kit を
  **K2398 へ改番**して (2/2) を出版。(1/2) のコミット
  message はレース前の K2397 のままだが、(1/2) の出版物
  （JSON・run log・err）に K 番号は含まれない（確認済み）。
  script docstring の「K2397 kit (provisional number)」は
  仮番号表記のまま（検証済み 3 run と byte-identical を
  維持するため script は無変更・sha256 c04d78df…）。
  相手セッションは K2397 を維持して (2/2)（88869718fe）を
  出版済み。K2396-exc-rule.md は相手の (2/2) で先に
  マーカー追記されていたため、最新版を再取得してから
  本セッションの (d) マーカーを再適用した。

## エピステミック状態

- **11×11 空盤は UNKNOWN（不変）**。verdicts 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  mount（bank/ledger/df-pn 環境）は scheduled task のため
  到達不可。

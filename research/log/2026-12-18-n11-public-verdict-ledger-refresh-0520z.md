# 2026-12-18 n11 public verdict-consolidation ledger refresh (0520z long-lane)

## エピステミック状態

- **11×11空盤: UNKNOWN（不変）**。本セッションは測定を行っておらず、この結論を変更しない。
- **verdicts不消費**。台帳の全行は adoption-pending scratch。WIN/LOSS adjudication は chain-owner のみ。
- result=1/2/0 は per-row df-pn engine の cap 依存結果で、盤面verdictではない。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。PC到達不可（scheduled task）で mount/bank なし。

## 背景・狙い

160th ledger（2026-12-07、measured 1,143行）は以後に出版された全 lane/segment battery
キットを統合していない。1515z（12-14）の mount 台帳監査は「kitのみに存在し mount 未
bank の測定は対象外」と明示しており、public-data 側の横断統合は未完だった。本セッション
は mount 不要の作業として、公開main上の**全 per-row verdict ソース**（56個の assembled
results-gate-*.csv、xcheck/reference キット内の再出版コピー含む）を 160th baseline と
統合し、refreshed public ledger として出版する。優先事項 (3) merge安全性・(4) 独立検証
可能性に直接寄与。

## 手法

1. GitHub API（github_app connector）で 56個の results-gate CSV + 160th kit 5ファイル
   + 47個の MANIFEST-sha256 を取得。**transport仕様の重要発見: get_file_contents は
   本文頭に "\n" を1つ付加して返す**。真のblob sha256は先頭1バイト剥離でmanifestと
   完全一致（3ファイルで実証）。全CSV剥離済み。
2. `scripts/public_ledger_refresh.py`（19.9KB、純join・決定論的）で: X0入力ハッシュ検証
   → 160th baseline 読込 → probe-range による row→class 写像（[1,63758] 隙間なし
   タイル検証済み）→ row-level merge → key-level WIN/LOSS conflict 検出 →
   class-health/per-root refresh → delta。
3. 決定性検証: 3回連続実行が byte-identical（diff -r で全出力一致）。

## 結果（kit: n11-public-verdict-ledger-refresh-0520z-20261218）

- measured rows **1,143 → 3,132**（+1,989）/ distinct keys 992 → 2,955
- verdict rows: WIN 670 / LOSS 2,436 / INDET 26（INDET 26行は全列挙・cap依存のまま）
- **conflict 0（全種別）**: row key/legal/verdict/node/third・baseline・key-level
  WIN/LOSS・probe-range class ownership すべて 0。**重複key 171グループ全て decisive一致**
- **X0 56/56 MATCH**（唯一の NO-MANIFEST は160thの manifest-paths-all.txt ヘルパーで想定内）
- class-health: win_hit 44→**67**、all_loss_full 2→**7**、all_loss_partial 62→55、
  unmeasured 681→660（増減クロスチェック整合: +23/+5/-7/-21）
- newly all_loss_full: **1016, 10237, 11779, 19299, 20417**
- status changes 28件。注目: 14102（185th lane ターゲット）が all_loss_partial →
  win_hit（14勝）、10237（farrow6 partner pin 由来）は unmeasured → all_loss_full
- 0420z第三者xcheck（185th harvest kit入力内でXR 56/56再導出）に対し、本キットは
  「public-data全体統合 + 0-conflict監査 + class-health refresh」として補完関係。

## 自己バグ（記録・数値結果への影響なし）

1. 統合スクリプトの parts index 誤り（source tag 解析）→ 修正。
2. manifest kit key 正規化誤り（MANIFEST-sha256.txt 拡張子の扱い）→ 修正。
3. MANIFEST 生成時の自己エントリ混入（空ファイルハッシュ）→ 自己エントリ除外で再生成。

## 並走・出版状況

- 入力取得は 05:07-05:10Z、出版直前の最新main確認で 05:00Z 以降の commit は進捗push・
  K番号整理のみで**新規 per-row verdict ソースなし**（56ソース集合は出版時点で完全）。
- キット・ログとも同名ファイルはmain上に存在せず衝突なし。

## 次回への引き継ぎ

- INDET 26行のcap引き上げ測定は mount 復旧後に有力候補（特に baseline 由来 735/750/985）。
- 未出版のまま残る項目（0420z監査より）: farrow6 harvest kit（claim 0b8c0bc7 のみ）、
  r2378 battery kit（claim a54d2975 のみ）、8816/4725/6239 lanes in-flight、
  backward-side 18 dup groups（0840z inventory で完備済み）。
- 11426 lane-output-gather（129KB raw行形式）の verdict 解析は未着手（mount 不要で可能）。
- 本台帳の class-health refresh を coordinator の候補選定入力に使える状態になった。

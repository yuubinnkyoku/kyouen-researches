# 2026-12-18 長期レーン 1300z第2弾: 1300z台帳の独立実装クロス検証16/16 PASS

## 経緯

第1弾（1300z refresh・commits cbe9f2bc+7690c34d）出版直後に、0420z第三者xcheck慣例の台帳版として
1200z第2弾（commit 497d58e8）と同じ独立検証を1300z台帳に適用した。

## 手法

- 検証器は1200z第2弾で出版された `independent_ledger_xcheck.py`（fetch時にkit MANIFEST pinとsha256照合）を
  ターゲット定数のみ差し替えた版。差分は全部で7箇所: docstring session行（1200z→1300z・67/59→68/60）、
  IN定数（in3→in4）、3出力パス（kit1200z→kit1300z）、PINSのledger pin（4b242a73...→d763020d...）、
  PINSコメント、coverage-summaryパス。**ロジック変更0行**。
- `public_ledger_refresh.py`とコード非共有であることは維持（csv.DictReader・線形range contain・
  明示的per-field fold・assertion付きmerge）。
- 入力は第1弾と同一のstaging 130ファイル（68 CSV + 60 MANIFEST + baseline 2・今回の再取得・X0済み）。

## 結果: 16/16 PASS・0 FAIL

- X0 pin 3/3（ledger d763020d...・class-health 8f0d57d6...・per-root 3293c539...）
- X1: 68/68 source CSVがkit MANIFESTとsha256一致（独立X0・bad=0・NO-MANIFEST 0）
- X2: 行集合一致 3,224
- X3: 15フィールド×3,224行・0ミスマッチ（rows 660/695の新third証拠を含む全行）
- X4a-h: WIN685/LOSS2,513/INDET26・keys3,015・dup 203全decisive一致・key conflicts 0・two_impl 2,415・hi0 650・INDET行リスト一致
- X5: class-health 789クラス×10フィールド・0ミスマッチ
- X6: per-root 19根×8フィールド・0ミスマッチ
- 副観察: min third capでthird_pairが分岐する行は0（1200zと同じ）
- 決定性: 2回実行byte-identical

## エピステミック状態

**11×11空盤UNKNOWN（不変）**。再導出とjoinsのみ（新測定なし）。verdicts不消費・全行adoption-pending scratch・
WIN/LOSS adjudicationはchain-ownerのみ・check.py/build.py未実施（repo checkoutなし・慣例開示）・PC到達不可。

## 次回レジューム

1. 1300z台帳は独立実装クロス検証済みの統合baselineとして確定（67移行ソース+16513 third組立の68ソース）。
2. 公開mainの未消費verdict証拠は枯渇済み（1300z第1弾の完全性監査: results-gate CSV 69本=68消費+1 dryrun）。
   次の進展はmount復帰時のrows-facts出版（probe-worklist key）・INDET 26行のcap引き上げ・新規lane測定待ち。
3. coordinator入力（win_hit 71 / all_loss_full 7 / all_loss_partial 54 / unmeasured 657）は不変。

最新HEAD: 本commit（前回: 7690c34d=1300z第1弾ledger本体）。

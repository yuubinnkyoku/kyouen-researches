# n9 ge19 cdcl2 第三実装レーン（2026-12-18）

宣言: research/log/2026-12-18-n9-ge19-cdcl2-retakeover-declaration.md
（2026-12-08 手法適応宣言のさらに続き・受入条件と分岐表は同宣言に固定）。

## 目的

9×9 盤の安全 19 石配置の存在判定 = plain CNF `n9_ge19.cnf`（1,449 vars / 34,525 clauses・
FNV-1a-64 `e7dfa0c0c01cbf81`）の SAT/UNSAT。UNSAT ⟹ W9 と合わせ K_9=18 が repo 内で確定。
SAT ⟹ 19石証人の復号・独立検証。判定は宣言の分岐表 A-D に従う。

## 現在の状態: 実行中（verdict 未観測・不在・上界の主張は一切しない）

## 手法

- `cdcl2.js`: スクラッチ CDCL（minicdcl.js / fastsat.js と設計・コード非共有）。
  Int32Array 節アリーナ、blocked-literal キャッシュ伝播、Luby(512) リスタート、
  Minisat 型再帰学習節最小化（失敗ロールバック付き）、stamp 配列 LBD、
  EVSIDS(0.95) + フェーズ保存、LBD ベース DB 縮約、チェックポイント/レジューム
  （`--save`/`--load`・学習節DB+活動性+フェーズ+統計の定期的保存と復元）、
  DRAT 出力（学習節のみ・同期 writer）、`--seed` 多様化（2% ランダム决策+初期フェーズ）。
- 実行形態: 約285秒セグメント × チェックポイント連結（bash 呼び出し間でプロセスが
  生存しない環境のため）。DRAT はセグメント別に保存し後段で連結（宣言の soundness 記述参照）。
- 交差系: minicdcl.js（2026-12-08 出版・fuzz 900件・DRAT修正済み）を分岐A/B の第2実装として使用。

## 制御・較正（2026-12-18 実施・verdict 観測前・詳細は results/controls-20261218.json）

| 対象 | 期待 | cdcl2 結果 | 対照 |
|---|---|---|---|
| gen_n9_cnf.mjs ALL CHECKS | F_9=29,152・FNV両ピン | PASS（ge19 FNV e7dfa0c0c01cbf81・590,502 bytes） | 同一 pinned スクリプト |
| gen_cnf_general.mjs n9/K19 | pinned とバイト同一 | PASS（cmp 0差分） | 12-08 キットの系統と同一手順 |
| strong CNF 再生成 | FNV 83f9407a12eff3ea | PASS（89,733 vars / 278,538 clauses） | gen_strong_cnf.js（20261120 lane・read-only） |
| W9 ge18 充足 | 違反0節 | PASS（gen スクリプト内蔵対照: violations=0, det4x4 0/3060, addcostMin=3） | 第三系・意味論的 |
| n5_ge9 / n5_ge10 | SAT / UNSAT | SAT（900 conflicts）/ UNSAT（4,366 conflicts） | fastsat: 294/5,340（12-08） |
| n7_ge14 | SAT | SAT（306,800 conflicts / 14.0s） | fastsat 34,459/1.9s（参考・SAT発見は実装差が大きい） |
| n7_ge15 | UNSAT | UNSAT（535,154 conflicts / 37.8s） | minicdcl 572,840 / 97.2s・fastsat TIMEOUT（12-08） |
| n8_ge15 | SAT | SAT（25,411 conflicts / 1.0s） | minicdcl 106,853 / 7.5s |
| PHP(7,6) / PHP(7,7) / PHP(8,7) | UNSAT / SAT / UNSAT | すべて一致 | — |
| fuzz（最終バイナリ） | brute force と一致 | 950 インスタンス・0不一致・モデル違反0 | 250@nv14/r4.2・250@nv16/r5.0・150@nv10/r6.0・300@nv15/r4.4 |
| チェックポイント/レジューム | 判定不変 | n7_ge15: 8.0s セグメント(213,199 conflicts)+レジューム→UNSAT 540,455 累計。n8_ge15: レジューム後 SAT | — |
| n9_ge18 探索による SAT 発見 | （参考） | cdcl2 60s×3設定・minicdcl 60s すべて INDET → 検索での SAT 発見は難しく、対照は意味論的 W9 検証を用いる（20261115 と同一規約） | — |
| n8_ge16 | UNSAT（既知・K_8=15 は K1169/K1229 で確定済み） | キャリブレーション実行は宣言後に実施（新規主張なし） | minicdcl 270s timeout >1.6M conflicts（12-08） |

## エピステミック規約

- 有限盤面（9×9）の完全判定のみ。n≠9 へ外挿しない。
- 有限計算・観測・独立検証・数学的証明を混同しない。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py / build.py 未実行（repo checkout なし・慣例開示）。
- 実行環境はユーザーのPCに非到達（scheduled task 実行）。

## v2 修正（2026-12-18・grind 中に発見・verdict 観測前の開示）

### 修正内容
- v1 は学習節DB が大きくなると saveState の巨大文字列生成で V8 OOM（約177k 復元節・
  ヒープ上限 512MB で発生）。
- v2: (1) ストリーミング保存 + cursor ベースロード、(2) maxLearnts DB 縮約ポリシー
  （開始 orig/8、×1.05 成長、ハードキャップ 40,000）、(3) 実行は --max-old-space-size=1200。
- 併発インシデント: 実行環境リセット（約11:45Z・作業ディレクトリ全喪失・既知障害モード）。
  v1 は本キット（コミット fcc27f36）から再取得し v2 パッチを再適用、制御電池を再実施した。
- 注意: v2 の DB 縮約は探索経路を変える（v1 と同じ conflicts 数にはならない）。
  verdict には影響しない。チェックポイントの連結は v2 同士のみ（v1 チェックポイントは
  破棄済み）。DRAT も v2 セグメントのみを後段で連結する。

### v2 再検証（2026-12-18 12:05Z・詳細は results/controls-20261218.json v2_reverification）
- fuzz 200 インスタンス: fails=0
- n5_ge9 SAT（900 conflicts）/ n5_ge10 UNSAT（4,366 conflicts）: v1 と同一
- n7_ge15 UNSAT 645,433 conflicts / 30.4s（v1: 535,154 / 37.8s）
- n8_ge15 SAT 29,208 conflicts / 1.1s（v1: 25,411 / 1.0s）

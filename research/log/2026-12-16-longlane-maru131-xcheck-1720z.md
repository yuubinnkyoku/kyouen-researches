# 長期レーン 1720z セッション（続き）: 丸 131 kit（K2536/K2537）第三者 xcheck

2026-12-16 17:23Z 開始セッションの後半。前半は K2535 kit の xcheck
（commit 6f499cfa・`2026-12-16-longlane-k2535-xcheck-1720z.md` 参照）。
本エントリは丸 131（K2536/K2537・出版 commit 69220fd8・2026-12-16T17:19:17Z・
第三者検証なし）の xcheck。

## 実施内容と結果（XCHECK1720Z_OK）

対象: `research/experiments/w3q-e6-trace-set-20261217/`（12 ファイル）。
W(E6) 51840 元全列挙による NS 跡集合の 9 値確定・三次曲面点数の 9 値定理・
25 類表・指標分解・明示曲面。詳細は xcheck キット
`research/experiments/w3q-e6-trace-xcheck-1720z-20261216/` の README。

- **X0**: 12/12 git blob SHA 完全一致（出版 commit 69220fd8 から fetch・
  末尾 LF 喪失なし）。sibling 依存（fields 6b32d7ad・cubic 00882ab7・
  toolkit 67f462ba）も正本確認。
- **X1**: run.py ×3 = rc=0・41 gates 0 failed ×3・model.json content-identical ×3・
  unittest 26 tests OK・mutate.py 対照 PASS・5 kill / 1 survive（文書化済み等価変異体）・
  mutants.json content-identical・README 再生成 byte 同一。
  **開示済み環境適応**: toolkit.points が F_64 で 1677 万タプルを物化し ~1 GB 環境で
  OOM するため、出力が厳密同一のメモリ効率版 shim に差し替え（q=4,5,16,25 で
  元実装と厳密一致を検証・shim は kit に収録）。キット単体では実行不能
  （sibling round-130 dir と characters.json が必要）なことも記録。
- **X2**: 67 チェック・66 PASS・1 erratum。跡表・内積・25 類集計・9 値表・
  明示曲面・直線数・order3・coverage、すべて model.json から再導出で一致。
- **XR**: 独立実装 61 チェック全 PASS。(a) Bourbaki E6 Cartan（det=3）から
  51840 元を 6×6 整数行列で全列挙 → tr_NS 分布・固定直線分布
  （G/W(D5) coset 27 個・双対 D5 でも同一）・(位数, fixes, t) 類集計・
  指標内積・t=−2→位数3・t=7→単位元、すべて出版と完全一致。
  (b) 自前有限体（異なる剰余多項式・自前埋め込み）で Fermat 45/369/4545・
  9 点曲面 9/225/4545・naive 273・16 項曲面 16/576・PG(3,4) 357 直線
  （Fermat 27 本・t=−2 は 0 本）・PG(3,5) 806 直線・9 値表、すべて一致。
- **MUT**: 外部変異 5 種（対照 PASS）: 2 kill（e6.reflect 符号・
  trace_from_count off-by-one）・3 survive（spectrum 二重計数・lines3 正規化省略・
  pairs key シフト）。survive はテストスイートのカバレッジ境界
  （スイートが独自再計算し成果物は model.json 経由で検査するため）で、
  主張の欠陥ではない。/tmp 配置で sibling import が壊れ全変異が vacuous に
  なる罠も実測確認（キットの copy_tree docstring の警告の追試）。

## erratum 1 件（prose・chain-owner の修正判断待ち）

README「テスト 25 個」→ 正しくは **26**（test_trace.py は 26 test メソッド・
unittest は "Ran 26 tests"。make_readme.py 102 行目の固定文字列で model.json
非由来。K2536/K2537 項目の artifacts ノート「25 テスト」も同じ誤り）。
数値的主張・類表・跡表への影響ゼロ。

## エピステミック状態

- **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費。K2536/K2537 は
  三次曲面の点数スペクトルの全称改良で 11×11 の勝敗とは独立。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
- mount 不使用（scheduled task・PC 到達不可）。
- push 直前に最新 main を再取得し、fetch-back git blob SHA 照合を実施。

## 追記（同セッション・XR-2）: 25 類表の行単位厳密比較

XR を拡張し、Cartan 構成の 51840 元から (位数, 周期型, 跡) → 類サイズ の表を
独立に作成して出版 25 類表と比較: **25 行すべて行単位で完全一致**
（双対 D5 = 27* 側の coset 作用でも同一の表）。当初の XR は
(位数, 固定直線数, 跡) の集計比較までだったが、周期型込みの全行比較に強化した。
キットの scripts/xr_maru131.py と output/xr-log.txt を差し替え
（63 チェック・0 fail・MANIFEST 更新）。

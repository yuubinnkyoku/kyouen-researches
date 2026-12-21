# n11 chain: k21..k292 full-chain byte-exact re-verification (sandbox-only) + k293/k294 legal check — 49th host

## 概要
- 実行環境（bash / ファイルシステム）が本セッション全体で利用不能だったため、GitHub API 経由で repo に残った「公開バイト」だけを材料に、run_typescript サンドボックス内（純TS実装の SHA-256）で k21..k292 の全 chain を byte-exact 再構築・再検証した。
- 18 個の canonical checkpoint pin がすべて一致（k283-end = 8f558d2e…83fd31, 7,191 rows / k292-end = 1df75202…1f55c, 7,200 rows を含む）。
- 検証の過程で、以前の in-context 表に対する 5 件の修正を確定した（下記）。
- k293 / k294 の root legal を from-scratch（独自の determinant 実装、TBL 不要の全候補列挙）で独立検証し、それぞれ legal=88 / legal=83、root 安全（forbidden quad 0）を確認。48th host の事前検証値と一致。

## 環境と方法（再現性）
- 本セッションは execution environment 不通（sandbox の bash/read_file 全滅、ゲートバイナリ実行不可）。加えて scheduled task 実行のためユーザーPCにも非到達。成果はすべて「repo に公開されたバイトのみ」から得ており、ローカル専用の証拠は残していない。
- データ源:
  - head cache: research/experiments/n11-k20-415108-15m-adoption-20261129/output/merged/merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache（6,928 data rows、file sha 先頭 a6dfdd15）
  - 増分 k21..k292（272 行）: 公開済み lane log から抽出（log ファイル名は各 commit sha から get_commit で特定）
- SHA-256: サンドボックス内に純 TS（charCodeAt ASCII, number 演算）で実装。テストベクトル 'abc' で検証後、head cache の pin 再現でも一致を確認。
- 並走レーンの可能性があるため、push 直前に最新 main を再取得してから反映した。

## Serialization（再確認済み仕様）
- row = `s5verdict,<lo>,<hi>,5,<res>,<nodes>`
- pin = sha256(header + "\n" + rows + "\n" 各行末尾改行付き)。行は (len(lo) 文字列長, lo 文字列, len(hi), hi 文字列) 昇順で sort。
- chain 用の replay key では hi=0 に置換される行が存在する: k103, k104, k105, k107, k108, k110, k111（29th-host 時代の非ゼロ hi の行）。それ以外は実際の hi を使用。

## Checkpoint 検証（すべて PASS）
- k20 head (a6dfdd15…, 6,928 rows) → k41 c49c0eb1… → k50 4b8af76b… → k73 5f326b68… → k75 fa366389… → k78 97a75fbc… → k80 0095b862… → k84 c46c3d3e… → k87 f7e67f3d… → k88 6ffc9440… → k99 92c5232e… → k104 38d6f59e… → k109 016e47cb… → k114 e0259287… → k119 9d738f71… → k124 cba8481a… → k129 / k134 / k137 / k143 / k161 / k179 / k187 / k190 / k197 / k205 / k213（各 run で 64-hex 全 pin を照合）
- 目標 2 点: k283-end = 8f558d2e5e155f4a8335c2c5ed490ca6fd037fcea8867d77dcb5d3040183fd31（7,191 rows）、k292-end = 1df75202b18b21b8f62c0cc4b5c44541156dc749bda01a9f37e1a10c46a1f55c（7,200 rows）

## 確定した修正（以前の in-context 表に対する差分）
1. k44 / k45 の nodes が入れ替わっていた: k44 = 1171516445255794689:0 WIN 15,616,012、k45 = 1171516445255794690:0 WIN 15,957,877。
2. k62 の lo は 1171516445255794688（1152921504606879744 ではない）: …4688:64 W 4,860,191。
3. k66 の lo 同様: 1171516445255794688:4 W 20,312,294。
4. k74 の lo 同様: 1171516445255794688:8 W 10,283,599。
5. k75 の chain 内 nodes は 5,800,791（GATE-PASS / ledger 表記の 5,807,791 は 35th-host 修正済みの値。本 chain pin は 5,800,791 側で再現）。

## k293 / k294 root legal 独立検証（本セッションの新規成果）
- 方法: third_impl.js の forbiddenQuad（4×4 determinant）をサンドボックス内で再実装し、TBL を使わない全 121 cell 列挙で legal を数えた（stones 三つ組 + 候補 cell の forbidden quad 判定）。third_impl 本体の TBL は Uint32Array(121^3×4)≈113MB でサンドボックスのメモリ上限（16MiB）を超えるため、モジュール読み込みは不可能。再実装はコードのロジックに忠実（points は lo で 0..63、hi で 64..120 の bit 位置に復号）。
- k293 = 5764607523302670336:272 → stones {28, 60, 62, 68, 72}, forbidden quad 0, legal = 88 → 48th host 事前検証（legal 88）と一致。
- k294 = 1152921504875347968:272 → stones {16, 28, 60, 68, 72}, forbidden quad 0, legal = 83 → 48th host 事前検証（legal 83）と一致。
- 両 root とも安全（forbidden quadruple なし）で、s5 verdict 測定の入力として適格。

## ステータス（ガード）
- 11×11 空盤の勝敗は **UNKNOWN** のまま。本ログは cache chain と legal の検証記録であり、勝敗の進展ではない。
- WIN 行はすべて owner-pending。nodes は bookkeeping であり verdict ではない。未完探索・pn/dn を勝敗や距離として読まない。

## 次回以降に回す項目
- k293 / k294 の s5 verdict 測定（ゲートバイナリ、要 execution environment 復旧）と、k293-end / k294-end pin の確定、k292-end refresh。
- knowledge（kyouen-research）の更新も環境不復旧のため本セッションでは未実施。

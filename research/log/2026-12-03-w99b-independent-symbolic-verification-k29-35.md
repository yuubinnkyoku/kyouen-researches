# 2026-12-03 w99b: f=3 out-of-sample k=29..35 の独立検証 (symbolic 構成) と w99/K1575 との node-exact 収束 (高速レーン)

- 着手時 HEAD = `74e6e6bd` (n11 82nd 第2ログ)。K1574 の次候補「f=1 表 k=29..35 による f=3 崩壊の out-of-sample 予言と機械検証」に着手。パターン計算前に予言を記録 (λ(L) = 252/84/420/120/120/80/240・λ(2L) = 252/84/420/240/240/80/240 より k=34 のみ 3∤λ(M) で f3=f1 確定・k=29..33,35 は崩壊の可能性のみ)。
- **並走 w99 (K1575, `18bee5fe`・11:38:32Z) と互いを知らずに同一候補へ着手**し、k=29..35 の f=3 崩壊数 (raw/merged)・最小周期が全 28 値で node-exact 収束 (両レーンとも F1 クロスチェックで公表値 28/28 再現・同じ表に到達)。w99 は k=36 まで延長し K1572 の k=36 モジュラス訂正 (L=235620→21420)・fit29 全素数掃引 (最大 16e6)・cube-fiber 規準 (66/66) まで実施済みだったため、**K 番号は w99 側 (K1575) が保持し、本レーンは独立検証・収束記録 (w99b) に役割を変更** (AGENTS.md「main に先に存在する番号は変更しない」・重複出版なし)。K1575 項目の evidence に第 3 独立経路として統合済み。
- w99b の独自貢献 (w99 の fit29 と独立の経路):
  - **symbolicX**: 全互素類の f=1/f=3 類多項式を Burnside 項構成から BigInt 直接導出 (fit・素数掃引不使用・Theorem P 違反で throw・違反 0)。f-普遍性 834/834 (構成多項式の係数一致)・engine 照合 3508 評価 0 失敗・symbolic-vs-fit 恒等 505 agree 0 disagree。
  - **単射性を全パターン空間の完全列挙で検証** (k=29..35 の 7 k すべてで post-merge 崩壊数 = distinct 類多項式数・unexpected equality 0・merge 破れ 0)。素数掃引 (w98・w99) と違い取りこぼしゼロの有限計算。
  - **k=35 の周期不変観測**: 崩壊 72→48・144→96 するのに最小周期は 19635/78540 不変 (19635 = 3·6545 で周期は 3 で割れるのに縮まない初の明示例。定理 F の系は一方向のみで、この現象は系の逆の反例ではない)。
  - gcd 簡約検証を k=4..35×f=1..12 の 384 組に拡大。
- 出版: 実験 `research/experiments/w99-primepower-f3-outof-sample-20261203/` (w99.js・README.md・proof.md・outputs 10 files・rawtab.js・中間 staging 4 commit 含む) + K1575 evidence/artifacts 更新 + 本 log。
- 環境事象 (開示): セッション中 3 回の sandbox reset (300s コマンド枠超過・codeload tarball 256MB 断念) で作業 tree 喪失。出版済み bytes から都度再構築し同一コマンドを再実行、出力値が reset 前後で完全一致 (cross-reset 決定性)。中間成果は 4 staging commit で逐次出版 (ea66fc6a・02001008・25709f48・fa7aabd3)。join('\n') エスケープバグ 1 件を修正 (表示のみ)。
- 次候補 (K1574 系): f=2 表 k=29..36 延長 (K1575 の f=1 raw と rawtab の組で即時可能)・「3|λ(M) でも崩壊不変」の cube-fiber 規準の一般命題化 (k=30..33 型不変性の十分条件の理論化・w99 の 66/66 が出発点)・k=36 の記号 derive (K1570..1572 流)・単射性の全称証明。
- 開示: 11×11 は全時点 UNKNOWN・verdict 不消費・check.py/build.py は sandbox に repo 全体がなく未実行 (慣例)・本成果は理論面で 11×11 枝刈りに直接効かない。

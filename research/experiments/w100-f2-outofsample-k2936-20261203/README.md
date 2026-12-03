# w100: f=2 (q = p²) out-of-sample k=29..36 + QR-fiber 規準 — 再現手順

K1573 (w95b・f=2 表 k=4..28) と K1574/K1575 (f-普遍パターン理論・f=3 out-of-sample) の続き。
本命は K1576/K1577。検証器は w100.js（w99.js の包含拡張・Node.js・外部依存なし・全 BigInt 厳密計算）。

## 内容

1. **f=2 崩壊・最小周期表 k=29..36**（新規・k=36 行は完全新規・k=29..35 は並走 w99 の f=2 列と node-exact 収束）。
2. **QR-fiber 規準（定理 Q）**: collapse_f2 = 「f=1 繊維が QR(M) と交わるパターン数」（定理 F の集合論的帰結・
   f=1 表から素数掃引なしで f=2 崩壊数を予言する予言可能形）。k=4..36 両側 66/66。
   f=3 cube-fiber（K1575）も同一実装で再検証 66/66。
3. **死ぬパターンの構造**: dead-forcing 符号規則（命題 R・証明つき十分条件・alive 例外 0）は必要条件でない
   （starvation 死 1187/2432・最小例 k=4 NPGL 010）。**素局所性（予想 L）**: 全 2432 死が witness 素数を持つ
   （k=4..36・有限検証・全称証明は未解決）。
4. **多項式レベル検証 (symbolicX2)**: 定理 P・f-普遍性 230/230・engine 4676 評価 0 失敗・
   symbolic-vs-fit 230/230・単射性・merge（k=29 は f=2 でも raw 18 → merged 12・両側 6 対）。

## 実行方法

proof.md §7 を参照（全コマンド 300s 枠内）。

## 出力 (outputs/)

- w100_patterns2.txt: f=2 表 k=4..36（F1PUB 33/33・F2PUB 25/25・w99 収束 7/7・定理 F 恒等式 33/33）
- w100_qrfiber.txt: QR-fiber 規準 66/66・cube 再検証 66/66・per-k 死亡内訳（forcing/starvation/witnessed）・
  starvation 死の全列挙（witness 素数つき）・prime-locality 2432/2432
- w100_symbolicX2_k{29,30_32,33,34,35,36}.txt: 多項式レベル検証（f-普遍性・engine・fit・単射性・merge）

## 注意

- k=33 GSPLIT の稀パターン（111111111000・密度 ≈ 1/947）は PMAXFIT=600000 で fit 点を確保（200000 では 19 < 31）。
- 再実行で patterns2/qrfiber の出力が byte-exact 一致することを確認済み（決定性・sha256 比較）。

# w99b: f=3 (q = p³) out-of-sample k = 29..35 の独立検証 (symbolic 構成) — 再現手順

K1575 (w99, `w99-f3-outofsample-k2936`) が本命。本実験は独立検証・収束記録 (詳細は proof.md)。検証器は w99.js (w98.js の包含拡張・Node.js・外部依存なし・全 BigInt 厳密計算)。

## 実行方法

```bash
node w99.js patterns              # 崩壊/周期表 k=4..35 + 全クロスチェック (約 8s)
node w99.js symbolicX 29 30 2000 200000   # k=29..30 (約 166s)
node w99.js symbolicX 31 31 2000 200000   # k=31 (約 84s)
node w99.js symbolicX 32 32 2000 200000   # k=32 (約 195s)
node w99.js symbolicX 33 33 2000 200000   # k=33 (約 225s)
node w99.js symbolicX 34 34 2000 200000   # k=34 (約 214s)
node w99.js symbolicX 35 35 2000 50000    # k=35 (約 147s・PMAXFIT を下げた理由は proof.md §5)
node rawtab.js > outputs/w99_f3_table_29_35.txt  # f1/f3 生値対照表
```

## 出力 (outputs/)

- w99_patterns.txt: F1 クロスチェック 28/28 (k=4..35)・F2 25/25・定理 F 恒等式 32/32・単調性 32/32・立方規準 16/16・gcd 簡約 384/384・f=3 表
- w99_symbolicX_{29_30,31,32,33,34,35}.txt: f-普遍性 834/834 (構成多項式の係数一致)・engine 3508 評価 0 失敗・symbolic-vs-fit 505/0・merge/単射性の完全列挙検証 (unexpected 0・broken 0)
- w99_f3_table_29_35.txt: k=29..35 の λ・f1 raw・f3 raw・f3 merged 対照表

## w98 からの差分・w99 (K1575) との役割分担

- 本レーンは Burnside 項構成による類多項式の全互素類直接導出 (fit 不使用) で、f-普遍性を多項式係数レベルで照合し、単射性を全パターン空間の完全列挙で検証する。
- k=36・fit29 素数掃引 (最大 16·10⁶)・cube-fiber 規準・k=36 モジュラス訂正は K1575 (w99) 側。両レーンの k=29..35 の値は全 28 値で node-exact 収束 (proof.md §2)。

## 注意

- 1 回の reset 前後で symbolicX の出力値が完全一致することを確認済み (cross-reset 決定性)。

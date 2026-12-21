# 2d-cap99-18-hunt-0235z-thirdparty-xcheck-0434z-20261213 — cap(9,9) ≥ 18 証人の第三者検証

2026-12-13 長期レーン 0434z セッション（scheduled task・パソコン到達不可）。
0235z レーン出版の cap(9,9) ≥ 18（K2232・18点 quad-free 証人）に対する
第三者独立検証。**XCHECK-0434Z OK**。

## 位置づけ

- 主張の正本は K2232（キット `2d-cap99-18-hunt-0235z-20261213/`）。
  本キットは新規主張を立てず、出版証人の独立再検証のみを提供する。
- 出版キットの検証は3述語族（ablib Ptolemy+有理・出版pin整数行列式
  9c1346e3・float64行列式）。本キットはそれらと**コード共有なし**の
  独立3軸で同じ有限事実（C(18,4)=3060 全組で禁止quad 0）を再現する。

## 検証軸（すべて本文書のためにゼロから実装）

| 軸 | 手法 | 出版実装との差分 |
|---|---|---|
| X2 | Bareiss 小数なし整数消去による det[[x²+y²,x,y,1]] | 出版pinはLaplace展開（アルゴリズムが異なる） |
| X3 | 有理数（Fraction）Cramer で3点の外接円 x²+y²+Dx+Ey+F=0 を厳密解き4点目を判定・3点共線時は直線判定 | 円方程式の直接解法（行列式不使用） |
| X4 | Ptolemy 整数判定: 4点が共円または共線 ⟺ ある対角ペアリングで Ptolemy 等式 (pq−rs−tu)² = 4·rs·tu（距離2乗はすべて整数） | 距離のみを使う特性化（円も行列式も不使用） |

## 結果（output/xcheck_output.txt）

```
X1 idx/coords/distinct/bounds: PASS; idx==x*9+y: PASS; colProfile: PASS
X2 Bareiss det over 3060 quads: forbidden=0 -> PASS
X3 rational circle/line over 3060 quads: forbidden=0 -> PASS
X4 Ptolemy integer over 3060 quads: forbidden=0 -> PASS
X5 grounding 5x5 board (12650 quads): 3-axis agreement=PASS, forbidden quads found=826 (positive control present)
X6 negative controls (cocircular square + collinear line flagged by all 3 axes): PASS

OVERALL: XCHECK-0434Z OK
```

- X1: 出版 witness_9x9_18.json の idx [63,27,...,21] と座標 [[7,0],...] の
  整合（idx = x·9+y）・18点の相異・盤内・colProfile {0:3,1:2,2:2,3:1,4:1,5:2,6:2,7:3,8:2}。
- X5 grounding: 5×5盤の C(25,4)=12,650 全組で3軌が完全一致（不一致 0）。
  禁止quad 826件が実在し正の対照として検出される（検証器の偽陰性がないことの
  盤上証拠）。
- X6: 意図的に仕込んだ共円4点（正方形の隅）と共線4点は全軸で検出。

## エピステミック状態

- 本キットは構成的下限（存在主張）の第三者確認のみ。上限 ≤20（K2199）は不変。
  cap(9,9) ∈ [18,20] は K2232 のまま。
- **11×11 空盤は UNKNOWN のまま**。verdicts 不消費。WIN/LOSS裁定は
  chain owner 専限。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。
- パソコン到達不可（scheduled task 実行）。

## ファイル

```
README.md                    本書
MANIFEST-sha256             sha256 一覧（自己を除外）
scripts/xcheck_cap99_18.py   独立3軸検証器（X1..X6）
output/xcheck_output.txt     検証出力（XCHECK-0434Z OK）
```

再実行: `python3 scripts/xcheck_cap99_18.py`（自己完結・外部ファイル非依存）。

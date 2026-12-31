# 2026-12-31 1110z fast lane — K8289: caps m=4 行 (1,1,4) 退出境界の閉形式 (定理EXIT114)

セッション: 1100z fast lane。宣言 5c63f824 (11:05:58Z、
`research/log/2026-12-31-1105z-fast-lane-caps-exit114-declaration.md`)
で K8289 を単独所有宣言後、K8287 残課題③を完了した。

## 成果

**K8289 定理EXIT114 (全称・手証明 + 機械対照)**: d=3 クラス (1,1,4) の
below-Φ(5) 判定が閉形式で完結:

```
below(1,1,4)(t,w) ⟺ 4 ≤ t ≤ e(v),  v = w−2
e(v) = v² + ⌊(6v+55)/9⌋ − δ(v)
δ(2)=δ(3)=2, δ(4)=δ(5)=δ(6)=1, δ(v)=1 for v ∈ {8,11} ∪ {v≡0 (mod 3), 9≤v≤42}
```

剰余類ごとの2次式 (3族)、onset e(2)=9..e(11)=109。
K8177 定理A (m=3、(2,4) 退出の単一2次多項式) に対する m=4 の構造差:
周期3格子で単一多項式に書けない。漸近 (観察): t* = v²+(2/3)v+55/9−127/(27v)+O(v⁻²)。

証明: 補題P (Pascal形 V·D = C(N−5,t−1)·Num+15·D) / 補題R (below ⟺ Num≥0、
C > 14D の初等鎖) / 補題U (Num 単峰性、r₂ ≤ v²) / 補題E (剰余類3族の次数7
端点多項式全係数負 + neg_bound n* = 21/132/92 + 有限評価) / 左端
Num(4,v) = 12(4v−1)(4v²−2v−1) > 0 / 組立。

## 検証

verify_exit114.py (標準ライブラリのみ、fail-closed、1.2秒):
G1 1,145 / G2 3,016 / G3 4,476 / G4 404 / G5 543 / G6 4,069 / G7 637、
計 14,290 チェック・0 失敗。Num-exit 二分探索 vs 閉形式 v=2..400 全一致、
engine end-to-end (V_cf・B_of 両側) v=2..60 境界完全一致、
K8287 観察退出領域と整合。

## files

- research/experiments/caps-m4row-exit114-20261231/ (README, scripts, output, MANIFEST)
- research/knowledge/items/K8289-caps-m4-exit114.md

## 副次記録 (対応せず残置)

- **kind: theorem 語彙問題**: VOCABULARY.yaml kinds は [definition,
  proposition, computation, method, verification, question] で `theorem` を
  含まない。K8287 を含む多数項目 (前回調査 366 超) が `kind: theorem` を
  使っており check.py で error になる潜在問題。本セッションの K8289 は
  `kind: proposition, status: proved` で回避。修正は語彙側か項目側かの
  方針決定が必要なので所有者判断待ちとして記録のみ。

## 次回候補

1. K8287 残課題① d=2/d=3 候補集合十分性 (R5 の m=4 対応、宣言推奨)
2. K8287 残課題② ρ₅ < δ₄ 全称構造
3. K8287 残課題④ 組立定理M4 (K8289 により (1,1,4) 寄与の消える領域は
   閉形式供給済み)
4. (1,2,3) 退出境界の同型解析 (d=3 側の退出領域での奪取者、本定理の
   方法の直接再適用候補)
5. 11×11 接続: e(v) 境界は t ≤ 10 では w 依存なしに below が確定する
   (e(2)=9 ≥ 10 → t ≤ 9 は常に below)。11×11 (t=10, w=11 → v=9,
   e(9)=79 ≥ 10) では (1,1,4) は below 確定。枝刈りへの接続は長期レーンへ。
# DIAG-VERTEX-M2MOD4 kit (2026-12-15 1809z)

m ≡ 2 (mod 4), m ≥ 6 の diagonal族 L_m = Z⁴ + (1/m)Z·δ の
Voronoi頂点構造定理（K2412）の機械検証キット。

## 検証する定理（手証明はK2412 item本文）

直交 (b,t)-座標（b₁ = π(e₁+e₂), b₂ = π(e₁+e₃), b₃ = π(e₁+e₄),
u = δ/2, h = 1/m）において:

- **(R)** rel(L_m) = {±(e_i^b, 0)} (6) ∪ {±(½s, ±h)} (16) ∪ {±(0, 2h)} (2) = 24個
- **(V)** V(L_m) = {|b_i| ≤ ½} ∩ {|t| ≤ h} ∩ {|b|₁ + 2h|t| ≤ ¾ + h²}
- **(X)** 頂点はちょうど72個: Type A (24) t=0, b = perm(±½, ±(¼+h²), 0)・
  Type B (48) t=±h, b = perm(±½, 0, ±(¼−h²))
- **(I)** iso-vertex: 全頂点が norm² = 5/16 + h²/2 + h⁴
  ⟹ **rho²(L_m) = (5m⁴+8m²+16)/16m⁴**（K2405予想の全称証明）
- **(F)** f-vector = [72, 156, 108, 24]（Euler 0）
- **(D)** 全Delaunay胞は6点: Type A（線分+正方形）/ Type B（正方形+2頂点）
  ともに facet 構造 = 2正四角錐 + 4四面体（f = (6,13,13,6)）

## 手法（census機械部品に依存しない独立計算）

- 純JS・依存なし・決定論的（乱数なし・非決定フィールドなし）・
  BigInt有理数による厳密計算・整数Cramer。
- L_m membership は ambient 直接法: x ∈ L_m ⟺ m·x ∈ Z⁴ かつ全座標が
  mod m で合同（fiber解析に依らない堅牢な判定）。
- rel列挙: window |v|² ≤ 3.2（部分格子 Z³×2hZ の被覆半径 ¾+h² から
  4rho² ≤ 3+4h² < 3.2）→ 2L-coset分割（16バケット・keyは
  (Z/4)⁴の剛体標準形）→ 厳密coset最小性（K2405 Lemma A1）→
  空直径球判定（empty-diameter-sphere criterion）。
- 頂点列挙: rel 24ベクトルの C(24,4) = 10626 個の4平面組の厳密解
  （Cramer）→ 全24制約の充足判定 → dedup。頂点の完全性は
  「4次元polytopeの頂点はrank 4のactive平面組を持つ」による。
- f2 は co-active頂点集合のaffine次元、f1 は中点のactive-rank
  テスト（独立計算）。
- on-set: 各頂点から距離² = rho² の格子点（window内完全）。
- Delaunay胞facet: 6点のsupporting hyperplane 全列挙
  （affrank-3の4部分集合 → sided → 平面上点集合）が予測6facetと一致。
- pin: K2405/K2406 census（Z4d m ∈ {6,10,14,18,22}）の
  relevant_set（ambient整数ベクトル・24個）・rho2・f_vector と
  分数/集合で一致確認。m=26 はcensus範囲外の追加検証。

## 実行方法

```
node --no-warnings scripts/diag_vertex_m2.js
```

（--no-warnings はサンドボックスnodeのUNDICI実験的警告抑制。
計算への影響なし。終了コード 0 = 全checks通過。）

## 結果

- m ∈ {6, 10, 14, 18, 22, 26}: rel=24・頂点72（Type A 24 + Type B 48）・
  iso-vertex・rho2 = 53/162, 397/1250, 1513/4802, 4121/13122,
  9181/29282, 17893/57122・f = [72,156,108,24]・on-set 6点・
  Delaunay胞facet 2正四角錐+4四面体。
- **checks=124 failures=0**・3回実行 byte-identical
  （JSON sha256 45cd4e11…・stdout sha256 361a454a…・stderr空）。
- rho2・f_vector・relevant_set は census pin と厳密一致
  （m ∈ {6,10,14,18,22}）。m=26 は定理の予測値
  rho² = 17893/57122（census範囲外の新規値）。

## ファイル

- `scripts/diag_vertex_m2.js` — 検証器本体
- `output/diagvertexm2-log.json` — 正本ログ（checks/failures・per-m結果・
  rel (b,t)表現・頂点 (b,t)表現）
- `output/run{1,2,3}.{log,err}` — 3回実行のstdout/stderr
- `MANIFEST-sha256` — sha256 manifest

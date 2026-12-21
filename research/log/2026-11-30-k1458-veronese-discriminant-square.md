# 2026-11-30 K1458 — Pentagon 像の Veronese 行列式 = 判別式の2乗 (par5: Δ₅² / mixed: Δ₄² / 7×7系: Δ₅, det6=det7²)

## 経緯

- K1457 残務 (c)「par5 det6 = Δ₅×非定数対称因子の因子同定」を最有力と
  して着手。記号 GF(2) 多変数 engine で det Veronese(N, w(a..e)) を
  直接展開したところ、両辺 120 単項式の完全一致で det = Δ₅² が確定
  (斉次 20 次・各変数指数 ≤ 8・精確除商は商 Δ₅・剰余 0)。
- 同じ手法で mixed 6×6 = Δ₄² = R(σ)² (24 項・12 次) が記号恒等式と
  して確定し、K1457 V3 (GF(16) multiset 全件) を全称昇格。u 点 4×4 系
  (列 X²,Z²,XY,XZ) は Δ₄·σ₃ (24 項・9 次) というボーナス恒等式。
- K1457 の 7×7 係数比較系 (u₁..u₅,α,β) の行列式が Δ₅ (120 項・10 次)
  で、det6 = det7² も記号恒等式として確定 (K1457 V4 数値の全称昇格)。
- 有限層: 数値 det6 は par5 14,424 / mixed 42,850 非零 hexagon で閉形式
  と一致 (q=8,16,32 全件 + q=32,64,128 標本)。一般 conic+nucleus
  machinery の校準 15,134 件で K1454/K1457 閉形式を全再現。
- monomial hyperoval 拡張: 妥当性表を完全列挙で確定 (q=16 は d=2 のみ、
  q=64 は d=32 のみ、q=128 は d=4,6,8,16,32,64 全部有効)、有効 (q,d)
  の大規模標本で 6 pentagon 点 distinct の 6-subset は全て 6-arc かつ
  det6≠0。観察層として明示し、全称主張はしない。

## verify engine のバグ (開示)

- 独立実装 verify_k1458.py の esym2 が次数空間の次元を
  len(多項式 dict)=項数 と誤認し、zip が指数 tuple を 1 変数に切り詰め、
  det6 = Δ₅·(abcde)² という誤った記号結果を返していた。数値層の
  14,424 件 det との交叉評価で検出し、指数 tuple 長からの次元取得に
  修正。修正後 6/6 ALL_OK。

## 検証

- probe_k1458.py 14/14 PASS (~25s)、verify_k1458.py 6/6 ALL_OK (~22s)、
  fresh_run.sh で両方 ~48s。2 走 byte 同一
  (probe out sha256 5becf9a1…, verify out b6db0768…)。
- 第2既約 modulus 群 (x³+x²+1, x⁴+x³+1, x⁵+x³+1, x⁶+x³+1, x⁷+x³+1)、
  q×q 乗法表、Leibniz/最終行展開、tangent 交点 nucleus、RREF rank。

## 残務 (次回候補)

1. monomial hyperoval 内の pentagon 像の全称化 (定理A の monomial 版):
   w-map の閉形式がないため、tangent/nucleus machinery からの
   導出が必要。妥当性表の d-q 片側拘束 (q=16 のみ d=2 等) の理由の
   一般命題化を含む (K1459)。
2. δ 塔第 2 段: 第 1 iterate W (H 内 6-arc・conic 非内接) の pentagon
   像は一般に H を離れる。その時の det6 の零点構造の実験。
3. LS/monomial (K1453) 内の conic 非内接 (K1457 related note の開放)。

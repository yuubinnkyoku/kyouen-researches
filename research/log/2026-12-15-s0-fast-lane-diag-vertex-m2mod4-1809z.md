# 2026-12-15 s0 fast-lane: diag-vertex-m2mod4-1809z (K2412)

## 概要

同日fast-laneの第2成果。K2407次課題(a)＝K2405次課題(b)の
m≡2(4)側として、**m ≡ 2 (mod 4), m ≥ 6 の diagonal族 L_m の
Voronoi頂点構造を完全決定**した。K2412 DIAG-VERTEX-M2MOD4 として出版（番号は暫定K2411で構築・push直前スキャンでK2411が並走レーンTSMI-XRESに取得されたためK2412へ再採番）。

## 数学的成果（K2412 item本文参照）

- 定理R: rel(L_m) = {±(e_i^b,0)} ∪ {±(½s,±h)} ∪ {±(0,2h)} = 24個。
  包含は K2405 Lemma A1（手証明済み）+ 16 coset 最小計算、
  逆包含は空直径球判定のタイプ別場合分け（3ケース）で手証明。
  **K2405 Theorem A の逆包含（一般m側）を ≡2(4) クラスで補完**。
- 定理V: V(L_m) = {|b_i|≤½} ∩ {|t|≤h} ∩ {|b|₁+2h|t|≤¾+h²}
  （box ∩ slab ∩ L1錐の閉形式）。
- 定理X: 頂点72個 = Type A 24（t=0, perm(±½,±(¼+h²),0)）+
  Type B 48（t=±h, perm(±½,0,±(¼−h²))）。スライス解析
  （0<|t|<h に頂点なし・t=0/±h スライスの菱形頂点）で完全列挙。
- 系: iso-vertex（恒等式 (¼+h²)²=(¼−h²)²+h²）により
  **rho² = (5m⁴+8m²+16)/16m⁴ を全称証明**（K2405予想→定理）。
  pin: 53/162, 397/1250, 1513/4802, 4121/13122, 9181/29282。
  m=26 は新規値 17893/57122。
- Delaunay胞: 全6点・Type A（線分+正方形）/Type B（正方形+2頂点）、
  facet はともに2正四角錐+4四面体（f=(6,13,13,6)・census胞型と整合）。
- f(V) = [72,156,108,24]: f0・f3 は手証明、f1・f2 は独立計算
  （f2 = co-active頂点affine次元、f1 = 中点rank-3テスト）+census pin。

## kit検証状況（diag-vertex-m2mod4-1809z-20261215）

- census機械部品不使用の独立列挙検証器。純JS・依存なし・決定論的
  （乱数なし・JSONに非決定フィールドなし）・BigInt Frac厳密有理数・
  整数Cramer。membership は ambient 直接法（m·x ∈ Z⁴・mod m 合同）。
- m ∈ {6,10,14,18,22,26}。rel 24（window |v|²≤3.2 → 16 coset →
  厳密coset最小 → 空直径球）→ Theorem A 閉形式・census relevant_set
  pin と一致。C(24,4)=10626 全列挙で頂点72・Type A/B 閉形式一致・
  rank 4。iso・rho² pin・f-vector 独立計算・on-set 6点・Delaunay
  facet 全列挙（supporting hyperplane）= 予測6個。
- **checks=124 failures=0**・3回 byte-identical
  （JSON sha256 45cd4e11…・stdout sha256 361a454a…・stderr空）。
- check.py/build.py 未実行（repo checkoutなし・fast-lane慣例・開示）。

## 失敗・教訓（開発中）

- 初回2種のバグ: (1) β候補（½s+a）の重複で W に重複ベクトルが入り
  on-set サイズが7になる（vkey dedupe で解決）。(2) Delaunay胞の
  「共面4部分集合」判定: R⁴では4点は常にaffrank ≤ 3 で自明に真。
  supporting hyperplane 全列挙（affrank-3 の4組 → sided →
  平面上点集合の同一視）に設計変更。いずれも checks の失敗として
  即検出され、修正後に全通過。
- Cramer解で y = 2x を解いていることを失念しかける（x = y/2 を忘れる
  と頂点座標が2倍になり予測一致で即検出）。
- K2405 censusログ（70KB）は get_file_contents の resource.text から
  取得可能（placeholder に騙されない）。

## 次回への引き継ぎ

- K2412次課題(a)-(d): 奇数mの4相頂点解析（rel 30・頂点120・非対称
  制約・rho² = (5m⁴+6m²+5)/16m⁴ の全称証明が目標）・f1/f2軌道計数の
  手証明・A1の(b,t)再証明（独立第2証明化）・D4d族への適用。
- 奇数mの予備解析（本セッションの思考内で一部進行）: rel(odd) の
  (b,t) 予測 = {±(0,2h)} ∪ {±(½s_even, ±h/2)} ∪ {±(e_i^b, ±h)}
  （e_i型は τ = ½−2g/m、g ∈ {⌊m/4⌋,⌈m/4⌉} で m≡1(4) は
  {h/2,−3h/2}、m≡3(4) は {3h/2,−h/2}）。制約は
  |b·s ± hτ| ≤ ¾+h²/4 と |b·s ∓ 3hτ| ≤ ¾+9h²/4 の非対称ペア
  （±τ対称でない点が m≡2(4) との本質的差）。τ=0 スライス頂点
  (½+h²/2, ¼−h²/4, 0) で rho² 公式と一致確認済み（m=3: 29/81）。
  頂点120の構造は未解明（0<|τ|<h からの寄与か非対称頂点か）。
- 並走注意: K2405(1658z)・K2406(1703z)・K2407(1740z)・K2408-2410
  (TSMI系・長期レーン)・K2460/2461(ホモロジー系)・K2412(本回・TSMI-XRESのK2411は並走レーンが17:56に出版済み)。
  K2413以降はpush直前にコミットログで確認。

# diag-d4d-orth-1853z-20261215: D4d_m = D4 + Z(1/m)δ の relevant vectors・Voronoi構造の厳密決定

## 対象

D4d_m := D4 + Z·(1/m)δ, δ=(1,1,1,1), m≥2（K2405 次課題(c) = K2412 次課題(d)）。
D4 = {x ∈ Z^4 : x·δ ≡ 0 (mod 2)}（和が偶数な整数ベクトル）。index [Z^4 : D4d_m] = m。

## スコープの区別（重要）

1. **全称手証明（本kit機械検証の対象外、item本文で証明）**
   - 定理E: m 偶数のとき D4d_m = Zb1 ⊕ Zb2 ⊕ Zb3 ⊕ Z(1/m)δ（直交直和）,
     b1=(1/2,1/2,-1/2,-1/2), b2=(1/2,-1/2,1/2,-1/2), b3=(1/2,-1/2,-1/2,1/2)。
     b_i = d_i + u, u = (m/2)(1/m)δ ∈ Z(1/m)δ。包含と covolume 一致 (det=2/m) による。
   - 系: m 偶数なら rel = {±b_i} ∪ {±(1/m)δ}（8本）, rho² = 3/4 + 1/m²。
    積構造から V = [−½,½]³_b × [−1/m,1/m]_δ（4-box）, f = (16,32,24,8)（cube×interval の積f-vector）,
    ach = {1,2,4,8,16}（kit慣例・census慣例では {2,4,8,16}, 因子achの積で全称）,
    Delaunay胞 = 4-box×16 も全称導出される。D4d_2 ≅ Z⁴（{b1,b2,b3,δ/2} は正規直交基底・det=1）。
   - 「D4d_m が D4 の直交直和因子に分ける ⟺ m 偶数」: 奇数 m では rel に混合符号根 ±(e_i−e_j) が残るため直交分解は不可能。
2. **per-lattice 機械検証（本kitが行うこと）**: 有限個の m に対し、完全 window による relevant vectors の全列挙と、
   予測集合（手で導いた閉形式）との一致、Voronoi 頂点・f-vector・on-set・Delaunay 胞体の厳密計算。
   **これは全称定理ではなく、特定 m に対する完全列挙による確認である。**
3. **open**: 奇数 m の ach（achievable on-set sizes）の全決定。本kitは witnesses {1,2,4,5,8} の発見のみ（下界）。

## 手法（厳密性）

- 純 JavaScript (node)、決定論的、float 不使用。全数値は BigInt 分数 (Frac)。
- relevant 判定: 完全 window |v|² ≤ 4（rho²(D4)=1 なので relevant v は |v|² ≤ 4·rho² ≤ 4 に落ちる。
  D4d_m ⊃ D4 かつ rho² ≤ rho²(D4) = 1 は包含による単調性から正当化）。window 内で
  v ∉ 2L かつ「閉直径球 B(v/2, |v|/2) ∩ L = {0, v}」を厳密に判定（relevant の定義そのもの）。
- Voronoi 頂点: relevant 4本ごとの連立一次方程式の厳密解 (C(rel,4) 全列挙)、アフィン次元・ノルム検査。
- f-vector: 部分集合閉包法（頂点の on-set の共通部分が張る face を全部分集合について列挙）。
- Delaunay 胞体: facet 列挙 + 各 facet の外接球中心の on-set サイズ。
- 「D4d_m が（自明でない2因子以上の）直交直積に分解する ⟺ m 偶」: 偶数 m は4重 rank-1 直積
  （orthSplits が各 m で64個の分割を検出・正の対照）。奇数 m は rel の非自明な直交分割が存在しない
  （全ペア (v,w) 列挙・機械検証、m∈{3,5,7,9,11,13} で 0 splits）。手証明: 奇数 m では
  (1,1,0,0) ∈ D4 の対角成分 k=m/2 が非整数となり Z(1/m)δ 因子への分裂が不可能。
- 自己検証: 268 checks、failures>0 で exit 1。実行3回 byte-identical（run1/2/3.log 同一 md5）。
- 11×11 空盤は UNKNOWN のまま（本kitは格子の幾何のみ、ゲーム盤面の探索はしない）。
- verdicts は不使用（本kitは verdict を消費・生成しない）。

## 主な出力（output/log.json）

- 偶数 m ∈ {2,4,6,8,10,12,16,20,24,32,48,64}: rel=8, rho²=3/4+1/m², f=(16,32,24,8),
  Delaunay 4-box, onset_hist {2:8, 4:24, 8:32, 16:16}, ach witnesses {2,4,8,16}。
  D4d_2 ≅ Z^4（det=1, rel=±e_i 型）。
- 奇数 m ∈ {3,5,7,9,11,13}: rel=26 = {±(1/m)δ} ∪ {12本 ±(e_i−e_j)} ∪ {12本 ±((m−1)/(2m)δ − (e_i+e_j))},
  56 頂点・5型 (t1..t5), rho² = (3m²+1)/(4m²) = 3/4 + 1/(4m²)（t1+t2 の16 iso 頂点）,
  f=(56,144,114,26), Delaunay: 40 単体 (5,10,10,5) + 16 交叉多面体 (8,24,32,16),
  頂点 on-set sizes {5:40, 8:16}, ach witnesses {1,2,4,5,8}。
- W-map（Hitchhiker 型簡約）: y = x − ((m−1)/(4m))(x·δ)δ, |x|² = |y|² + ((m²−1)/4)(y·δ)²,
  制約 |y_i+y_j| ≤ (m²+1)/(2m²), |y_i−y_j| ≤ 1, |y·δ| ≤ 2/m²。全機械確認済み。

## ファイル

- `scripts/diag_d4d_orth.js`: 本体（自己sha256付き）。`node scripts/diag_d4d_orth.js` で再現。
- `output/log.json`: 全データ。`output/run{1,2,3}.{log,err}`: 3回実行のログ（stdout は3回とも
  byte-identical・sha256一致。stderr は実行環境由来の node [UNDICI-EHPA] 実験的警告のみで
  スクリプト由来のエラー出力はない）。
- `MANIFEST-sha256`: 全ファイルの sha256。

## 開示

- repo の check.py / build.py は未実行（fast-lane 慣例に従い開示）。

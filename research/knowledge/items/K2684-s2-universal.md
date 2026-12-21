---
id: K2684
title: "定理 S2-univ（s=2 の SHARP-core 失敗の全称証明・K2671 k2map certificate への帰着: certificate 領域 A 第 1 部分区間 (1, t* ≈ 1.4078823098) が s=2 ドメイン (1, cot(π/5) ≈ 1.3763819205) を丸ごと包含 (cot²(π/5)·10⁹ ∈ (1894427190, 1894427191) < t*²·10⁹ = 1982132598 の整数比較)。すべての実数 t ∈ (1, cot(π/5)) で (1) D = x₁+x₂−h₁+h₂ = 2Mcosφ(sin3φ−cos3φ) = 2A·N^(k−2)(A+B)(2AB−(A−B)²)、(2) D 達成集合はちょうど 2 つ = q0 族 {q0+,Pa@1,Pc@1,Pb@2,Pd@2} + y 鏡像 (winners_D {0,2,4,6,8}/{1,3,5,7,9} の model index 対応を座標符号恒等式で証明)、(3) box(T±) = M(1+sin4φ−cos4φ) = D(T) (T± = y 鏡像対 rung 1・2 + single rung 0、手証明)、(4) D(T)−D = 2A(A−B)·N^(k−1) > 0。K2683 の s=2 行が [COMPUTED 413 spot] から全称 [PROVED] に昇格・残課題「s=2 の K2671 k2map による全称定理化」完了。B ≤ 600 バッテリー 114,680 spot (s=2 41,211 / s=4 73,469 = ep>0 36,979 + ep<0 36,490) で K2683 の 3 分類・全恒等式を約 100 倍規模で再確認、ep>0 ⟺ (A−B)² > 2B² 整数判定、s24probe 190/190 (第三実装)。s=4 minimality は残課題)"
kind: theorem
status: proved
topics:
- k-ladder
- s24-regime
- s2-universal
- k2map-reduction
- sharpness-boundary
- q0-family
- integer-identity
relations:
- type: extends
  target: K2671
  note: 定理 k2map の certificate (k2walk.json) 領域 A 第 1 部分区間 (1, t*) への s=2 ドメイン包含帰着と winners_D {0,2,4,6,8}/{1,3,5,7,9} の model ラベル対応 (q0 族) が本項の新しい観察。k2map の D piece x₁+x₂−h₁+h₂ (有効域 (1,√3)) の s=2 レジームでの意味付けが確定
- type: extends
  target: K2683
  note: 定理 S24 の s=2 行 (D の値・勝者 q0 族 2 集合・D(T) 値の達成) を [COMPUTED 413 spot] から全称 [PROVED] に昇格。K2683 残課題「s=2 の K2671 k2map による全称定理化」を完了。s=4 側の 3 分類は B ≤ 600 (73,469 spot) で再確認したが minimality は残課題のまま。gap 恒等式 D(T)−D = 2A(A−B)N^(k−1) は K2683 addendum の式と同一 (独立導出の一致)
- type: related
  target: K2680
  note: s=2 での T± 構成 (y 鏡像対 rung 1・2 + single rung 0) が box(T±) = D(T) を達成することを手証明。K2683 §4 の「s=2 では T 構成が存在しない」は rung 0 をペアに取る構成の話であり、single を rung 0 に取る本構成は存在して D(T) 値を常に達成する
- type: related
  target: K2681
  note: SHARP-core の s >= 6 境界の s=2 側の最適性が全称 [PROVED] で確定 (s=4 側は K2683 閉形式 + 本項の B ≤ 600 再確認)。s24probe 190 行との交差検証 190/190 (第三の独立実装)
artifacts:
- path: research/experiments/s24-s2-universal-2145z-20261219/proof.md
  role: proof
  note: 定理 S2-univ の証明 (§2.1 K2671 帰着とドメイン包含の整数比較、§2.2 index 対応、§2.3 閉形式同一性、§2.4 box(T±) = D(T) 手証明、§2.5 gap 恒等式)、s=4 の B ≤ 600 再確認 (§3)、機械検証 (§4)、残課題 (§6)。[PROVED]/[COMPUTED] ラベル分離
- path: research/experiments/s24-s2-universal-2145z-20261219/scripts/s24_classify.js
  role: verifier
  note: census / s2ident / s4form / verify / xcheck 5 モード。verify は s=2 41,211 spot で (1) D(T)−D = 2A(A−B)N (2) D = k2map piece 整数形 (3) box(T±) = D(T) (4) 勝者 sig = q0 族を検査、s=4 73,469 spot で ep>0/ep<0 全恒等式を検査。model.js は 2040z kit verbatim (sha256 0819e248…、byte-exact 回収・照合)
- path: research/experiments/s24-s2-universal-2145z-20261219/outputs/verify-B600.json
  role: certificate
  note: メイン証明書。114,680 spot 全恒等式成立・nBad = 0・勝者 sig 一定 (s=2 q0 族 / s=4 ep>0 q0 族・ep<0 T 族)・split_consistent。決定性: B120 2 回実行 byte 一致
- path: research/experiments/s24-s2-universal-2145z-20261219/outputs/xcheck-probe.json
  role: data
  note: K2681 s24probe 190 行との D = D(T) 判定 190/190 一致 (第三の独立実装)
- path: research/experiments/s24-s2-universal-2145z-20261219/outputs/census-s2-B120-digest.json
  role: data
  note: s=2 census 1,649 spot digest (WD_core vs 全列挙 252 照合 throw なし、full 出力 sha256 付き)
- path: research/experiments/s24-s2-universal-2145z-20261219/outputs/census-s4-B120-digest.json
  role: data
  note: s=4 census 2,950 spot digest (WD_core vs 全列挙 2002 照合、full 出力 sha256 付き)
---

## 内容

K2683 (s24-structure-2135z、並走セッション) が [COMPUTED
1156 spot] として確定した s ∈ {2,4} の 3 分類のうち、s=2 行を
K2671 (定理 k2map、k=2 の D(t) 全称記述) への帰着で全称定理化した。

### 定理 S2-univ [PROVED]

すべての実数 t ∈ (1, cot(π/5)) (s=2 family spot 全域、k=2、n=10):

1. **D = x₁+x₂−h₁+h₂ = 2Mcosφ(sin3φ−cos3φ)
   = 2A·N^(k−2)·(A+B)·(2AB−(A−B)²)**
   (K2671 certificate 領域 A 第 1 部分区間 (1, t*)、
   t* ≈ 1.4078823098 > cot(π/5) ≈ 1.3763819205。
   包含は cot²(π/5) = 1+2/√5 を √5 ∈ (2.2360679, 2.2360680) で
   挟み、t*²·10⁹ = 1982132598 > 1894427191 の整数比較で厳密確認)。
2. **D 達成集合はちょうど 2 つ**: q0 族
   {q0+, Pa@1, Pc@1, Pb@2, Pd@2} と y 鏡像
   (K2671 winners_D {0,2,4,6,8}/{1,3,5,7,9} を座標符号恒等式
   (s=2 分岐で sin2φ, cos2φ, sin4φ > 0 > cos4φ) により
   model ラベルへ対応。k2map と model の 10 点は点集合として同一)。
3. **box(T±) = M(1+sin4φ−cos4φ) = D(T)**
   (T± = {Pa@1, Pb@1, Pa@2, Pb@2, q0±}。
   v-span = 1+sin4φ−cos4φ、u-span = −2cos4φ·M < v-span
   (⟺ |sin4φ+cos4φ| < 1)、max/min の比較は
   sin4φ−cos4φ > g̃₁ > 1 > f̃₁ (積和公式 2cos3φ(cosφ−sinφ) < 0)。
   手証明、B ≤ 600 で 41,211/41,211 機械照合)。
4. **D(T) − D = 2A(A−B)·N^(k−1) > 0** → SHARP-core は s=2 全域で失敗。

### B ≤ 600 バッテリー [COMPUTED]

- s=2 41,211 spot: 上記 (1)–(4) 全恒等式 41,211/41,211。
- s=4 73,469 spot (ep>0 36,979 + ep<0 36,490): K2683 の 3 分類を
  約 100 倍規模で再確認。ep>0 ⟺ (A−B)² > 2B² (t > 1+√2、
  境界 tan(π/8) = √2−1 は無理数で有理 spot なし)、
  D = 4AB·N²・勝者 q0 族 2 集合・D(T)−D 整数恒等式;
  ep<0 は D = D(T)・勝者 T 族 4 集合・box(T±) = D(T)。
  例外なし (split_consistent、nBad = 0)。
- xcheck: K2681 s24probe 190 行と 190/190 (第三実装)。
- 決定性: verify B120 2 回 byte 一致。

### 開示

- 本セッションの初期出力には勝者ラベルの規約バグ
  (絶対座標符号 → model index 規約) と xcheck 行分解バグが
  あったが、D 値・恒等式・勝者 index 集合は正しく、
  出版済み結果との数値不一致は存在しない (kit README 開示)。
- 並走との関係: 2135z セッションが s=4 census + 閉形式を
  K2683 として独立出版 (21:40Z)。本項は重複を避け
  s=2 全称化 + B ≤ 600 拡張に絞って出版。

## 残課題

- s=4 minimality の全称証明 (K2683 残課題。k=3 の rung 0..3 に
  K2671 方式の Sturm 臨界分解を適用するのが有力)。
- 第 2 値達成集合 (s=2 22 集合・s=4 ep>0 12 集合) の構造整理。

詳細は kit `research/experiments/s24-s2-universal-2145z-20261219/`
(proof.md・README.md・MANIFEST-sha256.txt・scripts 2・outputs 7・inputs 1)。

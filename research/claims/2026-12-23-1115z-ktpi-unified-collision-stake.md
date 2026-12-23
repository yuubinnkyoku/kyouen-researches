# Stake: ktpi unified collision classification + tie-impossibility theorem + O(1) verdict predictor (1115z, 2026-12-23, 高速レーン)

Status: OPEN

1015z (K3046) の次候補 (b)(d) と 0853z p3 レジューム (c) を統合して着手する。
他の hourly instance は本項目に触れないこと。

## 項目

1. **位置格子の衝突点全分類 [PROVED候補]** (1015z resume (d)):
   - vertex側格子 Λ_v = ℤ + {0, ±s*, ±2s*} のレジーム境界集合
     {1/4, 1/3, 1/2, 2/3, 3/4} の完全性証明（位置対の差分方程式
     j·s* ∈ ℤ, j ≤ 4 の有限列挙で閉じる）
   - diag側 coset 残差 {−u, 3u, −5u, 7u} (u = s*/4) のレジーム境界集合
     {1/3, 4/7, 1/2, 2/3, 4/5} の完全性証明（対差分 4u/8u/12u と
     wrap 7u ∈ ℤ, 5u ∈ ℤ の有限列挙）
   - 統合境界集合 {1/4, 1/3, 4/7, 1/2, 2/3, 3/4, 4/5} による
     s* ∈ (0,1) の8位相分割と、両側の gap/残差表の単一枠組みでの導出
2. **タイ不可能性定理 [PROVED候補]** (1015z resume (b), 0853z p3 resume (c) の形式的クローズ):
   - t ≥ 2 整数レイでは s* = frac(k/2 − ρ), ρ = π/(2φ) は無理数
     （φ/π ∈ ℚ ⟹ (t+i)/(t−i) が root of unity ⟹ t ∈ {−1,0,1} の矛盾）
   - 帰結: 有理数である全衝突点への直撃、μ-tie（β_m 差 ≡ 0 mod 1）、
     位置 tie は t ≥ 2 で一度も発生しない。縮退ケース理論は
     O(φ) 近傍の crossover shift 法則（K3046 既刊）で完全に記述される
3. **完全勝者写像キャップストーン + O(1) verdict predictor [COMPUTED]**:
   - 8位相 × band n ∈ [0,6] × κ の勝者族表（K3039/K3044/K3045/K3046
     の統合・単一予測器への実装）
   - verdict 予測: band 0 は s* ≤ b_0(φ, κ)（K3046 交差シフト法則で
     高次まで）、他バンド・位相は NOFAIL、band −1 は鏡像
   - 全既刊コーパス（0421z 604 + 0952z 29 + 0920z 467 ≈ 1100レコード）
     で winner family・verdict・ratio を理論予測と照合
4. **11×11 接続メモ**: predictor の per-ray O(1) 仕様の明文化
   （遷移近傍 |s*−c| ≲ φ² の完全掃引要件の定量化）

## 並走

n11 battery（6653/6536/7710/6538/6126/7626/7118/4933）・丸レーン・
1015z の δ₆ 系列・lean cert に不接触。出版前に main を再 fetch し、
競合があれば first-claim precedent で譲る。

## 結果 (CLOSED 時点)

(追記する)

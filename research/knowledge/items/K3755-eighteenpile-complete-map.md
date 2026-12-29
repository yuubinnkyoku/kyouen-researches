---
id: K3755
title: 18パイル族 (n,1^17) j=16 完全閉形式地図 (定理X): 例外 112 = FAM 72 + CROW 36 + SATB 4 + STEP0 0、B=n+17+[n偶]・帯 {2,..,35}∖{1mod4}・プラトー Zeros/Ones(n−18)・階段 8 段・安定化 w≥n+34、シグネチャ 354 飽和
kind: theorem
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - eighteen-pile-family
  - line-family-reference-rows
  - complete-closed-form-map
aliases:
  - eighteen-pile family complete map
  - Theorem X
  - X map j=16
relations:
  - type: extends
    target: K3752
  - type: extends
    target: K3754
  - type: related
    target: K3750
  - type: related
    target: K3753
artifacts:
  - research/experiments/cm7-eighteenpile-0525z-20261229/Xmap.py
  - research/experiments/cm7-eighteenpile-0525z-20261229/emit_xmap.py
  - research/experiments/cm7-eighteenpile-0525z-20261229/verify_xmap.py
  - research/experiments/cm7-eighteenpile-0525z-20261229/output/verify_xmap.txt
  - research/experiments/cm7-eighteenpile-0525z-20261229/output/verify_xidentity.txt
  - research/experiments/cm7-eighteenpile-0525z-20261229/output/verify_xsat.txt
  - research/experiments/cm7-eighteenpile-0525z-20261229/output/verify_xextra.txt
  - research/experiments/cm7-eighteenpile-0525z-20261229/output/verify_xstab.txt
experiment: research/experiments/cm7-eighteenpile-0525z-20261229/
---

# K3755: 18パイル族 (n,1^17) j=16 完全閉形式地図

**スコープ**: pinned engine model 447f639d のセマンティクス内の有限族価値命題
(j=16)。塔 (n,1^{j+1}) の j=16 ステップ。j≥17 への拡張は予想 (未証明)。
11×11 空盤は管轄外 (UNKNOWN 不変)。

## 主張 (定理X)

X_w(n,y) = H(y+w, (n,1^17), y) (対角座標 w=R−z) は次の完全閉形式で
表される (c = [n偶]・B(n) = n+17+c・R = y+w・SAT(B') = 2[R奇] if R<B' else c):

1. **(A) SAT 則**: w≤0 または w ∈ 帯 {2,3,4}∪({6..35}∖{1mod4})
   → SAT(B(n))。2j+3=35≡3(4) は帯入り (j偶パリティ則どおり)。
2. **(B) 特殊 1mod4**: w ∈ {1,5,9,13,17,21,25,29,33} (9 元素・j=15 と同集合):
   n偶 → C(1)・n奇 → Ones(n+17−4i, 0) (i=(w−1)/4・k<0 は C(0) に縮退)。
3. **(E) プラトー/階段 (n偶・Zeros 型・奇数 w)**: w≥37 奇数:
   37≤w≤n+17 → Zeros(n−18,1)・w=n+19+2s (s=0..7) → Zeros(n−20−2s,1)・
   それ以外 → C(1)。**プラトー k = n−2⌈(j+1)/2⌉ = n−18**。
4. **(F) (n奇・Ones 型・偶数 w)**: w≥36 偶数:
   36≤w≤n+17 → Ones(n−18,0)・w=n+19+2s → Ones(n−20−2s,0)・
   それ以外 → C(0)。**階段は 8 段** (⌊(j+1)/2⌋=8)。
5. **安定化**: w≥n+2j+2=n+34 → c=[n偶]。
6. **例外 112 行 (すべて n≤15)**: FAM 72 + CROW 36 + SATB 4 + STEP0 0。
   - FAM: w≡n(4) [j偶]・2n+1≤w≤35・2k+w=36+[n奇]−2[n≡0,3(4)]・
     Zeros(k,1) (n偶) / Ones(k,0) (n奇)
   - CROW: w≡n+2(4) [j偶]・w≥2n・C([n偶]) (可視行のみ・
     k=0 特殊行 (3,21),(7,25),(11,29),(15,33) を含む)
   - SATB: (3,5),(7,13),(11,21),(15,29): n≡3(4)・w=2n−1<B(n) → SAT(B(n))
   - STEP0: j偶で不出現 (k=0 特殊行は CROW 残差に載る・j=14 と同じ機構)

## 検証 (kit output/・全 BAD=0)

| チェック | 規模 | 窓 |
|---|---|---|
| アンカー (engine 直接) | 110,594 cells | n≤22, −8≤w≤74, y≤60 |
| 恒等式 + シグネチャ | 192,338 pts | 4 段窓 (n≤10..22)・シグネチャ 354 |
| エスカレーション | 1,797,690 pts | n≤26,30,34,38,42・シグネチャ 354 のまま (+0 が 5 窓連続) |
| ランダムスポット | 2,980 点 | n≤40, −10≤w≤100, y≤100 |
| オートマトン再帰 | 55,044 cells | n≤12, −6≤w≤41, y≤95 |
| 安定化 | 13,530 cells | n≤22, w=n+34..n+48, y≤40 |
| 階段 | 3,075 cells | n=18..22, w=n+19..n+33, y≤40 |
| 例外 112 行 | 全行 engine-assert | 生成は emit_xmap.py (機械生成・手転写ゼロ) |

恒等式は W (K3752・証明済み) を onepile 子として使用:
X(w,n,y) = mex(X(w−1,n−1,y) ∪ W(w−2,n,y+1) ∪ 1⊕X(w,n,y−1))。

## 意義

- 塔の完全地図が j=13..16 の 4 ステップ連続で確立。メタ公式
  (B_j・帯・特殊集合・プラトー k=n−2⌈(j+1)/2⌉・階段数 ⌊(j+1)/2⌋・
  安定化 n+2j+2) が j=16 ですべて成立。
- 例外数 112 が K3754 準多項式 count(16)=j(3j+8)/8 (j≡0(4)) の
  最初の未検証点で正確に成立 (K3756 で条項別も検証)。
- j パリティ依存構造 3 つ (2j+3 帰属・STEP0 出現・階段の向き) が
  偶側 2 点目 (j=14,16) で再確認。

## エピステミック定型

本項は pinned engine model 447f639d 内の有限族 (j=16) の価値命題。
飽和有限事例検証 (アンカー+恒等式+エスカレーション+シグネチャ飽和)
に基づく証明形式は K3750/K3752 と同一。j≥17 への拡張は予想 (未証明)。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。
adoption-pending scratch。WIN/LOSS 判定は chain-owner 専権。
check.py / build.py 未実行 (PC 到達不可・scheduled task)。

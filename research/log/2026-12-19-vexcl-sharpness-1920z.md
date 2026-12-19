# 2026-12-19 1920z (fast lane s11): V-EXCL 鋭敏性 — β 座標・法則 LAW・系 DENSITY・予想 SHARP

## セッション概要

K2678 (1845z) の winner-is-TT 無条件証明 (V-EXCL) の直後、その
鋭敏性 (inf minV/D は 1 に迫れるか) に着手した。
kit: `research/experiments/vexcl-sharpness-1920z-20261219/`、
K2679、claim `2026-12-19-1920z-vexcl-sharpness-claim.md`。
K2678 の補題 SPEC・TOP3 を前提に、β 座標
(β_r = dist(2rφ, π/2+πℤ)) を導入して family spot の top-3 を
厳密特定し、gap の閉形式法則を導出・機械照合した。

## 主成果

1. **[PROVED] 恒等式 β**: β_r = π/2 − ε_r = dist(2rφ, π/2+πℤ)、
   X_r = M cos β_r、h_r = M sin β_r、ψ 順序 = β 逆順序。
   (dist(x,πℤ) + dist(x,π/2+πℤ) = π/2 の恒等式から。)
2. **[PROVED] 補題 FAM**: s = round(π/(2φ)) 偶数 ≥ 6、k = s/2+1 で
   (p1,p2,p3) = (s/2, s/2∓1, s/2±1) が全 rung から厳密特定できる。
   窓補題 (2rφ ∈ (0,π)、φ ≤ π/11) と刻み 2φ の単調性が本体。
   β_{p2} = 2φ−e、β_{p3} = 2φ+e (e = |2sφ−π|/2 ≤ φ/2)。
3. **[PROVED] 法則 LAW**: minV = 2M sin(2φ+e)、
   D(T) = 2M sin2φ(cos e+sin e) (g₂−f₃ 枝)、
   minV − D(T) = 2M sin e(cos2φ−sin2φ)、
   gap ≈ e/(2φ)。t=14,28,42,56,70 で厳密 BigInt 照合
   (相対誤差 ≤ 4e-13)。
4. **[PROVED] 系 DENSITY**: f(u) = π/(2 arctan(1/u)) は連続・
   単調・値域 (2,∞) → 任意の偶数 s に有理 t で迫れる →
   **inf minV/D(T) = 1**。
5. **[COMPUTED] D = D(T)**: family spot (偶数 t ≤ 80、
   k = floor(s/2)+1) 39/39 で大域 D = TOP3 構成値 (厳密 BigInt)。
   t = 904 (n=2846)・1808 (n=5686) は float 1e-14 で一致、
   family 構成・gap は厳密 (法則と ≤ 9.1e-10)。
6. **[OBSERVED] レジーム REG**: P3 551 グリッドスポットで
   「floor(s/2)+1 ≤ k ≤ s−2 ⟹ D = D(T)」が無違反。
   崩壊機構を特定: k = s の rung は ε = 2e の**準退化 TT rung**
   ((0,±M) の近複製点) で D が激減 (t=14 で k=22=s から崩壊、
   gap 0.012 → 0.79)。初期予測 k ≤ s−1 の 7 件の違反がすべて
   k = s−1 で出たことで上界を s−2 に特定。
7. **[CONJECTURE] SHARP**: inf minV/D = 1。残る課題はレジーム内で
   D ≥ D(T) を証明すること。記録系列 (法則予測):
   t = 28: 1.000459 (厳密検証済) → 904: 1.0002288 → 1808:
   1.0000242 → 66430: 1.0000016 → 729826: 1.000000065。
   算術的機構: t = 2m で gap ≈ ½|πm + π/(12m) − s|、大 m では
   π 収束分数の偶数分子分母 (m = 7, 33215, 364913) が支配。

## 機械検証 (7 モード・決定性 2 回バイト一致)

- law: 法則 vs 厳密 BigInt、5 スポット全 OK。
- sweep: 偶数 t=4..80、39/39 D = D(T) (s 偶数 18 は法則一致 1e-12)。
- predict: 記録系列 m ≤ 2e6 (float 法則)。
- bigspot: t=904/1808、family 構成厳密・D=D(T) float・gap 厳密。
- census: P3 551 スポット、D=D(T) 224・D<D(T) 327、マージン最小は
  family 記録 4.59e-4 (family 外 ≥ 0.0116)。
- regime: 予測含意 551/551 無違反。
- kscan: t=14 で k ≤ 21 は D=D(T)・gap 同一、k=22=s で崩壊。

## K2678 との接続

- K2678 grid の minV/D 最接近 (23,28),(24,28) = 1.00046 は
  family 記録系列の最初の点 (t=28, s=44, e=3.54e-5)。
- V-EXCL のマージン minV − D は family で 2M sin e(cos2φ−sin2φ)
  と閉形式化され、e → 0 で消滅 → **一様マージンは存在しない**。
  (定理の強みは「消滅しない t では常に正」なこと。)
- D(T) が大域 D と一致しない 327 スポットでも minV/D マージンは
  family 記録以上に大きい (D < D(T) は minV/D を改善しない)。

## 11×11 への接続

family 記録帯 (t ≈ 28, k ≈ 23..24) は K2678 の sparse failure
優先帯と一致。レジーム内では D を D(T) の閉形式で評価でき、
WD_core の O(n³) を省ける枝刈りになる。k = s の準退化 TT rung
による D の急落は、k が大きい sparse 探索の D 側の説明にもなる。

## 制約 (慣例開示)

repo checkout なし (check.py/build.py 未実施)。PC 到達不可
(scheduled task)。11×11 空盤 UNKNOWN 不変・verdicts 不消費。
[COMPUTED] は有限範囲 (t ≤ 1808) の厳密検証で全称ではない。
bigspot の D = D(T) のみ float 精度 (1e-14)。手証明は proof.md 全文。

## 追記 (closure 後、同一セッション内の追加成果)

- **near-miss 全列挙** (mode nearmiss、addendum commit 9df0d056):
  (23,28) と (13,14) で box ≤ 1.02·D(T) の 5 点集合は各 12 個のみ
  — T の符号変形 4 個 (box = D(T)) と鏡像構造 {p3×2, p1×2, p2×1}・
  {p3×2, p1×1, p2×2} の符号変形 8 個 (box = minV)。**D と minV の
  間に box を持つ競合は存在しない**。SHARP 証明の戦略を proof.md
  §7bis に記録 (u 値の窓分析 → 競合は T と鏡像の 2 構造のみ)。
- **witness** (mode witness): (22,28), (23,28), (24,28) すべてで
  D = D(T) 厳密。k=22 < s/2+1 = 23 でも一致 (レジーム下界は
  十分条件でしかないことの確認)。

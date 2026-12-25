# e2e2mn kit (2026-12-25 2105z fastlane)

K3286 E2E2MN: E_2×E_2×E_m×E_n (積符号・k=4・4mn 点・m,n ≥ 3) の
Aut 完全分類・full 4mn-cycle・cyclicity。

## 主結果

1. **THM-E2E2MN** (全称・証明つき): 細胞正準性 (4 点細胞 = 全符号語
   等値類) より Aut(E_2×E_2×E_m×E_n) = S_4 ≀ Aut(Q')。
   Q' = 細胞符号 = k=3 THM-E2MN (K3281) と同一の商
   (両奇なら Q_{m,n}・それ以外は E_m×E_n+⟨1⟩ = E_m×E_n)。
   |Aut| = 24^{mn}·|Aut(Q')|。
2. **下側 G wreath の full criterion**: π = (σ_c, τ) が single
   4mn-cycle ⟺ τ ∈ Aut(Q') が single mn-cycle ∧ 輪積 P が 4-cycle。
   #full = 6·24^{mn−1}·ν (ν = Aut(Q') 内 mn-cycle 数)・
   共役類 ⟷ Aut(Q') 内 mn-cycle の共役類 (κ 類)・C(c) = ⟨c⟩。
3. **cyclic ⟺ gcd(m,n) = 1** (m,n ≥ 3): K3223 criterion +
   K3234/K3276 THM-GCD-NONCYC (E-case) + K3281 (Q-case) より。
   coprime・m≠n・4 ∉ {m,n}: #full = 6·24^{mn−1}·(m−1)!(n−1)!
   = |Aut|/(4mn) 単一類。4 ∈ {m,n} は K3275 H_n の
   ν = 3(k−1)!·4^k/2 で置換 (引用)。
   full は偶長 single cycle → 全て奇置換 → R(Aut∩A_{4mn}) = ∅。

## 検証 (verify_e2e2mn.py・stdlib のみ・決定的・ALL PASS)

- prodcode: 3 ≤ m ≤ n ≤ 8 全 21 ケース: 次元公式
  dim = m+n−1−[m 偶]−[n 偶] (ガウス消去ランク)・細胞正準性
  (等値類 = 4 点細胞)・細胞符号 = ⟨1⟩+E_m×E_n・
  重量分布 hist[4w] = hist_Q'[w] (全語列挙・重み非 4n 倍は 0)。
- k3reg: k=3 E_2×E_m×E_n の 2 点細胞と同一商 Q' (K3281 整合)。
- autgens: S_4≀Aut(Q') 生成元 (細胞内 S_4 全細胞・行/列隣接交換・
  m=n 転置) の基底所属検査 21 ケース。cellaut_brute: (3,3) の
  Aut(Q_{3,3}) を S_9 全列挙で 72 元 ((S_3×S_3)⋊C_2)。
- wreath_census: S_4≀G 完全センサス 8 案例 (最大 S_4≀S_4 =
  7,962,624 元): full 4·nc-cycle 全列挙 (orbit follow・criterion
  非依存) で #full = ν_G·6·24^{nc−1}・類サイズ = |W|/(4·nc)・
  #full = κ_G·類サイズを直接検証。
  C2: 144 単一類 / C3: 6912 = 2 類×3456 (可換 G は κ=2) /
  S3: 6912 単一類 (= K3284 anchor (4,3)) / V4: 0 / C4: 165888 =
  2 類×82944 / D4: 165888 単一類 / A4: 0 (4-cycle は奇) /
  S4: 497664 単一類 (= K3284 WREATH-FULL (4,4) 公式一致・新規
  センサス)。
- nu: S_m×S_n (グリッド作用) の mn-cycle 数 = (m−1)!(n−1)!·[gcd=1]
  (3 ≤ m ≤ n ≤ 6 直接数え上げ)。
- arith: coprime 8 ケースで #full = |Aut|/(4mn) 算術恒等式。

決定性: 別 cwd 再実行で log byte-identical・JSON は meta.elapsed_sec
以外一致 (49.55s vs 46.47s)。

## エピステミック状態

m,n ≥ 3 の k=4 E_2² 積符号族は本キットで完結。境界 (m or n = 2:
E_2³×E_n 族) と k ≥ 5 は未着手。4 ∈ {m,n} 枝の ν は K3275 引用
(H_n 生成元レベルの機械検査は本キット範囲外)。11×11 空盤 UNKNOWN
不変・verdicts 不消費。

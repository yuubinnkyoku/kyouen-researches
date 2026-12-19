# vexcl-sharpness-1920z-20261219 — V-EXCL 鋭敏性 (minV/D の inf は 1 か)

fast lane s11、2026-12-19 19:20Z セッション。
claim: `research/claims/2026-12-19-1920z-vexcl-sharpness-claim.md`
K item: `research/knowledge/items/K2679-vexcl-sharpness.md`

## 何をしたか

K2678 (1845z) が無条件証明した minV > D (定理 V-EXCL) の鋭敏性。
inf minV/D は 1 に迫れるか。β 座標 (β_r = dist(2rφ, π/2+πℤ)) を導入し、
family spot (s = round(π/(2φ)) 偶数, k = s/2+1) で top-3 を厳密特定、
minV・D(T)・gap の閉形式法則を導出・機械照合した。

1. **[PROVED] 恒等式 β** (proof.md §2): β_r = π/2 − ε_r =
   dist(2rφ, π/2+πℤ)、X_r = M cos β_r、h_r = M sin β_r、ψ 順序 =
   β 逆順序。
2. **[PROVED] 補題 FAM** (§3): family spot で (p1,p2,p3) =
   (s/2, s/2∓1, s/2±1)、β_{p2} = 2φ−e、β_{p3} = 2φ+e
   (e = |2sφ−π|/2 ≤ φ/2)。窓補題 (2rφ ∈ (0,π)) と刻み 2φ の
   単調性で全 rung から厳密に特定。
3. **[PROVED] 法則 LAW** (§4): minV = 2M sin(2φ+e)、
   D(T) = 2M sin2φ(cos e+sin e) (g₂−f₃ 枝)、
   minV − D(T) = 2M sin e(cos2φ−sin2φ)、
   gap = sin e(cos2φ−sin2φ)/(sin2φ(cos e+sin e)) ≈ e/(2φ)。
   t = 14,28,42,56,70 で厳密 BigInt 照合 (相対誤差 ≤ 4e-13)。
4. **[PROVED] 系 DENSITY** (§5): f(u) = π/(2 arctan(1/u)) の連続性と
   有理数稠密性で inf minV/D(T) = 1。
5. **[COMPUTED] D = D(T)** (§6): 偶数 t ≤ 80・k = floor(s/2)+1 の
   39/39 スポットで大域 D = TOP3 構成値 D(T) (厳密 BigInt)。
   t = 904 (n=2846)・t = 1808 (n=5686) は float 精度で一致 (≤ 3.4e-14)、
   family 構成と gap は厳密 BigInt (法則と ≤ 9.1e-10)。
6. **[OBSERVED] レジーム REG** (§7): k=2..24 × t=2..40 の P3 551
   スポットで「floor(s/2)+1 ≤ k ≤ s−2 ⟹ D = D(T)」が無違反。
   崩壊機構: k = s の準退化 TT rung (ε = 2e) が (0,±M) の近複製を
   生み D が激減 (t=14 で k=22=s から D < D(T)、gap 0.012 → 0.79)。
7. **[CONJECTURE] SHARP** (§7): inf minV/D = 1。残る課題は
   レジーム内での D ≥ D(T) の証明。記録系列 (法則予測):
   t = 28: 1.000459 (厳密検証) → 904: 1.0002288 → 1808: 1.0000242
   → 66430: 1.0000016 → 729826: 1.000000065。算術的機構:
   gap ≈ ½|πm + π/(12m) − s| (t = 2m)、大 m では π 収束分数の
   偶数分子分母 (m = 7, 33215, 364913) が記録を支配。

## 検証 (scripts/sharp_explore.js、全数厳密整数 BigInt、float は明示)

| モード | 内容 | 結果 |
|---|---|---|
| law | 法則 vs 厳密 BigInt (t=14,28,42,56,70, k=s/2+2) | 5/5 OK (gap 相対誤差 ≤ 4e-13、minV=2h_{p3}・D=D(T) ✓) |
| sweep mMax | 偶数 t ≤ mMax、k = floor(s/2)+1、厳密 | 39/39 D = D(T)、family 18 は法則一致 (1e-12) |
| predict mMax | 記録系列 (float 法則、m ≤ mMax) | t = 28 → 729826、gap 4.59e-4 → 6.48e-8 |
| bigspot | t = 904, 1808: family 構成 (厳密) + D=D(T) (float) + gap (厳密) | 両方 OK (§6) |
| census | k=2..24 × t=2..40、P3 551 スポット | D=D(T) 224、D<D(T) 327、マージン最小 4.59e-4 (family) |
| regime | 予測 floor(s/2)+1 ≤ k ≤ s−2 ⟹ D=D(T) | 551 スポット無違反 (含意片方向) |
| kscan | t=14, k=12..24 | k ≤ 21 で D=D(T)・gap 同一、k=22=s で崩壊 |
| nearmiss | box ≤ 1.02·D(T) の 5 点集合全列挙 (float, (23,28) と (13,14)) | 12 個のみ: T の符号変形 4 (box=D(T)) + 鏡像 8 (box=minV)。競合空間の完全分類 |
| witness | (22..24,28) の D 達成帯の厳密抽出 (BigInt) | 3 スポットとも D = D(T) 厳密 (k=22 < s/2+1 でも一致 — レジーム下界は片方向) |

実行: `node scripts/sharp_explore.js <mode> [args]`
(K2678 kit の wtt_verify.js を読み込む。repo 内では相対パス
`../../winner-is-tt-1845z-20261219/scripts/wtt_verify.js` を自動解決。
環境変数 `WTT_VERIFY` で上書き可)

## 制約 (慣例開示)

repo checkout なし (check.py/build.py 未実施)。PC 到達不可
(scheduled task)。11×11 空盤 UNKNOWN 不変・verdicts 不消費。
[COMPUTED] は有限範囲の厳密検証で全称主張ではない。
手証明全文は proof.md。

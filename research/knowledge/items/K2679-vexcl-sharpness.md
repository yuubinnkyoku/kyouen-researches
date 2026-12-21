---
id: K2679
title: "V-EXCL 鋭敏性: 恒等式 β (β_r = dist(2rφ, π/2+πℤ)、X = M cos β、h = M sin β、ψ 順序 = β 逆順序)・補題 FAM (s = round(π/(2φ)) 偶数 ≥ 6, k = s/2+1 で (p1,p2,p3) = (s/2, s/2∓1, s/2±1) が窓補題 2rφ ∈ (0,π) と刻み 2φ 単調性で厳密特定、β_{p2} = 2φ−e、β_{p3} = 2φ+e、e = |2sφ−π|/2 ≤ φ/2)・法則 LAW (minV = 2M sin(2φ+e)、D(T) = 2M sin2φ(cos e+sin e) は g₂−f₃ 枝、minV − D(T) = 2M sin e(cos2φ−sin2φ)、gap = sin e(cos2φ−sin2φ)/(sin2φ(cos e+sin e)) ≈ e/(2φ))・系 DENSITY (f(u) = π/(2 arctan(1/u)) の連続性と有理数稠密性で inf minV/D(T) = 1)・[COMPUTED] family spot 39/39 で大域 D = TOP3 構成値 D(T) (t ≤ 80 厳密 BigInt、t = 904/1808 は float 1e-14 + gap 厳密)・[OBSERVED] レジーム REG (P3 551 スポットで floor(s/2)+1 ≤ k ≤ s−2 ⟹ D = D(T) 無違反、崩壊機構は k = s の準退化 TT rung ε = 2e が (0,±M) 近複製を生み D 激減)・[CONJECTURE] SHARP (inf minV/D = 1 — 残る課題はレジーム内で D ≥ D(T) を証明)"
kind: theorem
status: proved
topics:
- k-ladder
- v-excl
- sharpness
- psi-spectrum
- beta-coordinate
- pi-approximation
- d-side-window
relations:
- type: extends
  target: K2678
  note: K2678 が無条件証明した minV > D (定理 V-EXCL) の鋭敏性。補題 TOP3 (minV = 2h_{p3}、D(T) = max(g₃−f₂, g₂−f₃)) と ψ スペクトル閉形式 (補題 SPEC) を前提に、β 座標で family spot の top-3 を厳密特定し gap の閉形式法則を導出。K2678 grid の minV/D 最接近 (23,28),(24,28) = 1.00046 が family 記録帯の最初の点であることが判明
- type: related
  target: K2677
  note: K2677 の V-EXCL 定式化に対し、family レジームで minV > D(T) > D の明示的マージン (2M sin e(cos2φ−sin2φ)) を与える。マージンは e → 0 で消滅するため、V-EXCL は一様マージンを持たない (鋭敏性の定量評価)
- type: related
  target: K2649
  note: φ/π 無理性 (Conway–Jones) は正 rung 境界 β = π/4 排除で継続使用。系 DENSITY の記録系列は π の収束分数 (偶数分子: 22/7, 104348/33215, 1146408/364913) と atan 補正 π/(12m) で支配されるという算術的機構
artifacts:
- path: research/experiments/vexcl-sharpness-1920z-20261219/proof.md
  role: proof
  note: 恒等式 β・補題 FAM・法則 LAW・系 DENSITY の手証明全文 + [COMPUTED]/[OBSERVED]/[CONJECTURE] の明確分離 (§0 結果一覧、§7 予想 SHARP と残る課題、§8 11×11 接続)
- path: research/experiments/vexcl-sharpness-1920z-20261219/scripts/sharp_explore.js
  role: verifier
  note: 7 モード (law/sweep/predict/bigspot/census/regime/kscan)。K2678 kit の wtt_verify.js を読み込み全数厳密 BigInt (bigspot の D=D(T) のみ float 明示)。決定性 2 回バイト一致
- path: research/experiments/vexcl-sharpness-1920z-20261219/outputs/law.json
  role: certificate
  note: 法則 vs 厳密 BigInt: t=14,28,42,56,70 (k=s/2+2) で minV=2h_{p3} ✓、D=D(T) ✓、gap 相対誤差 ≤ 4e-13
- path: research/experiments/vexcl-sharpness-1920z-20261219/outputs/sweep.json
  role: certificate
  note: 偶数 t=4..80、k=floor(s/2)+1 の 39 スポット (s 偶数 18・奇数 21) 全部で D = D(T) (厳密)。family 18 は gap 法則一致 (≤1e-12)。最接近 (23,28) 1.000459
- path: research/experiments/vexcl-sharpness-1920z-20261219/outputs/bigspot.json
  role: certificate
  note: t=904 (n=2846)・t=1808 (n=5686): family 構成は厳密 BigInt スペクトル整列で確認、D=D(T) は float 相対差 ≤ 3.4e-14、gap は厳密 BigInt で法則と ≤ 9.1e-10
- path: research/experiments/vexcl-sharpness-1920z-20261219/outputs/census.json
  role: certificate
  note: k=2..24 × t=2..40 の P3 551 スポット: D=D(T) 224・D<D(T) 327、minV/D マージン最小 = family 記録 4.59e-4、family 外は ≥ 0.0116
- path: research/experiments/vexcl-sharpness-1920z-20261219/outputs/regime.json
  role: certificate
  note: 予測 floor(s/2)+1 ≤ k ≤ s−2 ⟹ D=D(T) の 551 スポット検定: 無違反 (含意片方向、レジーム外でも 64 件 D=D(T))
- path: research/experiments/vexcl-sharpness-1920z-20261219/outputs/kscan.json
  role: certificate
  note: t=14 (s=22): k=12..21 で D=D(T)・gap 同一 (k 独立性)、k=22=s で崩壊 (準退化 TT rung の近複製機構)
- path: research/experiments/vexcl-sharpness-1920z-20261219/outputs/predict.json
  role: data
  note: 記録系列 (法則予測、float): t=28 (4.59e-4, 厳密検証済) → 904 (2.29e-4) → 1356 (1.02e-4) → 1808 (2.42e-5) → 66430 (1.57e-6) → 729826 (6.48e-8)。算術的機構: gap ≈ ½|πm + π/(12m) − s| (t=2m)
---

# K2679: V-EXCL 鋭敏性 (β 座標・法則 LAW・系 DENSITY・予想 SHARP)

K2678 が無条件証明した minV > D は一様マージンを持つか。
β_r = dist(2rφ, π/2+πℤ) 座標を導入すると、family spot
(s = round(π/(2φ)) 偶数 ≥ 6、k = s/2+1) で top-3 正 rung が
{s/2−1, s/2, s/2+1} と**厳密に特定**でき (補題 FAM)、
minV・D(T)・gap がすべて閉形式になる (法則 LAW):

- minV = 2M sin(2φ+e)
- D(T) = 2M sin2φ(cos e+sin e)  [g₂−f₃ 枝]
- minV − D(T) = 2M sin e(cos2φ−sin2φ) > 0  (φ ≤ π/11 < π/8)
- gap = minV/D(T) − 1 ≈ e/(2φ) → 0  (e → 0)

f(u) = π/(2 arctan(1/u)) の連続性により任意の偶数 s に有理 t で
迫れるので、**inf minV/D(T) = 1** が証明される (系 DENSITY)。
D(T) は構成値なので、inf minV/D = 1 (予想 SHARP) には
「レジーム内で D = D(T)」が残る。これは以下の証拠で支持される:

- family spot 39/39 (t ≤ 80、厳密 BigInt) で大域 D = D(T)
- t = 904・1808 (n = 2846・5686) で float 1e-14 で D = D(T)、
  family 構成と gap は厳密 BigInt
- レジーム REG: floor(s/2)+1 ≤ k ≤ s−2 ⟹ D = D(T) が
  P3 551 グリッドスポットで無違反 [OBSERVED]
- 崩壊機構の特定: k = s の rung は ε = 2e の準退化 TT rung で
  (0,±M) の近複製点を生み D が激減 (t=14 で gap 0.012 → 0.79)。
  レジーム上界 k ≤ s−2 はこの機構の排除

記録系列 (法則予測): t = 28 → 729826 で gap 4.59e-4 → 6.48e-8。
算術的機構: t = 2m で gap ≈ ½|πm + π/(12m) − s|。大 m では π の
収束分数の偶数分子 (22/7, 104348/33215, 1146408/364913) が記録を
支配し、無限に続く (収束分数は無限個)。

**未解決 (次課題)**: レジーム内で D ≥ D(T) の証明 (競合 5 点集合の
ケース解析。u/v 座標で rung の点は (±f_r, ±g_r)、rung 0 は (±M, ∓M)。
u 窓の 1 次元ギャップ構造に帰着できる可能性)。証明できれば
予想 SHARP (inf minV/D = 1) が定理になる。

詳細は kit `research/experiments/vexcl-sharpness-1920z-20261219/`
(proof.md に手証明全文・ラベル分離、README.md にモード表)。

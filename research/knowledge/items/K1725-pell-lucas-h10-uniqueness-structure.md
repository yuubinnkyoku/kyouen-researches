---
id: K1725
title: "K1724 の {1,2,5} Pell 交叉 H=10 一意性予想の構造解析: survivor class 掃討（M ∈ [2,300]・窓 10^15）で追加解は n > 10^15 かつ m > 10^15 に還元、個数公式 2(m−10) の有効範囲を 4×10^40 から 2·(3+2√2)^{10^15+1} ≈ 1.78×10^{765551370675727} に拡大。障害補題（有限個の法では一意性を証明不能・毒入り class n ≡ 1 mod Λ が常に残る）を証明し、Thue 型である理由を厳密化。LTE 付値補題 v₂(x_n−3) = v₂(n−1)+v₂(n+1)+2（奇数 n ≥ 3）・v₂(L_{2m}−3) の 3 分岐を証明、系として任意の解は m ≡ ±1 (mod 12)。K1724 補題 L3 のエッジケース（u₁=3 は等号）を修正記録"
kind: proposition
date: 2026-12-06
experiment: research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/
topics: [geometry, rectangles, verification]
aliases:
- H=10 uniqueness of the 1-2-5 Pell intersection reduced to n and m exceeding 10^15 by survivor class sweep over 299 moduli
- counting formula 2(m-10) for six-row tangent seven-point circles extended to m <= 2(3+2sqrt2)^(10^15+1)
- obstruction lemma: no finite set of congruence moduli can prove uniqueness (poisoned class n = 1 mod lcm of periods)
- LTE valuation lemmas for the Pell sequence x_n minus 3 and Lucas L_2m minus 3 in Q(sqrt2) and Q(sqrt5)
- any solution of the Pell-Lucas intersection satisfies m = plus or minus 1 mod 12
relations:
- type: extends
  target: K1724
  note: "K1724 が予想として残した {1,2,5} Pell 交叉の H=10 一意性を構造的に解析。追加解は n > 10^15 かつ m > 10^15 に還元（survivor class 掃討・M ∈ [2,300]・機械検証）。個数公式 2(m−10) の有効範囲を 11 ≤ m ≤ 4×10^40 から 11 ≤ m ≤ 2·(3+2√2)^{10^15+1} に拡大（K1724 の補題 L3 を u₁ ≥ 4 で適用）。K1724 本文の L3 記述のエッジケース（u₁ = 3 では等号・u₁ > 3 が厳密不等式の正しい条件）を修正記録。定理本文への影響なし"
- type: related
  target: K1723
  note: "K1723/K1724 の接線 7 点円の個数確定の前提となる Pell 交叉の一意性に対する初の構造的障壁の特定: 障害補題により合同法だけでは一意性が証明できないことが厳密に示され、10^15 超の掃討には付値論・評価論的手段が必要であることが確定した"
artifacts:
- path: research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/README.md
  role: proof
  note: "主張（10^15 還元・公式拡大）・survivor class 解析・障害補題証明・LTE 補題 A/B 証明（ℚ(√2) 分岐 v(α²−1)=5/2>1・ℚ(√5) 惰性 F₄・LTE 条件明記）・L3 エッジケース修正・検証スタック・範囲と限界（10^15 超は UNKNOWN・OOM による計算限界の正直記録）"
- path: research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/scripts/h10_structure.js
  role: verifier
  note: "主実装: V1 拡張直接検証（u₁ ≤ 10^1000）・V2 survivor class 列挙（K=120 フル/K=300 窓付き・BigInt）・V3 299 法の周期証明書・V4 補題 A/B 付値照合・VW kill witness"
- path: research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/scripts/independent.py
  role: verifier
  note: "独立第 2 実装（Python・math.isqrt・行列累乗・独立フィルタ）: 全 Node 出力と一致・FAILURES: 0・負の対照 C1–C4 全発火"
- path: research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/output/h10_v2_k300_w1e15.json
  role: data
  note: "主成果の証明書: K=300・窓 10^15 で survivor は毒入り class 1 のみ（両側）・Λ_A(300) と Λ_B(300) の正確値"
- path: research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/output/h10_v2_k120_full.json
  role: data
  note: "K=120 フル survivor 証明書（n 側 10,368・m 側 33,696 class・最小偽 survivor n=53,721,359・m=460,933,199）"
- path: research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/output/h10_v3_k300.json
  role: data
  note: "299 法の周期 A_M/B_M と毒入り class x_{1+A_M}≡3・g_{1+B_M}≡3 の機械検証"
- path: research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/output/h10_v4.json
  role: data
  note: "補題 A（n ≤ 3000 厳密・n ≤ 10^6 mod 2^64 走査）・補題 B（m ≤ 3000）の付値照合・不一致 0"
- path: research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/output/h10_v1.json
  role: data
  note: "V1 拡張直接検証: u₁ ≤ 10^1000（n ≤ 1306）で唯一解 n=1・m ≤ 2392 で唯一解 m=1・K1724 52 項交差照合"
- path: research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/output/h10_vw_k300.json
  role: data
  note: "kill witness: n=53,721,359→M=122・n=65,031,119→M=151・m=460,933,199→M=127・m=1,077,148,799→M=139"
- path: research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/MANIFEST-sha256
  role: data
  note: "実験一式の sha256 正本（自ファイルを除く 9 ファイル）"
status: proved
---

# K1725: Pell–Lucas 交叉 H=10 一意性の構造解析

## 主張

K1724 の {1,2,5} Pell 交叉（H = u₁²+1 ∧ u₂² = 2(u₁²−1) ∧ u₅² = 5(u₁²−4)）について:

1. **還元（機械検証済み）**: 追加解は **n > 10^15 かつ m > 10^15**。
   M ∈ [2,300] の 299 法の合同条件をすべて通過する survivor class は
   窓 [0, 10^15] に既知解 n=m=1 を含む毒入り class 1 のみ（両側）。
2. **公式拡大**: K1724 の個数公式 2(m−10) の有効範囲が
   **11 ≤ m ≤ 2·(3+2√2)^{10^15+1} ≈ 1.78×10^{765551370675727}** に拡大。
   （u₁ = x_n > α^{10^15+1}/2、L3 より u₅ ≥ 2u₁ > α^{10^15+1}、m ≥ 2u₅+1。）
3. **障害補題（証明）**: 任意の有限法集合では n ≡ 1 (mod lcm(周期)) が全法を通過
   （x_n ≡ 3 で 5·(3²−4) = 25 は整数厳密解）。ゆえに合同法だけでは一意性は
   証明不能であり、本問題が Thue 型であることの厳密な理由を与える。
4. **LTE 補題（証明）**: v₂(x_n−3) = v₂(n−1)+v₂(n+1)+2（奇数 n ≥ 3・ℚ(√2) で
   v(α²−1) = 5/2 > 1 で 2 進 LTE 適用可）、v₂(L_{2m}−3) = 0 / 2+v₂(m−1) /
   2+v₂(m+1)（3|m で 0・ℚ(√5) で 2 は惰性・剰余体 F₄ で ψ = φ² は位数 3・
   v(ψ³−1) = 2 > 1）。**系**: 任意の解は m ≡ ±1 (mod 12)。
5. **L3 修正**: K1724 の L3 の不等式は u₁ > 3 が正しい条件（u₁ = 3 は等号）。
   K1724 は u₁ > 10⁴⁰ で適用しており定理への影響なし。

## 検証

5 モード（V1 拡張直接検証 u₁ ≤ 10^1000・V2 survivor 掃討・V3 周期証明書・
V4 付値照合・VW kill witness）+ Python 独立実装（FAILURES: 0）+
負の対照 C1–C4 全発火 + 全 6 出力 2 回実行 byte 同一。

## 範囲と限界

- **H=10 一意性は依然として予想（UNKNOWN）**。還元先は n, m > 10^15。
  10^15 は計算限界（K=300 フルは OOM・W=10^18 は破綻）であり、
  障害補題により法を増やしても毒入り class は残る。
  次の一手は survivor class 内での付値・評価論的絞り込み。
- 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN。verdict 不消費。

## 事後進展: K1727 による還元窓の拡大（2026-12-06）

K1727（survivor スキャナの Uint32Array ワード表現化と greedy 法順序による
メモリ効率化・ピーク class 数の激減）により、本項が還元した
「追加解は n > 10^15 かつ m > 10^15」は **n > 10^22 かつ m > 10^24** に強化された。
窓 [0,10^22]/[0,10^24] の全 survivor（n 側 580,086・m 側 549,577 個・rep ≥ 2）が
法 M ∈ [311,422]/[311,353] で個別撃殺され未撃殺 0。
毒入り class 1 内の追加解は n > Λ_A(300) ≈ 4.13×10^30・
m > Λ_B(300) ≈ 5.75×10^31 に明示化された。
個数公式 2(m−10) の有効範囲も 2·(3+2√2)^{10^22+1} に自動拡大。
H=10 一意性は依然として予想（UNKNOWN）。
詳細: K1727 および research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/

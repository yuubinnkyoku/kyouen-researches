---
id: K3051
title: "奇数 q ノルム模型と 2-ovoid ペアリング定理: すべての奇素数 q で W(3,q)_τ の楕円 2 次曲面対 Z_c ∪ Z_{τ²/c} は 2-ovoid であり、不動点なし対合 c ↦ τ²/c の (q+1)/2 ペアが点集合を σ 不変 2-ovoid 分割に分割する。証明は GF(q⁴) ノルム模型内で完結: K⁻* の全元は E* の非平方、class(τ²) は奇、τ_K² は GF(q) の非平方、拡散線はラベルパリティ議論、非拡散線は判定子完全平方恒等式 D_c·D_{τ²/c} = W² (W^q = −W、正規化 m(u,v) = ττ_K のもとで φ(s)φ(μ/s) = (ν₀τ_K²u + 2tτ^{2q}/ν₀)²)。census は q = 3,5,7,11,13,17 の両側完全列挙で K1822 閉形式と完全一致 (q = 11, 13 の未走査セルと q = 17 全体が新規)"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- for every odd prime q in the norm model (E = GF(q^4), K = GF(q^2), tau in K^- = {z: z^{q^2} = -z}, B(x,y) = Tr_{K/GF(q)}((x^{q^2}y - xy^{q^2})/tau)) the element sigma = omega^{q^2-1} acts freely on points and lines of W(3,q)_tau with 2(q+1) orbits each of size (q^2+1)/2, labels dlog_{g2}(N_{E/K}(x)) mod 2(q+1) biject orbits, and each quadric Z_c = {Tr(c^{-1}N(x)) = 0} is an elliptic Q^-(3,q) containing no line
- every element of K^-* is a non-square of E* (both square roots of -1 lie in K; the norm argument forces y = 0), hence chi_K(tau^2) = tau^{q^2-1} = -1 and class(tau^2) is odd, tau_K^2 is a non-square of GF(q), and the involution c -> tau^2/c on K*/GF(q)* is fixed-point-free (chi_K(s) = (chi_q(s))^{q+1} = 1 for s in GF(q)*)
- for every odd prime q and every c in K* the union Z_c ∪ Z_{tau^2/c} meets every B-isotropic line in exactly 2 points: on spread lines L = y_0 K exactly one of the two quadrics matches the label parity (pi_{c'} = pi_c + 1 since class(tau^2) is odd); on non-spread lines the discriminants satisfy D_c D_{c'} = W^2 with W^q = -W, so chi(D_c)chi(D_{c'}) = -1 unless W = 0 in which case both quadrics are tangent (no mixed case)
- consequently the (q+1)/2 pairs {Z_c, Z_{tau^2/c}} partition the (q+1)(q^2+1) points of W(3,q)_tau into (q+1)/2 sigma-invariant 2-ovoids, the odd-q analogue of the K3050 pair unions P_i ∪ P_{-i}
- machine verification at q in {3,5,7,11,13,17} over all 2(q+1) line orbits and all q+1 quadrics: identity W^2 = D_c D_{c'}, W^q = -W, zero-case consistency all PASS; both-side sigma-invariant m-ovoid/m-cover census matches the K1822 closed form exactly (point side even m only with C((q+1)/2, m/2), line side m in {0,1,(q+1)/2,q,q+1} with counts 1,1,2(q-1),1,1), filling the unpublished cells of q = 11, 13 and the whole prime q = 17
relations:
- type: extends
  target: K1822
  note: "K1822 は奇数 q の σ 不変 census を閉形式 (点側偶数 m のみ C((q+1)/2, m/2)、線側 5 点) として公刊していたが、その構造根拠 (ペア合併がなぜ 2-ovoid か) は有限列挙のみだった。本項は構造の存在部分を全奇数 q で証明し、census 値を q = 11, 13, 17 に拡張照合した。完全性 (これらのみ) は引き続き有限列挙 (q ≤ 17) であり奇数 q ≥ 19 は予想のまま"
- type: related
  target: K3050
  note: "偶数 q の Coxeter トーラス census 定理の奇数 q 側の対応物。K3050 は κ 恒等式 κ(c,β)+κ(c^{-1},β) = Tr(β) でペア和を得たが、奇数 q では代わりに判定子完全平方恒等式 D_c D_{c'} = W² (W はトレースゼロ) が同じ 2-ovoid ペア構造を与える。K3050 が残していた「奇数 q ≥ 11 のケース」のうち存在部分 (m = 2 と偶数 m の witness) を全奇数 q で定理化"
- type: supports
  target: K1732
  note: "K1732 完成予想 (Q(4,q) は全 m で m-ovoid を持つ = W(3,q) は全 m で m-cover を持つ) の奇数 q ケースに、全奇数 q で witness となる σ 不変 2-ovoid 分割を明示的に構成した (m = 2 と、ペア合併による偶数 m の存在)。偶数 m の完全性と奇数 m は引き続き未解決"
- type: related
  target: K1708
  note: "K1708 (q = 3 の詳細構造) の一般 q への模型化。ラベル・軌道・quadric 類の記述は K1708 の q = 3 記述と整合"
artifacts:
- path: research/experiments/oddq-norm-model-1400z-20261223/notes/oddq-norm-model.md
  role: proof
  note: "完全証明 (§0 模型と補題、§1 K⁻ 構造補題、§2 主定理と判定子完全平方恒等式、§3 census 検証、§4 偶数 q との対比)"
- path: research/experiments/oddq-norm-model-1400z-20261223/scripts/verify_theorem.py
  role: verification-script
  note: "恒等式 (2.8)(2.9)・ケース分析の機械検証 (q = 3,5,7,11,13,17、全線軌道×全 quadric)"
- path: research/experiments/oddq-norm-model-1400z-20261223/scripts/oddq_norm_model.py
  role: code
  note: "奇数 q ノルム模型本体 (GF(q⁴) 表、軌道、ラベル、n 行列、MITM census)"
- path: research/experiments/oddq-norm-model-1400z-20261223/scripts/gen_outputs.py
  role: code
  note: "census vs K1822 照合・ペアリングパリティ式・δ 検査の生成器"
- path: research/experiments/oddq-norm-model-1400z-20261223/outputs/census_pairing.json
  role: data
  note: "q = 3..17 の両側 census・ペアリング表・δ/τ² ∈ GF(q)* 検証結果"
- path: research/experiments/oddq-norm-model-1400z-20261223/outputs/verify_theorem.log
  role: log
  note: "verify_theorem.py 全出力 (ALL PASS)"
- path: research/experiments/oddq-norm-model-1400z-20261223/outputs/MANIFEST-sha256
  role: manifest
  note: "キット全体の SHA-256"
---

# 奇数 q ノルム模型と 2-ovoid ペアリング定理

## 命題 (status: proved、全奇素数 q)

K3050 (偶数 q) が「残るは奇数 q ≥ 11」と明示的に残していた奇数 q 側
の構造定理。奇数 q ノルム模型 (E = GF(q⁴)、K = GF(q²)、K⁻ =
{z : z^{q²} = −z}、τ ∈ K⁻*、交代形式 B(x,y) = Tr_{K/GF(q)}(m(x,y)/τ)、
m(x,y) = x^{q²}y − xy^{q²}) の中で:

1. **模型 (Lem 0.1-0.4)**: B は非退化で σ = ω^{q²−1} ∈ Sp(B) は
   点・直線に自由作用 (両側 2(q+1) 軌道 × (q²+1)/2)。ラベル
   dlog_{g₂}(N_{E/K}(x)) mod 2(q+1) が軌道と全単射。
   Z_c = {Tr(c⁻¹N(x)) = 0} は非退化 2 次形式の射影零集合で
   楕円 Q⁻(3,q) (直線を含まない)。quadric 類 Q_i = P_i ∪ P_{i+q+1}
   は Z_c (c-ラベル u = i + (q+1)/2) に一致し、q+1 個が点集合を分割。
2. **K⁻ の構造補題 (Lem 1.1-1.4)**: K⁻* の全元は E* の非平方
   (τ₀ = y² とすると ζ = y^{q²}/y は ζ² = −1 を満たし、−1 の
   平方根は両方 K にあるので ζ ∈ K、ノルム対比で N(y) = −N(y)
   で矛盾)。χ_K(τ²) = τ^{q²−1} = −1 (class(τ²) は奇)、τ_K² は
   GF(q) の非平方、c ↦ τ²/c は K*/GF(q)* 上不動点なし
   (s ∈ GF(q)* は常に K の平方: χ_K(s) = (χ_q(s))^{q+1} = 1)。
3. **主定理 (Thm 2.1)**: **全奇素数 q・全 c ∈ K* で
   Z_c ∪ Z_{τ²/c} は W(3,q)_τ の 2-ovoid** (全 B-等方線と
   ちょうど 2 点で交わる)。
   - 拡散線 L = y₀K: 点のラベルは parity(class(N(y₀))) の全類と
     1 対 1。|L ∩ Z_c| = 2·[π_c = π_L]、π_c = parity(class(c) +
     class(τ_K))。class(τ²) が奇なので π_{c'} = π_c + 1 で
     ちょうど片方が 2 点を寄与し、和 = 2。
   - 非拡散線: 判定子 D_c = B² − 4AC は D_c = 𝒟(c^{-1})、
     𝒟(z) = m²z² + 2tz^{1+q} + (m²)^q z^{2q} (t = Tr(G)/2、
     G = n^{1+q} − 4N_uN_v^q、n² = m² + 4N_uN_v)。v を GF(q)* 倍
     して m(u,v) = ττ_K に正規化すると、s = c^{q−1}、μ = (τ²)^{q−1}、
     u = s + μ/s に対し **φ(s)φ(μ/s) = (ν₀τ_K²u + 2tτ^{2q}/ν₀)²**
     (m²μ = (m²)^q が定数項を消す) となり、
     **D_c·D_{c'} = W²、W = (ν₀τ_K²u + 2tτ^{2q}/ν₀)/τ^{2q}、
     W^q = −W**。W ≠ 0 なら W² は GF(q) の非平方で
     χ(D_c)χ(D_{c'}) = −1 (和 = 2)、W = 0 なら φ(s) = φ(μ/s) = 0
     で両方接線 (和 = 1+1 = 2)。混合ケースは不存在。
   - 系: (q+1)/2 ペア {Z_c, Z_{τ²/c}} が点集合を σ 不変
     2-ovoid 分割に分割 (各 Z_c は σ 不変なので各 2-ovoid も)。
4. **census (§3、computed、q = 3,5,7,11,13,17)**: 両側完全列挙が
   K1822 閉形式と完全一致。点側は偶数 m のみ C((q+1)/2, m/2)
   (解は quadric ペアの完全合併)、線側は m ∈ {0,1,(q+1)/2,q,q+1}
   個数 1,1,2(q−1),1,1。q = 11, 13 の未走査セルと q = 17 全体が
   新規データ。

## 根拠

- 証明: notes/oddq-norm-model.md (§0-2、手証明完結)。
- 機械検証 (二重化): verify_theorem.py が恒等式 (2.8)(2.9)・
  混合ケース不存在・ゼロケース整合を q = 3,5,7,11,13,17 の
  全 2(q+1) 線軌道 × 全 q+1 quadric で検証 (ALL PASS)。
  gen_outputs.py が census・ペアリング・δ/τ² ∈ GF(q)* を検証
  (全 q PASS)。
- 手証明の鍵ステップ (トレンド恒等式 Tr(x)² = Tr(x²) + Tr(x^{1+q})、
  正規化の可達性 δ = τ_K/(m/τ) ∈ GF(q)*、u^q = u/μ、ν₀^q = −ν₀)
  は全て機械検証の対象に含まれる。

## 限界・今後

- census の**完全性** (σ 不変解がペア合併のみ) は有限列挙
  (q ≤ 17) による computed であり、奇数 q ≥ 19 は予想
  (K1822 データと整合)。MITM はメモリ制限で q ≤ 17 まで。
  q = 19 以降は C 実装か代数的補題が必要。
- K3050 の偶数 q census 完全性定理 (V 族のみ・個数 C(q/2,⌊m/2⌋))
  に対応する奇数 q 完全性 (ペア合併のみ・C((q+1)/2, m/2)) は
  未証明。本項は存在部分のみ全称化。
- 線側 census の m = (q+1)/2 (2(q−1) 個) の構造記述は未着手
  (次回候補)。

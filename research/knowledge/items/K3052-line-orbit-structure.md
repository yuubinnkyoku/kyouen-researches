---
id: K3052
title: "奇数 q ノルム模型の線軌道構造定理 B: τ_K-乗法 M : x ↦ τ_K x (τ_K = g₂^{(q+1)/2} ∈ T₀*) は σ と可換な射影対合で B の相似変換 (B(Mx,My) = τ_K²B(x,y))、固定線はちょうど拡散線 y₀K、非拡散線軌道に自由。点ラベルを u ↦ u+q+1 シフトし各 quadric 類内の 2 軌道を交換、col(Mj) = swap(col(j))。線軌道 2(q+1) = 2 拡散軌道 (M 固定) + (q+1)/2 非対称 M-対 (接線は必ず quadric ペア {Z_c, Z_{τ²/c}} をなす、各 quadric の各点はちょうど 1 本の等方接線を持ち p^⊥ は決して接平面でない、計 q²+1 本 = 2 軌道 = 1 M-対、非対称 M-対 ↔ quadric ペアは接線で全単射) + (q−1)/2 双璧 M-対 (接線なし、profile は {0,2} のみ)。m=(q+1)/2 線側 σ 不変解は各非対称 M-対を全か無かで含む (パリティ論法 Σ_j profile(j)_i = q+1 で証明済み)。予想 C (全奇素数 q で証明昇格、K3127): 各解はちょうど 1 拡散軌道 + ちょうど 1 双璧対の片割れを含み、シグネチャ (拡散軌道, 半分双璧対, メンバー) が解と全単射、2·(q−1)/2·2 = 2(q−1) が K1822 census 値を構造的に説明"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- the tau_K-multiplication M is a projective involution of PG(E) commuting with sigma, a similitude of B with multiplier tau_K^2 in GF(q)*; its fixed lines are exactly the spread lines y_0 K (any M-stable 2-space contains span(w, tau_K w) = wK), and it acts freely on non-spread line orbits (M(L) = sigma^k L forces sigma^{2k} L = L, and the projective sigma-period (q^2+1)/2 is odd)
- M shifts point labels by q+1 (2 dlog(tau_K) = q+1 mod 2(q+1)), swapping the two point orbits inside every quadric class and preserving every quadric Z_c; hence col(Mj) = swap(col(j)) and profile(Mj) = profile(j)
- tangent quadrics of an isotropic line come in pairs {Z_c, Z_{tau^2/c}} (from the K3051 identity phi(s)phi(mu/s) = square; s^2 = mu has no solution in T_1), so every line profile has 0 or 2 one-entries, at classes {i, d-i}
- each point p of Z_c lies on exactly ONE isotropic tangent line to Z_c: p^perp is never the tangent plane (Kp lies in p^perp but the tangent plane meets Kp properly), so p^perp cap Z_c is a conic through p with q other points on q secants, leaving 1 tangent; Z_c has q^2+1 isotropic tangent lines = exactly 2 sigma-orbits forming one M-pair
- Theorem B: the 2(q+1) line orbits = 2 spread orbits (M-fixed) + (q+1)/2 asymmetric M-pairs (tangent to exactly one quadric pair, bijectively) + (q-1)/2 twin M-pairs (tangent to nothing); every sigma-invariant line-side m-cover at m=(q+1)/2 contains each asymmetric M-pair fully or not at all (parity of sum_j profile(j)_i = q+1)
- Conjecture C (PROVED for every odd prime q, promoted by K3127): each such solution contains exactly one spread orbit and exactly one half twin pair, and the signature (spread orbit, halved twin pair, member) bijects the 2(q-1) solutions, explaining the K1822 line-side census count structurally; the closed form of the forced rest is y(t') = 1 + sigma chi_q(t'-tau) with sigma = +-chi(2)(-1)^((q+1)/2) by spread parity (full inclusion iff chi_q(t'-tau) = sigma)
relations:
- type: extends
  target: K3051
  note: "K3051 の判定子完全平方恒等式 (2.7)-(2.9) と K⁻ 構造補題の上に、線軌道の分類 (定理 B) と m=(q+1)/2 線側 census の構造説明 (予想 C) を追加した。接線ペアの存在 (Lem 7.1) は K3051 の恒等式から直接従う"
- type: related
  target: K1822
  note: "K1822 線側 census の m=(q+1)/2 セル (2(q−1) 個) の構造説明。個数は予想 C のシグネチャ計算 2·(q−1)/2·2 で再現され、q = 3,5,7,11,13,17 で全解列挙と照合済み"
- type: supports
  target: K1732
  note: "K1732 (Q(4,q) は全 m で m-ovoid を持つ) の m=(q+1)/2 について、σ 不変 witness の完全なパラメトライズ (予想 C) を与える"
- type: related
  target: K1708
  note: "τ_K-対合・接線構造は K1708 の q=3 詳細構造の一般 q 対応物"
- type: related
  target: K3126
  note: "本項の「双璧 ⟺ 列対称」逆方向 (非接線 ⟹ 全 secant (1,1)、旧 verified only) が Lemma TWIN-Δ として全奇素数 q で証明された"
- type: related
  target: K3127
  note: "予想 C が K3079 + K3126 の系として全奇数 q で証明昇格 (verified → proved)。閉形式 y(t') = 1+σχ(t'−τ) も確定"
artifacts:
- path: research/experiments/oddq-norm-model-1400z-20261223/notes/line-orbit-structure.md
  role: proof
  note: "定理 B の完全証明 (§6 τ_K-対合、§7 接線論、§8 census への帰結、§9 証明/検証の区別)"
- path: research/experiments/oddq-norm-model-1400z-20261223/scripts/line_orbit_structure.py
  role: verification-script
  note: "B1-B5 (τ_K 作用・列スワップ・接線ペア・双璧/非対称計数・接線数) + 予想 C (解列挙・シグネチャ全単射) の機械検証 (q = 3,5,7,11,13,17)"
- path: research/experiments/oddq-norm-model-1400z-20261223/outputs/line_orbit_structure.log
  role: log
  note: "line_orbit_structure.py 全出力 (全 q PASS)"
- path: research/experiments/oddq-norm-model-1400z-20261223/notes/oddq-norm-model.md
  role: proof
  note: "主定理 (K3051) の証明。本項の Lem 7.1 はその恒等式 (2.7) に依存"
- path: research/experiments/oddq-twin-bridge-0100z-20261224/notes/conjc-closure.md
  role: proof
  note: "予想 C の系証明 (K3079 + K3126 経由、2026-12-24 0100z) と強制残部の閉形式"
---

# 奇数 q ノルム模型の線軌道構造定理 B と census m=(q+1)/2 の説明

## 命題 (status: 定理 B と Prop 8.1/8.2 は proved、予想 C は K3127 により proved に格上げ)

K3051 (2-ovoid ペアリング定理) と同じ奇数 q ノルム模型における
**線軌道の完全分類**と、線側 census の m=(q+1)/2 セル
(2(q−1) 個) の構造説明。

1. **τ_K-対合 (Lem 6.1-6.4)**: M : x ↦ τ_K x は GF(q)-線形で
   M² = τ_K² (GF(q)* のスカラー) → 射影対合。σ と可換で
   B(Mx,My) = τ_K²B(x,y) (相似変換、等方部分空間を保つ)。
   **固定線はちょうど拡散線 y₀K** (M-安定 2-空間は
   span(w, τ_K w) = wK を含む)。非拡散線軌道に自由
   (M(L) = σ^kL ⟹ σ^{2k}L = L ⟹ (q²+1)/2 | 2k、奇数なので
   k ≡ 0 ⟹ M(L) = L で矛盾)。点ラベルを u ↦ u+q+1 シフト
   (2 dlog(τ_K) = q+1 mod 2(q+1))、各 quadric 類内の 2 点軌道を
   交換し全 quadric を保つ。よって col(Mj) = swap(col(j)),
   profile(Mj) = profile(j)。
2. **接線ペア (Lem 7.1)**: K3051 の恒等式 (2.7)
   φ(s)φ(μ/s) = (…)² より φ(s) = 0 ⟺ φ(μ/s) = 0、かつ
   s² = μ は T₁ に解を持たない → 線の接 quadric は必ず
   ペア {Z_c, Z_{τ²/c}} をなす。profile の 1-エントリは
   ちょうど類ペア {i, d−i} (d = class(τ²) mod (q+1))。
   拡散線は接線を持たない (|L∩Z_c| ∈ {0,2})。
3. **接線の計数 (Lem 7.2-7.4)**: p ∈ Z_c に対し Kp ⊆ p^⊥ だが
   接平面 T_pZ_c は Kp と真に交わる (k ↦ Tr(kc⁻¹N(p)) は
   非零汎関数) → **p^⊥ は接平面でない**。p^⊥ ∩ Z_c は p を通る
   conic (q+1 点)、他の q 点は q 本の割線、等方線は q+1 本
   すべて p^⊥ 内 → **各点でちょうど 1 本の等方接線**。
   Z_c の等方接線は計 q²+1 本 = ちょうど 2 σ-軌道 = 1 M-対。
4. **定理 B (全奇数 q)**: 線軌道 2(q+1) = 2 拡散軌道 (M 固定)
   + **(q+1)/2 非対称 M-対** (ちょうど 1 つの quadric ペアに
   接する; 接線は非対称 M-対 ↔ quadric ペアの全単射を与える)
   + **(q−1)/2 双璧 M-対** (接線なし、profile は {0,2} のみ)。
   計数: 2 + (q+1) + (q−1) = 2(q+1) ✓。
5. **m=(q+1)/2 解の構造**: M と補集合は解集合を保つ (証明済み)。
   各 quadric 類 i で Σ_{j∈T} profile(j)_i = q+1 (偶数)。
   拡散・双璧軌道は偶数 (0 or 2) を寄与、非対称軌道は自分の
   接線ペアの類でちょうど 1 を寄与 → 各 quadric ペアに対し
   T はその非対称 M-対を**全か無か**で含む (**Prop 8.2、証明済み**)。
6. **予想 C (2026-12-24 に proved に格上げ、K3127)**: 各解は
   ちょうど 1 つの拡散軌道と、ちょうど 1 つの双璧対の
   「片割れ」(どちらか 1 軌道) を含み、他の M-対は全か無か。
   シグネチャ (拡散軌道, 半分にする双璧対, メンバー) が解と
   全単射で、2·(q−1)/2·2 = **2(q−1) が K1822 census 値を
   構造的に説明**する。証明は K3079 (Thm A'・Cor 1.1・CL・
   Theorem E・Lemma R) + K3126 (双璧ブリッジ) の系。
   強制残部の閉形式 y(t') = 1 + σχ_q(t'−τ) も確定
   (σ = ±χ(2)(−1)^{(q+1)/2}、拡散パリティで符号)。

## 根拠

- 証明: notes/line-orbit-structure.md (§6-8、手証明完結)。
- 機械検証: line_orbit_structure.py が B1-B5 (τ_K 作用の幾何
  的特定・列スワップ恒等式・接線ペア・双璧/非対称計数・
  接線数 q²+1 と各点 1 本) と予想 C (全解列挙・シグネチャ
  全単射・τ_K/補集合閉性) を q = 3,5,7,11,13,17 で検証、
  ALL PASS。
- secant スプリットの二分法 (Lem 7.5): 同じ Z_c 上の 2 点
   p₁ ≠ p₂ のラベル差は dlog(t₂/t₁) ∈ {0, q+1}
   (t₂/t₁ ∈ GF(q)*、平方/非平方で (2,0)/(1,1) スプリット)。
- 予想 C の格上げ (2026-12-24): 0100z キット
   notes/conjc-closure.md (系証明) + verify_twin_bridge_conjc.py
   (独立実装 C1-C4、q ≤ 23、C4 は q ≤ 19 全列挙集合一致)。

## 限界・今後

- 予想 C は **proved (全奇素数 q、K3127)**。q ≥ 19 の MITM
  制限は解消 (崩壊系 + CL による全称証明)。
- 双璧 ⟺ 列対称の逆方向 (非接線 ⟹ 全 secant スプリット
  (1,1)) も **proved (K3126 Lemma TWIN-Δ)**。
- シグネチャから残りの軌道を決める「閉形式」も **確定
  (K3127)**: y(t') = 1 + σχ_q(t'−τ)。

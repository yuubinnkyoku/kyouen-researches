---
id: K3071
title: "非拡散等方線の t パラメータ化と (Span) の全称証明: 各非拡散線 L に正規化基底 (m(u,v) = ττ_K) から t(L) = Tr_{K/GF(q)}(n^{1+q} − 4N_uN_v^q)/2 ∈ GF(q) が定まり (σ・M 不変、SL₂(GF(q)) 基底変更で well-defined)、各 quadric ペア P に t_P = −(m²/2)(s_P + μ/s_P) ∈ GF(q) (s_P = c(P)^{q−1} ∈ T_1、ペアごとに互いに異なる) と ε_P = χ_q(2)s_P^{(q+1)/2} ∈ {±1} を対応付けると、profile 文字公式 profile_L(i) − 1 = ε_P·χ_q(t(L) − t_P) が成り立つ (Thm 2.3)。点 p を通る q 本の非拡散線の t は pencil パラメータの 2 次式で、その頂点 ν_p = (τ_K²/2)Tr(τ²N(u)^{q−1}) = −t_P(ζ^{label(p)}) は label 周期 q+1 を持ち、χ(γ_p) = −χ(−2)(−1)^{label(p)} のパリティ因子で点ごとの判別式寄与の総和が恒等的に相消する (Thm 4.1)。よって各 t₀ ∈ GF(q) を取る非拡散線はちょうど q²+1 本 = 2 軌道 = 1 M-対で、非拡散 M-対 ↔ t ∈ GF(q) は全単射 (非対称 M-対 ↔ {t_P}、双璧 M-対 ↔ GF(q)∖{t_P})。Jacobi 和 Σ_t χ(t−a)χ(t−b) = (q−1)δ_{ab} − (1−δ_{ab}) と合わせて Gram は厳密に G = 4(qI_h − εε^T) (固有値 4q が h−1 重と 2(q−1)、rank G = h、det G = 4^h q^{h−1}(q−1)/2)、これが全奇素数 q で (Span) を証明する"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- t-invariant of a non-spread isotropic line: with a normalized basis (u,v) (m(u,v) = tau tau_K, K3051 (2.4)), t(L) = Tr_{K/GF(q)}(G)/2 where G = n^{1+q} - 4 N_u N_v^q; independent of the normalized basis (two normalized bases differ by SL_2(GF(q)), D_c transforms by det^2 = 1, and the characters z^2, z^{1+q}, z^{2q} of K* are independent); invariant under sigma (N(sigma) = 1) and under M : x -> tau_K x (renormalize by delta = tau_K^{-2} in GF(q)*), hence constant on each non-spread M-pair of line orbits
- tangent values: for each quadric pair P (representative class i, c-label u = i + (q+1)/2, s_P = c^{q-1} = zeta^u in T_1, partner class d-i carries mu/s_P), t_P = -(m^2/2)(s_P + mu/s_P) lies in GF(q) and is injective on pairs (s + mu/s = s' + mu/s' iff s' in {s, mu/s}); tangency D_{c(P)}(L) = 0 iff t(L) = t_P (phi_t(s_P) = 2(t - t_P)s_P)
- profile character formula (Thm 2.3): profile_L(i) - 1 = eps_P chi_q(t(L) - t_P) with eps_P = chi_q(2) s_P^{(q+1)/2} in {+-1}; proof: chi_q(D_c) = (z^2/s^2)^{(q-1)/2} phi_t(s_P)^{(q-1)/2} = s_P * chi_q(2) chi_q(t - t_P) s_P^{(q-1)/2}; recovers T1 (profile(i) + profile(d-i) = 2) and refines the K3052 tangent bijection: the asymmetric M-pair tangent at P is the unique M-pair with t = t_P
- pencil quadratic (Lem 3.2): the q non-spread lines through p = <u> are L_rho = span(u, v_1 + rho u tau_K), rho in GF(q) (unique representatives of the non-spread pencil classes), and t(L_rho) = alpha + beta rho + gamma rho^2 with gamma = -8 N(u)^{1+q} tau_K^2, beta = 4 tau_K (X a^q - X^q a), alpha = a^{1+q} - 2(X C^q + X^q C), X = N(u), a = n(u,v_1), C = N(v_1)
- vertex formula (Lem 3.3): nu_p = alpha - beta^2/(4 gamma) = (tau_K^2/2) Tr_{K/GF(q)}(tau^2 N(u)^{q-1}), independent of v_1; label form nu_p = -t_P(s = zeta^{label(p)}), period q+1 in the label, each value on exactly 4 of the 2(q+1) point orbits; parity factor chi_q(gamma_p) = -chi_q(-2) (-1)^{label(p)} (chi_q(N_{K/GF(q)}(X)) = chi_K(X) = (-1)^{label})
- t-bijection (Thm 4.1): N(t_0) (q+1) = sum_p [1 + chi_q(gamma_p) chi_q(t_0 - nu_p)]; the point sum equals -chi_q(-2)((q^2+1)/2) sum_{u=0}^{2q+1} (-1)^u chi_q(t_0 - nu_u) which cancels pairwise under u <-> u+q+1 (nu equal by period, parities opposite since q+1 even), so N(t_0) = q^2+1 for every t_0: exactly 2 sigma-orbits = 1 M-pair per value; the q non-spread M-pairs biject with GF(q), asymmetric ones carrying {t_P} and twins carrying GF(q) \ {t_P}
- exact Gram (Thm 5.2): G = 4 sum_j rho_j rho_j' = 4(q I_h - eps eps^T) by the classical Jacobi sums sum_t chi_q(t-a) chi_q(t-b) = (q-1) if a = b else -1 (proof: substitute y = c/x in sum chi_q(x(x+c))); eigenvalues 4q (h-1 times) and 2(q-1); rank G = h, det G = 4^h q^{h-1}(q-1)/2 for every odd prime q; proves the observed diagonal 4(q-1) and off-diagonal +-4 of K3067 Thm B(iii)
- (Span) proved (Thm 5.3): the Gram of the antisymmetric profile parts r-_j on the basis e_i - e_{d-i} is nonsingular, so the r-_j span the antisymmetric class space A for every odd prime q; K3067 Thm B(ii) then applies: every rational y-solution is a t-family point, valid y = t-family (3^h, all S-symmetric), and the point-side census closed form C((q+1)/2, m/2) is conditional on Conjecture C' (z-kill) alone
relations:
- type: depends_on
  target: K3051
  note: "正規化基底 (2.4)、判別式恒等式 (2.3) D_c = m²z² + 2tz^{1+q} + (m²)^q z^{2q} と t = Tr(G)/2 の定義、n² = m² + 4N_uN_v (2.1)、Lem 0.1 (m_u の全射性・核 uK)、Lem 1.2-1.4 (class(τ²) 奇、τ_K² 非平方、c ↦ τ²/c の不動点自由性)、2-ovoid ペアリング定理 (profile 形式 T1 の前提)"
- type: depends_on
  target: K3052
  note: "線軌道の M-対構造 (2 拡散 + (q+1)/2 非対称 + (q−1)/2 双璧、B1: M は非拡散軌道を固定しない)、接線ペア全単射 (B4)、非拡散 M-対がちょうど q 個という計数"
- type: extends
  target: K3067
  note: "K3067 の open problem (Span) (r⁻_j の張り性 ⟺ rank G = h) を全奇素数 q で証明し、Thm B(iii) の観測値 (対角 4(q−1)、非対角 ±4) を厳密値 G = 4(qI − εε^T) に確定。Cor 16.2 (valid y = t 族) を無条件化し、点側 census 閉形式の残条件を予想 C' のみに減らす"
- type: related
  target: K1822
  note: "点側 census 閉形式 C((q+1)/2, m/2) の全奇数 q 完全性が「(Span) + C'」から「C' のみ」に条件減少 (Cor 17.1 の条件付き結論の前半を解消)。q = 23 点側 census は本項キットで computed・閉形式と一致"
artifacts:
- path: research/experiments/oddq-span-1717z-20261223/notes/span-proof.md
  role: proof
  note: "完全証明 (§1 t の well-definedness・不変性、§2 t_P・ε_P・profile 文字公式 Thm 2.3、§3 pencil 2 次式・頂点公式、§4 主計数定理 Thm 4.1、§5 Jacobi 和・厳密 Gram Thm 5.2・(Span) Thm 5.3、§6 検証計画、§7 status)"
- path: research/experiments/oddq-span-1717z-20261223/scripts/t_span.py
  role: verification-script
  note: "V1-V6 (全非拡散線の t ヒストグラム q²+1、t_P の distinctness と接線一致、profile 文字公式の全 rep×全 pair 照合、Gram = 4(qI−εε^T) の成分照合、頂点 ν_p の公式・パリティ相消和、判別式恒等式) を q = 3,5,7,11,13,17,19,23 で実行"
- path: research/experiments/oddq-span-1717z-20261223/outputs/t_span.json
  role: output
  note: "V1-V6 全チェックの結果 (8 素数すべて ALL PASS)"
- path: research/experiments/oddq-span-1717z-20261223/scripts/census_q23.py
  role: verification-script
  note: "q = 23 点側 census (K3067 Thm A 崩壊系による無条件計算): y-MITM (有効 y の per-m 計数 = t 族計数の検証) + mixed ペア集合ごとの符号計数 (C' の q = 23 検証) + z-rank"
- path: research/experiments/oddq-span-1717z-20261223/outputs/census_q23.json
  role: output
  note: "q = 23 点側 census = C(12, m/2) との一致、C' (全 4095 mixed 集合が 0 寄与) の検証結果、valid-y = t 族計数検証"
---

# 非拡散線の t パラメータ化と (Span) の全称証明

## 命題 (status: proved、全奇素数 q)

K3067 の open problem だった (Span) を、非拡散等方線の不変量
t(L) ∈ GF(q) を導入して全奇素数 q で証明した。証明の骨子:

1. **t の定義と不変性 (Lem 1.1-1.2)**: 正規化基底
   (m(u,v) = ττ_K) に対し t = Tr(n^{1+q} − 4N_uN_v^q)/2。
   基底変更は SL₂(GF(q)) に制限され、K3051 (2.3) の
   z², z^{1+q}, z^{2q} の線形独立性から t は well-defined。
   σ・M 不変 (M は δ = τ_K^{−2} ∈ GF(q)* で再正規化) なので
   M-対ごとに定数。
2. **接線値 t_P と profile 文字公式 (Lem 2.1-2.2, Thm 2.3)**:
   各 quadric ペア P に t_P = −(m²/2)(s_P + μ/s_P) ∈ GF(q)
   (互いに異なる)、ε_P = χ_q(2)s_P^{(q+1)/2} ∈ {±1} を対応付けると
   profile_L(i) − 1 = ε_P·χ_q(t(L) − t_P)。接線 ⟺ t = t_P。
   非対称 M-対 = t_P を持つ唯一の M-対 (K3052 接線全単射の精密化)。
3. **pencil 2 次式と頂点 (Lem 3.1-3.4)**: 点 p を通る q 本の
   非拡散線の t は pencil パラメータ ρ の 2 次式
   (γ = −8N(u)^{1+q}τ_K² ≠ 0) で、頂点は
   ν_p = (τ_K²/2)Tr(τ²N(u)^{q−1}) = −t_P(ζ^{label(p)})。
   ν は label に関し周期 q+1、各値ちょうど 4 軌道。
   χ(γ_p) = −χ(−2)(−1)^{label(p)} (ノルムの平方性
   χ_q(N_{K/GF(q)}(X)) = χ_K(X) = (−1)^{label} がパリティ因子)。
4. **主計数定理 (Thm 4.1)**: 各 t₀ の線数 N(t₀) は
   N(t₀)(q+1) = Σ_p [1 + χ(γ_p)χ(t₀ − ν_p)] で、右辺の補正項は
   label 和 Σ_u (−1)^u χ(t₀ − ν_u) が u ↔ u+q+1 で
   (ν 同値・パリティ反転) 恒等的に相消して 0。
   よって N(t₀) = q²+1 = 2 軌道 = 1 M-対、
   M-対 ↔ t ∈ GF(q) は全単射。
5. **厳密 Gram と (Span) (Lem 5.1, Thm 5.2-5.3)**: 古典 Jacobi 和
   Σ_t χ(t−a)χ(t−b) = (q−1)δ_{ab} − (1−δ_{ab}) から
   G = 4(qI_h − εε^T)、固有値 4q (h−1 重)・2(q−1)、
   rank G = h、det G = 4^h q^{h−1}(q−1)/2。
   特に (Span) は全奇素数 q で成立し、K3067 Thm B(ii) が適用
   できる: 有効 y = t 族 (3^h、全て S 対称) は無条件の定理。

## 根拠

- 手証明: notes/span-proof.md (K3051/K3052 の証明済み補題のみに
  依存し、新規補題はすべて本文内で証明)。
- 機械検証: t_span.py V1-V6 を q = 3,5,7,11,13,17,19,23 で
  ALL PASS (V3 の全 rep×全 pair 文字公式照合と V4 の Gram 成分
  照合が本体、V5 のパリティ相消和が Thm 4.1 の核心の直接検証)。
- q = 23 点側 census (census_q23.py): 崩壊系による無条件計算で
  C(12, m/2) と完全一致、C' の q = 23 検証 (全 4095 mixed
  ペア集合が 0 符号パターン) も PASS。

## 限界・今後 (open)

- **予想 C' (z-kill)** は引き続き open (q ≤ 23 で verified:
  z-rank full、全 mixed y 0 寄与)。文字公式 (2.2) により
  z-体系の解析は非対称 rep の secant split 構造 (Δ_j の
  (2,0)/(1,1) 分岐、K3052 Lem 7.5) に帰着し、次の攻撃対象。
- 双璧 M-対と t 値の対応 (どの双璧対が GF(q)∖{t_P} のどの値を
  持つか) は計算可能だが本項では不要。(Span) には非対称側の
  {t_P} 全単射と Thm 4.1 の計数で十分。
- 線側 census の q = 23 セルは 2^24 MITM メモリで未計算
  (点側のみ新規セル追加)。

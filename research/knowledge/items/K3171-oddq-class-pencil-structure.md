---
id: K3171
title: "類pencil構造定理(奇数qノルム模型、全奇素数qでproved): 類c割線方程式はPG(1,q)係数線形のpencil(det(Nu,g_c)r²+det(n,g_c)r+det(Nv,g_c)=0)、割線y値のVieta閉形式 y=[±C·e_c−det(W,g_c)]/(2α_c²)(W=Cn+2ANu∈K)、判別式の接線類因数分解 Δ_c=κ_j·det(g_{i1},g_c)·det(g_{i2},g_c)、接線類対のデッキ公式 {class(W±2sNu)}={i1,i2}(C≠0)/{class(Nu),class(λ²Nu−4Nv)}(C=0)、接線半ビットは割線公式の退化値 χ(y(i))で u_P=χ(y(i1)y(i2))。退化類はc=class(Nu)(∞点の類)で常に線形。独立数値検証はq≤37全PASS"
kind: proposition
status: proved
topics: [geometry, algebra, number-theory]
aliases:
- class-pencil structure theorem: for every odd prime q and every asymmetric rep line j = <u0, v2> (m = tau*tau_K) of the odd-q norm model, with the parametrization x = r*u0 + v2 (r in P^1(GF(q))), Q(r) = N(x) = Nu r^2 + n r + Nv, deck (A,B,C) (split convention A = -det(Nu,Nv), B = det(Nv,n), C = det(Nu,n), det = a_x b_y - b_x a_y on K = GF(q^2)), and class reps g_c = g2^c: (P1) the class-c points of the line are exactly the GF(q)-roots of det(Nu,g_c) r^2 + det(n,g_c) r + det(Nv,g_c) = 0; the coefficients are linear in the PG(1,q)-coordinates of g_c, so the family is a pencil of quadratics and c -> [a_c:b_c] bijects Z_{q+1} with PG(1,q). (P2) alpha_c = 0 iff c = class(Nu) (the r = infinity point's class); there the equation is linear and the class is always secant or tangent. (P3) for secant c with alpha != 0: {y1,y2} = {[C e_c - det(W,g_c)]/(2 alpha^2), [-C e_c - det(W,g_c)]/(2 alpha^2)} with W = C n + 2A Nu in K, e_c = sqrt(Delta_c), Delta_c = beta^2 - 4 alpha gamma; y1 y2 = (A^2+BC)/alpha^2, y1+y2 = -det(W,g_c)/alpha^2; chi(y1) = chi(y2) is equivalent to chi(A^2+BC) = +1 (new proof of the secant same-label coincidence). (P4) Delta_c = kappa_j det(g_i1,g_c) det(g_i2,g_c) for ALL classes c, kappa_j in GF(q)*, {i1,i2} = tangent classes; the selection bit [c secant for j] = [chi(Delta_c) = +1]. (P5) tangent classes from deck alone: C != 0: {class(W-2s Nu), class(W+2s Nu)} = {i1,i2} with s = sqrt(A^2+BC) in GF(q)* (exists by K3077 Thm SZ + K3111); C = 0 (n = lambda Nu): {class(Nu), class(lambda^2 Nu - 4 Nv)} = {i1,i2}. (P6) tangent halfbits are the degenerate values: halfbit = chi(y(i)) with y(i) = -det(W,g_i)/(2 alpha_i^2), u_P = chi(y(i1) y(i2)) - a second independent route to u_P besides K3136 Lemma VI
- proof method: (P1) class condition (Q(r)/g_c)^q = Q(r)/g_c expands via x^q g - x g^q = (g2-g2^q) det(x,g); (P3) expansion of Q at the quadratic-formula root plus the 3-vector Pluecker identities n alpha - Nu beta = g C, Nv alpha - Nu gamma = -g A; the product formula uses the binary-form identity det(W,.)^2 - C^2 Delta(.) = 4(A^2+BC) det(Nu,.)^2 proved coefficient-wise; (P4) Delta(.) is a nonzero binary quadratic form vanishing exactly at the 2 distinct tangent classes, and the forms vanishing at 2 distinct PG(1) points form a 1-dim space; (P5) compares the two factorizations of the same form (C != 0) resp. uses Delta = det(Nu,.) det(lambda^2 Nu - 4 Nv, .) (C = 0)
- E-matrix consequence: delta_{P,j} = chi(y_j(c_P(j))) = chi(2) chi(C_j e_c - det(W_j, g_c)) with e_c = sqrt(kappa_j det(g_i1,g_c) det(g_i2,g_c)) - the U1 character-sum route (G = E^T E, K3134/K3162) now has fully explicit summands; the sqrt(Delta_c) factor is the precise obstruction behind the 2015z/2215z negative results on pure GF(q) character formulas for delta
- independent re-proof (P0, known via K3109): {t_P} = {t : chi(t^2 - N(m^2)) = -1} via z_P not in GF(q) => minimal polynomial irreducible => discriminant 4(t^2-c) nonsquare
scope: 全奇素数 q、W(3,q) ノルム模型の非対称 rep 線。証明は純代数(既存の証明済み事実: 接線類対の存在・一意性と h-1 割線類(K3052 Thm B / K3071)、デッキと χ(A^2+BC)(K3077/K3111)、halfbit 枠組み(K3136)のみに依存)。数値検証(q≤37)は独立実装による照合であり証明の一部ではない。
evidence: 全称導出はキット notes/notes-0500z.md §1-§7。独立数値検証 verify_struct.py (S0-S7、q∈{5,7,11,13,17,19,23,29,31,37} ALL PASS、1176 割線類検査・退化ケースは行ごとにちょうど1個(すべて c=class(Nu)、§2の予言どおり)、fails 0)。outputs/verify_struct.json。
relations:
- type: depends_on
  target: K3077
  note: "デッキ係数 (A,B,C) と Thm SZ(双璧 ⟺ χ(A²+BC)=−1 ⟹ 非対称行では s=√(A²+BC)∈GF(q)* が存在)"
- type: depends_on
  target: K3052
  note: "接線類対の存在と一意性(Thm B)。P4 の零点集合が2 distinct points であることに使用"
- type: depends_on
  target: K3071
  note: "線-類 incidence(h−1 割線類・2 接線類)と類対 involution の fixed-point-free 性(ペア分割)"
- type: depends_on
  target: K3136
  note: "halfbit = (N/g2^c)^{(q−1)/2} 枠組み(Lemma HB)。y 値 = halfbit の引数そのもの"
- type: extends
  target: K3136
  note: "半ビット閉形式を接線・固定点側から全類の pencil 構造へ拡張。u_P への第2独立路(P6)"
- type: related
  target: K3109
  note: "trace 形 disc·N(c_i)=2(t_j−t_P) の Δ_c は (P1) と比例(係数は平方)なので χ(Δ_c)=χ(2(t_j−t_P))×(類のみの因子)が従い、選択ビットが t 値差で書ける。正確な正規化は K3174(Theorem PN: Δ_c=γ_q·η^c·(t_j−t_P)、γ_q=−2/(ηδ²) は q-only)で解決済み。{t_P}=χ(t²−c)=−1 側の独立再証明も記録"
- type: related
  target: K3162
  note: "U1 ⟺ det C≠0 のコア還元に対し、pencil 構造は G=E^T E の成分の明示的和項を与える(Jacobi 和路線の入力)"
- type: related
  target: K3134
  note: "G の非対角成分が小さい事実の説明に向けて: 和項 δ_{P,j} が (A,B,C,α,β,√Δ) で明示的に書けた"
- type: related
  target: K3163
  note: "ker B の零和3分割(q=11,17,41)の t 空間構造を pencil で幾何化する未解決リード(§8)"
artifacts:
  - path: research/experiments/oddq-class-pencil-0500z-20261224/scripts/verify_struct.py
    role: verifier
    note: "S0-S7 検証器(割線点の直接根検査・退化線形ケース・接線点二重根検査を含む)"
  - path: research/experiments/oddq-class-pencil-0500z-20261224/outputs/verify_struct.json
    role: output
    note: "q∈{5,...,37} 全結果(ALL PASS、fails 0、退化ケース計数)"
  - path: research/experiments/oddq-class-pencil-0500z-20261224/notes/notes-0500z.md
    role: proof-note
    note: "§1-§7 全称導出、§3b 形式恒等式 (F) の係数ごとの証明、§8 U1 リード"
date: 2026-12-24
---

# 類pencil構造定理

## 命題(status: proved、全称)

非対称 rep 線 j = 〈u₀, v₂〉(m = ττ_K)、パラメータ化 x = r·u₀ + v₂
(r ∈ P¹(GF(q)))、Q(r) = Nu r² + n r + Nv、デッキ (A, B, C)
(split 規約)、類代表 g_c = g2^c に対して:

1. **(P1) 類pencil**: 類 c の割線/接線点は GF(q) 2次方程式
   det(Nu,g_c)·r² + det(n,g_c)·r + det(Nv,g_c) = 0 の根として
   与えられる。係数は g_c の PG(1,q) 座標 [a_c:b_c] に線形で、
   {Q_c} は2つの固定 GF(q) 2次式が張る pencil。c ↦ [a_c:b_c] は
   Z_{q+1} → PG(1,q) の全単射。
2. **(P2) 退化類**: α_c = 0 ⟺ c = class(Nu)(∞ 点の類)。そこでは
   方程式は線形で、その類は常に割線(∞ 点 + 有限根 1 個)または
   接線(∞ 点のみ)。各行の退化類はちょうど1個。
3. **(P3) Vieta 閉形式**: 割線 c(α ≠ 0)の 2 点の y 値
   y = N(x)/g_c ∈ GF(q)* は
   y = [±C·e_c − det(W,g_c)]/(2α_c²)、W = C·n + 2A·Nu ∈ K、
   e_c = √Δ_c と明示的に書ける。
   y₁y₂ = (A²+BC)/α_c²、y₁+y₂ = −det(W,g_c)/α_c²。
   χ(y₁) = χ(y₂) ⟺ χ(A²+BC) = +1(非対称性)であり、
   割線 same-label 事実の別証明を与える。
4. **(P4) 判別式因数分解**: Δ_c = κ_j·det(g_{i₁},g_c)·det(g_{i₂},g_c)
   (全類 c、κ_j ∈ GF(q)*)。選択ビット
   [c が線 j の割線類] = [χ(Δ_c) = +1]。
5. **(P5) 接線類のデッキ公式**: C ≠ 0 のとき
   {class(W−2sNu), class(W+2sNu)} = {i₁,i₂}、s = √(A²+BC)。
   C = 0(n = λNu)のとき {class(Nu), class(λ²Nu−4Nv)} = {i₁,i₂}。
   接線類対 τ_j がデッキデータのみから計算できる。
6. **(P6) 接線半ビットの退化**: 接線類 i では e_i = 0 で
   halfbit = χ(y(i))、y(i) = −det(W,g_i)/(2α_i²)、そして
   u_P = χ(y(i₁)·y(i₂))。u_P への K3136 Lemma VI とは独立な第2路。
7. **(P0) 再証明(既知)**: {t_P} = {t : χ(t²−N(m²)) = −1}
   (K3109 系)。z_P ∉ GF(q) ⟹ 既約 ⟹ 判別式 4(t²−c) 非平方
   という短い独立証明を記録。

## 意義

- E 行列の成分 δ_{P,j} = χ(y_j(c_P(j))) が (A,B,C,α,β,√Δ) の
  明示的 GF(q) 式で書けた。√Δ_c が純文字公式を阻む因子の正体であり、
  2015z/2215z の否定的結果と整合する。
- (U1) への Jacobi 和路線(K3134 残課題、K3162 のコア還元)の
  和項が完全に明示化された。Δ_c ∝ trace 形 disc(K3109 の
  disc·N(c_i) = 2(t_j−t_P))を経由して選択ビットが t 値差で
  書ける見通し(正規化は K3174 で解決済み: Δ_c = γ_q·η^c·(t_j−t_P)、
  γ_q = −2/(ηδ²) は q-only)。
- 接線類対・接線半ビット・u_P がすべてデッキ側のデータから
  構成できることを意味し、E/F 行列の幾何データ非依存構成に道を開く。

## 根拠

- 証明: キット notes/notes-0500z.md §1–§7(全称、純代数)。
  形式恒等式 det(W,·)² − C²Δ(·) = 4(A²+BC)det(Nu,·)² は
  §3b で係数ごとに証明。
- 独立検証: verify_struct.py S0–S7、q ∈ {5,...,37} ALL PASS
  (1176 割線類検査、fails 0、退化ケースは行ごと 1 個)。
  検証は証明の代替ではなく照合。

## 限界・今後

- χ(Δ_c) と t 値差を結ぶ正規化定数の決定(§8 リード)は
  K3174(Theorem PN)で解決済み(γ_q = −2/(ηδ²)、q-only)。
- ker B の零和 3 分割(K3163)の pencil による幾何化は未着手。
- q = 41 の数値照合は 0540z セッションで実施済み
  (research/experiments/oddq-pencil-normalization-0540z-20261224/outputs/verify_struct_q41.json、
  S0–S7 ALL PASS。証明は全称なので影響なし)。
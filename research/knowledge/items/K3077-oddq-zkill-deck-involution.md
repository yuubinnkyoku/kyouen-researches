---
id: K3077
title: "デッキ対合定理(奇数 q ノルム模型): クラス写像 φ_L のデッキ対合 ι_L=(Ar+B)/(Cr−A)∈PGL₂(GF(q)) はノルム形式 N(r)=N_ur²+nr+N_v の K-根 ρ₁,ρ₂ を常に交換する(Lemma SWAP: B·N_u=A·n+C·N_v、成分展開で即時に消える形式恒等式)。このとき N(r)/G(r)≡κ'=(A²+BC)⁻¹(定数、G=N-形式の (Ar+B,Cr−A) 評価)となり、(i) Theorem S: 全非拡散線 L の全クラス(割線・接線・外部)の分割文字は σ(L)=χ_q(A²+BC) でクラスに依らず一定、(ii) Theorem SZ: σ(L)=+1 ⟺ ι_L 双曲型(A²+BC 平方)⟺ 接線クラス 2 個 ⟺ 非対称 M-対、σ(L)=−1 ⟺ 楕円型 ⟺ 接線クラス 0 個 ⟺ 双璧 M-対。K3067/K3071 の残課題だった σ 二分法の非対称側が全称証明で確定し、予想 C'(z-kill)は「全非対称行 σ=+1(証明済み)の剛性 z-系が非空混合ペア集合に対し常に不能」という純組合せ命題に帰着した"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- deck involution theorem: the class map phi_L(r) = [N'(r):N''(r)] (direction of N(r) in K = GF(q)+GF(q)g2) has deck involution iota(r) = (Ar+B)/(Cr−A), A = a2v1−a1v2, B = n2v1−n1v2, C = n2a1−n1a2 from the GF(q)-components of (N_u, n, N_v); verified by direct root-pair computation (the other root of the fiber quadratic tN'−sN'' at [s:t]=phi(r)) including r=0, r=infinity
- Lemma SWAP: B·N_u − A·n − C·N_v = 0 holds identically in K for ANY (N_u,n,N_v) (both g^0 and g^1 components cancel term-by-term); hence iota swaps the norm-form roots rho± = (−n±m)/(2N_u), m² = n²−4N_uN_v
- Theorem S (split uniformity, universal proof): G(r) = N_u(X−rho1Y)(X−rho2Y) at (X,Y)=(Ar+B,Cr−A) factors as N_u(A−rho1C)(A−rho2C)(r−rho2)(r−rho1) by SWAP, so N/G ≡ kappa' = N_u/Lambda = (A²+BC)^{−1} (second use of SWAP in Lambda = N_uA²+nAC+N_vC² = N_u(A²+BC)); since N(x_r)/N(x_iota(r)) = kappa'·(Cr−A)² and same point orbit ⟺ norm ratio in (GF(q)*)² (g2^{2(q+1)} = squares of GF(q)*), every class of L has split character chi_q(kappa') = chi_q(A²+BC), independent of the class
- Theorem SZ (sigma dichotomy, universal proof): fixed points of iota solve Cr²−2Ar−B=0 with discriminant 4(A²+BC); size-1 fibers = fixed points = tangent classes; tangent count is even (sum_c |L∩Z_c| = q+1) and at most 2, so {0,2}; parabolic case A²+BC=0 (one fixed point) is excluded by parity; hence sigma(L)=+1 iff hyperbolic iff 2 tangent classes iff asymmetric M-pair, sigma(L)=−1 iff elliptic iff 0 tangent classes iff twin M-pair
- consequence for C': with SZ the asymmetric z-rows all have sigma_j=+1 (every non-tangent pair contributes exactly ±2 at one secant class, no external pairs), twin rows vanish (CC2/K3067), so C' reduces to the pure combinatorial impossibility of the rigid sign system; delta_{P,j} (orbit half-bit) is NOT determined by the product N1N2 (needs mod 4(q+1) data)
scope: 全奇素数 q、W(3,q) ノルム模型の全非拡散線。接線クラス数と M-対型(非対称/双璧)の一致は、2026-12-24 の K3126 Lemma TWIN-Δ により直接証明に格上げされた(旧: structure() 判定による模型事実、q≤31 全走行検証)。A²+BC≠0(放物型排除)も同じ検証に含まれる。
evidence: 証明は research/experiments/oddq-zkill-2015z-20261223/notes/zkill-structure.md §1–4(成分展開・因数分解のみ、有限計算に依存しない)。機械検証 deck_analysis.py: D1(SWAP 恒等式)・D2(kappa'=(A²+BC)^{−1} の GF(q) 元としての一致)・T1(N/G∈GF(q))・T2(psi=chi_q(N/G) は不動点で+1・他で一定)・T3(不動点=接線クラス、非対称2/双璧0)・T4(sigma と M-対型の一致)が q∈{5,7,11,13,17,19,23,29,31} の全 M-対代表で ALL PASS、全ケース SWAP。
relations:
- type: depends_on
  target: K3067
  note: z-体系・M-対・profile の定義と双璧行消滅(CC2)は K3067 の崩壊定理による
- type: related
  target: K3071
  note: t-パラメータ化・Gram 行列の文脈。SZ により K3071 系の解析で非対称行 sigma=+1 を仮定不要にできる
- type: related
  target: K3126
  note: "K3126 Lemma TWIN-Δ(双璧ブリッジ)は本項の Theorem S・SZ が本体。K3126 は本項が模型事実として残した「接線クラス数 ⟺ M-対型」の直接証明を与え、Thm S/SZ を Δ≡0 (CC2 幾何学的方向) に接続した"
artifacts:
- path: research/experiments/oddq-zkill-2015z-20261223/notes/zkill-structure.md
  role: proof-note
  note: Theorem S・SZ の完全証明と C' 剛性化、未解決一覧
- path: research/experiments/oddq-zkill-2015z-20261223/scripts/deck_analysis.py
  role: verifier
  note: D1,D2,T1-T4 の機械検証(q≤31)
- path: research/experiments/oddq-twin-bridge-0100z-20261224/notes/twin-bridge.md
  role: proof
  note: "Thm S/SZ からの Lemma TWIN-Δ の導出(2026-12-24 0100z)。本項の模型事実の直接証明と K3053/K3067/K3079 への CC2 接続"
---

# デッキ対合定理(Theorem S・SZ)

## 主張

奇素数 q・ノルム模型(K3067 の記号)。非拡散線 L の正規化基底 (u,v)、
ノルム多項式 N(r) = N_ur²+nr+N_v ∈ K[r](判別式 m²、GF(q)² 上非退化等方なし)。
N = N'+N''g2(N',N''∈GF(q)[r]) としてクラス写像は方向写像
φ(r) = [N'(r):N''(r)] と書ける(K*/GF(q)* ≅ PG¹(GF(q)))。

1. **デッキ対合の明示式**: ファイバー(クラスの線上点)は二重対称形式
   tN'−sN'' の PG¹(GF(q)) 零点集合で、「もう一方の点」は
   ι(r) = (Ar+B)/(Cr−A) ∈ PGL₂(GF(q))(A,B,C は N_u,n,N_v の GF(q) 成分の
   2×2 小行列式)で与えられる。r=0, r=∞ は別計算で同じ式に一致。
2. **Lemma SWAP**: B·N_u−A·n−C·N_v = 0 が N_u,n,N_v ∈ K について恒等的に
   成立(g⁰,g¹ 成分とも項別に相殺)。よって ι(ρ₁)=ρ₂(ノルム形式の根交換)。
3. **Theorem S**: G(r)(=N-形式の (Ar+B,Cr−A) 評価)は
   G = N_u(A−ρ₁C)(A−ρ₂C)(r−ρ₂)(r−ρ₁) と因数分解され、
   N/G ≡ κ' = N_u/Λ = (A²+BC)⁻¹(Λ=N_uA²+nAC+N_vC²、SWAP をもう一度使用)。
   N(x_r)/N(x_ι(r)) = κ'(Cr−A)² と「同一軌道 ⟺ ノルム比 ∈ (GF(q)*)²」
   (g2^{2(q+1)} がちょうど GF(q) の平方元群)から、全クラスの分割文字は
   σ(L) = χ_q(A²+BC) で一定。
4. **Theorem SZ**: ι の不動点 = サイズ 1 ファイバー = 接線クラス。
   不動点方程式 Cr²−2Ar−B=0 の判別式は 4(A²+BC)。接線クラス数は
   Σ_c|L∩Z_c| = q+1 と |L∩Z_c|∈{0,1,2} で偶数、不動点は高々 2 個なので
   {0,2}(放物型 A²+BC=0 は偶数性で排除)。よって
   σ(L)=+1 ⟺ 双曲型 ⟺ 接線 2 個 ⟺ 非対称 M-対、
   σ(L)=−1 ⟺ 楕円型 ⟺ 0 個 ⟺ 双璧 M-対。

## C' への帰着

K3067 の z-体系で非対称行は全て σ_j=+1(全ペア ±2 寄与・外部ペアなし)、
双璧行は Δ≡0 で消滅。よって C' は「剛性 z-系(行: 各非対称 j の
Σ_{P∈S\τ_j}2δ_{P,j}z_{c_P(j)} + 接線ペア項 = 0)が非空混合 S に対して
常に符号解をもたない」という純組合せ命題になった。δ_{P,j}(半ビット)は
積 N₁N₂ からは決まらず mod 4(q+1) の情報が必要(S4 結果式の限界)。

## 限界・未解決

- C' 自体の全称証明は未解決(K3078 が q≤23 の厳密 DFS 検証)。
- 接線クラス数 ⟺ M-対型 の一致は **K3126 Lemma TWIN-Δ (2026-12-24)
  で直接証明された**(旧: 模型事実・q≤31 検証)。Thm S/SZ から
  Δ≡0 (CC2 幾何学的方向) への接続も同時に閉じた。
- δ_{P,j} の閉形式(半ビット)は未解決。

---
id: K3067
title: "点側クラス崩壊定理: 奇数 q ノルム模型の σ 不変点側 census 系は quadric クラスごとの (y, z) 体系に崩壊する。x ∈ {0,1}^{2(q+1)} をクラス i ごとに y_i = x_{P_i}+x_{P_{i+q+1}} ∈ {0,1,2}、z_i = x_{P_i}−x_{P_{i+q+1}} ∈ {−1,0,1} に分解すると、m-ovoid 条件は (a) y-体系 (拡散 2 行 + 非拡散 M-対代表 q 行の profile 類方程式)、(b) z-体系 (非対称 M-対代表 (q+1)/2 行、双璧行は Δ≡0 で消滅)、(c) クラスごとの結合条件 (y,z) ∈ {(0,0),(1,1),(1,−1),(2,0)} の同値な連立系になる (Thm A、全奇数 q で証明)。y-体系の解構造も解明: t 族 (y_i = y_{d−i}、各 quadric ペアに t_P ∈ {0,1,2}、m = Σt_P) は常に解に含まれ (Thm B(i)、2-ovoid 定理の profile 形式から)、解が t 族のみ ⟺ 反対称 profile 部 r⁻_j = r_j − 1 が反対称クラス空間 A を張る (Thm B(ii) 還元、含意方向は証明)。Gram 行列 G = 4Σ_j ρ_jρ_j' は K3071 により厳密に G = 4(qI − εε^T) と確定 (rank h、det 4^h q^{h−1}(q−1)/2)、(Span) は全奇数 q で解決済み"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- point-side class collapse: substituting x = ((y+z)/2, (y-z)/2) per quadric class i in Z_{q+1}, the 2(q+1) per-line-orbit census equations of a sigma-invariant point set become (a) 2 spread rows sum_{i=p mod 2} y_i = m plus q profile rows sum_i y_i profile_j(i) = 2m (one per non-spread M-pair rep), (b) (q+1)/2 sign rows sum_i z_i Delta_j(i) = 0 (one per asymmetric M-pair rep; twin rows vanish identically), (c) per-class coupling; proved for every odd prime q from CC1 (spread columns are parity indicators), Cor 6.5 (col(Mj) = swap(col(j))) and CC2 (twin columns equal), grouping line orbits into M-pairs and taking sum/difference
- Lemma 15.1: every y-solution of (a) satisfies 1·y = 2m, by the double counting sum over all 2(q+1) line orbits of profile_j(i) = 2(q+1), spread contribution 1, non-spread M-pair equality profile_{Mj} = profile_j, hence q per class from the q non-spread reps
- Theorem B(i): the t-family (y pair-constant under the 2-ovoid involution i -> d-i, d = class(tau^2) odd) always solves (a); each quadric pair straddles both label parities (d odd) and profile_j(i) + profile_j(d-i) = 2 (the K3051 2-ovoid theorem in profile form)
- Theorem B(ii) reduction: if the antisymmetric parts r-_j = r_j - 1 span the antisymmetric class space A (dim (q+1)/2) then every rational solution of (a) is a t-family point (proof: w = y - Sy is antisymmetric, orthogonal to spread rows by the parity flip and to profile rows by Lemma 15.1 + Lemma 16.1, hence w = 0 under the spanning); equivalently the kernel of the homogeneous system in (y, m) is exactly the t-subspace
- Theorem B(iii): the Gram matrix G[P,P'] = 4 sum_j rho_j(P) rho_j(P') on the antisymmetric basis has diagonal 4(q-1) (proved: a non-spread rep meets the quadric pair P in profile 2+0 unless it is the tangent M-pair of P, unique by the K3052 tangent bijection, where the profile is 1+1); off-diagonal exactly -4 eps_P eps_P' and G = 4(qI - eps eps^T), hence rank(G) = (q+1)/2 and det G = 4^h q^{h-1}(q-1)/2 for every odd prime q (proved in K3071 via the t-parametrization of non-spread lines and classical Jacobi sums; previously verified at q <= 19)
- Conjecture C' (z-kill, open): every mixed t (some t_P = 1) is killed by the z-system (forced signs z_i = +-1 on y_i = 1 classes solve no z-row); together with the spanning claim it is equivalent to the point-side census closed form C((q+1)/2, m/2) for all odd q (completeness of the quadric-pair-union family, the point-side half of the K1822/K3051 census conjecture); the spanning half is now proved (K3071), so the closed form is conditional on C' alone; verified at q <= 23 (z-matrix full row rank, all mixed y contribute 0 sign patterns, single-pair kill at q = 7, 11; q = 23 via census_q23.py in the K3071 kit, all 4095 mixed-pair sets killed, census = C(12, m/2) unconditionally)
relations:
- type: depends_on
  target: K3051
  note: "2-ovoid ペアリング定理の profile 形式 (profile_j(i)+profile_j(d−i) = 2、Thm B(i) の鍵) と d = class(τ²) が奇 (Lem 1.2、ペアがパリティを跨ぐことの鍵)、非拡散線のケース分析 (2+0 vs 接線 1+1、Gram 対角の証明に使用)"
- type: depends_on
  target: K3052
  note: "線軌道の M-対構造 (2 拡散 + (q+1)/2 非対称 + (q−1)/2 双璧)、Cor 6.5 (col(Mj) = swap(col(j)))、接線ペア全単射 (B4、Gram 対角 4(q−1) の証明に使用)"
- type: depends_on
  target: K3053
  note: "CC1 (拡散列 = パリティ指示)、CC2 (双璧同一列 → Δ≡0)、類崩壊の枠組み。本項はその点側対応物"
- type: extends
  target: K3053
  note: "線側 m=(q+1)/2 のクラス崩壊 (Thm 12.2) を点側全 m に拡張。線側が (拡散, 半分双璧対) の選択問題に落ちたのと対称に、点側は (y, z) の (値, 符号) 問題に落ち、y 側は t 族に構造化された"
- type: related
  target: K1822
  note: "K1822 点側閉形式 C((q+1)/2, m/2) の完全性 (ペア合併のみ) は (Span) 解決後は予想 C' のみを残す (Cor 17.1)。q ≤ 23 で有限検証、点側 q = 23 セルは K3071 キットで computed"
- type: related
  target: K3071
  note: "本項の open problem (Span) (r⁻_j の張り性 ⟺ rank G = h) を K3071 が全奇素数 q で証明。Thm B(iii) の観測 (対角 4(q−1)、非対角 ±4) は厳密値 G = 4(qI − εε^T) に確定し、Thm B(ii) が無条件で適用可能になった (valid y = t 族、3^h、全 S 対称)"
artifacts:
- path: research/experiments/oddq19-pointside-1537z-20261223/notes/pointside-collapse.md
  role: proof
  note: "完全証明 (§13 setup、§14 Thm A、§15 Lem 15.1、§16 Thm B と Gram、§17 予想 C'、§18 検証表と status summary)"
- path: research/experiments/oddq19-pointside-1537z-20261223/scripts/pointside_collapse.py
  role: verification-script
  note: "崩壊系 census (y-MITM + 符号計数) と直接 MITM の全 m 照合、z-行列 rank、mixed y 計数 (q = 3..19)"
- path: research/experiments/oddq19-pointside-1537z-20261223/scripts/y_structure_analysis.py
  role: verification-script
  note: "T1-T6 (profile pairing、t 族妥当性、同次系核 = t 部分空間、Gram rank、z-rank) の有理数厳密計算 (q = 3..19)"
---

# 点側クラス崩壊定理

## 命題 (status: proved、全奇素数 q; 予想 C' は本文内に open として明記)

K3052/K3053 (線側) の点側対応物。奇数 q ノルム模型で σ 不変点集合
x ∈ {0,1}^{2(q+1)} の m-ovoid 条件を、quadric クラス
i ∈ Z_{q+1} (Q_i = P_i ∪ P_{i+q+1}) ごとの

    y_i = x_{P_i} + x_{P_{i+q+1}} ∈ {0,1,2}
    z_i = x_{P_i} − x_{P_{i+q+1}} ∈ {−1,0,1}

に分解すると:

1. **定理 A (クラス崩壊)**: m-ovoid ⟺ (a) y-体系
   (拡散 2 行 Σ_{i≡p} y_i = m + 非拡散 M-対代表 q 行
   Σ_i y_i profile_j(i) = 2m)、(b) z-体系 (非対称 M-対代表
   (q+1)/2 行 Σ_i z_i Δ_j(i) = 0、双璧行は Δ ≡ 0 で消滅、
   拡散行に z は現れない)、(c) 結合
   (y_i, z_i) ∈ {(0,0), (1,1), (1,−1), (2,0)}。
   証明: 線軌道を M-対にグループ化し和と差を取る
   (CC1・Cor 6.5・CC2 のみを使用)。
2. **補題 15.1**: (a) の解はすべて 1·y = 2m (二重計数)。
3. **定理 B(i)**: t 族 (y_i = y_{d−i}、m = Σ t_P) は (a) の解
   (d 奇でペアがパリティを跨ぐ + profile 形式の 2-ovoid 定理)。
4. **定理 B(ii) 還元**: r⁻_j = r_j − 1 (Lem 16.1) が反対称クラス空間
   A を張れば、(a) の有理解はすべて t 族 (系: valid y = 3^h)。
   含意方向は証明済み。同値性 (kernel(H~) = t 部分空間) も証明済み。
5. **定理 B(iii)**: Gram G = 4Σ_j ρ_jρ_j' は対角 4(q−1)
   (2-ovoid ケース分析 + 接線全単射から証明)、
   非対角は 4×奇数 (q−2 個の非零項、パリティ証明)。
   **K3071 により厳密値が確定**: 非対角は正確に −4ε_Pε_P' で
   G = 4(qI_h − εε^T) (ε_P = χ_q(2)s_P^{(q+1)/2})、
   固有値 4q (h−1 重) と 2(q−1)、rank G = h、
   det G = 4^h q^{h−1}(q−1)/2 (全奇素数 q、Jacobi 和による)。

## 根拠

- 手証明: notes/pointside-collapse.md §13-16 (K3051/K3052/K3053
  の証明済み補題のみに依存し、新規補題はすべて本文内で証明)。
- 機械検証: pointside_collapse.py (崩壊 census vs 直接 MITM、
  q = 3,5,7,11,13,17,19 の全 m で完全一致 = 相互検証)、
  y_structure_analysis.py (T1-T6 の有理数厳密計算、q ≤ 19)。
- (Span) の全称証明と厳密 Gram は K3071 (t パラメータ化、
  t_span.py で q = 3..23 の機械検証)。

## 限界・今後 (open)

- **(Span): 解決済み (K3071)**。r⁻_j の張り性は全奇素数 q で
  証明され (非拡散線の t 不変量と profile 文字公式
  profile−1 = ε_Pχ(t−t_P) から Gram = 4(qI−εε^T)、rank h)、
  Thm B(ii) が無条件で適用される: valid y = t 族 (3^h、全 S 対称)。
- **予想 C' (z-kill)**: mixed t (t_P = 1 を含む) は z-体系に全て
  殺される。q ≤ 23 で verified (z-行列 full row rank、
  3^h − 2^h 個の mixed y は全て 0 寄与、単一 mixed pair でも
  0/4 符号組が生存しない、q = 23 は K3071 キット census_q23.py
  で全 4095 mixed 集合を検証)。全称証明は未解決。
- C' ⟹ 点側 census 閉形式 C((q+1)/2, m/2) の全奇数 q
  完全性 (Cor 17.1、(Span) の条件は解消済み)。
  現時点の完全性は有限列挙 (q ≤ 19) + q = 23 崩壊系計算
  (無条件・新規セル) の computed。

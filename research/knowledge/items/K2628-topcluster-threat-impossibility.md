---
id: K2628
title: "命題 G2（top-cluster 脅威の構造的不可能性・q0=2・全称・初等）: W ≡ 2 mod 4 のクラスではいかなる top-cluster 5 点部分集合 {(±a, ±b), (0, m)} も span_rot = 2a+2b ≤ W+6 を満たさない。ケース B（span = 2a ≥ m+b）は 2b ≤ 6 → b ∈ {1,3} → (m,a) = (5,4) のみで W = 8 ≡ 0 mod 4 はスコープ外、ケース A（span = m+b ≥ 2a）は δ = 2a+b−m ≤ 6 かつ δ ≡ b−m ≡ 0,2,6 mod 8（M・a ≡ 0 mod 4）で、δ = 0（a(3a+4b) = 0）・δ = 2（4b(a−1) = −3a²+8a−4 < 0）・δ = 6（4b(a−3) = −3a²+24a−36、唯一解 (a,b,m) = (4,3,5) はスコープ外）のいずれも解なし。K2626 が open として残した top-cluster 窄間（異符号 b・span = W+2・δ = 2）は未観測ではなく構造的に不可能。あわせて補題 E1′（E1 の強化・全称）: E1 の場合分けは隣接性を使わないため、垂直対 rung r + シングル rung s（間隔任意）でも range_y ≥ y(r)+y(s)、span ≤ W+2 の全 edge 構成はペア/シングル rung 高さ和 ≤ W+2 が必須（非隣接シングルの不在は m ≤ 20000 全列挙のみで 200000 は open）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
aliases:
- Proposition G2 (universal, elementary, hand proof): in a W = 2 mod 4 class, NO top-cluster 5-subset {(+-a, +-b), (0, m)} of B has span_rot <= W+6, so a gap-8 counterexample can never be a top-cluster. span_rot = 2a+2b (since m < a+b on the circle), span = max(2a, m+b), W <= span. Case B (span = 2a >= m+b): 2a+2b <= W+6 <= 2a+6 forces 2b <= 6, b in {1,3}; b=1 gives (m-a)(m+a)=1 (degenerate), b=3 gives (m,a)=(5,4) whose W = 8 = 0 mod 4 (out of the gap-8 scope). Case A (span = m+b >= 2a): delta = 2a+b-m <= 6 with delta = b-m mod 8 in {0,2,6} (Lemma M: b = +-m mod 8; a = 0 mod 4 gives 2a = 0 mod 8); substituting m = 2a+b-delta into a^2+b^2 = m^2: delta=0 gives a(3a+4b)=0 (degenerate only), delta=2 gives 4b(a-1) = -3a^2+8a-4 < 0 for a >= 4 (no solutions), delta=6 gives 4b(a-3) = -3a^2+24a-36 with the unique positive solution (a,b,m) = (4,3,5), again W = 0 mod 4 (out of scope)
- consequence (threat surface reduction): the K2626 top-cluster sliver (opposite-sign b, span = W+2, delta = 2) is structurally IMPOSSIBLE, not merely unobserved; G1's W-optimal exclusion is extended to all top-clusters (span = W, W+2, W+4, W+6); gap-8 counterexample candidate structures are now confined to edge-clusters (single adjacent to a pair: Type E, closed m <= 200000 by E1+census; single non-adjacent: open beyond 20000) and arc/other
- Lemma E1' (universal, elementary, strengthening of K2626's E1): the E1 case analysis never uses adjacency: any 5-subset with a vertical mirror pair at rung r and a single at rung s (ANY spacing) has range_y >= y(r) + y(s); hence every edge config with span <= W+2 requires the pair-rung/single-rung height sum <= W+2. The S2 census (5 adjacent pairs, all harmless) covers only the adjacent subcase; non-adjacent single absence is verified only by the m <= 20000 full enumeration
- machine verification (finite support): m <= 200000, all 12952 W = 2 mod 4 gap classes, all 61570 top-cluster configs (one per point (a,b) of B with a>0, b != 0): span_rot <= W+6 count is ZERO; min(span_rot - W) = 32 at (m,a,b) = (29,20,21), matching the threat-zone census min top delta = 32
relations:
- type: extends
  target: K2626
  note: G1 の W-最適 top-cluster 排除を全 top-cluster に拡張し、脅威局在化の open 窄間（top 側: 異符号 b・span = W+2・δ = 2）を閉鎖。E1 を E1′ に強化（隣接性不要）
- type: depends_on
  target: K2625
  note: 補題 M（y ≡ ±m mod 8）と a ≡ 0 mod 4（type c の座標条件）
- type: depends_on
  target: K2615
  note: 補題 1（span ≤ span_rot、δ ≥ 0）と脅威条件 span_rot ≤ W+6 の定式化
- type: related
  target: K2623
  note: gap-8 予想（W ≡ 2 mod 4 ⟹ D ≥ W+8）の脅威表面を edge-cluster + arc/other に縮小
artifacts:
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/proof.md
  role: proof
  note: §6.5 命題 G2（ケース A/B の Diophantine 解析）・§7.5 補題 E1′・§8 更新
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/scripts/g2_verify.py
  role: verifier
  note: 全 top-cluster の span_rot ≥ W+8 検証（m ≤ 200000・12952 クラス・61570 構成・脅威 0）
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/outputs/g2-topcluster-200000.json
  role: data
  note: 検証集計（脅威 0・min(span_rot−W) = 32・argmin m=29）
scope: 命題 G2 と補題 E1′ は全称・初等・手証明（Diophantine 場合分け・円方程式と脅威条件の連立）。機械検証（61570 構成・脅威 0）は有限支持で全称性の根拠ではない。K2626 の top 側窄間は閉鎖、edge 側は隣接（Type E・m ≤ 200000 不在）と非隣接（m ≤ 20000 全列挙のみ）に分かれ、非隣接・m > 20000 は open。gap-8 予想そのもの・arc/other 理論は open のまま
evidence: universal_elementary_hand_proof_caseB_b_in_1_3_only_5_4_outofscope_caseA_delta_0_2_6_diophantine_no_solutions_machine_61570_topcluster_configs_0_threats_m200000_min_spanrot_minus_W_32_m29_E1prime_adjacency_free_strengthening
---

# 命題 G2: top-cluster 脅威の構造的不可能性

## 背景

K2626 の脅威局在化は、W-最適 top-cluster を G1（δ ≡ 0 mod 8）で排除したが、
span > W の top-cluster（異符号 b で span = W+2・δ = 2 等）を open の窄間として
残していた。脅威ゾーン・センサス（m ≤ 20000）で top の min δ = 32 と観測されて
いたが、構造的理由はなかった。

## 定理

**命題 G2**: W(B) ≡ 2 mod 4 のクラスでは、いかなる top-cluster
{(±a, ±b), (0, m)} も span_rot ≤ W+6 を満たさない。

**証明**: span_rot = 2a+2b（m < a+b より）、span = max(2a, m+b)、W ≤ span。
- ケース B（span = 2a ≥ m+b）: 2b ≤ 6 → b ∈ {1, 3}。b=1 は退化、b=3 は
  (m, a) = (5, 4) のみで W = 8 ≡ 0 mod 4（スコープ外）。
- ケース A（span = m+b ≥ 2a）: δ = 2a+b−m ≤ 6、δ ≡ b−m ≡ 0, 2, 6 mod 8。
  δ=0: a(3a+4b) = 0（退化のみ）。δ=2: 4b(a−1) = −3a²+8a−4 < 0（a ≥ 4）。
  δ=6: 4b(a−3) = −3a²+24a−36、唯一の正解 (4, 3, 5) はスコープ外。∎

## 補題 E1′（E1 の強化）

E1 の場合分けは隣接性を使わない: 垂直対 rung r + シングル rung s
（間隔任意）でも range_y ≥ y(r) + y(s)。よって span ≤ W+2 の全 edge 構成は
ペア/シングル rung の高さ和 ≤ W+2 が必須。S2 センサスは隣接対のみを数えた
ため、非隣接シングルの不在は m ≤ 20000 の全列挙でのみ確認済み。

## 検証

m ≤ 200000・12952 gap クラス・61570 top-cluster 構成で span_rot ≤ W+6 は 0。
min(span_rot − W) = 32（m = 29, a = 20, b = 21）。脅威ゾーン・センサスの
min top δ = 32 と一致。

## 残る open

gap-8 反例の候補は edge-cluster と arc/other に限定された。edge 側:
隣接シングル（Type E）は m ≤ 200000 で完全不在（E1 + センサス + 全列挙）、
非隣接シングルは m ≤ 20000 の全列挙のみ。arc/other は一般理論なし。

---
id: K2627
title: "定理 T2（no-chord・q0=2）: T(B) は等 u 対も等 v 対も含まない（等 v 対は T の引き戻しでスワップ対 (y,x)、等 u 対はスワップ否定対 (−y,−x) に対応し、type c/d の座標パリティが両方を排除）。K2615 witness-window（failure は等 y/等 x の witness 弦を要求）と合わせ、T(B)・T(A)（2m² 円の type-a コセット）は全称で非 failure、D(B) ≤ 2W(B) − 2 が無条件で成立。K2624 §5 のコセット open 問題（D(B) < 2W(B)・ι/σ 固定点障害付き）を完全解決: T2 は弦の差のパリティを使わず弦の非存在を直接示すため固有点障害に当たらない（固有点 x = ±y は 2x² = m² で存在せず、仮にあっても 2 点の相異なる性と矛盾）。境界は tight（m=5 で D = 2W−2 = 14・gap(T(B)) = 2）。T1 の「D ≢ 0 mod 8」条件付けは不要になり全 m で D ≠ 2W"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
aliases:
- Theorem T2 no-chord (universal, elementary, hand proof, two routes): for odd m with |B| >= 5, T(B) = {(x-y, x+y): (x,y) in B} contains NO pair of points with equal u and NO pair with equal v. Route (i) swap pullback: an equal-v pair T(p1), T(p2) with p1 != p2 pulls back to x1+y1 = x2+y2 and equal norms, giving (x1-x2)(x1+x2-v) = 0, x1 != x2 (else same point), so p2 = (y1, x1) = sigma(p1); an equal-u pair gives p2 = (-y1, -x1) = iota(p1). Type c (x = 0 mod 4, y odd) excludes both: sigma(p) and iota(p) have ODD x-coordinate. Type d (x odd, y = 0 mod 4) excludes both: sigma(p), iota(p) have x-coordinate y = 0 mod 4, even. Route (ii) coset congruence: T(B) = {(u,v): u,v odd, u+v = 0 mod 8, u^2+v^2 = 2m^2}; an equal-v pair forces u2 = -u1 (circle) and u1 = u2 mod 8 (coset), so 2u1 = 0 mod 8, u1 = 0 mod 4, contradicting u1 odd; equal-u symmetric
- corollary (universal): by K2615 (witness-window: any failure X requires an equal-y or equal-x witness chord inside X), T(B) and T(A) are NEVER failures; via the T-identities W(T(B)) = D(B), D(T(B)) = 2W(B) (K2625 A3/A4) this is D(B) <= 2W(B) - 2 unconditionally (both sides even). This supersedes the T1 conditional (D = 0 mod 8 branch) and completely resolves the K2624 sec.5 open problem "coset-level T1' analogue (D(B) < 2W(B))", including the 1043 classes with D = 0 mod 8 (of which 194 are W = 2 mod 4 gap classes with 2W - D = 0 mod 8). Point-set level (X_{2m^2} = T(B) union T(A), K2624 Cor.2) needed the full iota/sigma fixed-point analysis; the coset level collapses in a few lines because the coset's own parity class kills the swap
- tightness (decisive example): m = 5 attains D(B) = 14 = 2W(B) - 2 (gap(T(B)) = 2), so the bound cannot be improved to 2W - 4; over the W = 2 mod 4 gap classes the empirical min(2W - D) = 18 (K2625 census, m <= 200000)
- structural remark: for odd m the type b (x = 2 mod 4) and type b' (x odd, y = 2 mod 4) cosets of C_m are always EMPTY (x^2 + y^2 = 4+1 = 5 mod 8 != 1), so C_m = type c union type d and X_{2m^2} = T(B) union T(A) exactly
- machine verification (finite support): m <= 200000, both cosets (142282 cosets: 71141 type c + 71141 type d): swap/swap-negation exclusion 0 violations, all-u-distinct and all-v-distinct in T(X) 0 violations; m <= 3000 (1906 cosets): T-identities W(T(X)) = D(X), D(T(X)) = 2W(X) directly re-verified 0 violations, direct non-failure W(T(X)) < D(T(X)) 0 violations, min margin 2 at m = 5
relations:
- type: depends_on
  target: K2615
  note: witness-window 定理（failure ⟺ witness 弦 + L1 窓内 5 点）の「failure は等 y/等 x 弦を要求する」方向が T2 の帰結の根拠
- type: depends_on
  target: K2625
  note: T-恒等式 A3（W(T(B)) = D(B)）・A4（D(T(B)) = 2W(B)）と C1 の T(B) 記述
- type: extends
  target: K2625
  note: T1 の条件付き不等式（D ≢ 0 mod 8 ⟹ D ≤ 2W−2）を無条件化。系 T1' が残した D ≡ 0 mod 8 部分族（1043 クラス）も非 failure
- type: related
  target: K2624
  note: §5 のコセット open 問題（D(B) < 2W(B)・ι/σ 固有点障害）を完全解決。点集合レベル T1' とは補完関係（X_{2m^2} = T(B) ∪ T(A)）
artifacts:
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/proof.md
  role: proof
  note: §3.5 定理 T2（2 通りの証明・K2624 障害の回避説明・tightness・機械検証）
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/scripts/nochord_t2.py
  role: verifier
  note: スワップ排除・u/v 全 distinct（m ≤ 200000・142282 コセット）・T-恒等式・直接非 failure（m ≤ 3000）
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/outputs/nochord-t2.json
  role: data
  note: 検証集計（違反 0・min margin 2 = m=5）
scope: 定理 T2 と系（T(B)/T(A) の全称非 failure・D(B) ≤ 2W(B) − 2 無条件）は全称・初等・手証明（2 独立ルート）。K2624 §5 のコセット open 問題を完全解決（ι/σ 固定点障害は弦非存在ルートには無関係）。機械検証（142282 コセット・違反 0）は有限支持で全称性の根拠ではない。境界の tightness（m=5）は有限実例。W ≡ 2 mod 4 gap クラスでの min(2W−D) = 18 は有限観測のまま。gap-8 予想そのもの・span > W の窄間・arc/other 理論は open のまま
evidence: universal_elementary_hand_proof_two_routes_swap_pullback_coset_congruence_witness_window_dependency_machine_142282_cosets_0_violations_m200000_direct_nonfailure_1906_cosets_0_violations_m3000_tightness_m5_D_14_2Wm2_k2624_sec5_open_resolved
---

# 定理 T2（no-chord）: T(B) は決して failure しない

## 背景

K2624 は点集合レベルの T1'（$X_{2m^2}$ は非 failure）を証明したが、コセット
レベルの類似（$D(B) < 2W(B)$）を §5 で open として残した
（「ι/σ 固有点がパリティ論法を破る」）。K2625 の T1 は
$D(B) \not\equiv 0 \pmod 8$ の条件付きで $D(B) \le 2W(B) - 2$ を与え、
残るのは $D \equiv 0 \pmod 8$ の 1043 クラス（うち W ≡ 2 mod 4 gap クラス
194 クラスは $2W - D \equiv 0 \pmod 8$）だった。T2 はこの残りを閉じ、
open 問題を完全解決する。

## 定理と証明

**定理 T2**: $m$ 奇、$|B| \ge 5$。$T(B)$ は等 $u$ 対も等 $v$ 対も含まない。
したがって $T(B)$ は全称で非 failure、$D(B) \le 2W(B) - 2$（無条件）。

**(i) swap 引き戻し**: 等 $v$ の相異なる 2 点を $T$ で引き戻すと
$(x_1 - x_2)(x_1 + x_2 - v) = 0$ で $x_1 \ne x_2$ より
$(x_2, y_2) = (y_1, x_1)$（スワップ $\sigma$）。type c は
$x \equiv 0 \pmod 4$・$y$ 奇なので $\sigma(p)$ の $x$ 座標は奇で $B$ に
属さない。等 $u$ 対は $(x_2, y_2) = (-y_1, -x_1)$（$\iota$）で同じく排除。
type d も同様（$\sigma(p), \iota(p)$ の $x$ 座標は偶）。

**(ii) コセット合同**: $T(B) = \{(u,v): u,v \text{ 奇},\ u+v \equiv 0 \pmod 8,\ u^2 + v^2 = 2m^2\}$。
等 $v$ 対は円より $u_2 = -u_1$、コセットより $u_1 \equiv u_2 \pmod 8$、
よって $u_1 \equiv 0 \pmod 4$ で奇奇矛盾。等 $u$ も同様。

**K2624 の障害への回答**: T2 は弦の差のパリティを使わず弦の非存在を示す。
$\sigma, \iota$ の不動点（$x = \pm y$）は $2x^2 = m^2$ で $C_m$ 上に存在せず、
仮に存在しても等 $v$/等 $u$ の 2 点の相異なる性と矛盾する。

## 系と tightness

- $D(B) \le 2W(B) - 2$ が全称・無条件で成立（T1 の条件付けを廃止）。
- $T(B), T(A)$（$2m^2$ type-a コセット）は全称で非 failure。
  K2624 §5 のコセット open 問題は完全に閉じた。
- 境界は tight: $m = 5$ で $D(B) = 14 = 2W(B) - 2$。
  W ≡ 2 mod 4 gap クラスでは経験的 $\min(2W - D) = 18$（K2625 センサス）。
- $m$ 奇では type b/b' コセットは常に空（$x^2 + y^2 \equiv 5 \pmod 8$）で、
  $X_{2m^2} = T(B) \cup T(A)$。

## 機械検証

`scripts/nochord_t2.py`: $m \le 200000$・type c/d 142282 コセットで
スワップ排除・$T(X)$ の u/v 全 distinct が 0 違反。$m \le 3000$・1906
コセットで T-恒等式・直接非 failure が 0 違反（min margin 2 = $m=5$）。

## 残る open

gap-8 予想本体（W ≡ 2 mod 4 ⟹ D ≥ W+8）、span > W の top/edge 窄間、
arc/other の一般理論。T2 は $D$ の上側 ($\le 2W - 2$) を閉じたが、
下側（gap-8）には直接効かない。

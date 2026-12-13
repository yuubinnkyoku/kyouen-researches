id: K2269
title: "鏡映三角形分解（全称・紙証明+機械交叉）: 内点レジスタ 1≤k≤2d−1 の単一2-exchange値集合が Ê(k,d) = T(k) ∪ T(2d−k) ∪ A(d,k)、T(x) := {2sr : 1≤s<r≤x, s+r>x}（d-自由の2倍積三角形集合）・A∩[1,8d) = {4d+2}。系M: 5≤m≤d（m=min(k,2d−k)）で μ₂..μ₇ = T(m)∪T(2d−m)∪{4d+2} の6最小distinct（Ê側全称・multi側d≤70機械）→ 全分支のμ₂..μ₇が決定。系T-m1/m2/m3/kd・μ₂=2m（K2268）は全て即時系"
kind: theorem
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- mirror triangle decomposition (universal, paper proof + machine cross-check): for every interior register 1<=k<=2d−1 (hole h=k−d not at the window ends), the single-2-exchange increment set decomposes as Ehat(k,d) = T(k) ∪ T(2d−k) ∪ A(d,k) where T(x) := {2sr : 1<=s<r<=x, s+r>x} is a d-FREE set (doubled products of the strict upper triangle above the anti-diagonal) and A(d,k) ∩ [1,8d) = {4d+2}. Proof = coordinate changes on the K2266 taxonomy closed forms. Type C: inc = 2kt+2j(k−t−j), substitute (s,r) := (t+j, k−j), gives inc = 2sr; domain 2j<=k−t−1 ⟺ s<r, t>=1 ⟺ s+r>k, j>=0 ⟺ r<=k — a bijection onto the triangle index set. Type B: inc = t(4d−2k)+2c(2d−k−t−c), q := 2d−k, (s,r) := (t+c, q−c), inc = 2sr; domain 2c<=q−t−1 ⟺ s<r, t>=1 ⟺ s+r>q; the t=q corner dies (c=0 forces x=y) so B = T(q) EXACTLY (no 2q²). Type A: p>=max(a+1,b+1) (eps=1), inc = 2p(2d−a−b+p); WLOG a>=b: inc >= 2(a+1)(2d−b+1); b=0 gives 4d+2 at (a,b,p)=(0,0,1) and >=8d+4 for a>=1; b>=1 gives >= 2(b+1)(2d−b+1) >= 8d (concave in b, endpoint minimum); symmetric for b>a — so A∩[1,8d)={4d+2}, attained by the (0,0,1) exchange (hole interior keeps x=−d, y=d occupied). Machine: type BC values == T(k)∪T(2d−k) for ALL interior registers d=2..50 (V1, 2499 regs, full value-set equality up to CAP); type A ∩ [1,8d) == {4d+2} (V2); brute-force full-enumeration cross-check d=2..8 in the band [1,8d) (V4)
- corollary M (mu2..mu7 for all m>=5 branches, Ehat-side universal + multi-side machine d<=70): for 5<=m<=d, m=min(k,2d−k): mu2..mu7(d,k) = the 6 smallest distinct values of T(m) ∪ T(2d−m) ∪ {4d+2}. Ehat-side proof: T(m)∪{4d+2} always contains SIX distinct values < 8d — m>=7: {2m, 4m−4, 4m, 6m−12, 6m−6, 6m} ⊆ T(m) (each 2sr with (s,r)=(1,m),(2,m−1),(2,m),(3,m−2),(3,m−1),(3,m), all in the triangle for m>=7, distinct, <= 6m <= 6d < 8d); m=6: T(6) ⊇ {12,20,24,30,36,40} < 48 <= 8d; m=5: d>=6 has T(5)={10,16,20,24,30,40} < 48 <= 8d, d=5 has {10,16,20,22,24,30} (adding 4d+2=22) < 40 = 8d. So A∖{4d+2} (>= 8d) never interferes with the 6th smallest. Multi-exchange side machine d<=70: F-necessity map (K2267 amendment 2) — m>=5 registers are pure single-exchange (6 smallest all Ehat values) on ALL of d=2..70; V3 of ehat_triangle_check.py: prediction == exact mu table on all 4356 registers with 5<=m<=d, d=2..70, zero mismatches
- corollary M-14 (m=1..4): small-m registers need the F values (universal constructions F_U1/U2/V1/V2/V3/m4 + explicit sporadics, symbolically verified) and, at tiny d where the candidate pool has fewer than 6 values below 8d, the higher type-A values (>=8d) enter; with candidates T(m)∪T(2d−m)∪A(parametric)∪F_values the prediction matches the exact table on all 543 registers m=1..4, d=2..70 (V3x). Together with T-k0 (m=0, universal), ALL branches' mu2..mu7 are determined: m=0 universal closed list, m>=5 universal triangle merge, m=1..4 universal-F + parametric-A + finite sporadics. The only remaining non-universal component anywhere in the mu spectrum is the multi-exchange covering generalization beyond d=70
- corollary M8 AMEND (1235z session, K2274): the triangle merge extends one index higher — for 5<=m<=d, except the single sporadic (d,k)=(5,5) (mu8=34 by an explicit witness outside the pool): mu8(d,k) = the 7th smallest distinct value of T(m) ∪ T(2d−m) ∪ {4d+2}, and this 7th smallest is always < 8d (so type A never interferes at mu8 either); machine: 9215/9216 registers d=2..100 (K2274 F4). The T(m)-determined region 4d >= tau7(m)+2m and 4d+2 >= tau7(m) (tau7(m) = 7th smallest of T(m), staircase m>=13: 8m−24, m=9,12: 8m−16, m=8,10,11: 6m, m=7: 42, m=6: 48) gives mu8 = tau7(m) (3430 OK / 0 BAD, d<=100); region-condition universality open
- unification: the kd-branch observation (h=0 makes type B and type C coincide in values) is the diagonal q=d=k of the decomposition; K2268's mu2=2m is min T(x)=2x (s=1,r=x); the published corollaries T-m1/T-m2/T-m3/T-kd are immediate restrictions (V5 reproduces their exact value sets from the decomposition at d=10,20,30); the intermediate-branch d-free type-C family 2(j+1)(k−j) of K2268 is the t=1 slice s=j+1 of T(k)
relations:
- type: depends-on
  target: K2266
  note: "座標変換 (s,r)=(t+j,k−j)/(t+c,q−c) はtaxonomyの型A/B/C閉形式に直接作用する。定理Mはtaxonomyの系"
- type: related
  target: K2268
  note: "μ₂=2m は min T(x)=2x として即時系。t=1スライス族 2(j+1)(k−j) は T(k) の s=j+1 列"
- type: related
  target: K2267
  note: "全レジッド family-min モデルの Ê 部が d-自由閉形式に普遍化された（multi側は d≤70 機械のまま）"
- type: related
  target: K2265
  note: "一般分支の family-min 予測（J/H/I/R/b族）の値側は三角形分解で一本化"
- type: related
  target: K2258
  note: "機械チェックのμ表はK2258包含定理によりμ₇まで厳密"
- type: related
  target: K2274
  note: "系M8（μ₈への1インデックス拡張・d≤100機械）と τ₇ 領域分割は K2274 が確立"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/scripts/ehat_triangle_check.py
  description: "定理M・系Mの機械交叉 V0–V5（T閉形式定義等価・型BC全値一致・型A低スライス・μ表4356+543レジッド一致・brute交叉・既出版系の再現）"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/output/ehat_triangle_check.log
  description: "V0–V5 ALL PASS（ehat_triangle_check: ALL PASS (0)）"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/README.md
  description: "定理M・系M・系M-14の節（座標変換の証明つき・到達点: 全分支のμ₂..μ₇決定）"

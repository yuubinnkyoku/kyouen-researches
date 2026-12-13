id: K2268
title: "μ₂の統一則（値側・単一交換被覆側は全称・multi-exchange側はd≤70機械）: 全レジッドで μ₂(d,k) = 4d (m=0)・4d−2 (m=1)・2m (m≥2)。2≤k≤dでは型C角交換（remove {−d, k−d−1}, add {h, −d−1}・inc=2k）が単一witnessで全称供給し、型A/B/C全列挙で2k未満の単一交換値は存在しない。型C一般閉形式 inc=2kt+2j(k−t−j)（角値2kt・d-自由）が全分支の定数μ値を統一（m=2→4・m=3→6,12・kd→2d,4d・中間分支は2(j+1)(k−j)族）"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- unified mu2 law (value side and single-exchange covering side UNIVERSAL; multi-exchange covering machine-verified d<=70): for every register (d,k), k in [0,2d], m = min(k,2d−k): mu2(d,k) = 4d if k=0, 4d−2 if m=1, 2m if m>=2. For 2<=k<=d (mirror by T5/K2250): (i) VALUE SIDE (universal): the type-C corner exchange (t=1, j=0) removes {−d, k−d−1} (both occupied: −d ≠ h=k−d since k>=1; k−d−1 = h−1 ≠ h and >= −d) and adds {h, −d−1} (hole + outside window), sum preserved (k−2d−1), inc = h²+(d+1)²−d²−(k−d−1)² = 2k — one explicit witness valid for ALL d>=2, 2<=k<=d. (ii) SINGLE-EXCHANGE COVERING SIDE (universal): no single-exchange value lies in (0,2k): type C values are inc=2kt+2j(k−t−j) >= 2k (t>=1; j-term nonnegative on the valid range 2j<=k−t−1); type B values are t(4d−2k)+2c(2d−k−t−c) >= 4d−2k >= 2k (k<=d; c-term nonnegative on valid range); type A values are >= 4d+2 > 2k (p=1 forces (a,b)=(0,0) for k>=1; p>=2 gives >= 8d−4). min(Ehat)=2k also machine-confirmed on ALL registers 2<=k<=d, d=2..70 (violations=0). (iii) MULTI-EXCHANGE SIDE: machine-verified d<=70 on all 5037 registers: table mu2 == 2m for every 2<=m<=d (violations=0); combined with the F-necessity map (K2267 amendment 2): for m>=5 and m=0 registers NO multi-exchange value enters the 6 smallest at all, so mu2=2m is machine-exact there; for m=2,3,4 the known F values (4d+8, 4d+6, 4d+10, sporadices) all exceed 2m on the stable range, so mu2=2m is machine-exact there too
- general type C closed form (universal; direct expansion of K2266's d-free reduction inc = k²+t²−a²−a'² with a+a' = k−t): parametrizing x = −d+j (a=j), y = k−d−t−j (a' = k−t−j) gives inc(t,j) = 2kt + 2j(k−t−j), valid for 1<=t<=k−1, 0<=j, 2j<=k−t−1 (x<y), j <= k−t (y>=−d); the corner value j=0 is 2kt — INDEPENDENT OF d. This unifies the constant mu values of small branches (k=2: t=1 -> 4; k=3: t=1 -> 6, t=2 -> 12; k=d: t=1 -> 2d, t=2 -> 4d, and j>=1 gives 4d−4, 6d−12, 6d−6) and shows type C values depend only on (k,t,j): the structural reason why small-m branches have CONSTANT mu2/mu3 while intermediate branches get the d-free corner family 2(j+1)(k−j) = 2k, 4k−4, 6k−12, 8k−24, ... (j <= (k−2)/2). Machine checks (mu2_2k_check.py, ALL PASS): closed-form values ⊆ exhaustive parametric Ê for d=2..25, k=2..d; corner witness inc==2k direct numeric check d=3..25
- k=0 and m=1 cases (already known, restated for the unified law): k=0 has empty types B/C (single block) and mu2 = 4d via type A (a,b,p)=(1,0,1) (universal, K2266 corollary T-k0); m=1 (k=1) has empty type C (t<=k−1=0) and mu2 = 4d−2 via type B corner t=1 (universal, K2266 corollary T-m1)
relations:
- type: depends-on
  target: K2266
  note: "排除議論とwitnessはtaxonomyの3型閉形式とd-自由型C還元に依存。μ₂統一則はtaxonomyの系"
- type: related
  target: K2250
  note: "角witnessは最小ノルムwitness W₁ のwindow-minus-hole構造（hole h）を直接利用"
- type: related
  target: K2267
  note: "multi-exchange側の機械証拠（μ₂==2m 表チェック・F必要性マップ amendment 2）はK2267の表と survey に基づく"
- type: related
  target: K2258
  note: "機械チェックのμ表はK2258包含定理によりμ₇まで厳密"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/scripts/mu2_2k_check.py
  description: "μ₂==2m 全レジッド表チェック・min(Ê)==2k・型C閉形式のÊ包含検証・角witness直接検証"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/output/mu2_2k_check.log
  description: "ALL PASS（violations=0・closed-form subset ALL PASS・witness direct ALL PASS）"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/scripts/ehat_only_check.py
  description: "F必要性マップ（Êのみ vs 正確なμ表・全5037レジッド）: multi-exchange側の証拠"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/output/ehat_only_check.log
  description: "409レジッドがF必需（m=1,2,3,4）・m=0とm≥5は純単一交換"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/README.md
  description: "μ₂統一則とF必要性マップの節（証明つき）"

id: K2267
title: "全レジッド family-min モデル（Ê∪F・機械確定 d=2..70 全5037レジッド完全一致）: μ₂..μ₇ = 6最小 distinct of Ê（K2266 taxonomy の3型単一交換閉形式）∪ F（新 multi-exchange 族 F_U1:8d−2/F_U2:8d+2 (m=1)・F_V1:4d+8 (m=2)・F_V2:4d+6/F_V3:4d+10 (m=3) + K2264 の F_m4/F_m6 + sporadic6）。K2265 の一般分支モデルを m≤3・k=0・k=d 分支へ拡張し全レジッドで同一モデル。μ表は d=51..70 に拡張（既出版 d≤50 と2597/2597バイト一致・P₇境界監査2440レジッド violations=0）。分支別 piecewise 閉形式（k0/m1/m2/m3/kd）も機械抽出。amendment 1: F 族の値がスペクトル値であることは記号検証（S1–S4b 多項式恒等式）で全称化。amendment 2: F必要性マップ（Êのみとの全レジッド比較）— F値が第6最小に入るのは m=1,2,3 分支と m=4 の3レジッドのみ、m=0 と m≥5 の全レジッドは純単一交換（6最小が全てÊ値・d=2..70）。amendment 3: Ê 部が鏡映三角形分解（K2269・全称）で d-自由閉形式 Ê=T(k)∪T(2d−k)∪A に普遍化 — 中間分支の値側・単一交換被覆側も全称決定（系M）"
kind: computation
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- whole-register family-min model (machine-verified d=2..70, 5037 registers = every k=0..2d for every d=2..70, NO branch restriction): mu2..mu7 = the 6 smallest distinct values of Ê(d,k) ∪ F(d,k). Ê = parametric values of the K2266 taxonomy (types A/B/C, CAP=13d+40). F = explicit window-minus-holes multi-exchange constructions with closed-form inc: F_U1 window[−d−1,d+1]∖{−d,−d+2,d−1} inc 8d−2 and F_U2 window[−d−1,d+2]∖{−d,−d+2,d,d+1} inc 8d+2 (both fire on m=1 registers, i.e. k=1 and k=2d−1), F_V1 window[−d−2,d+1]∖{−d−1,−d,−d+1,d} inc 4d+8 (m=2), F_V2 window[−d−1,d+1]∖{−d+1,−d+2,d} inc 4d+6 and F_V3 window[−d−2,d+1]∖{−d−1,−d,−d+2,d} inc 4d+10 (m=3), plus K2264's F_m4 (4d+8, m=4) and F_m6 (40, m=6) and six small-d sporadic sets (explicit in model_check.py SPORADICS). Each F construction is machine-verified on every register where it fires (sum==s0, 2d distinct, inc==closed form; 484 value-adds over d=2..70, F-errs=0). Verification T3: EXACT on ALL 5037 registers, fail=0 — this closes K2265's data-only gap (small-m branches m<=3 and k=0/k=d branches) and subsumes the K2265 amendment-2 general-branch model (2162 residues) under one uniform model, extended from d<=50 to d<=70
- mu-table extension (exact): the layered-BFS depth-6 table (exact through mu7 by K2258) extended from d=2..50 (published mu67_spectrum.tsv) to d=2..70. d<=50 part: byte-identical to the published table on the projection (d,k,mu2..mu7), 2597/2597 registers, independent fresh-process recomputation. d=51..70 part (2440 registers): single-run layered BFS + containment-boundary audit: with depth 7, layer P_7 contains no value below mu7 that is absent from P_1..P_6 (violations=0 on all 2440 extension registers) — a direct machine check of the K2258 depth-6 exactness boundary on the extension range. Max mu7 over all 5037 registers = 834 < CAP
- branch-wise piecewise closed forms (machine-extracted from the exact d=2..70 table; OBSERVED except where noted, NOT claimed universal): k0: mu2..mu5 = 4d, 8d−4, 8d, 8d+4 (all d>=2), mu6 = 12d−12 (d>=5), mu7 = 12d−6 (d>=4); m1: 4d−2, 4d+2 (all d), 8d−8, 8d−4, 8d−2 (d>=3), 8d+2 (d>=4); m2: 4 (all d), 4d−4 (d>=3), 4d+2 (d>=4), 4d+8 (d>=5), 8d−12 (d>=6), 8d−8 (d>=6); m3: 6, 12 (d>=5), 4d−6, 4d+2 (d>=5), 4d+6 (d>=6), 4d+10 (d>=7); kd: 2d (all d), 4d−4, 4d, 4d+2 (d>=4), 6d−12 (d>=8), 6d−6 (d>=9). The k0 row's 6-value stable form is universal on the single-exchange side (K2266 corollary). An earlier observation that kd mu6 had a mod-3 periodic pattern is corrected: the extracted form is 6d−12 for d>=8 with small-d transition pieces. Full piecewise tables (including small-d transition pieces) in branch_formulas.tsv; witness diffs (removed/added points per mu value at d=12,15 for every branch) in branch_formulas.txt, showing which values are realized by type A/B/C single exchanges and which by F multi-exchanges (e.g. m1 d=12: mu6=94 is F_U1, mu7=98 is F_U2; m2 d=12: mu6=84, mu7=88 are type A)
- verification runs: T1 taxonomy cross-check d=2..12 (165 registers) ALL PASS; T2 F constructions 484 value-adds valid+closed-form errs=0; T3 5037 registers exact=5037 fail=0; T5 mirror invariance table[(d,k)]==table[(d,2d−k)] ALL PASS; T4 max mu7=834<CAP. Runtimes: mu-table generation ~18 min (d=2..70), model_check ~10 s, P7 boundary audit ~11 min
- F-family universality (symbolic verification, amendment 1): every F construction has all elements affine in d, so count/sum/norm are polynomials (degree <=3) verified as EXACT identities with Fraction arithmetic (f_family_symbolic.py, S1–S4b ALL PASS): S1 |X(d)|=2d, S2 sum(X(d))=d−k (target register k of the family), S3 norm(X(d))−norm(W_1(d))=claimed closed form, S4 no hole collisions for d>=2, S4b holes within the window for all d>=2. Hence each F value is a spectrum value of register (d,k) (k<=d) and of the mirror register (d,2d−k) (via −X, sum k−d) FOR ALL d>=2 — universal. This resolves promotion gap (a)
- F-necessity map (amendment 2, machine-verified d=2..70, all 5037 registers): comparing the exact mu table with the 6 smallest distinct values of Ê ALONE (ehat_only_check.py; input mu_all_d70.tsv rebuilt from the published mu67_spectrum.tsv d<=50 + mu_allbranch_d70_ext51_70.tsv d=51..70) gives exactly 409 registers where F is needed, distributed: m=1: 138/138 (missing values are always exactly 8d−2 and/or 8d+2 = F_U1/F_U2; 6 small-d registers miss only one), m=2: 135/137 (missing exactly 4d+8 = F_V1; exceptions (5,2)/(5,8) where Ê alone suffices), m=3: 133/135 (missing exactly 4d+6 and/or 4d+10 = F_V2/F_V3; exceptions (4,3)/(4,5)), m=4: only 3/133 ((4,4) sporadic 28; (8,4)/(8,12) F_m4 40). ALL registers with m=0 or m>=5 (67 m-values incl. kd): ZERO mismatches — the exact 6 smallest spectrum values are all single-exchange values, i.e. NO multi-exchange value of any kind (listed or unlisted) enters the 6 smallest, for every d=2..70. Consequences: promotion gap (b) is narrowed to m=1,2,3 (+3 sporadic m=4 registers); for m>=5 and m=0 the covering side is machine-closed in the strongest form. Related: mu2 unified law (K2268): table mu2 == 2m for every 2<=m<=d (violations=0)
- Ehat universalization (amendment 3): the Ehat part of the model no longer needs parametric enumeration — K2269's mirror triangle decomposition Ehat(k,d) = T(k) ∪ T(2d−k) ∪ A(d,k) with T(x) = {2sr : s<r<=x, s+r>x} (d-free) and A∩[1,8d) = {4d+2} is UNIVERSAL (paper proof, machine-crossed: type BC value sets == T(k)∪T(2d−k) on all 2499 interior registers d=2..50; brute-force band check d=2..8). Hence for 5<=m<=d the model's prediction needs no enumeration at all (corollary M, 4356-register table match), and for m=1..4 it needs only the finite F list plus parametric A (543-register match). See K2269 for the decomposition and its proof
- promotion gap (to universal): (a) RESOLVED (amendment 1, symbolic verification S1–S4b — F values are spectrum values universally), (b) NARROWED (amendment 2, F-necessity map): for registers with m=0 or m>=5 NO multi-exchange value enters the 6 smallest (all 6 exact values are single-exchange values, machine d<=70), so the multi-exchange covering problem is confined to m=1,2,3 registers (plus 3 sporadic m=4 registers: (4,4), (8,4)/(8,12)); for these the needed F values are known and their optimality vs unlisted multi-exchanges is machine-verified d<=70 only, (c) RESOLVED for all five branch families k0/m1/m2/m3/kd (K2266 corollaries T-k0/T-m1/T-m2/T-m3/T-kd: universal value side and single-exchange covering side, machine-crossed d<=70), and — amendment 3 — RESOLVED for intermediate branches 5<=m<=d−1 as well: the mirror triangle decomposition (K2269) turns the general type C closed form inc=2kt+2j(k−t−j) and type B closed form t(4d−2k)+2c(2d−k−t−c) (K2268) into the d-free triangle sets T(k), T(2d−k), giving Ehat-side mu2..mu7 = 6 smallest of T(m)∪T(2d−m)∪{4d+2} UNIVERSALLY (corollary M, machine-crossed on all 4356 registers 5<=m<=d, d=2..70). The single remaining non-universal component of the whole mu spectrum is the multi-exchange covering generalization beyond d=70
relations:
- type: extends
  target: K2265
  note: "K2265 の family-min モデルを一般分支から全レジッド（m≤3・k=0・k=d を含む）へ拡張し、d≤50 から d≤70 へ延長。K2265 の残課題『small-m 分支・k=0/k=d 分支はモデルの範囲外（データのみ）』を解決"
- type: depends-on
  target: K2258
  note: "μ表の層別BFS depth6 が μ₇ まで厳密な根拠（包含階層定理・全称）。拡張レンジ d=51..70 では P₇ 境界監査で直接機械検証"
- type: depends-on
  target: K2266
  note: "Ê の値集合は K2266 taxonomy の3型閉形式（全称）から parametric 全列挙"
- type: related
  target: K2264
  note: "F_m4/F_m6 は K2264 の明示構成の再掲。J/H/I/R/b/4d+2 の値は Ê に包含（K2266）"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/scripts/model_check.py
  description: "主検証器（T1 taxonomy交叉・T2 F構成・T3 全レジッドモデル一致・T5 鏡映・T4 CAP）"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/output/model_check.log
  description: "T1–T5 ALL PASS・5037レジッド完全一致 fail=0"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/output/mu_allbranch_d70_ext51_70.tsv
  description: "μ₂..μ₇ 表拡張 d=51..70（2440行・列 d,k,m,s0,mu2..mu7）"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/output/p7_boundary_all.log
  description: "K2258 境界監査 d=51..70 全2440レジッド violations=0"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/output/projection_match.log
  description: "既出版 d≤50 表との 2597/2597 バイト一致の記録"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/output/branch_formulas.tsv
  description: "分支別 piecewise 閉形式の全形（k0/m1/m2/m3/kd・μ₂..μ₇）"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/scripts/branch_formulas.py
  description: "閉形式抽出器（witness 差分出力つき）"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/scripts/p7_boundary_check.py
  description: "包含境界監査スクリプト"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/scripts/f_family_symbolic.py
  description: "F 族の全称記号検証（S1–S4b・Fraction 厳密多項式恒等式・amendment 1）"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/output/f_family_symbolic.log
  description: "S1–S4b SYMBOLIC ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/scripts/ehat_only_check.py
  description: "F必要性マップ調査スクリプト（amendment 2）"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/output/ehat_only_check.log
  description: "409レジッドF必需（m=1,2,3,4）・m=0とm≥5純単一交換（amendment 2）"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/scripts/ehat_triangle_check.py
  description: "鏡映三角形分解の機械交叉（amendment 3・K2269: V0–V5）"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/output/ehat_triangle_check.log
  description: "V0–V5 ALL PASS（Ê部の全称化の機械証拠・amendment 3）"

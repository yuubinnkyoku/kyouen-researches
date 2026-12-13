id: K2276
title: "(m,d)平面の領域分割（定理R・Ê側全称・紙証明+機械交叉）: 全 m≥12 レジッド（遷移帯を含む全 j≥0）の μ₂..μ₇ = 10個の (m,j) アフィン候補 {2m, 4m−4, 4m, 6m−12, 6m−6, 6m, 2m+4j, 4m+8j−4, 4m+8j, 4m+4j+2} の6最小distinct。補題S（T(x) 階段構造: x>s(s+1) で slice ブロック順序・x≥12 で T(x)∩[1,6x]={2x,4x−4,4x,6x−12,6x−6,6x}）、補題S′（m≥12, j≥1 で T(q)∩[1,6m) は高々3値 {2q,4q−4,4q}）。10候補の全順序による領域マップ = 30 full-order ピースへの完全分割（box m∈[12,1000]×j∈[0,1001] 全点・総和989989一致・飽和スポットチェック3000/3000）。μ₈純領域閉形式 min(8m−24, 4d−2m)・μ₉(d=2m)=8m−16、純 m≥13 レジッドでの μ₁₀/μ₁₁ への multi-exchange 侵入の初観測（92@(13,26), 108@(15,30)）"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-region-decomposition-1215z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- Theorem R (universal Ehat-side paper proof + machine cross-check, 4356 registers incl. mirror rows): for ALL m>=12 registers (every j=d-m>=0, i.e. including the unstable transition band below D(m)), mu2..mu7 = the 6 smallest distinct values of the 10 (m,j)-affine candidates S(m,j) = {a1..a6 = A6(m)} u {b1=2m+4j (=2q), b2=4m+8j-4 (=4q-4), b3=4m+8j (=4q)} u {c=4m+4j+2 (=4d+2)}. Proof: A6(m) has 6 distinct values <= 6m so the 6 smallest of the corollary-M pool T(m) u T(q) u {4d+2} are <= 6m; below 6m the pool reduces by Lemma S (T(m) side = A6(m)) and Lemma S' (T(q) side = at most the 3 values 2q, 4q-4, 4q for j>=1; T(q)=T(m) for j=0). Machine VB: exact match on all 4356 m>=5 register rows (fresh mu table recomputed in this kit, published model_check T1-T5 re-run on the fresh table ALL PASS), plus S-formula == direct-brute-union on all m>=12 registers (reduction mismatches 0). With the m=5..11 exception table (58 registers, explicit 6 values) this gives a complete affine description of mu2..mu7 for all m>=5 registers
- Lemma S (staircase structure of T(x), universal paper): slice s := {2sr : r in [max(s+1, x-s+1), x]}; (i) for x>=12, T(x) cap [1,6x] = {2x, 4x-4, 4x, 6x-12, 6x-6, 6x} strictly increasing (slices 1-3; slice s>=4 minimum is 2s*max(x-s+1, s+1) >= 8x-24 >= 6x for s<=x/2, and 2s(s+1) > x^2/2+x >= 6x for s>x/2); (ii) explicit A6 table for x=5..11; (iii) BLOCK-ORDER criterion: x > s(s+1) implies max(slice s) = 2sx < min(slice s+1) = 2(s+1)(x-s), so the k-th smallest for k <= s(s+1)/2 comes from slices 1..s only — generalization of K2270 Theorem S proof step 1 (the x=m instance) and the stepping stone for mu9+ staircase generalization
- Lemma S' (T(q) intrusion bound, universal paper, m>=12, j>=1): T(2d-m) cap [1,6m) = {2q, 4q-4, 4q} cap [1,6m) where q=m+2j (for s>=3, 2sr >= 6(q-2) = 6m+12j-12 >= 6m; for s in {1,2} the sum-preservation s+r>q, r<=q leaves r=q (s=1) and r in {q-1,q} (s=2))
- region map (finite-complete enumeration + saturation evidence): the FULL order of all 10 candidates (not only the 6 smallest) was extracted at every point of the box m in [12,1000] x j in [0,1000] (989989 points) and grouped by order signature: exactly 30 distinct full-order pieces, each a convex region defined by a conjunction of comparisons, all of the form m >= alpha*j+c (alpha in {1,2,4}, 0<=c<=7) except one j>=2 (b2 vs c). Completeness: (a) partition: the 30 point counts sum to 989989 = box size; (b) saturation: 3000 random points with m in [12,1e6], j in [0,1e6] all fall into the 30 pieces, 0 new signatures. Notable pieces: pure A6 (488566 points, j>=m+1), kd line j=0 (values {2m, 4m-4, 4m, 4m+2, 6m-12, 6m-6}, consistent with the published kd stable form), j=1 line, tie lines j=m / j=m-3 / j=m-2 / j=m-1 (989 points each), j=m/2 and j=(m-2)/2 (m even, 495 points each), 4 single-point pieces at (12,3),(13,3),(14,4),(15,4). The 6-smallest projection of the map is Theorem R (universal); the full-order partition is box-complete + saturation-checked (not a formal universal claim)
- pure-region closed form (independent derivation, PRIORITY K2271): the exact purity characterization pure <=> (T(q) cap [1,L(m)) subset of A6(m)) and (4d+2 < L(m) => 4d+2 in A6(m)) yields for m>=12: pure <=> j>=m or j=m-3 or (m even and j=m/2) — equivalent to K2271 Theorem T (S(m) = {2m-3} u ({3m/2} if m even) u [2m,inf), m>=13 paper) derived here by an independent route (Lemma S/S' + Theorem R). Machine VA-exact: both directions on all (m,d) m=5..70 (1015 pure registers found), VA2 closed form ALL PASS. Tie windows below the sufficient threshold D*(m)={13,13,14,15,18,19,22} (m=5..11), 2m (m>=12): m=5:{10}, m=6:{12}, m=7:{7,11}, m=8:{11,12,13,14}, m=9:{15}, m=10:{14,15,17}, m=11:{19} — fully CONSISTENT with K2270's sharp D(m) table and K2271's T(m) lists (our windows additionally include the kd register d=m, e.g. m=7 d=7 with 4d+2=30=6m-6=a5 tie, and points at/above their band edges; zero contradictions)
- Proposition U (pure-region mu8 closed form, Ehat-side universal paper): for m>=13, pure registers (j>=m): mu8 = 8m-24 at d=2m (2q=6m duplicates a6), else mu8 = min(8m-24, 4d-2m). Consistent with K2274's corollary M8 and tau7 staircase (m>=13: tau7=8m-24); refines it inside the pure region where K2274's T(m)-determined region condition (4d >= tau7+2m) fails (2m <= d < 2.5m-6 gives mu8 = 4d-2m < tau7). Machine VH (529 pure (m,d) pairs, direct-union 7th smallest exact match ALL PASS) + VH2 (parametric Ehat 7-smallest vs formula, 9 samples ALL PASS)
- mu9 at the d=2m boundary (Ehat-side paper + 3-sample full-spectrum depth-stability): at d=2m (T(q)=T(m), c=8m+2), mu9 = 8m-16 (slice-4 second value 2*4*(m-2); slice-5 minimum 10(m-4) >= 8m-16 for m>=12). Full-spectrum BFS depth 8/9 (and depth 10 at (13,26)) stable agreement confirms mu8=8m-24, mu9=8m-16 at (13,26),(14,28),(15,30). K2274 determined mu8 completely; the mu9 value determination is first observed here (sample level)
- FIRST OBSERVATION of multi-exchange intrusion at mu10/mu11 in pure m>=13 registers (3-sample finite BFS observation, NOT a universal claim): at (13,26) the full-spectrum mu11 = 92 and at (15,30) mu10 = 108 are values NOT in Ehat (single-2-exchange enumeration; Ehat has 96 and 110 at those positions) but realized in the multi-exchange BFS closure (depth<=9, depth-stable through 10 at (13,26)). At (14,28) no multi value intrudes in the first 11. K2267's pure-single-exchange necessity map holds for mu2..mu7 and K2274's F_W2/F_W3 are mu8-specific families needed only in the m=2/m=3 branches; this observation shows that even in pure m>=13 registers the single-exchange completeness breaks at mu9+ — the mu9+ covering problem must handle multi-exchange explicitly
- exception table (finite data artifact): explicit 6-value lists (direct union) for all 58 registers m=5..11 with m<=d<D*(m), machine-matched to the fresh mu table (VC ALL PASS); together with Theorem R this is the complete affine description of mu2..mu7 for all m>=5 registers
relations:
- type: depends-on
  target: K2269
  note: "定理Rは系Mのプール T(m)∪T(2d−m)∪{4d+2} を10アフィン候補に退化させる。系Mがbruteな値集合を与えるのに対し定理Rは遷移帯を含む全レジッドの陽公式を与える"
- type: depends-on
  target: K2258
  note: "μ表（本キットで新規全計算・出版 model_check T1–T5 再検証 ALL PASS）の μ₇までの厳密性の根拠"
- type: related
  target: K2270
  note: "定理Sの D(m) は安定化閾値。定理Rは D(m) 未満の遷移帯の6値も閉形式で与える（補完関係）"
- type: related
  target: K2271
  note: "本項のVA2純領域閉形式は定理Tと同値（補題S/S′経由の独立導出・優先権はK2271）。タイ窓はK2270 D(m)表・K2271 T(m)リストと完全整合（kd レジッドと band 境界点を含む拡張 convention）"
- type: related
  target: K2274
  note: "命題Uは系M8の純領域特化（τ₇階段と整合・T(m)-determined region 外の細分）。μ₉(d=2m)=8m−16 と μ₁₀/μ₁₁ multi 侵入は K2274 の μ₈ 地平の先"
- type: related
  target: K2272
  note: "per-value 閾値 D_i(m) と30ピースの境界の対応（ピース境界 = D_i の等式条件）は次の課題"
- type: related
  target: K2267
  note: "F必要性マップの純単一交換性は μ₂..μ₇ の現象。μ₁₀/μ₁₁ での multi 侵入観測はその限界の最初の直接証拠"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-region-decomposition-1215z-20261213/scripts/region_check.py
  description: "本体検証器 VE/VF/VB/VA/VA-exact/VA2/VA3/VC/VG/VG2/VH/VH2（ALL PASS 0 errors）"
- path: research/experiments/parabola-ddim-moment-curve-s0-region-decomposition-1215z-20261213/scripts/mu8_sample.py
  description: "d=2m境界のフルスペクトラム depth 8/9/10 安定検査・μ₈/μ₉確認・multi 侵入観測"
- path: research/experiments/parabola-ddim-moment-curve-s0-region-decomposition-1215z-20261213/scripts/vg_postcheck.py
  description: "マップ30ピース完全性の事後検査（partition 総和一致 + saturation 3000点スポットチェック）"
- path: research/experiments/parabola-ddim-moment-curve-s0-region-decomposition-1215z-20261213/output/region_check.log
  description: "VE..VH2 ALL PASS（0 errors）+ 事後検査記録"
- path: research/experiments/parabola-ddim-moment-curve-s0-region-decomposition-1215z-20261213/output/mu8_sample.log
  description: "μ₈/μ₉ depth 安定・Ê一致・multi 侵入（92@ (13,26), 108@(15,30)）の出力"
- path: research/experiments/parabola-ddim-moment-curve-s0-region-decomposition-1215z-20261213/output/exception_table_m5_11.tsv
  description: "m=5..11・m≤d<D*(m) の58レジッド例外表（直合成6値）"
- path: research/experiments/parabola-ddim-moment-curve-s0-region-decomposition-1215z-20261213/output/region_map_pieces.tsv
  description: "30 full-order ピース（全順序ラベル・値式・6最小・点数・min/max witness）"
- path: research/experiments/parabola-ddim-moment-curve-s0-region-decomposition-1215z-20261213/README.md
  description: "補題S/S′・定理R・系P′・例外表・領域マップ・μ₈/μ₉/multi 侵入の日本語証明つき解説（K2270〜K2275 との整合・優先権の明示つき）"

---
id: K2274
title: "μ₈完全決定（d=2..100・10098レジッド・機械確定）+ 新multi-exchange族F_W2/F_W3（μ₈固有・μ₂..μ₇非干渉）+ 系M8（m≥5三角形mergeのμ₈拡張）: μ₈ = {Ê∪F_pub∪F_W2∪F_W3∪2 sporadics}の第7最小distinct（全10098レジッド一致・Ê/F構成側は全称・multi被覆はd≤100機械）。m=0: μ₈=12d（d≥6・Ê(k=0)の≤12d値集合は全称parametric・witness (a,b,p)=(1,2,3)は全称）。m=0..4分支閉形式（882/882）。shallow j=8をd≤100に拡張（K2263 amend）。T(m)-determined region（4d≥τ₇+2m ∧ 4d+2≥τ₇）でμ₈=τ₇(m)"
kind: theorem
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-mu8-1235z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- mu8 complete determination (machine-established, d=2..100, 10098 registers): all mu8 - mu1 values computed exactly by depth-7 capped BFS (K2258 containment, mu8 witness depth <= 7) with per-residue self-verification at cap=mu8 (fails=0) and cross-check against the published cap protocol (cap 16d+80, capdiff=0 for d<=20) and the published d<=15 table (238/238 exact match, independent reproduction). Fast initial cap = 7th-smallest of parametric Ehat (Ehat values are depth-1 reachable so mu8 <= E8_7th; correctness by strict monotone norm increase along paths). OFF-BY-ONE CORRECTION (important): mu_j is the j-th distinct of {0} u reachable increments, so mu8 is the 7th smallest increment (not the 8th); all purity judgments use the 7th-smallest convention
- complete value model (10098/10098): mu8(d,k) = 7th smallest distinct of Ehat(d,k) u F_pub(d,m) u F_W2 u F_W3 u sporadics, verified on every register d=2..100 (by m: 0:99, 1:198, 2:197, 3:195, 4:193, >=5:9216; bad=0). Ehat side universal (K2266/K2269 closed forms), F-side constructions universal (validity machine-sampled d=3..200), multi-exchange covering machine range d<=100 (same epistemic status as K2267/K2269)
- new multi-exchange families F_W2 / F_W3 (mu8-specific, universal constructions): F_W2 (m=2): window [-d-1, d+1], holes {-d, -d+3, d-1}, |X|=2d, sum=s0, inc = 8d-4, valid for all d>=3 (d=2 hole collision); F_W3 (m=3): window [-d-3, d+1], holes {-d-2, -d-1, -d, -d+1, d}, inc = 4d+18, valid for all d>=3. Non-interference with published mu2..mu7 models (F8): 8d-4 > 8d-8 = mu7(m=2) and 4d+18 > 4d+10 = mu7(m=3) universally; confirmed on the published ext table d=51..70 (274 registers). The published mu2..mu7 models are unchanged
- sporadics (2): (d,k)=(5,5): mu8=34, witness X=(-7,-4,-3,-2,0,1,2,3,4,6) (window [-7,6], holes {-6,-5,-1,5}) — the unique exception to corollary M8; (d,k)=(2,0): mu8=32, witness X=(-3,-2,3,4) (holes {-1,0,1,2}) — the m=0, d=2 case of the branch closed form
- corollary M8 (mu8 for m>=5 branches; Ehat-side universal + multi-side machine d<=100): for 5<=m<=d, m=min(k,2d-k), except the sporadic (5,5): mu8(d,k) = the 7th smallest distinct value of T(m) u T(2d-m) u {4d+2}; the 7th smallest is always < 8d (9215/9215) so type A (>=8d) never interferes; machine: 9215/9216 registers d=2..100. Extends K2269 corollary M (mu2..mu7) one index higher
- region partition and tau7 staircase (machine d<=100, structure description): in the T(m)-determined region 4d >= tau7(m)+2m and 4d+2 >= tau7(m) (tau7(m) = 7th smallest of T(m)), mu8 = tau7(m) (3430 OK / 0 BAD). tau7(m) staircase (verified m=6..59, follows for larger m from the 7 candidate values {2m, 4m-4, 4m, 6m-12, 6m-6, 6m, 8m-24} all lying in T(m)): m=6: 48=8m; m=7: 42=6m; m=8,10,11: 6m; m=9,12: 8m-16 (8m-24 duplicates 6m-6/6m); m>=13: 8m-24 (8m-24 > 6m iff m>12). Outside the region 5412 registers have mu8 != tau7 (transition band where T(2d-m)/4d+2/F values intrude; 183 boundary/duplicate registers agree). Universal proof of the region condition is open
- m=0 branch: mu8 = 12d for all d>=6 (machine, 95 registers d=6..100); Ehat(k=0) values <= 12d form exactly the 7-set {4d, 8d-4, 8d, 8d+4, 12d-12, 12d-6, 12d} (universal parametric, verified d=6..200) so 12d is the 7th-smallest Ehat value and only 6 Ehat values lie below; 12d witness (a,b,p)=(1,2,3) universal (remove x=-d+1, y=d-2; add u=-d-2, v=d+1; x+y=u+v, u,v outside occupancy; verified d=2..200). Hence mu8(m=0)=12d is machine-established d=6..100 with a universal Ehat-side lower bound of 6 values
- branch closed forms m=0..4 (882/882 registers, explicit check): m=0: d=2:12d+8, d=3:12d+4, d=4:12d, d=5:12d-4, d>=6:12d; m=1: d=2:8d+8, d=3:8d+2, d>=4:8d+4; m=2: d=2:30, d=3:24, d=4:30, d=5:8d, d>=6:8d-4 (=F_W2); m=3: d=3:28, d=4:4d+6, d=5:4d+8, d=6:4d+10, d=7:4d+12, d=8:4d+16, d>=9:4d+18 (=F_W3); m=4: d=4:32, d=8:4d+12, else 4d+8. The asymptotic m=2/m=3 values coincide with the F_W2/F_W3 increments (the new families close the 7th slot for d>=6/d>=9)
- shallow j=8 extension (K2263 amend): depth-6 and depth-7 7th-smallest increments agree on all 10098 registers d=2..100 (shallow-fails=0), extending the published d<=15 (238 registers) range by two orders of magnitude
relations:
- type: extends
  target: K2263
  note: "j=8 shallow 検証レンジを d≤15 から d≤100（10098レジッド）に拡張。μ₈完全表は本項"
- type: extends
  target: K2269
  note: "系M（μ₂..μ₇の三角形merge）の1インデックス拡張として系M8 を確立（(5,5) sporadic 1件を除く）"
- type: depends-on
  target: K2258
  note: "μ₈ witness 深さ≤7 の包含定理が精確計算の根拠"
- type: depends-on
  target: K2266
  note: "Ê parametric 閉形式（3型taxonomy）がモデルのÊ側"
- type: related
  target: K2267
  note: "F必要性マップの μ₈ 版: m=2/m=3 で新族 F_W2/F_W3 が必需（既存F族では第7最小が足りない）"
- type: related
  target: K2264
  note: "F_m4/F_m6 族に F_W2/F_W3 を追加（μ₈固有・μ₂..μ₇非干渉）"
- type: related
  target: K2270
  note: "D(m) 安定化閾値（μ₂..μ₇の6値安定）と本項の τ₇(m) 領域分割（μ₈）は補完関係。遷移帯の接続は次の課題"
- type: related
  target: K2271
  note: "定理T（S(m) 遷移帯算術）は μ₂..μ₇ 側。μ₈ の遷移帯（領域外5412レジッド）への適用は次の課題"
- type: related
  target: K2272
  note: "per-value thresholds D_i(m) の μ₈ 版（D_8(m)）は本項の領域条件から導出可能（未実施）"
- type: related
  target: K2273
  note: "並走の stable-form 分類（Prop E: 一般形 iff m∈{9,12}∪{m≥13}）と本項の τ₇(m) 階段（m≥13: 8m−24、m=9,12: 8m−16）は候補7値 {2m,4m−4,4m,6m−12,6m−6,6m,8m−24} の重複構造の両面（第6値の安定と第7値の階段）を捉える互补関係"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-mu8-1235z-20261213/scripts/mu8_ext_scan.py
  role: verifier
  note: "μ₈拡張計算（深さ7 capつきBFS+自己検証+shallow検査+fullcap照合・d=2..100実運行）"
- path: research/experiments/parabola-ddim-moment-curve-s0-mu8-1235z-20261213/scripts/mu8_final_check.py
  role: verifier
  note: "最終検証スイート F0..F8 ALL PASS（公開表再現・新族妥当性・完全モデル・閉形式・三角形merge・領域分割・m=0・shallow・非干渉）"
- path: research/experiments/parabola-ddim-moment-curve-s0-mu8-1235z-20261213/output/mu8_ext_table.tsv
  role: output
  note: "μ₈完全表（10098行・d=2..100・mu8-depth6・shallow・e8hat・fullcap列つき）"
- path: research/experiments/parabola-ddim-moment-curve-s0-mu8-1235z-20261213/output/mu8_final_check.log
  role: output
  note: "F0..F8 ALL PASS の検証ログ"
- path: research/experiments/parabola-ddim-moment-curve-s0-mu8-1235z-20261213/README.md
  role: document
  note: "主結果R1..R9・エピステミック状態・次の課題"

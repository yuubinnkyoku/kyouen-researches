id: K2270
title: "中間分支の安定化閾値 D(m)（sharp・Ê側全称）: 各 m ≥ 4 に eventual stabilization の閾値 D(m) が存在し全 d ≥ D(m) で単一交換6最小値が安定——m ≥ 13 では D(m)=2m で安定形 {2m,4m−4,4m,6m−12,6m−6,6m}（純粋に紙証明・C(m)∩[2m,6m] の完全場合分けと sharpness の厳密方程式 jm′=3m−2 による）、m=5..12 は D=13,12,14,11,18,19,22,24（機械 d≤70 + 紙 d≥71）、m=4 は D(4)=9 で d-依存形 {8,12,16,24,4d−8,4d+2}。安定は非単調（m=5 は d=10 で安定→d=11,12 で侵入→d≥13 で再安定）。あわせて F_m6 は multi-exchange でなく型C(t=3,c=1) 単一交換（K2264 amend）・K2269鏡映三角形分解の独立実装による交叉検証"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- intermediate branch stabilization thresholds D(m) (Ehat-side UNIVERSAL, SHARP, EVENTUAL): for every m>=4 there is a sharp threshold D(m) such that for ALL d>=D(m) the 6 smallest single-exchange values of the intermediate register (d,m) (both k=m and mirror k=2d-m) stabilize. m>=13: D(m)=2m SHARP, form {2m, 4m-4, 4m, 6m-12, 6m-6, 6m} (d-free), PURE PAPER: (i) C(m)∩[2m,6m] = exactly those six — j∈{1,2,3} give them; j>=4 with j<=(m+1)/2 gives 2jm' >= 8m-24 > 6m; j>(m+1)/2 (j=m-s) gives only dups of 4m-4 (s=1,m'=2), 6m-6 (s=1,m'=3), 6m-12 (s=2,m'=3) since (m-s)(s+1) <= 3m forces s<=2; diagonal exclusion never bites below 6m for m>=13; (ii) type B (=T(2d-m), K2269) all values >= 4d-2m (concavity in q), =6m∈C(m) dup at d=2m, >6m beyond; (iii) type A ∩[1,8d)={4d+2} (K2269) > 6m; (iv) SHARPNESS: at d=2m-1 the type B value 6m-4 < 6m and 6m-4 ∉ C(m) for m>=13 — the exact equation jm'=3m-2 has no solution: j=3 impossible mod 3, j>=4 forces j∈{m-2,m-1} (quadratic j²-(m+1)j+3m-2>=0, discriminant (m-1)(m-9)), and m'=3+1/(m-1) resp. 3+4/(m-2) are non-integral for m>=13. m=5..12: D = 13,12,14,11,18,19,22,24 (machine d<=70: all 2211 intermediate registers closed-form 6-smallest == mu table, only expected F_m4 exceptions (8,4)/(8,12); paper d>=71: type B >= 260 > 72 >= max c6[5], type A slice > 282 > 72) — universal for all d>=D(m), sharpness machine-extracted. m=4: D(4)=9 SHARP with d-DEPENDENT form {8,12,16,24,4d-8,4d+2} (C(4)={8,12,16,24} has only 4 values; type B min 4d-8 and type A min 4d+2 complete the six; at d=8 the dup 4d-8=24 collapses the 6th to 8d-20=44). NON-MONOTONE: m=5 is stable at d=10, broken at d=11,12 by intruders 34,38, re-stable from d=13 — D(m) is the EVENTUAL threshold; K2269 corollary M gives the exact 6 smallest for every d (transition band included), D(m)/sharpness/non-monotonicity are this item's increment
- F_m6 attribution amendment (K2264): the m=6 family F_m6 (inc=40) is NOT a multi-exchange family — it is exactly the type C single exchange (t=3, c=1) [j=4]: inc = 2·4·(6-1) = 40 = 2·4·5 ∈ T(6) (s=4, r=5, s+r=9>6), an Ehat value for ALL d>=7. Machine G4: witness set-identity (remove/add point sets) + inc=40 verified d=7..70 (errors=0). K2267's F-necessity map treating m=6 as pure single-exchange is correct, but K2264's description of F_m6 as an m=6-specific multi-exchange family is amended. F_m4 (inc=40, m=4) remains a genuine 3-exchange (40 ∉ Ehat(8,4)); (8,4)/(8,12) have mu7=40=F_m4 (the only G2 mismatches, expected); (4,4) has mu7=28 sporadic (28 ∉ Ehat(4,4)). All three multi-exchange-intruding registers have d < 9 = D(4)
- K2269 mirror-triangle cross-validation (independent implementation): (a) independent T(x) := {2sr : 1<=s<r<=x, s+r>x} equals this kit's type C product structure Ehat_C(m) = {2jm' : j+m'>=m+1, m'<=m, j<m} ∖ {2j² : 2j>=m+1} for all m=2..70 (set equality, violations=0) — confirming K2269's type C = T(k); (b) T(2d-m)∩[1,CAP] == type B closed form {2q(2d-m-q+t) : 1<=t<=q<=2d-m, 2q≠2d+t-m} on 2484 registers d=2..70 — confirming type B = T(2d-k); (c) K2269 corollary-M pool T(m)∪T(2d-m)∪{4d+2} 6-smallest == this kit's stabilized form on 801 (m,d) pairs with d>=D(m) — D(m) thresholds are consistent with corollary M; plus brute-force full-enumeration cross d=2..12 (extends K2269's V4 d=2..8) and the explicit type C witness remove {-d+c,(m-j)-d} / add {m-d,-d-(j-c)} with complete d-cancellation in inc = 2j(m-c)
- mu-side corollary (epistemic note): with K2258 (mu7 from Ehat) and K2267 amendment 2 (F-necessity: m>=5 pure single-exchange; m=4 needs F only in (4,4),(8,4),(8,12) — all with d < D(4)), the stabilized forms equal mu2..mu7 on the machine range d<=70. For d>70 the Ehat side is universal but the mu side's multi-exchange non-intrusion remains machine-only (F families are 4d+O(1)-shaped and 4d+O(1) < 6m is possible for m close to d; universal mu-side non-intrusion for m>=13 stays OPEN — same epistemic status as K2268/K2269 multi-exchange sides)
relations:
- type: depends-on
  target: K2269
  note: "安定形の値集合と型B=T(2d−m)・型A∩[1,8d)={4d+2} はK2269鏡映三角形分解・系Mを土台に使う。D(m)閾値・sharp性・非単調性はK2269が述べていない本アイテムの増分。G6はK2269主張の独立実装による交叉検証"
- type: depends-on
  target: K2266
  note: "3型taxonomyの閉形式が出発点。型B最小値補題の証明はtaxonomyの型B構造に依存"
- type: related
  target: K2268
  note: "型C一般閉形式 inc=2kt+2j(k−t−j) と (t,j)パラメタ化を積構造の同値検証（G5）で利用。μ₂=2m は安定形の第1値と整合"
- type: related
  target: K2267
  note: "F必要性マップ（amend 2/3）によりμ側の帰属を決定。(8,4)/(8,12) のμ₇=40=F_m4 がG2の予想済み例外"
- type: related
  target: K2264
  note: "F_m6 は型C単一交換であることを発見（amend: multi-exchange扱いの訂正）。F_m4 は真正3-交換と確認"
- type: related
  target: K2258
  note: "μ₇までのÊ包含定理により、Ê側安定化がμ表と直接突合可能"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/scripts/genbranch_check.py
  description: "主検証器 G0..G6: μ₂統一則交叉・閉形式==parametric+brute-force・中間分支2211レジッドのμ表突合・安定化D(m)抽出と紙補題検証・F_m6/F_m4帰属・積構造3方式同値・K2269三角形分解の独立交叉検証"
- path: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/output/genbranch_check.log
  description: "ALL PASS（G0..G6・予想済み例外2件はF_m4帰属）"
- path: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/output/typeC_tables.tsv
  description: "D(m)表（m=4..20）とC₆(m)・安定形の一覧"
- path: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/README.md
  description: "紙証明: 定理S（m≥13の完全場合分け・sharpnessの厳密方程式jm′=3m−2・m=4・m=5..12ハイブリッド・非単調性）・F_m6帰属のamend・K2269独立検証の節"

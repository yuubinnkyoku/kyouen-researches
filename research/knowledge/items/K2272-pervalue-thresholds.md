id: K2272
title: "per-value 安定化閾値 D_i(m)（系P・m ≥ 13 は全称紙証明・K2262経験則の定理化）: μ_i の eventual 閾値が D₂=m+1・D₃=⌈(3m−2)/2⌉・D₄=(3m−2)/2（m偶数）/(3m+1)/2（m奇数）・D₅=2m−3・D₆=2m−1・D₇=2m と完全決定（sharp）。K2262 が「閉形式導出が昇格課題」として残した経験的 μ₆ 閾値（m=5: 30@d≥10・m=6: 36@d≥12・m=7: 36@d≥13・m=8: 40@d≥11・m=9: 48@d≥17・m≥10: 6m−6@d≥2m−1）が機械抽出 D₆(m) と m=5..20 全域で完全一致し、K2269系Mのプール閉形式+K2270/K2271の閾値分析により定理として閉じた"
kind: corollary
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- per-value stabilization thresholds (Corollary P, m>=13 UNIVERSAL paper, all SHARP): with mu_i's eventual value v_{i-1} = the (i-1)-th smallest of C6(m) (m>=5), the eventual threshold D_i(m) at which mu_i stabilizes is, for m>=13: D2=m+1 (trivial, K2268), D3=ceil((3m-2)/2) (=(3m-2)/2 even m, (3m-1)/2 odd m), D4=(3m-2)/2 (m even) / (3m+1)/2 (m odd), D5=2m-3 (coincides with K2271's isolated stable point), D6=2m-1 (THEOREMIZES K2262's empirical observation), D7=2m (=D(m), K2270). PROOF (paper): pool values below 6m are the six C(m) values plus intruders; intruders are only (a) the type B q=1/corner-t=1 value 4d-2m, (b) type B q∈[2,Q-1] values >= 4(Q-1), (c) corner t>=2 values >= 4Q, (d) type A 4d+2; C(m)∩(2m,4m-4)=∅ and C(m)∩(4m-4,4m)=∅ (j=2 forces m'>=m-1, j=3 forces m'>=m-2, j>=4 gives >=8m-24>4m). D3: for d<1.5m-1 the intruder lands in (2m,4m-4) outside C(m) (2d-m ∈ (m+2,2m-2) misses P(m)∩[1,2m)={m}); sharpness via 4m-8 (jm'=2m-4, the (2,m-2) index invalid since j+m'=m) resp. 4m-6 (jm'=2m-3 has no valid solution: j(m+1-j)<=2m-3 fails for j>=3, j=2 gives half-integer). D4: the intruder lands in (4m-4,4m) only at odd m's d=(3m-1)/2 with value 4m-2 (jm'=2m-1: no valid solution). D5: for d>=2m-3 exactly {2m,4m-4,4m} lie below 6m-12; sharpness via 6m-16 (jm'=3m-8, discriminant m²-10m+33). D6: for d>=2m-1 exactly 4 values lie below 6m-6; sharpness via 6m-8 (jm'=3m-4). D7: K2270 Theorem S itself (6m-4 intrudes in (6m-6,6m) at d=2m-1)
- K2262 empirical mu6 thresholds CLOSED as theorems (P2 ALL MATCH m=5..20): K2262's machine-observed mu6 values and thresholds — m=5: 30 (d>=10), m=6: 36 (d>=12), m=7: 36 (d>=13), m=8: 40 (d>=11), m=9: 48 (d>=17), m>=10: 6m-6 (d>=2m-1) — are exactly the machine-extracted D6(m) of this kit, and for m>=13 the paper formula D6=2m-1 makes the observation a theorem (Ehat-side universal; mu-side machine d<=70 as in K2270). This closes K2262's explicitly-open task ("closed-form derivation is a promotion task; transition-band family analysis incomplete") via K2269 corollary M's pool closed form plus K2270/K2271 threshold analysis
- machine table for m=5..12 (finite band, complete enumeration): D_i(m) for i=2..7: m=5: 6,7,8,9,10,13; m=6: 7,8,8,11,12,12; m=7: 8,10,11,11,13,14; m=8: 9,11,11,11,11,11 (all thresholds coincide at D(8)=11, simultaneous stabilization); m=9: 10,13,14,15,17,18; m=10: 11,14,14,17,19,19; m=11: 12,16,17,19,21,22; m=12: 13,17,17,21,23,24. m=4 (d-dependent form): 5,5,5,8,9,9. Sharpness machine-verified for all (P3 violations=0: unstable at D_i - 1)
relations:
- type: depends-on
  target: K2270
  note: "D₇=D(m)=2m はK2270定理Sそのもの。安定形・C(m)∩[2m,6m] の6値決定を利用"
- type: depends-on
  target: K2271
  note: "D₅=2m−3 はK2271定理Tの孤立安定点と一致（同じ重複値 6m−12 に由来）。P(m)算術を共有"
- type: depends-on
  target: K2269
  note: "プール閉形式 T(m)∪T(2d−m)∪{4d+2} と A∩[1,8d)={4d+2} が侵入値の分類の基盤"
- type: related
  target: K2262
  note: "K2262の経験的 μ₆ 閾値・構造観察を定理化・閉形式で説明（K2262の昇格課題をクローズ）"
- type: related
  target: K2265
  note: "μ₆/μ₇ 完全決定表（d≤50）と整合。m=6 の μ₇=40 は K2270 R2 により型C値（sporadic族でなくT(6)の第6値）"
- type: related
  target: K2268
  note: "D₂=m+1 は μ₂=2m 統一則の自明系"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/scripts/pervalue_check.py
  description: "系P検証器 P1..P3: 機械D_i抽出と紙公式突合・K2262経験則突合・sharp性確認"
- path: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/output/pervalue_check.log
  description: "ALL PASS（P1 ALL MATCH・P2 ALL MATCH・P3 violations=0）"
- path: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/README.md
  description: "系Pの紙証明（D₃..D₆の侵入値分析とsharpnessの厳密方程式）と m=5..12 表を含むキットREADME"

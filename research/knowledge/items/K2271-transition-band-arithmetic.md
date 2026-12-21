id: K2271
title: "遷移帯の安定集合の算術（定理T・m ≥ 13 は全称紙証明）: 安定集合 S(m) = {2m−3} ∪ ({3m/2} if m even) ∪ [2m, ∞)——D(m)=2m 未満の遷移帯に孤立安定点は奇数 m ならちょうど1点 d=2m−3（重複値 6m−12 = 2·3·(m−2) に由来）、偶数 m ならちょうど2点 d=3m/2（重複値 4m = 2·2·m）と d=2m−3、それ以外はすべて不安定。候補 (3m−2)/2 は型A値 6m−2 ∉ C(m) の侵入で崩れる。鍵は積集合 P(m) := {jm′ : j+m′≥m+1, m′≤m, j<m, m′≠j} の算術: P(m) ∩ [1,3m] = {m, 2m−2, 2m, 3m−6, 3m−3, 3m}（m ≥ 13）。m=5..12 は有限帯の機械完全列挙+候補基準（P候補+型A条件）で完全説明"
kind: theorem
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- transition-band arithmetic (Theorem T, m>=13 UNIVERSAL paper): the stability set S(m) := {d >= m+1 : 6 smallest Ehat values == stabilized form} is completely determined for m>=13: S(m) = {2m-3} ∪ ({3m/2} if m even) ∪ [2m, ∞). Below the eventual threshold D(m)=2m (K2270) the transition band contains EXACTLY ONE isolated stable register for odd m (d=2m-3) and EXACTLY TWO for even m (d=3m/2 and d=2m-3); every other d in [m+1, 2m) is unstable. The isolated points come from the dup values 6m-12 (j=3, m'=m-2) and 4m (j=2, m'=m). PROOF (paper): stability at d in [m+1,2m) requires every Ehat value < 6m to lie in C(m); type A can only intrude via 4d+2 (A∩[1,8d)={4d+2}, K2269; 8d > 6m); the type B q=1/corner value 4d-2m < 6m is always in the danger zone and must be a dup, i.e. 2d-m ∈ P(m); the P(m) lemma gives P(m)∩[1,3m] = {m, 2m-2, 2m, 3m-6, 3m-3, 3m} for m>=13 (j=1: m'=m; j=2: m'∈{m-1,m}; j=3: m'∈{m-2,m-1,m}; j>=4 & j<=(m+1)/2: jm' >= 4m-12 > 3m; j>(m+1)/2: s=m-j<=2 only, giving jm' ∈ {2m-2, 3m-3, 3m-6}), so candidates are d ∈ {(3m-2)/2, 3m/2, 2m-3} (last candidate (4m-3)/2 non-integral; first two need m even); d=2m-3 is stable (q=1 dup 6m-12; q∈[2,Q-1] values >= 4(Q-1)=12m-28 > 6m by concavity-in-q endpoint minimum; corner t=1 dup, t>=2 >= 4Q; type A 8m-10 > 6m); d=3m/2 (m even) is stable (dup 4m; q∈[2,2m-1] >= 8m-4; type A 6m+2 > 6m); d=(3m-2)/2 (m even) is UNSTABLE (type A value 4d+2 = 6m-2 < 6m and 6m-2 ∉ C(m) by the exact equation jm'=3m-1 having no solution for m>=13: j=3 fails mod 3, j∈{4,5} fail j+m'>=m+1, j∈{m-3..m-1} give non-integral m')
- m=5..12 transition bands (machine-complete + explanatory criterion): the band [m+1, D(m)) is finite, so machine enumeration is COMPLETE: T(5..12) = {10}; {}; {11}; {}; {15}; {14,15,17}; {19}; {18,21}. All are exactly explained by the candidate criterion T(m) = {d=(p+m)/2 : p ∈ P(m), p <= c6[5]/2, d in band, 4d+2 > c6[5] or 4d+2 ∈ C(m)} (machine T4 violations=0). The individual failures are also explained: m=5 d=7 fails by the m'=j exclusion (9=3·3 ∉ P(5)); m=6 d=8,9 fail by type A intruders 34,38 < 40=c6[5]; m=12 d=17 fails by type A intruder 70 < 72=c6[5]. m=4: T(4)={7} with d-dependent form (intruders 20,28,44 at d=5,6,8)
- dup arithmetic (the number-theoretic core): 4d-2m ∈ C(m) ⟺ 2d-m ∈ P(m) — stability of the dominant type B value reduces to the solvability of jm' = 2d-m in the index triangle {j+m' >= m+1, m' <= m, j < m, m' ≠ j}. For m>=13 the relevant window 2d-m ∈ [m+2, 3m-2] meets P(m) only in {2m-2, 2m, 3m-6, 3m-3}; each corresponds to a dup of one of the six stabilized values (4m-4, 4m, 6m-12, 6m-6). The non-membership lemmas 6m-4 ∉ C(m) (K2270 sharpness), 6m-2 ∉ C(m), 6m-10 ∉ C(m) are all proved by the same exact-equation method (discriminants (m-1)(m-9) resp. m²-10m+5 resp. (m-3)(m-7) forcing j into {m-4..m-1}, where m' = (3m-c)/j is non-integral for m>=13)
relations:
- type: depends-on
  target: K2270
  note: "D(m)=2m（m≥13）の eventual 閾値と安定形・C(m)∩[2m,6m] の6値決定の上に構築。定理TはK2270が注記した非単調性（m=5 の d=10 安定→11,12 不安定→13 再安定）の全称一般化"
- type: depends-on
  target: K2269
  note: "A∩[1,8d)={4d+2} と型B=T(2d−m) を利用。遷移帯の各 d の6最小値は系Mですでに決定済みであり、定理Tはその安定/不安定の算術構造を明示する"
- type: related
  target: K2268
  note: "型C閉形式の (t,j) パラメタ化が P(m) の定義の基盤"
- type: related
  target: K2267
  note: "μ側の帰属はF必要性マップ（amend 2/3）に依存（K2270と同じく機械範囲 d≤70）"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/scripts/transition_check.py
  description: "定理T検証器 T0..T4: S(m)全数列挙・m≥13のT(m)==候補族・P(m)∩[1,3m]補題・6m-2/6m-10∉C(m)補題・m=5..12候補基準"
- path: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/output/transition_check.log
  description: "ALL PASS（T1 ALL MATCH・T2/T3/T4 violations=0）"
- path: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/README.md
  description: "定理Tの紙証明（P(m)補題・候補の安定/不安定分析・m=5..12の説明基準）を含むキットREADME"

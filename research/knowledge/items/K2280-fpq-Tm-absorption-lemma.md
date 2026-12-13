id: K2280
title: "補題N′（F(p,q) の T(m) 吸収・補題Nの一般化）: P = p+q+1、c = (p+1)(q+1) = pq+P とおくと (i) P | pq ならば全ての m ≥ P+c/P+1 で F(p,q) = 2mP−2c ∈ T(m)（明示分解 s = P、r = m−c/P。s+r > m は P² > c ⟺ p²+q²+pq+p+q > 0 常真）、(ii) P ∤ pq ならば F(p,q) ∈ T(m) ⟹ m ≤ M(p,q) := U(P+1)+c（U = P+P²−c−1）。3場合解析: s < P では m ≤ c、s = P では P | c 必要、s > P では m = s+u・u ≤ U・s | uP−c（u = c/P は r = P < s で不成立）⟹ s ≤ UP+c。(iii) 吸収条件の特徴づけ: (p+q+1) | p(p+1)（q = n−p−1 > p ⟺ n > 2p+1）。各 p ≥ 2 で (p, p²−1) は常に解、(p, p+1) は p 偶数のとき解。p=1/q=1（F(u) 族）は吸収不可（(u+2)|u 不可能）⟹ 補題N「F(2)/F(3) は m ≥ 19/28 で T(m) 非所属」の一般化と説明。系: 吸収対の F(p,q) は m ≥ 閾値でプール値（Ê の slice-P 要素）であって multi 侵入ではなく、μ₉₊ 窓への F 族の multi 侵入候補は非吸収 F(p,q) のみ。最小吸収値 F(2,3) = 12m−24（m ≥ 9 で 2·6·(m−2)）。命題O（F順序）: P < P′ の2組は m(P′−P) > c′−c で値順序が (P,−c) 辞書式と一致（P ≤ P₀ では m ≥ c_max(P₀)−1 で安定）、各レベルPの最小F値はバランス対（P偶数: (P/2−1,P/2)・P奇数: ((P−3)/2,(P+1)/2)）、非吸収multi候補列は F(2), F(3), F(4), F(2,4), F(5), F(3,4), F(2,5), F(6), F(3,5), F(2,6), F(7), F(3,6), ... の順、m ≥ 14 で妥当レジッドの10m−40以下のF値はF(2)のみ（K2278のμ₈..μ₁₄モデルがF(2)だけで済んだ理由）"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-fm-multi-1415z-20261213/
topics: [number-theory, geometry, parabola, d-dimensional, spectrum, exchange-graph]
aliases:
- Lemma N' (F(p,q) T(m)-absorption, universal): with P = p+q+1, c = (p+1)(q+1) = pq+P, F(p,q) = 2mP-2c (left branch k=m). (i) ABSORPTION: if P | pq (equiv. P | c), then F(p,q) in T(m) for ALL m >= P + c//P + 1 via the explicit factorization s = P, r = m - c//P (s < r iff m >= P + c/P + 1; r <= m trivial; s + r > m iff P^2 > c, i.e. p^2+q^2+pq+p+q > 0, always true). (ii) SPORADIC BOUND: if P does not divide pq, then F(p,q) in T(m) implies m <= M(p,q) := U(P+1) + c with U = P + P^2 - c - 1. Three-case proof: s < P: r <= m gives m(P-s) <= c so m <= c. s = P: r integer needs P | c, contradiction. s > P: r < m automatic; s < r <= m gives m = s+u (u >= 1); s+r > m gives u < P + (P^2-c)/(s-P) <= P + P^2 - c so u <= U; sr = mP - c = sP + (uP - c) gives s | uP - c; u = c/P would give r = P < s (invalid) so uP != c, hence s <= UP + c and m = s+u <= M. (iii) Characterization: absorbed pairs are {(p, q=n-p-1): n | p(p+1), n > 2p+1}; (p, p^2-1) always absorbed (p >= 2); (p, p+1) absorbed iff p even; p=1 or q=1 (the F(u) family) NEVER absorbed ((u+2) | u impossible), generalizing and explaining Lemma N's "never for m >= 19/28"
- Corollary (mu-model): absorbed F(p,q) values are POOL values (elements of T(m) in Ehat, slice s=P), not multi intrusions, for all m >= threshold. Smallest absorbed value F(2,3) = 12m-24 in T(m) for all m >= 9 (2*6*(m-2), slice 6). Multi-intrusion candidates into mu9+ windows are exactly the non-absorbed F(p,q)
- Lemma N machine-range extension: F(2) membership exactly {2,3,6,9,12,14}, F(3) exactly {2,4,8,10,16,17,22}, now verified for m <= 2000 (previous kit V5 checked m <= 500; paper proof already covered all m >= 19/28)
- Machine fpq_absorption_check.py (ALL PASS): V1 box 1<=p<q<=12 exact membership sets m<=2000 (small pairs 5000): absorbed pairs (2,3),(3,8),(4,5),(5,9),(6,7),(8,9),(10,11) all-members-above-threshold with sporadic prefixes ((2,3): {3,4,6,7}; (4,5): {5,6,10,11,12}; (6,7): {7,8,14,15,16,17}); non-absorbed pairs finite lists (e.g. (2,4): {3,5,9,15,17,21,24,25,33,41}). V2 characterization via n | p(p+1) matches direct enumeration (74 absorbed pairs <= 60). V3 F(u) u<=100 never absorbed; Lemma N sets exact for m<=2000. V4 paper bound M(p,q) cross-checked on 9 non-absorbed pairs (m<=5000, all max-member <= M); AP structure terminates exactly at the s+r>m boundary (e.g. (10,12): m = 1 mod 24 AP with s = P+1 = 24 ends at boundary m=433, last member 409)
- Proposition O (F-spectrum ordering, universal + machine): (i) for two pairs with P < P', value order agrees with the (P, -c) lexicographic order whenever m(P'-P) > c'-c; for all pairs with P, P' <= P0 this holds uniformly at m >= c_max(P0) - 1, c_max(P0) = max pq + P0 = floor((P0-1)^2/4) + P0 (P0=16: m >= 71). (ii) the minimal F at each level P is the balanced pair: P even -> (P/2-1, P/2); P odd -> ((P-3)/2, (P+1)/2). (iii) first F values at m=100 (machine table): F(2)=8m-12, F(3)=10m-16, F(2,3)=12m-24 [ABSORBED/pool], F(4)=12m-20, F(2,4)=14m-30, F(5)=14m-24, F(3,4)=16m-40, F(2,5)=16m-36, F(6)=16m-28, F(3,5)=18m-48, F(2,6)=18m-42, F(7)=18m-32, F(4,5)=20m-60 [ABSORBED/pool], F(3,6)=20m-56; non-absorbed multi-candidate sequence: F(2), F(3), F(4), F(2,4), F(5), F(3,4), F(2,5), F(6), F(3,5), F(2,6), F(7), F(3,6), ... (iv) cap consistency: for m >= 14 the only VALID F value (m >= p+q+3) at or below 10m-40 (the d=2m mu14 cap) is F(2) = 8m-12 — an independent proof of why the K2278 mu8..mu14 model needed only F(2). Machine fpq_ordering_check.py: V1 order stability (49 pairs P<=16, m in {75,100,200}), V2 balanced-pair closed form vs brute force (P<=30), V3 first-14 table with absorbed interleaving, V4 cap check m in [14,60]. ALL PASS. Machine corrected the hand-predicted 12th-14th entries (level-10 (4,5)[absorbed], (3,6) precede level-11 (4,6))
relations:
- type: depends-on
  target: K2277
  note: "F(p,q) の値モデル・記号（P, c, 左分支 F(p,q) = 2mP−2c）と定理W′の構成的チェーンが前提。補題N（K2277内）の F(p,q) への一般化"
- type: related
  target: K2269
  note: "Ê = T(k) ∪ T(2d−k) ∪ {4d+2} のプール概念。吸収 F 値は T(m) 要素として Ê に入る"
- type: related
  target: K2278
  note: "d=2m の μ₈..μ₁₄ 表・侵入マップの解釈を補正: 吸収 F 値はプール値であって挿入ではない。F(2,3) = 12m−24 > 10m−40 で μ₁₄ 窓には影響しない"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-fm-multi-1415z-20261213/scripts/fpq_absorption_check.py
  description: "補題N′検証器 V1..V4（吸収対 box・特徴づけ・補題N拡張 m≤2000・紙の界 M(p,q) 交叉）ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-s0-fm-multi-1415z-20261213/output/fpq_absorption_output.txt
  description: "補題N′検証器全出力（ALL PASS・66対の正確な所属集合リスト）"
- path: research/experiments/parabola-ddim-moment-curve-s0-fm-multi-1415z-20261213/scripts/fpq_ordering_check.py
  description: "命題O検証器 V1..V4（F順序安定性・バランス対閉形式・先頭スペクトル表・cap整合）ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-s0-fm-multi-1415z-20261213/output/fpq_ordering_output.txt
  description: "命題O検証器全出力（ALL PASS・先頭14値の表つき）"
- path: research/experiments/parabola-ddim-moment-curve-s0-fm-multi-1415z-20261213/README.md
  description: "補題N′の証明（3場合解析）・系・機械検証の詳細"

## 主張

**補題N′。** p ≠ q ≥ 1、P = p+q+1、c = (p+1)(q+1) = pq + P とする。左分支（k = m ≤ d）で F(p,q) = 2mP − 2c。

(i) P | pq（⟺ P | c）ならば、**全ての m ≥ P + c/P + 1 で F(p,q) ∈ T(m)**。明示分解: s = P、r = m − c/P。

(ii) P ∤ pq ならば、F(p,q) ∈ T(m) ⟹ **m ≤ M(p,q) := U(P+1) + c**（U = P + P² − c − 1）。特に所属 m の集合は有限。

(iii) 吸収対は {(p, q) : (p+q+1) | p(p+1)} と特徴づけられる（q = n−p−1、n > 2p+1）。各 p ≥ 2 で (p, p²−1) は常に吸収、(p, p+1) は p 偶数のとき吸収。**p = 1 または q = 1（F(u) 族）は決して吸収されない**。

**系。** 吸収対の F(p,q) は m ≥ 閾値でプール値（Ê の T(m) slice-P 要素）であって multi 侵入ではない。μ₉₊ 窓への F 族の multi 侵入候補は非吸収 F(p,q) のみ。

## 証明の骨子（紙・3場合解析）

F(p,q) ∈ T(m) ⟺ ∃ 1 ≤ s < r ≤ m、s+r > m、sr = mP − c。

- **s < P**: r ≤ m ⟺ mP − c ≤ sm ⟺ m(P−s) ≤ c ⟹ m ≤ c。
- **s = P**: r = m − c/P ∈ ℤ には P | c が必要。(ii) の仮定下では不成立。(i) の場合は s = P、r = m − c/P が s < r（m ≥ P + c/P + 1）、r ≤ m、s+r > m（P² > c 常真）を全て満たす。
- **s > P**: r = (mP−c)/s < mP/P = m 自明に r ≤ m... 正確には r < m。s < r ≤ m より m = s + u（u ≥ 1）。s+r > m ⟺ m < (s²−c)/(s−P)。t = s−P ≥ 1 とおくと u < P + (P²−c)/t ≤ P + P²−c ⟹ u ≤ U。sr = mP−c = sP + (uP−c) より s | uP−c。u = c/P なら r = P < s で s < r に反し不成立。よって uP−c ≠ 0、s ≤ |uP−c| ≤ UP+c、m = s+u ≤ UP+c+U = U(P+1)+c。∎

(iii): P | pq ⟺ P | c（c = pq+P）。n = P とおくと q = n−p−1 ⟹ q ≡ −(p+1) (mod n) ⟹ pq ≡ −p(p+1) (mod n)、よって n | pq ⟺ n | p(p+1)。q > p ⟺ n > 2p+1。q=1: (p+2) | p ⟺ (p+2) | 2 不可能（p ≥ 1）。p=1: (q+2) | q ⟺ (q+2) | 2 不可能。∎

## 機械検証

fpq_absorption_check.py（キット）: V1 box 66対（p<q≤12）の正確な所属集合、V2 特徴づけ一致（74対 ≤ 60）、V3 補題N拡張（m ≤ 2000 で F(2)/F(3) の所属集合がちょうど既知の7元集合）、V4 紙の界 M(p,q) 交叉（9非吸収対・m ≤ 5000）。ALL PASS。

## 命題O（F-spectrum 順序）と機械検証

**命題O。** (i) P < P′ なる2組は m(P′−P) > c′−c ならば F 値の大小は (P, −c) 辞書式と一致する（F′ − F = 2m(P′−P) − 2(c′−c) > 0）。P, P′ ≤ P₀ では c′−c ≤ c_max(P₀) − 1 より **m ≥ c_max(P₀) − 1 で一様に安定**。(ii) レベル P での最大 c はバランス対（p+q = P−1、|p−q| 最小）で達成。（iii）（iv）は本文参照。

fpq_ordering_check.py（キット）: V1 順序安定性（49対・m ∈ {75,100,200}）、V2 バランス対閉形式（P ≤ 30 brute force 一致）、V3 先頭14値表（吸収対の介在確認）、V4 cap整合（m ∈ [14,60] で妥当F値のうち 10m−40 以下は F(2) のみ）。ALL PASS。手予測の第12〜14位は機械が訂正。

## エピステミック状態

- 補題N′ (i)(ii)(iii)・系・命題O: **全称・紙証明+機械交叉**（box は有限だが主張の証明は紙）。
- 補題Nの機械確認範囲は m ≤ 2000 に拡張（紙証明は既存のまま全 m をカバー）。
- 非吸収対の sporadic 所属リスト（V1 出力）は m ≤ 2000/5000 の正確な計算だが、リスト自体の完全性は紙の界 M(p,q) によって保証される（M > 走査範囲の対では「範囲内に無い」ことのみ確認）。
- 11×11 空盤は UNKNOWN のまま。

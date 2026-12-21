id: K2273
title: "系E・安定形の完全分類とdeep-core μ₇帰属の修正（K2265 erratum）: 安定形が一般式 {2m,4m−4,4m,6m−12,6m−6,6m} に一致するのは m ∈ {9,12} ∪ {m≥13} のみで、sporadic逸脱 m ∈ {5,6,7,8,10,11} の各原因が d-自由なC(m)算術で厳密決定（平方除外・重複・H3/I2侵入）。K2265のμ₇帰属ラベル「m=10,11: 8m−16 (I2)」は誤りで正しくは H3 = 8m−24（値56,64は不変）。6m = 8m−24 ⟺ m=12 がK2270定理Sのm≥13境界の算術的理由"
kind: corollary
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- Proposition E (stable-form classification, UNIVERSAL, d-free paper-verifiable arithmetic): the stabilized 6-value form equals the general formula {2m, 4m-4, 4m, 6m-12, 6m-6, 6m} if and only if m in {9, 12} or m >= 13 (m=4 is d-dependent, separate). The sporadic deviations are exactly m in {5, 6, 7, 8, 10, 11}, each with an exact d-free cause: m=5: 6m-12 = 18 = 2*3^2 is an EXCLUDED square (j=m'=3, 2j >= m+1) so the 4th slot rolls up to 20=4m and the 6th value is 40 = 2*4*5 (J4); m=6: 6m-12 = 24 = 4m DUPLICATE so the formula yields only 5 distinct values and the 6th is 40 (sporadic m=6 family = type C (t=3,c=1) single exchange, per K2270's amend); m=7: I2 = 8m-16 = 40 intrudes into (6m-6, 6m) = (36, 42) (H3 = 32 = 2*4^2 is an excluded square); m=8: H3 = 8m-24 = 40 intrudes into (6m-12, 6m-6) = (36, 42) (I2 = 48 = 6m duplicate); m=10: H3 = 56 intrudes into (54, 60); m=11: H3 = 64 intrudes into (60, 66). Non-deviating m=9: H3 = 48 = 6m-6 duplicate, (5,5) = 50 excluded square, I2 = 56 > 6m; m=12: H3 = 72 = 6m crossover. H3 = 2*4*(m-3) = 8m-24 trajectory m=5..12: 16=4m-4 (dup), 24=4m (dup), 32=2*4^2 (excluded), 40 (INTRUDES), 48=6m-6 (dup), 56 (INTRUDES), 64 (INTRUDES), 72=6m (crossover)
- K2265 ERRATUM (deep-core mu7 attribution labels m=10,11): K2265 states "m=10,11: 8m-16 (I2)" but the correct attribution is H3 = 8m-24. The VALUES (56, 64) are unchanged (triple-confirmed: K2265's machine table, c6[5] of C(m), K2270's stabilized forms). The wrong label 8m-16 would give 64 (the 8th distinct value of C(10)) and 72 (outside the 6 smallest of C(11)) respectively. K2265's own mu6 list already uses the H3 = 8m-24 convention (m=8: 40 = H3), so the correction restores the internal consistency of the mu6/mu7 family conventions (E5 verifies all 8 mu6 entries correct, including m=8: 40 = H3 = 8m-24 and m=9: 48 = I1 = H3 tie). K2265's prediction model (2162/2162 residues exact) is UNAFFECTED because H3 is in its candidate set; only the attribution label was wrong
- crossover arithmetic (explains K2270's m >= 13 boundary): 6m = 8m-24 iff m = 12 (J3/H3 crossover point), so m >= 13 iff 6m < 8m-24 — the arithmetic reason K2270 Theorem S's general form holds precisely from m = 13 is that H3 = 8m-24 is below 6m only for m <= 11 (and coincides at m=12, duplicates/excluded for m in {5,6,7,9}). Also I2 = 8m-16 < 6m iff m <= 7, with a NEW intruding value only at m=7 (m <= 6: duplicate or excluded square). The deep-core mu7 sequence m=5..12 (40, 40, 40, 42, 54, 56, 64, 72) is exactly c6[5] of C(m) — d-free arithmetic, hence Ehat-side universal for all d >= D(m); corrected labels: J4, sporadic-m6 (= type C t=3,c=1), I2, I1, J3, H3, H3, J3 (= H3 tie)
relations:
- type: depends-on
  target: K2270
  note: "安定形・D(m) を提供。系Eは m=5..12 の「例外帯」を sporadic {5,6,7,8,10,11} と一致 {9,12} に精緻化し、m≥13 境界の算術的理由（6m vs 8m−24 交叉）を同定"
- type: depends-on
  target: K2269
  note: "C(m) = T(m) の閉形式（型C積構造）が分類の基盤"
- type: corrects
  target: K2265
  note: "deep-core μ₇ 帰属ラベル m=10,11 を「8m−16 (I2)」から「H3 = 8m−24」へ修正。値・予測モデルは不変"
- type: related
  target: K2264
  note: "族規約 J/H/I を使用。H_a = 2(a+1)(m−a)（H3 = 8m−24）、I_b = 2(b+2)(m−b)（I2 = 8m−16）"
- type: related
  target: K2271
  note: "平方除外 2j²（j=m′）の算術は K2271 の P(m) 規約（m′≠j）と同一の機構"
- type: related
  target: K2272
  note: "μ₇ 値の修正は閾値 D₇(m) に影響しない（閾値は値でなく順序で決まる）"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/scripts/deepcore_check.py
  description: "系E検証器 E1..E5: 分類・sporadic原因・K2265値表/ラベル・交叉算術・μ₆リスト整合"
- path: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/output/deepcore_check.log
  description: "ALL PASS（E1 分類一致・E2 原因厳密・E3 値表+修正ラベル+誤ラベル矛盾・E4 交叉全称・E5 μ₆整合）"
- path: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/README.md
  description: "系Eの節（E-A erratum・E-B 分類表・E-C 交叉算術）を含むキットREADME"

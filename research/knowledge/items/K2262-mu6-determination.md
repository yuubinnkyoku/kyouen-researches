---
id: K2262
title: "μ₆ 完全決定（機械確定・d=2..30 構造 928 レジッド・閉形式なし）: K2258 包含階層定理（全称・証明済み）により μ₆ witness ∈ P₁∪…∪P₅ かつ単調増大チェーンで到達可能なので、cap ≥ μ₆ の深さ5 capつきBFSの第6Distinct値は真のμ₆。各レジッドで cap=μ₆ 再計算の自己検証つき（d=2..30・928レジッド・fails=0）。独立2系統アルゴリズム交叉: 0845z層別実装（mu4_hierarchy_check.py 逐語取得・無変更実行・深さ5層）と d=2..16・270レジッドで完全一致。μ₆ witness の min-depth は全928レジッドで ≤4（K2258上限の深さ5より1層浅い）。構造観察（経験的・閉形式ではない）: m=0: 12d−12(d≥5)・m=1: 8d−2(d≥3)・m=2: 8d−12(d≥6)・m=3: 4d+6(d≥6)・m=4: 4d−8(d≥9)・m=5: 30(d≥10)・m=6: 36(d≥12)・m=7: 36(d≥13)・m=8: 40(d≥11)・m=9: 48(d≥17)・m≥10: 深部コア 6m−6（閾値 d≥2m−1・m=10..15で確認）。閉形式導出が昇格課題（遷移帯の family 解析が未完）"
kind: computation
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-mu6-determination-0915z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- mu6 complete determination (machine-established; NOT yet universal, NO closed form yet): all mu6 - mu1 values computed exactly for d=2..30 (928 residues) by depth-5 capped BFS — exact by the containment hierarchy theorem K2258 (proved, universal): mu6 witnesses lie in P_1 u ... u P_5 and are reached by norm-monotone increasing outward chains, so a capped BFS with cap >= mu6 misses nothing below the cap; per-residue self-verification re-runs the BFS with cap exactly at mu6 and confirms the 6th distinct value is unchanged (928/928, fails=0)
- two-algorithm cross-validation: the 0845z layered implementation (mu4_hierarchy_check.py fetched verbatim from their kit and run unmodified, layers depth 5) reproduces this session's mu6 values for d=2..16 (270 residues, fails=0) — two independent exact algorithms (capped BFS vs layered BFS) agree
- depth structure: mu6 witness min-depth is <= 4 in ALL 928 residues (one layer shallower than the K2258 bound of 5); depths 1,2,3,4 all occur; the same one-layer-shallow phenomenon was observed for mu5 (depth <= 3 vs bound 4) — suggests the P_j bound may be systematically loose by one layer, worth investigating for the universal promotion
- structural observations (empirical, from the complete d<=30 data; NOT a closed form): m=0: 12d-12 (d>=5); m=1: 8d-2 (d>=3); m=2: 8d-12 (d>=6) / 8d-8 (d in {3,4,5}); m=3: 4d+6 (d>=6); m=4: 4d-8 (d>=9); m=5: 30 (d>=10); m=6: 36 (d>=12); m=7: 36 (d>=13); m=8: 40 (d>=11); m=9: 48 (d>=17); m>=10: deep-core value 6m-6, stable for d >= 2m-1 (checked m=10..15 within d<=30); transition band (d < 2m-1) mixes cases where 4d-2m wins (e.g. m=10, d=18: 52) and cases where it does not (m=10, d=17: 54) — the full family analysis (analogous to K2259's fam constructions) remains open
- promotion gap: (a) closed form for mu6 (family constructions for the m<=4 deep-window branches, the m=5..9 constant branches, and the m>=10 transition band); (b) universal promotion of all mu_j determinations (P_j-never-strictly-below analysis); the published table (mu6_table.tsv, 928 rows with mu4/mu5/mu6 gaps and witness depth) is the raw material
relations:
- type: extends
  target: K2259
  note: "μ₅ 完全決定の次の段。μ₆ は閉形式なしの値決定のみ"
- type: extends
  target: K2258
  note: "包含階層定理（全称）により深さ5 capつきBFSは μ₆ に対して厳密。μ₆ witness の観測深さ ≤4 は上限5より1層浅い"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-mu6-determination-0915z-20261213/scripts/mu6_scan.py
  role: verifier
  note: "深さ5 capつきBFS+自己検証（d=2..30・928レジッド）ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-s0-mu6-determination-0915z-20261213/scripts/mu6_xcheck_parallel.py
  role: verifier
  note: "0845z層別実装との交叉（d=2..16・270レジッド）ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-s0-mu6-determination-0915z-20261213/output/mu6_table.tsv
  role: output
  note: "全レジッド μ₄/μ₅/μ₆ ギャップ+witness深さ表（928行）"

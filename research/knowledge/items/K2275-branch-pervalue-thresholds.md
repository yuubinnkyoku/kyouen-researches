id: K2275
title: "系V・5分支族（k0/m1/m2/m3/kd）のper-value閾値 D_i の全称決定: K2267のOBSERVED piecewise行をÊ(+F)閉形式算術により昇格。D_i表: k0=[2,2,2,2,5,4]・m1=[2,2,3,3,3,4]・m2=[2,3,4,5,6,6]・m3=[3,5,5,5,6,7]・kd=[2,4,4,4,8,9]（position意味論・K2267観測行と全分支完全一致）。各閾値の算術的原因（重複・平方除外・交叉・witness非存在）を値レベルで決定。kd分支の 8d−24 vs 6d−6 交叉（d=9）と 2·3² 除外（d=5）は一般分支の H3交叉（m=12）・m=5除外とパラメータ役割を入れ替えた同一算術"
kind: corollary
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- Corollary V (per-value entry thresholds for the five branch families, UNIVERSAL Ehat(+F)-side): for each branch family, the per-position eventual threshold D_i = min d0 such that mu_i(d) = stable_i(d) for all d >= d0 is: k0 (k=0): values [4d, 8d-4, 8d, 8d+4, 12d-12, 12d-6], D = [2, 2, 2, 2, 5, 4]; m1 (k=1): values [4d-2, 4d+2, 8d-8, 8d-4, 8d-2, 8d+2], D = [2, 2, 3, 3, 3, 4]; m2 (k=2): values [4, 4d-4, 4d+2, 4d+8, 8d-12, 8d-8], D = [2, 3, 4, 5, 6, 6]; m3 (k=3): values [6, 12, 4d-6, 4d+2, 4d+6, 4d+10], D = [3, 5, 5, 5, 6, 7]; kd (k=d): values [2d, 4d-4, 4d, 4d+2, 6d-12, 6d-6], D = [2, 4, 4, 4, 8, 9]. These EXACTLY reproduce K2267's machine-observed piecewise rows (position semantics) on all five branches (V5 ALL MATCH), and upgrade them from OBSERVED to PROVED: the Ehat side is the K2266 taxonomy closed forms (universal), the F side is the explicit universal constructions (F_U1/U2 for m1, F_V1 for m2, F_V2/V3 for m3, sporadics for small-d kd/m2 registers), and the per-d 6-minimal extraction from closed forms is exact arithmetic
- arithmetic causes (value-level, machine-verified): kd: 4d-4 dups 2d at d=2; 6d-12 dups 4d at d=6 and 4d+2 at d=7; 6d-12 = 18 = 2*3^2 is an EXCLUDED square at d=5 (18 not in Ehat(5,5)); 8d-24 < 6d-6 iff d <= 8 (INTRUDER below the 6th stable value for d<=8, tie at d=9) — hence D_6(kd)=8, D_7(kd)=9. k0: 12d-12 dups 8d-4/8d/8d+4 at d=2/3/4, 12d-6 never dups, and at d=4 mu_6 = 8d+8 = 40 is a NON-STABLE transient (mu_7 = 42 = 12d-6 already correct). m1: the 8d-8 witness (type B t=1, c=1) is INVALID at d=2 (2c=2 > 2d-2-t=1), valid from d>=3. m2: 4d-4 dups 4 at d=2; 8d-12 dups 4d+8 at d=5; 8d-8 dups 4d+8 at d=4. m3: 4d-6 dups 6 at d=3
- STRUCTURAL PARALLEL between kd and the general branch (same arithmetic, swapped parameter roles): the kd-branch pair (8d-24 vs 6d-6, crossover at d=9, exclusion 2*3^2 at d=5) is the exact analog of the general-branch pair (H3 = 8m-24 vs 6m, crossover at m=12, exclusion of 6m-12 = 2*3^2 at m=5, K2273). In both cases the parameter value 5 triggers the 2*3^2 square exclusion (the value 2*3*(p-2) with p=5 forces j=m'=3 with 2j >= p+1), and the intruder 8p-24 crosses the stable value 6p at p=9 (kd) resp. p=12 (general, where it crosses 6m and the tie itself is stable). The general branch's exceptional band m=5..12 and the kd branch's transition band d=2..8 are governed by the same two arithmetic mechanisms
- independent verifications added: (V0) K2269's mirror decomposition re-verified at branch registers: Ehat value SETS (type A u BC) are exactly equal at k and 2d-k for all d=2..12, k=0..d (the F constructions are left-anchor form and fire via the canonical km = min(k, 2d-k) convention); (V1) layered-BFS depth-6 mu cross-check against the model at all canonical branch registers d=2..10; (V2) stable sets re-verified d=threshold..70 on all five branches
relations:
- type: depends-on
  target: K2266
  note: "5分支族の安定形とÊ閉形式（taxonomy）が基盤。系Vは閾値・算術的原因を追加"
- type: depends-on
  target: K2267
  note: "F構成（F_U/V族・sporadics）と全レジッドモデル。系Vは同itemのOBSERVED piecewise行を昇格・全分支で完全一致を確認"
- type: extends
  target: K2272
  note: "K2272は一般分支のper-value閾値 D_i(m) を決定。系Vは残る5分支族を決定し、全レジッド空間のper-value閾値が決定済みになった"
- type: related
  target: K2273
  note: "kd分支の交叉・除外と一般分支のH3交叉・除外の構造的平行（パラメータ役の入れ替え）"
- type: related
  target: K2269
  note: "鏡映分解 Ê(k,d)=T(k)∪T(2d−k)∪A を分支レジッドで独立再検証（V0）"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/scripts/branchlane_check.py
  description: "系V検証器 V0..V5: 鏡映集合一致・μ交叉・安定形・piecewise抽出+D_i・算術的原因・K2267観測行一致"
- path: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/output/branchlane_check.log
  description: "ALL PASS（V5で5分支すべてK2267観測行とMATCH）+ d=2..12の完全6最小値表"
- path: research/experiments/parabola-ddim-moment-curve-s0-genbranch-1211z-20261213/README.md
  description: "系Vの節（D_i表・算術的原因・kd/一般分支の構造的平行）を含むキットREADME"

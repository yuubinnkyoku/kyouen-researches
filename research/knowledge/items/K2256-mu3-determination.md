---
id: K2256
title: "μ₃ の完全決定（全 d≥2・全 s₀∈ℤ・K2257 で全称証明・元は機械確定 d=2..8/d=2..15）: μ₃ − μ₁ = min(P1₂(k), R(k))。P1₂（証明済み・K2254）: k∈{1,d,2d−1} は 2(2d+1)・その他 2·max(k,2d−k)。R(k) = pred(P1) 新規 landing の最小増分 = 3 経路の最小: E1 経路（A 経由）k=2: 4d+8・k=3: 12・k≥4: 4k−4、E3 経路 = E1(2d−k)（鏡映）、E2 経路（C 経由・k=0 は E 経由）k=0: 8d−4・k∈{1,2d−1}: 8d−2〔エラッタ訂正・出版時は 8d+2 だったが真値は 8d−2〕・k∈{2,2d−2}: 4d+8・3≤k≤2d−3: min(4d+2k, 8d−2k)〔エラッタ訂正・出版時は 4d+2+2·min(k−1,2d−k+1) だったが k≥d+1 側の真値は 8d−2k〕。結合閉形式（m=min(k,2d−k)）: k=0: 8d−4・m=1: 4d+2・m=2: 4d−4（d≥3）・m=3: min(4d−6,12)（d≥4）・4≤m≤d−1: min(4d−2m,4m−4)・k=d: 4d+2 (d=2) / 4d (d=3) / 4d−4 (d≥4)。k=d は K2246/K2249 の s₀=0 第3値定理に厳密一致（本結果はその全 2d レジッドへの一般化）。witness 数は基本1・k=d と P1₂=R 一致ケース（例: d=8 k=6）は2。E2 経路公式の出版時の過大評価はマスク領域のみ（K2257 のマスキング定理: 当該領域では常に min(E1,E3) < E2_true）なので R・μ₃・閉形式・witness 数は出版時から一貫して正しい"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum]
aliases:
- complete determination of the third spectrum value mu3 for the fixed-sum family (all residues; machine-established d<=8/d<=15 at publication, promoted to a universal theorem by K2257): mu3 - mu1 = min(P1_2(k), R(k)) with route decomposition R(k) = min(E1-route, E3-route, E2-route)
- E1-route (from witness A): k=2: 4d+8, k=3: 12, k>=4: 4k-4; E3-route = E1(2d-k) by mirror; E2-route (from witness C; k=0 from witness E): k=0: 8d-4, k in {1,2d-1}: 8d-2, k in {2,2d-2}: 4d+8, 3<=k<=2d-3: min(4d+2k, 8d-2k) — ERRATUM vs the originally published e2_route (k in {1,2d-1}: 8d+2; 3<=k<=2d-3: 4d+2+2*min(k-1,2d-k+1)), which overestimated the true per-witness minimum by exactly +4 in the masked regions; K2257's masking theorem proves R/mu3/closed form/witness counts were never affected
- combined closed form (m = min(k, 2d-k)): k=0: 8d-4; m=1: 4d+2; m=2: 4d-4 (d>=3); m=3: min(4d-6, 12) (d>=4); 4<=m<=d-1: min(4d-2m, 4m-4); k=d: 4d+2 (d=2) / 4d (d=3) / 4d-4 (d>=4)
- k=d case exactly reproduces K2246/K2249's third-value theorem for s0=0 (d=2: min+4d+2, d=3: min+4d, d>=4: min+4d-4) — this result strictly generalizes it to all 2d residues
- erratum vs K2251's relation note and the first-push README: the "2-step mu3" example is d=6 r=2 (k=4): P1_2 = 16 but mu3 - mu1 = 12 (E1-route witness); d=6 r=4 (k=2) has mu3 = mu1 + 20 = P1_2 (1-step). The earlier cited example (r=4 with mu3 = mu1+16) was a transposition error; values here are spectrum-verified
- verification: V2' route decomposition vs direct pred computation (238 residues, d=2..15) ALL PASS; V3' mu3 = min(P1_2, R) by full spectrum enumeration (70 residues, d=2..8) ALL PASS; V5' mu3 witness sets exactly equal the predicted landings ALL PASS; closed-form table vs structural computation (d=2..15) + k=d consistency with K2246/K2249 (d=2..8) ALL PASS; K2257 promotion verification P1-P6 (d=2..30, 928 residues + spectrum 70) ALL PASS
- promotion completed by K2257: the finite case analysis of the route table (each route = explicit exchange enumeration on explicit witnesses, exclusion checks landing in P1) is now a hand proof with machine verification; this item's statement is a universal theorem
relations:
- type: extends
  target: K2246
  note: "s₀=0 第3値定理（min+4d+2 / min+4d / min+4d−4）の全レジッド一般化。k=d で厳密一致（d=2..8 で機械確認）"
- type: extends
  target: K2249
  note: "第4値以降との接続: μ₄ 決定は次課題（包含階層の多段化）"
- type: related
  target: K2254
  note: "P1 完全特徴づけが P1₂ を与える（証明済み部分）"
- type: related
  target: K2255
  note: "唯一アトラクター定理の μ₃ 包含系が一般 d 昇格の鍵（証明済み）"
- type: corrects
  target: K2251
  note: "K2251 の relations ノートの「d=6 r=4 は μ₃=μ₁+16・2ステップ」は取り違えエラッタ。正しくは d=6 r=2（k=4）: μ₃=μ₁+12 < P1₂=+16（2ステップ）・d=6 r=4 は μ₃=P1₂=+20（1ステップ）"
- type: extended-by
  target: K2257
  note: "全称証明（定理昇格）と E2 経路公式エラッタの確定は K2257 で完了。本項の μ₃ 値・閉形式・witness 数は不変"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/mu3_final_check.py
  role: verifier
  note: "V2′（経路分解 238）・V3′（スペクトル μ₃ 70）・V5′（witness 集合一致）・V7′（包含）ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/mu3_table.py
  role: verifier
  note: "閉形式 vs 構造計算（d=2..15）+ k=d の K2246/K2249 整合（d=2..8）ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/route_promotion_check.py
  role: verifier
  note: "K2257 昇格検証器: P1–P6（真経路表・マスキング・スペクトル）ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/output/mu3_table.tsv
  role: output
  note: "全レジッド μ₃ 表（d=2..15・238 行・経路・witness 数つき）"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/output/mu3_final_check.log
  role: output
  note: "V1′–V7′ ALL PASS ログ"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/output/route_promotion_check.log
  role: output
  note: "K2257 昇格検証ログ（d=2..30・928 レジッド + スペクトル 70）"

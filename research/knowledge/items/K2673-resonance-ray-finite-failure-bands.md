---
id: K2673
title: "共鳴レイ有限failure帯の確定（family A (13+11m, 8+7m) は m=0..52 のみ・family B (10+11m, 6+7m) は m=0..21 のみ・全 519 メンバーが予想不要の厳密証明書つきで判定・K2672 のレイ無限族予想を否定）+ ウィンドウ競合理論（cluster 位相 x = k − π/(2φ) による特徴づけ: x ∈ (0, 2/3) でのみ cluster が W最小になり得る・x ∈ (1,2) では片側5連続窓の xspan = minTT·cos(2φ) が和積公式による厳密恒等式・crossover x = 2/3, 4/3, 5/3・両 family の帯の終端が x = 2/3 通過と一致・crossover 則 Xw/minTT = min(1, W1, W2) が 519/519 で不一致 0）+ 窓基準の 981 事例 WD_core 完全一致検証（min-window-W == W_global が 981/981・基準一致 981/981・nbad=0）+ L1/L2/L3/cluster/角度列挙/窓競合の補題群の手証明"
kind: computation
status: computed
topics:
- k-ladder
- integer-failure
- resonance-rays
- theorem-tt
- window-competition
- certificates
relations:
- type: refutes
  target: K2672
  note: K2672 の [CONJECTURE]「両 (11,7) レイは無限 failure 族」を否定。family A の failure は m=0..52、family B は m=0..21 の有限帯（全メンバー厳密証明書つき）。K2672 の観察した m ≤ 20 / m ≤ 11 の連続 failure は帯の一部だった。K2672 のセンサス・R ラベル則・窓命題 W は本項目と両立（タイ存在は無限に続くが「勝つ」のは有限帯まで）
- type: extends
  target: K2669
  note: 定理 TT の cluster 構造（min-TT = 2×2番目に小さい |x_r|、T1/T2 は t ≥ 2 で自動成立）を窓競合の基準値として使用。CERT-FAIL の挟撃論法は TT 構造が minTT を達成することに依拠
- type: extends
  target: K2670
  note: WD_core（全 C(n,5) 列挙）を verbatim 使用し 981 事例で窓基準を照合。K2670 の「failure ⟺ TT 勝者」観察を窓の言葉で再定式化（min-window-W == minTT）
- type: related
  target: K2666
  note: 座標系・点ラベル（r0±, r*(±±)）・(u,v) フレームの規約を verbatim 継承
artifacts:
- path: research/experiments/ray-window-theory-1500z-20261219/scripts/ray_pipeline.py
  role: solver
  note: build（漸進複素累乗・BigInt）/windows（円順序5連続窓の W,D 厳密最小）/min_tt/CERT-FAIL・CERT-NOFAIL 証明書/decide。spot・validate・fam（resume-safe）モード
- path: research/experiments/ray-window-theory-1500z-20261219/outputs/famA-slim.jsonl
  role: data
  note: family A 273 メンバー (m=0..272, k ≤ 3005) の判定レコード（verdict・証明書フラグ・Xw/minTT 比・勝者窓 index・x_frac・tt_pair。巨大整数は sha256+桁数）
- path: research/experiments/ray-window-theory-1500z-20261219/outputs/famB-slim.jsonl
  role: data
  note: family B 246 メンバー (m=0..245) の判定レコード（同形式）
- path: research/experiments/ray-window-theory-1500z-20261219/outputs/validation-slim.json
  role: certificate
  note: 981 事例 (k=2..24×t=2..40 + k=25..30×t=2..15) の WD_core 照合。nbad=0・min-window-W == W_global が 981/981・46 failure は全 CERT-FAIL
- path: research/experiments/ray-window-theory-1500z-20261219/outputs/summary.json
  role: data
  note: 帯の境界（famA m=52→53, famB m=21→22 の x 値）・crossover 則統計（519 メンバー不一致 0）・W₂ 支配帯の要約
- path: research/experiments/ray-window-theory-1500z-20261219/proof.md
  role: proof
  note: L1（円）・L2（ペア境界恒等式）・L3（遠ペア）・CL（cluster）・U（上側角度の厳密列挙）・W1/W2（窓競合恒等式・和積公式）・crossover 則・証明書の健全性・[PROVED]/[COMPUTED]/[RESOLVED] 区分
- path: research/experiments/ray-window-theory-1500z-20261219/README.md
  role: source
  note: kit 概要・再現手順・メモリ上限の開示
- path: research/experiments/ray-window-theory-1500z-20261219/MANIFEST-sha256.txt
  role: manifest
aliases:
- RESONANCE RAY FINITE FAILURE BANDS (exact, certificate-backed, no conjecture): family A (k,t) = (13+11m, 8+7m) has failures ONLY for m = 0..52 (53 consecutive, every one CERT-FAIL) and family B (10+11m, 6+7m) ONLY for m = 0..21 (22 consecutive, all CERT-FAIL); m = 53..272 (family A, k up to 3005) and m = 22..245 (family B) are ALL CERT-NOFAIL. This REFUTES K2672's conjecture that the (11,7) rays are infinite failure families: they are finite failure bands. Tie existence (K2672 window proposition W) continues along the rays, but the tie stops WINNING past the band edge. WINDOW COMPETITION THEORY (proved): with phi = arctan(1/t) and cluster phase x = k - pi/(2phi), the cluster (the 5-consecutive-angle window {r0+, pair at rho, pair at rho'} with W = D = min-TT = 2*second-smallest |x_r|) can be the W-minimum only for x in (0, 2/3). For x in (2/3, 4/3) the r0+-inclusive upper window S1 has W1 = m*sin((4-2x)phi) < minTT; for x in (4/3, 2) the one-sided (r0+-free) upper window S2 has xspan = minTT*cos(2phi) — an exact identity by the sum-product formula (m[sin((6-2x)phi) - sin((2x-2)phi)] = 2m cos(2phi) sin((4-2x)phi)), verified numerically at m=241 (2664,1695) with relative gap 6.95e-7 = 2phi^2 and winner window {r2661(--), r2644(+-)→r2664(+-), r1(-+), r2662(--), r2663(+-)} not crossing pi/2. Crossovers at x = 2/3 (W1 = minTT), x = 4/3 and x = 5/3 (W1 = W2). The band edges match the x = 2/3 passage exactly: famA m=52 x=0.662359 (last failure) vs m=53 x=0.666811 (first nofail); famB m=21 x=0.664740 vs m=22 x=0.669315. NUMERICAL LAW (computed, 519/519, 0 mismatches): Xw/minTT = min(1, W1/minTT, W2/minTT) with max relative deviation 4.3e-6 (float x_frac precision), and theory-winner-is-cluster iff CERT-FAIL on all 519 members. CRITERION VALIDATION (computed): failure iff min-window-W == minTT validated against exhaustive WD_core enumeration on 981 spots (k=2..24 x t=2..40 plus k=25..30 x t=2..15): min-window-W == W_global on 981/981, min-window-D == D_global on 981/981, criterion agreement 981/981, nbad = 0; all 46 failures CERT-FAIL, 932/935 non-failures CERT-NOFAIL (3 CONJ-NOFAIL). LEMMAS (hand-proved): L1 all 4k+2 points lie on X^2+Y^2 = m^2 at angles {pi/2 +- 2r*phi, 3pi/2 +- 2r*phi}; L2 pair bound identity max(|dx|,|dy|) = 2m sin(delta/2) max(|sin mu|,|cos mu|) >= sqrt(2) m sin(delta/2); L3 any 5-subset contains a pair >= 4 circular steps apart; CL the two smallest-|x| rungs plus rung 0 form a 5-consecutive window with W = D = min-TT; U (new) for x in (0,2) the only rungs with 2r*phi mod pi within 4phi of a multiple of pi are r in {1, 2, k-3, k-2, k-1, k}; W1/W2 (new) the two upper-window identities above. CERTIFICATES (rigorous, conjecture-free): CERT-FAIL via G4 == minTT squeeze (G4 = min L2 distance over far pairs; all far pairs with delta < d0 enumerated and checked exactly), CERT-NOFAIL via min-window-W < G4-45 (45-degree-rotated frame). SCOPE: the universal claim "x in (0, 2/3) implies failure" for arbitrary (k,t) off the rays remains unproved (needs the D-side window theory); the k/t ~ pi family (tie on {k/2, k}) is a separate mechanism, unresolved. Scan ceiling is memory: famA stopped at m=272 (k=3005, OOM in the progressive-power array), famB at m=245.
---

# 共鳴レイ有限failure帯とウィンドウ競合理論（k-ladder）

## 内容

1. **有限failure帯 [COMPUTED・証明書つき]**: family A (13+11m, 8+7m)
   の failure は m = 0..52 のみ（53連続・すべて CERT-FAIL）、
   m = 53..272 はすべて CERT-NOFAIL。family B (10+11m, 6+7m) の
   failure は m = 0..21 のみ（22連続）、m = 22..245 はすべて
   CERT-NOFAIL。K2672 の [CONJECTURE]（レイ無限 failure 族）は
   否定され、有限帯と確定。K2672 の観測した m ≤ 20 / m ≤ 11 の
   連続 failure は帯の一部だった。
2. **ウィンドウ競合理論 [PROVED]**: cluster 位相 x = k − π/(2φ)
   について、cluster が W最小になり得るのは x ∈ (0, 2/3) のみ。
   x ∈ (2/3, 4/3) では r0+ 入り上側窓 S₁（W₁ = m·sin((4−2x)φ)
   または m·sin(2xφ)）、x ∈ (4/3, 2) では片側窓 S₂
   （xspan = minTT·cos(2φ)、和積公式による厳密恒等式）が cluster
   を下回る。crossover は x = 2/3, 4/3, 5/3。
3. **帯の終端の説明 [COMPUTED]**: 両 family の帯の終端は x = 2/3
   の通過と一致（famA m=52 x=0.662359 → m=53 x=0.666811、famB
   m=21 x=0.664740 → m=22 x=0.669315）。
4. **crossover 則の数値検証 [COMPUTED]**: 519 メンバーすべてで
   Xw/minTT = min(1, W₁/minTT, W₂/minTT) が 4.3e-6 以内で一致
   （不一致 0）、「理論の勝者 = cluster ⟺ CERT-FAIL」が 519/519。
5. **窓基準の検証 [COMPUTED]**: failure ⟺ min-window-W == minTT
   が 981 事例で WD_core（全 C(n,5) 列挙）と完全一致（nbad = 0）。
   46 failure はすべて CERT-FAIL。
6. **W₂ 支配帯の超接戦 [COMPUTED・観察]**: x ∈ (4/3, 5/3)
   （famA m ≈ 204..272）では W_global = minTT·cos(2φ) と cluster
   窓の D = minTT が相対差 2φ²（m=270 で 5.5e-7）しか離れず、
   float 表示では W == D に見えるが BigInt では厳密に W < D。
   m=241 (2664,1695) の W 勝者窓は π/2 を跨らない片側5連続
   {r2661(−−), r2664(+−), r1(−+), r2662(−−), r2663(+−)}。

## エピステミック状態

519 メンバーの判定と 981 事例の照合は有限・厳密・決定的
[COMPUTED]。補題群（L1, L2, L3, CL, U, W1, W2）と証明書の健全性は
手証明 [PROVED]。K2672 のレイ無限族予想は [RESOLVED]（否定）。
「x ∈ (0, 2/3) ⟹ failure」の一般 (k,t) への全称は未証明（レイ外で
は D 側の窓理論が必要）。k/t ≈ π 族（タイ {k/2, k}）は別機構で
未解決。11×11 空盤 UNKNOWN 不変・verdicts 不消費。
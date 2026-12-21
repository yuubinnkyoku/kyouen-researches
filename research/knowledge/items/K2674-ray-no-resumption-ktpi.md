---
id: K2674
title: "共鳴レイ再開なし定理（全 m・タイ勝者形・手証明: family A は全 m ≥ 53、family B は全 m ≥ 22 で W < タイ値 2|x_R|。m ≤ 128/96 は厳密整数スイープ、以降は δ > 2φ の有理数境界証明（22/7 − π > 1/791・(2k−1)/t = 22/7 ∓ 1/(7t) 恒等式・arctan 交互級数）で K2673 のスキャン上限 m = 272/245 とウィンドウ補題の適用範囲 x ∈ (0, 2) を超えて全 m をカバー）+ 底窓 BW1 の厳密整数必要条件（値は厳密に |x_{k−2}| = N^k sin(4φ−δ)・タイ勝者 failure には δ < 2φ ∧ 2|x_R| ≤ |x_{k−2}| が必要・全 46 レコードで fail ⟺ 必要条件・非failure 点で W = |x_{k−2}| が厳密勝者・K2673 の crossover x = 2/3 記述の厳密化: 境界は x* = 2/3 − O(φ²) の整数比較切り替え点）+ 第二フリップ予測（1345z addendum m ≈ 225）の反駁証明（A/B ラベル境界は δ = φ で 2φ = δ ではなく δ/φ → ∞ により B 型永続・famA m ≥ 16・famB m ≥ 1）+ ktpi j·(22,7) の j = 7..12 拡張（6/6 failure・CK 成立・終端未発見）+ K2673 有限帯の独立検証（独立実装キットで famA m=21..56・famB m=12..25 の 50 レコード完全一致）"
kind: computation
status: computed
topics:
- k-ladder
- integer-failure
- resonance-rays
- theorem-tt
- eps1
relations:
- type: extends
  target: K2673
  note: 同日の並行 1450z セッション（本項目）と 1500z セッション（K2673）が同じく K2672 のレイ予想を独立に有限帯として解決した。K2673 は証明書つき全メンバースキャン（famA m ≤ 272・famB m ≤ 245）とウィンドウ競合理論（補題 U/W1/W2 は x ∈ (0, 2) が前提）を出版済み。本項目はその先を補完: (a) 再開なし定理により全 m ≥ 53/22 でタイ非勝利を証明（K2673 のスキャン上限・補題適用範囲の外を含む）、(b) 帯境界の整数比較 2|x_R| ≤ |x_{k−2}| が K2673 の crossover x = 2/3 の厳密版であることを特定（δ = 2xφ で同値・K2673 §7 の角度比較は1次近似）、(c) 本キット（独立実装・WD_core のみ共通 verbatim）が K2673 の帯判定と 50 レコードで完全一致
- type: extends
  target: K2672
  note: ktpi j·(22,7) を j = 7..12（k = 154..264）に拡張（全 failure・CK 成立・終端未発見・開問題のまま）。1345z addendum の第二フリップ予測（m ≈ 225 で A 型に戻る）は境界の取り違え（ラベル境界は δ = φ、2φ = δ は C0/j* 境界）として反駁証明。R ラベル則・窓命題 W・センサスは影響なし
- type: depends_on
  target: K2669
  note: 定理 TT。failure の勝ち値 2|x_R| とラベル規約（|x| 大側の rung）は K2669 の構造理論から。本項目の必要条件は W = 2|x_R| がタイ構造の実現値であることのみを使用
- type: depends_on
  target: K2649
  note: 系 Tka の rung 座標 H_r + ix_r = (t−i)^{k+r}(t+i)^{k−r}。底窓の span の閉形式（xspan = N^k sin(4φ−δ) 等）はこの座標恒等式から
artifacts:
- path: research/experiments/ray-termination-1450z-20261219/scripts/ray_termination.py
  role: solver
  note: 厳密整数レイ終端キット。WD_core/tt_ties 等は K2672/K2666 キットから verbatim。新規: cipow_fast・rung_coords_fast・model_points_fast・WD_core_b・tt_ties_f・criteria (C0/CB/C1/CK)・bottom_window（厳密必要条件 2|x_R| ≤ |x_{k−2}|）・sweep モード
- path: research/experiments/ray-termination-1450z-20261219/outputs/famA-21-56.json
  role: data
  note: famA m=21..56 の 36 レコード（m=21..52 failure・m=53..56 非failure）。全フィールド厳密整数。K2673 の証明書つき判定と完全一致（独立検証）
- path: research/experiments/ray-termination-1450z-20261219/outputs/famB-12-25.json
  role: data
  note: famB m=12..25 の 14 レコード（m=12..21 failure・m=22..25 非failure）。同上
- path: research/experiments/ray-termination-1450z-20261219/outputs/sweep-famA-0-128.json
  role: data
  note: 必要条件 2|x_R| ≤ |x_{k−2}| の famA m=0..128 全スイープ（真は [0,52] のみ・連続）。再開なし定理の有限基底部
- path: research/experiments/ray-termination-1450z-20261219/outputs/sweep-famB-0-96.json
  role: data
  note: famB m=0..96 全スイープ（真は [0,21] のみ・連続）
- path: research/experiments/ray-termination-1450z-20261219/outputs/validate.json
  role: certificate
  note: all_ok: 高速化関数の verbatim 交差検証（cipow 693・rung_coords 440・model_points 275・WD_core_b 40・tt_ties 319・full-subset 18）+ 出版アンカー 11 + フリップ判定 + 底窓境界 6 スポット
- path: research/experiments/ray-termination-1450z-20261219/outputs/determinism-famA.json
  role: certificate
  note: famA 21..56 を 2 回実行、canonical SHA256 一致
- path: research/experiments/ray-termination-1450z-20261219/outputs/ktpi-7-12.json
  role: data
  note: ktpi j=7..12（k=154..264）6 failure・CK（ε<φ）成立・終端未発見
- path: research/experiments/ray-termination-1450z-20261219/proof.md
  role: proof
  note: 補題 B1/B2（底窓の値 = |x_{k−2}| / |x_k|）・必要条件・再開なし定理（タイ勝者形）・第二フリップ不存在の [PROVED] 手証明と C1 1次近似の訂正記録
- path: research/experiments/ray-termination-1450z-20261219/README.md
  role: source
  note: kit 概要・K2673 との関係・再現手順・エピステミック状態
- path: research/experiments/ray-termination-1450z-20261219/MANIFEST-sha256.txt
  role: manifest
aliases:
- RAY NO-RESUMPTION THEOREM (proved, tie-winner form, unconditional, ALL m): for every member of family A (13+11m, 8+7m) with m >= 53 and family B (10+11m, 6+7m) with m >= 22, the global W is strictly below the TT tie value 2|x_R|, so no TT-tie-winner failure exists anywhere past the band edges. This COMPLEMENTS K2673 (concurrent 1500z session), whose certificate-backed scan stops at m = 272 / 245 (memory) and whose window lemmas U/W1/W2 assume cluster phase x in (0,2) (famA leaves that range near m ~ 354): here m in [53,128]/[22,96] is covered by an exact integer sweep of the necessary condition, and all larger m by delta > 2phi proved via rational bounds (22/7 - pi > 1/791 from 355/113 > pi, the identities (2k-1)/t = 22/7 -+ 1/(7t), and the alternating arctan series), where Lemma B2 gives W <= |x_k| < 2|x_k| = tie (B-type, itself proved for famA m >= 16 / famB m >= 1). BOTTOM-WINDOW EXACT CRITERION (proved + computed): BW1 = {r0-, r1(+-), r_{k-1}(++), r_k(-+), r_{k-2}(++)} has value exactly |x_{k-2}| = N^k sin(4phi-delta); a tie-winner failure requires delta < 2phi AND the integer comparison 2|x_R| <= |x_{k-2}|; on all 46 computed records fail <=> this necessary condition, and at every computed non-failure spot W = |x_{k-2}| exactly (BW1 is the W-winner). This is the mirror of K2673's upper window S1 (delta = 2x phi identifies the two parametrizations) and RIGORIZES its crossover narrative: the exact band edge is the integer-comparison switch at x* = 2/3 - O(phi^2), not x = 2/3 itself (K2673's angle comparison in its W1 proof is first-order; its certificates do not depend on it). SECOND-FLIP PREDICTION REFUTED (proved): the 1345z addendum predicted a return to A-type near m ~ 225 using the boundary 2phi = delta, but the A/B label boundary is delta = phi (CB <=> Im((t+i)^(2k-1)) < 0 <=> delta > phi); delta/phi -> infinity along both rays, so B-type persists for all famA m >= 16 and famB m >= 1 (m=16 razor margin 1.2e-6, the 355/113 crossover; sweep agrees: A-type members are famA m in [0,15], famB m = 0, matching K2672's flip certificates). KTPI EXTENSION (computed): the j*(22,7) sub-ray (k/t ~ pi family, tie {k/2, k}) still fails at j = 7..12 (k = 154..264, all six, CK eps<phi holds); no termination found, remains open (K2673 lists this family as unresolved). INDEPENDENT REPLICATION of K2673's bands: this kit (independent implementation; only WD_core shared verbatim from K2666/K2670) reproduces famA m=21..52 failure / m=53..56 non-failure and famB m=12..21 failure / m=22..25 non-failure — 50/50 agreement with K2673's certificate-backed scan. Negative controls around both edges: 8/8 non-failure. Determinism: famA 21..56 two runs byte-identical. CAVEAT: determining the failure SETS as exactly [0,52]/[0,21] still assumes the universally-observed (762+ spots, unproved) property that every failure is a TT tie-winner; the no-resumption theorem in the tie-winner form is unconditional.
---

# 共鳴レイ再開なし定理と底窓整数判定 (k-ladder)

## 内容

1. **再開なし定理 [PROVED・タイ勝者形・全 m]**: family A の全 m ≥ 53・
   family B の全 m ≥ 22 で W < タイ値 2|x_R|。m ∈ [53,128]/[22,96] は
   必要条件の厳密整数スイープ、m ≥ 129/97 は δ > 2φ の有理数境界証明
   （22/7 − π > 1/791・(2k−1)/t = 22/7 ∓ 1/(7t)・arctan 交互級数）。
   K2673 の証明書つきスキャン（m ≤ 272/245）とウィンドウ補題の適用範囲
   （x ∈ (0, 2)、famA は m ≈ 354 で離脱）を超えて、レイの全メンバーで
   タイ勝者 failure が存在しないことを証明する。
2. **底窓の厳密整数必要条件 [PROVED + COMPUTED]**: BW1 の値は厳密に
   |x_{k−2}| = N^k sin(4φ−δ)。タイ勝者 failure には δ < 2φ ∧
   2|x_R| ≤ |x_{k−2}| が必要。全 46 レコードで fail ⟺ 必要条件、
   非 failure 点では W = |x_{k−2}| が厳密勝者。δ = 2xφ により K2673 の
   上側窓 S₁ の鏡像であり、crossover x = 2/3 の厳密版（境界は
   x* = 2/3 − O(φ²) の整数比較切り替え点）。
3. **第二フリップ不存在 [PROVED]**: A/B ラベル境界は δ = φ。δ/φ → ∞
   より B 型永続（famA m ≥ 16・famB m ≥ 1）。1345z addendum の
   m ≈ 225 予測は境界の取り違え（2φ = δ は C0/j* 境界）。
4. **ktpi 拡張 [COMPUTED]**: j·(22,7) は j = 7..12（k = 154..264）も
   全 failure・CK 成立。終端未発見・開問題（K2673 も未解決と明記）。
5. **K2673 の独立検証 [COMPUTED]**: 独立実装キット（WD_core のみ共通
   verbatim）で famA m=21..56・famB m=12..25 の計 50 レコードが
   K2673 の証明書つき判定と完全一致。

## エピステミック状態

- [COMPUTED]: famA m=21..56・famB m=12..25 の全 W/D/fail・終端点近傍
  8 コントロール・サンプル 3 点・ktpi 6 点・スイープ 225 レコード
  （famA 0..128 + famB 0..96）・決定性 byte 一致・validate all_ok。
- [PROVED]: 補題 B1/B2・必要条件・再開なし（タイ勝者形・全 m）・
  第二フリップ不存在。手証明（proof.md）。数値境界は厳密な有理数評価。
- [限界]: failure 集合の確定 [0,52]/[0,21] は「全 failure は TT タイ
  勝者」(762+ スポット観測・全称証明なし) の仮定条件つき（K2673 の
  証明書はこの仮定なしに各メンバーを直接判定しており、m ≤ 272/245 では
  無条件で確定。本項目の再開なしはタイ勝者形として無条件）。非 TT
  failure (W = D < タイ値) は論理上未排除。ktpi 族の終端は未解決。
  11×11 空盤 UNKNOWN 不変・verdicts 不消費。

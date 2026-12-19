---
id: K2672
title: "整数failureセンサス拡張 k ≤ 60, t ≤ 500（518 点 = k=2 族 496 + sparse 22・新規 4 点 (50,16),(54,34),(57,36),(60,19)・全 518 点で TT 勝者・決定性 2 回実行 byte 一致・K2670 出版 314 点と完全一致）+ 共鳴レイの発見（(11,7) 格子レイ 2 本: family A (13+11m, 8+7m) m=0..20 全 failure・family B (10+11m, 6+7m) m=0..11 全 failure・k/t ≈ π 族 (k/2,k) タイ 19 点・計 44 点の census 範囲外予測が 44/44 的中・9 個のネガティブコントロール 9/9 非 failure）+ R ラベルの厳密予測則（Im((t+i)^(2k-1)) の符号で value rung R = k−1 か R = k かが 44/44 完全予測・family A のフリップは m=15 と m=16 の間で最後の A 型が (178,113) = (2k−1)/t = 355/113（π の第4収束分数）・family B のフリップは m=0 と m=1 の間）+ 窓命題 W（手証明: 反対極窓 π < 2kφ < π+2φ で top-rung TT タイ構造が存在し (T1)(T2) は窓内で自動成立・タイ存在と failure は別物（(12,7),(14,8) は窓内タイ存在だが非 failure））+ K2670 記録修正（「(46,29) が初の R < k」は K2670 自身のデータと矛盾）"
kind: computation
status: computed
topics:
- k-ladder
- integer-failure
- census
- resonance-rays
- theorem-tt
- eps1
relations:
- type: extends
  target: K2670
  note: センサスを k ≤ 48, t ≤ 300 から k ≤ 60, t ≤ 500 か拡張。K2670 出版 314 点と (k,t,W,D,value_ids,wpair,dpair) 全フィールドで完全一致（0 不一致）。K2670 次課題(b)を完了。ただし K2670 の記録修正あり（aliases 参照）
- type: depends_on
  target: K2669
  note: 定理 TT。tt_ties で全 failure のタイ構造抽出。518/518 全 failure で TT 構造が勝者（W = D = 2|x_R|）。R ラベルは |x| 大側の rung（K2669 と同じ規約）
- type: related
  target: K2671
  note: k=2 族 496 点は定理 k2map の failure 域 t ≥ 2+√5 と整合（t = 5..500 全て）
- type: related
  target: K2666
  note: (10,2) の value rung R = 7 < k = 10 は K2666 出版済み（2|x7| = 4,031,000）。K2670 の「(46,29) が初の R < k」主張の反例
- type: related
  target: K2658
  note: (7,4) は K2658 出版の整数 failure（本センサスで再現、win_ties = [[6,7]]）
- type: related
  target: K2673
  note: 本項目の無限族予想（aliases の CONJECTURE）は同日の並行 1500z セッション (K2673) により反駁。証明書つき全メンバースキャン (famA m ≤ 272・famB m ≤ 245) で family A は m = 53 (596,379)、family B は m = 22 (252,160) で終端する有限 failure 帯と確定。センサス・R ラベル則・窓命題 W・ktpi 予測は影響を受けない
- type: related
  target: K2674
  note: 並行 1450z セッション (K2674) は独立実装で同じ帯判定に到達し (50 レコード完全一致)、全 m の再開なし (タイ勝者形)・第二フリップ予測 (1345z addendum m≈225) の反駁証明・ktpi j=7..12 拡張を補完的に出版
artifacts:
- path: research/experiments/intfail-census-k60t500-1345z-20261219/outputs/census-merged.json
  role: data
  note: センサス本体 k ≤ 60, t ≤ 500・518 failure レコード（value_ids・wpair・dpair・tt_winner・win_ties 付き）
- path: research/experiments/intfail-census-k60t500-1345z-20261219/scripts/intfail_census_ext.py
  role: solver
  note: 拡張センサス（validate/census/merge/predictions モード・WD_core は K2670 kit から verbatim・tt_ties と Gaussian 整数共鳴診断が新規）
- path: research/experiments/intfail-census-k60t500-1345z-20261219/outputs/validate-ext.json
  role: certificate
  note: all_ok: full-subset 18/18・出版アンカー 6/6・TT 双条件スポットチェック 924 ケース 0 bad（構造スパン直接計算 vs (T1)(T2)・P2 恒等式込み）
- path: research/experiments/intfail-census-k60t500-1345z-20261219/outputs/xcheck-k2670.json
  role: certificate
  note: K2670 出版センサスを verbatim kit スクリプトでローカル再現（314 点・sparse 18 点リスト一致）し新センサスと全フィールド照合 0 不一致
- path: research/experiments/intfail-census-k60t500-1345z-20261219/outputs/predictions.json
  role: data
  note: レイ 44 メンバー（全 failure・全 TT 勝者・R ラベル予測 44/44 的中・フリップ証明書付き）+ ネガティブコントロール 9 点（全非 failure）
- path: research/experiments/intfail-census-k60t500-1345z-20261219/proof.md
  role: proof
  note: 窓命題 W の手証明・フリップ証明書（Gaussian 整数符号）・22/7 漸近論・[COMPUTED]/[PROVED]/[CONJECTURE] 区分
- path: research/experiments/intfail-census-k60t500-1345z-20261219/README.md
  role: source
  note: kit 概要・再現手順・エピステミック状態
- path: research/experiments/intfail-census-k60t500-1345z-20261219/MANIFEST-sha256.txt
  role: manifest
aliases:
- INTEGER FAILURE CENSUS EXTENSION (exact, k <= 60, t <= 500, deterministic, two full runs byte-identical): 518 integer-t failures = k=2 family (t = 5..500, 496 points, Theorem F / Theorem k2map) + 22 sparse, of which 4 NEW vs K2670: (50,16), (54,34), (57,36), (60,19); restricted to the published range the census matches K2670's 314 records on every field (0 mismatches). ALL 518 failures are Theorem-TT winners (W = D = 2|x_R| for a same-side pair structure S(r', R)), extending K2670's 18/18 to 518/518. RESONANCE RAYS (verified outside the census range, 44/44 failures): family A (k,t) = (13+11m, 8+7m) for m = 0..20 (k up to 233) and family B (10+11m, 6+7m) for m = 0..11 (k up to 131), both with the TT tie on the top two rungs {k-1, k}; k/t ~ pi family with the tie on {k/2, k} (19 members incl. the exact multiples j*(22,7), j = 1..6). 11/7 is a convergent of pi/2 and along both (11,7) rays 2k/t -> 22/7 (a convergent of pi), keeping rung k just past the antipode. R-LABEL LAW (exact, 44/44): the value rung is R = k-1 iff Im((t+i)^(2k-1)) > 0, else R = k (Gaussian-integer certificate); family A flips from R = k-1 to R = k between m = 15 and m = 16 — the last A-type member is (178,113) where (2k-1)/t = 355/113, the 4th convergent of pi; family B flips between m = 0 and m = 1 (its first member (10,6) has R = 9 = k-1, matching the published 2|x9|). WINDOW PROPOSITION (proved): if pi < 2k arctan(1/t) < pi + 2 arctan(1/t) then the top-rung TT tie exists and (T1)(T2) hold automatically; tie existence does NOT imply failure ((12,7), (14,8) have window ties but are not failures; 9/9 negative controls pass). CONJECTURE (REFUTED 2026-12-19, see K2673 and K2674): both (11,7) rays were conjectured to be infinite failure families; they TERMINATE — family A at m = 53 (596,379) and family B at m = 22 (252,160), where the bottom window value |x_{k-2}| drops below the tie 2|x_R| (K2673 determines the bands [0,52] / [0,21] with per-member certificates up to m = 272/245; K2674 independently replicates the bands, proves no resumption for ALL m in the tie-winner form via delta > 2phi rational bounds, and refutes the 1345z second-flip prediction). RECORD CORRECTION to K2670: "(46,29) is the FIRST sparse failure whose value rung R = 45 < k" contradicts K2670's own census — (10,2) has R = 7 < k = 10 (published in K2666) and (10,6), (13,8), (24,15), (35,22) all have R = k-1; the first sparse failure with R < k is (10,2), and R = k-1 first occurs at (10,6).
---

# 整数failureセンサス拡張と共鳴レイ（k-ladder）

## 内容

1. **センサス [COMPUTED]**: k ≤ 60, t ≤ 500 の全整数 t について failure
   (W = D) を厳密整数演算で全判定（プレフィルタなしの全数評価）。518 点 =
   k=2 族 496（t = 5..500・定理F/定理k2map）+ sparse 22。新規 4 点:
   (50,16), (54,34), (57,36), (60,19)。決定性: 3 チャンク全て 2 回実行
   byte-identical。K2670 出版センサス（verbatim kit でローカル再現・314 点）
   との照合: (k,t,W,D,value_ids,wpair,dpair) 全フィールド 0 不一致。
2. **winner-is-TT の拡大 [COMPUTED]**: 518/518 全 failure で TT 構造が
   W・D 双方の勝者（W = D = 2|x_R|）。K2670 の 18/18 観察の拡張。
3. **共鳴レイ [COMPUTED + CONJECTURE]**: sparse failure の分布が
   (11,7) 格子レイに並ぶ。family A (13+11m, 8+7m) m=0..20 全 failure
   （census 内 5 点 + 予測 16 点）、family B (10+11m, 6+7m) m=0..11 全
   failure（census 内 5 点 + 予測 7 点）、いずれもタイは top two rungs
   {k−1, k}。k/t ≈ π 族はタイ {k/2, k}（19 点、census 8 + 予測 11）。
   予測は全て census 範囲外 (k > 60) で実行し 44/44 的中。
4. **R ラベル予測則 [COMPUTED・44/44]**: 窓内で value rung は
   Im((t+i)^(2k-1)) の符号で完全に決まる（正 ⟹ R = k−1、負 ⟹ R = k）。
   family A のフリップは m=15 (178,113)（(2k−1)/t = 355/113 = π の第4
   収束分数）の直後、family B は m=0 の直後。レイ方向 (11,7) は 2k/t →
   22/7 > π を与え、反対極窓から rung k が永久に出ない機構。
5. **窓命題 W [PROVED・手証明]**: π < 2kφ < π+2φ なら top-rung タイが
   存在し (T1)(T2) は自動成立。ただしタイ存在 ≠ failure: (12,7), (14,8)
   は窓内だが非 failure。共鳴（窓）は必要条件で、勝つことが稀。
6. **K2670 記録修正**: 「(46,29) が初の R < k」は自前の census データ
   （(10,2) R=7、(10,6) R=9=k−1 等）と矛盾。正しくは R < k の初出は
   (10,2)、R = k−1 の初出は (10,6)。

## エピステミック状態

センサス・検証・xcheck・予測は有限・厳密・決定的 [COMPUTED]。窓命題 W
とフリップ証明書は有限データ上の厳密判定＋命題としての手証明 [PROVED]
（ただし証明するのはタイの存在とラベルであって failure ではない）。レイ
の無限族は [CONJECTURE] としたが、K2673・K2674 により**反駁**（family A は
m = 53、family B は m = 22 で終端する有限族。K2673 の証明書で m ≤ 272/245
は無条件で確定、K2674 が全 m で再開なし (タイ勝者形) を証明し、1345z
addendum の第二フリップ予測も反駁）。11×11 空盤 UNKNOWN 不変・verdicts
不消費。

---
id: K2629
title: "定理 Q（象限恒等式・全称・初等）+ 補題 M2（y 差 mod 8・全称・初等）+ 出版済み脅威ゾーン列挙のバグ開示と修正完全センサス（gap-8 有限検証を m ≤ 10⁶ へ拡大・w2 failure クラス 0・非隣接シングル edge 構成は存在するが無害・double-top チャネル有限閉鎖・全称 δ ≥ 8 は偽）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
aliases:
- Theorem Q (universal, elementary, hand proof): any 5-subset of B contained in a closed quadrant has all x pairwise distinct and all y pairwise distinct (vertical pairs cross y-signs, horizontal pairs cross x-signs), hence R_x >= 16 (x = 0 mod 4) and R_y >= 8 (odd y); on the closed-UL arc y = sqrt(m^2-x^2) is strictly increasing in x, so x and y are comonotone across the 5 points, giving range_v = R_x + R_y (and range_u <= R_x + R_y), i.e. span_rot = R_x + R_y and delta = min(R_x, R_y) >= 8. Corollary: a closed-quadrant 5-subset can never be a gap-8 counterexample (span >= W and delta >= 8 force span_rot >= W+8)
- Lemma M2 (universal, elementary, hand proof): for any two points of B, y1 - y2 is never 4 mod 8 (only 0, 2, 6). Proof: x = 0 mod 4 gives x^2 = 0 mod 16, so y1^2 = y2^2 mod 16; odd squares are 1 (y = +-1 mod 8) or 9 (y = +-3 mod 8) mod 16, forcing y1 = +-y2 mod 8. Consequence: configurations requiring y-level spacing 4 mod 8 (4, 12, 20, ...; 3-level 7-window type) are impossible in B
- Bug disclosure: the published threatzone.py / typee_census.py full_enum anchor-box enumeration is INCOMPLETE (a subset S is found only if some point of B lies at or below-left of it); witness m=25 (W=40, Wl=46): published logic finds 23 of 70 in-zone subsets, missing 47 including S = {(-24,+-7),(-20,+-15),(0,25)}. Published counts (1358 configs; 1-3 configs/class in the 5-class typee enumeration) were lower bounds (corrected: 2840; 4-8). The published CONCLUSIONS (0 threats, Type E absence) survive complete re-enumeration
- Corrected complete censuses (complete_inzone: min_x-anchored x-window pools + exact (min_y,max_y) pair decomposition, cross-validated by brute force on m=25 (70/70), 50 random classes, 25 classes in (200000, 10^6], and 1207 overlapping classes between the 20k and 200k runs): threat zone (span <= W+6) fully enumerated for ALL W = 2 mod 4 gap classes: 20k: 1207 classes / 2840 configs / 0 threats; 200k: 12952 / 31374 / 0; 10^6: 66982 / 165568 / 0 threats. min delta by type stable across ranges: edge 8, top 32, arc 184, other 342
- W/D direct census to 10^6 (exact spans): 364876 classes total, T1 violations 0, D = 2W zero; all 66982 w2 gap classes have gap >= 8 (gap = 8 only at m = 425, 1105, 15665); NEW finite observation: ZERO W = 2 mod 4 failure classes (W = D) exist up to 10^6, so the literal conjecture statement holds with no failure exception in this range
- Open item (1) of the 1530z addendum-3 resolved: NON-ADJACENT single edge configs with span <= W+2 EXIST (546 classes / 2184 configs at 200k; 3235 classes / 12940 configs at 10^6; span = W in 12932, W+2 in 8; all singles non-adjacent to both pairs; min delta = 8; zero threats). The adjacent version (Type E) remains absent under complete enumeration to 10^6 (0 of 12948 in-zone edge configs). The gap=8 sharpness configs (m=425/1105/15665, 12 configs with delta=8) are precisely of this non-adjacent type
- Double-top channel {(0,+-m),(+-a,y1),(+-b,y2)}: exists in general classes (m=25 delta=4, m=65 delta=0, both W = 0 mod 4) but appears ZERO times in the threat zone of any w2 gap class up to 10^6 (finite closure; universal theory open)
- Universal delta >= 8 is FALSE (strategy-relevant negative result): m=65 has an edge config with delta=0 ({(-60,+-25),(-56,-33),(-52,+-39)}, span = span_rot = 78) and an arc/double-top config with delta=0; m=5 top delta=6; m=85 other delta=4 (failure class). ALL counterexamples live in W = 0 mod 4 classes, so any universal proof of gap-8 must use the W = 2 mod 4 hypothesis essentially
relations:
- type: extends
  target: K2626
  note: 脅威ゾーン・センサスの計数を修正（1358 は下界・修正 2840）し、範囲を 20000 から 10⁶ へ。非隣接シングル edge 構成の open item ① を「存在するが δ ≥ 8 で無害」と決着
- type: extends
  target: K2628
  note: E1′ の非隣接ケースを完全列挙で 10⁶ まで決着（存在・無害）。Type E（隣接）不在も完全列挙で再確認
- type: depends_on
  target: K2623
  note: type c コセットの座標合同（x ≡ 0 mod 4・y 奇）が定理 Q・補題 M2 の全称証明の基盤
- type: depends_on
  target: K2615
  note: span ≤ span_rot・脅威条件 span_rot ≤ W+6 の定式化（補題 1）
- type: related
  target: K2625
  note: 定理 T1・T2 の有限検証も 10⁶ まで拡大（T1 違反 0・D=2W 0・全 364876 クラス）
artifacts:
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/proof.md
  role: proof
  note: §9 追補 4（定理 Q・補題 M2 の手証明・バグ開示・修正センサス・エピステミック状態）
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/scripts/a4_lib.py
  role: verifier
  note: complete_inzone（完全 in-zone 列挙・バグの機構説明付き）・構成属性抽出
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/scripts/a4_threatzone_complete.py
  role: verifier
  note: 修正 20k 完全センサス（出版ロジックとの差分記録付き）
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/scripts/a4_m2_quadrant.py
  role: verifier
  note: M2 センサス（m ≤ 200000・100000 クラス・0 違反）+ Q センサス（m ≤ 3000・953 クラス・49800 象限構成・0 違反）
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/scripts/a4_w2_census_1m.py
  role: verifier
  note: W/D センサス m ≤ 10⁶（w2 gap クラス 66982・T1 違反 0・D=2W 0・w2 failure 0）
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/scripts/a4_threatzone_complete_200k.py
  role: verifier
  note: 200k/10⁶ 完全脅威ゾーンセンサス（入力引数で範囲切替・チェックポイント付き）
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/outputs/a4-corrected-census-summary.json
  role: data
  note: 追補 4 全成果の集計（バグ開示 witness・3 範囲の修正センサス・10⁶ W/D・δ=8 構成 12 個・非隣接 edge・double-top・δ≥8 反例・ローカル大容量ファイルの sha256）
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/outputs/a4-threatzone-20000.jsonl
  role: data
  note: 修正 20k 完全センサスの per-class レコード（脅威・Q 恒等式・δ ヒストグラム・出版との差分）
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/outputs/a4-m2-quadrant.json
  role: data
  note: M2・Q センサス結果（0 違反）
scope: 定理 Q・補題 M2 は全称・初等・手証明（閉象限の鏡映対構造と mod 16 合同）。バグ開示は実証済み（m=25 総当たり witness）。修正センサス・10⁶ W/D・非隣接 edge 存在・double-top 有限閉鎖・w2 failure 0 は有限・決定的（完全列挙・総当たり交叉検証済み）で全称性の根拠ではない。gap-8 予想本体・arc/other の一般理論・double-top の全称理論・w2 failure-free の全称証明は open のまま
evidence: universal_hand_proof_Q_quadrant_comonotone_identity_M2_mod16_two_value_odd_squares_bug_witness_m25_23of70_brute_verified_corrected_census_2840_31374_165568_configs_0_threats_wd_1m_66982_gap_classes_gap_min8_w2failure_0_nonadjacent_edge_12940_configs_all_delta_ge8_typeE_recheck_0of12948_doubletop_inzone_0_universal_delta8_false_m65_m5_m85_all_W0mod4
---

# 定理 Q・補題 M2・列挙バグ開示と修正完全センサス（m ≤ 10⁶）

## 背景

1530z キット（K2625–K2628）は脅威ゾーンの全列挙（m ≤ 20000）を
「1358 構成・0 脅威」と出版し、E1′ の非隣接シングルの不在を
m ≤ 20000 の全列挙のみ確認（200000 は open）としていた。
本追補は (1) その列挙に実在バグを発見したこと、(2) 修正した完全列挙で
gap-8 の有限検証を m ≤ 10⁶ まで拡大したこと、(3) 象限構造と
y 差 mod 8 の 2 つの全称定理を証明したこと、(4) open item ① を
決着したことを報告する。

## 定理 Q（象限恒等式・全称・初等）

閉象限内の B の 5 点部分集合 S:
(i) x 座標・y 座標とも互いに相異（垂直対は y 符号を、水平対は x 符号を
またぐため閉象限内に共存できない）。
(ii) R_x ≥ 16（x ≡ 0 mod 4 の 5 相異値）・R_y ≥ 8（奇数 5 相異値）。
(iii) B の鏡映不変性で閉 UL に WLOG すると弧上で y = √(m²−x²) は x の
狭義単調増加関数 ⟹ 5 点で x・y は comonotone ⟹ v = x+y も狭義単調増加で
range_v = R_x + R_y（u 側は range_u ≤ R_x + R_y）。
(iv) span_rot = R_x + R_y・δ = min(R_x, R_y) ≥ 8。
系: span ≥ W と合わせ span_rot ≥ W+8、象限内構成は gap-8 反例になり得ない。

## 補題 M2（y 差 mod 8・全称・初等）

x ≡ 0 mod 4 ⟹ x² ≡ 0 mod 16 ⟹ y₁² ≡ y₂² (mod 16)。奇数の平方は
y ≡ ±1 (mod 8) で 1、y ≡ ±3 (mod 8) で 9 (mod 16) の 2 値なので
y₁ ≡ ±y₂ (mod 8) が強制。よって y 差 ≡ 4 (mod 8) は不可能（差は 0, 2, 6）。

## バグ開示

threatzone.py・typee_census.py full_enum は anchor を B の点に限定し
（∃r: x_r ≤ min_x(S) ∧ y_r ≤ min_y(S) が必要）、左アーチで x・y が
comonotone なため左側 edge 構成等を取りこぼす。m=25 で 23/70
（witness: {(−24,±7),(−20,±15),(0,25)} を含む 47 個を取りこぼし・
総当たりで実在確認）。出版計数 1358・1–3/クラスは下界
（修正 2840・4–8/クラス）。結論（0 脅威・Type E 不在）は維持。

## 修正完全センサス（m ≤ 10⁶）

- 脅威ゾーン完全列挙: 20k 2840 / 200k 31374 / 10⁶ 165568 構成・脅威 0。
- W/D 直接計算: 66982 w2 gap クラスすべて gap ≥ 8（gap=8 は 425, 1105, 15665）。
- w2 failure クラス 0（新観察・字義通りの成立）。
- 非隣接シングル edge 構成（span ≤ W+2）は 3235 クラス 12940 構成存在・
  全て δ ≥ 8・脅威 0（open item ① の決着）。
- double-top は w2 gap クラスの脅威ゾーンに 10⁶ まで 0（有限閉鎖）。
- 全称 δ ≥ 8 は偽（m=65 edge δ=0・m=5 top δ=6・m=85 other δ=4・
  すべて W ≡ 0 mod 4 クラス）。

## 残る open

gap-8 予想本体（全称）・arc/other の一般理論・double-top の全称理論・
w2 failure-free の全称証明。

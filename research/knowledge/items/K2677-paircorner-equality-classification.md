---
id: K2677
title: "補題 PC (pair-corner lemma・任意有限点集合: W(S)=D(S) ⟺ u/v 両極値を同時達成する軸平行コーナーペア {p,q} を含む、共通値=ペアのギャップ、全点は (u,v) 箱内)・系 PC1 (W ≤ D 常時、failure の任意 D-winner は等号部分集合)・定理 EQ (k-ladder 有理 t>1 の等号 5 点部分集合の完全分類: H 型=同 rung 同側水平ペア@R コーナー + 同側 rung-0 点(常時所属)と (T1) partner 同側ペアから任意 3 点、値 2|x_R| / V 型=同 rung 垂直ペア@R + x 符号同側で |x_c|≥max(|x_R|,|H_R|) の partner rung 2 個以上、値 2|H_R|、rung-0 は不所属)・命題 T2V (K2669 の (T2) は |x| ラベル下恒真、タイ条件は (T1) のみに簡約)・命題 VP (垂直 partner ⟺ |x_c| ≥ max(|x_R|,|H_R|))・定理 RED (failure の D-winner が H 型なら W=D=minTT かつ TT クラスターが W/D 同時勝者 → winner-is-TT 予想は「V 型 failure の不在」に完全還元)・系 k2 (k=2 は V 型不可能ゆえ無条件 winner-is-TT)・開放問題 V-EXCL への帰着 (垂直値 2|H_R| > D が証明されれば winner-is-TT 完結)・機械検証: 補題 PC 623,308 ケース bad 0、定理 EQ 65 スポット全列挙 5,862 等号部分集合の分類違反 0、518 failure 全てで RED 証明書 (win-tie クラスターの直接スパン = W = D) と minV > W、897 grid スポットで minV > D (最接近 1.0005 @ (23,28))"
kind: proposition
status: proved
topics:
- k-ladder
- integer-failure
- pair-structure
- equality-classification
- winner-is-TT
- d-side-window
relations:
- type: extends
  target: K2669
  note: 定理 TT は同側ペア構造 S 自身のタイのみを特徴づけ「値 2x 以外のタイの全称否定は証明していない」(K2669 限界節) としていた。補題 PC は任意 5 点部分集合の等号を完全特徴づけし、このギャップを解消。命題 T2V は (T2) が恒真であることを示し、タイ条件を (T1) のみに簡約 (K2669 の 8832 ケース証明書には影響なし、簡約注記)
- type: depends_on
  target: K2649
  note: モデル座標系 (系 Tka) と φ/π 無理性 (Conway–Jones) による cross-rung 一致排除
- type: related
  target: K2671
  note: k=2 の無条件 winner-is-TT (系 k2) は K2671 の完全地図と整合する構造証明
- type: related
  target: K2672
  note: 518 census failure での RED 証明書・垂直マージン計測に使用。value_ids の 2|H_r| チェックの理論的位置づけ (V 型) を初めて特定
- type: related
  target: K2673
  note: K2673 が open と明記した D 側窓理論 (非 TT failure の不可能性) の還波形の前進: 残りは V-EXCL のみ
- type: related
  target: K2674
  note: 同上 (K2674 次課題 (3) の一般化とは独立の構造アプローチ)
artifacts:
- path: research/experiments/paircorner-1815z-20261219/proof.md
  role: proof
  note: 補題 PC・系 PC1・命題 T2V・命題 VP・定理 EQ・定理 RED・系 k2・V-EXCL の手証明全文 ([PROVED]/[COMPUTED]/[OBSERVED] ラベル付き・H 型組成の初回手解析が機械検証で訂正された経緯も記録)
- path: research/experiments/paircorner-1815z-20261219/scripts/paircorner_verify.py
  role: verifier
  note: 全数厳密整数検証器 (lemma/model/grid/failures/anchors 5 モード、決定性 2 回バイト一致)。モデル機械語は K2672 kit から verbatim
- path: research/experiments/paircorner-1815z-20261219/outputs/lemma.json
  role: certificate
  note: 補題 PC: 376,992 + 26,316 + 200,000 + 40,000 ケース、bad 0、W>D 違反 0
- path: research/experiments/paircorner-1815z-20261219/outputs/model.json
  role: certificate
  note: 定理 EQ: 65 スポット全 5 点列挙、等号 5,862 件 (H 3,062 / V 2,800) 分類違反 0、存在予測不一致 0、RED 違反 0
- path: research/experiments/paircorner-1815z-20261219/outputs/grid.json
  role: certificate
  note: k=2..24 × t=2..40: (T2) 恒真 0 違反・partner 特徴づけ 0 不一致・ties=(T1) 0 不一致・構成 0 bad・46 failure RED 違反 0・572 vcfg スポットすべて minV > D
- path: research/experiments/paircorner-1815z-20261219/outputs/failures.json
  role: certificate
  note: 518 failure: 再計算 W=D・tt_winner 518/518・RED 証明書 (win-tie クラスター直接スパン = W = D) 518/518・dpair/wpair H 型コーナー 518/518・22 sparse で minV/W ∈ [1.61,16.7]
- path: research/experiments/paircorner-1815z-20261219/outputs/anchors.json
  role: certificate
  note: 出版アンカー 7/7 (K2658/K2660/K2663/K2666×3 + k2t5 960)・WD_core vs 全数列挙 6/6
- path: research/experiments/paircorner-1815z-20261219/MANIFEST-sha256.txt
  role: manifest
aliases:
- LEMMA PC (pair-corner lemma, universal over all finite point sets, hand proof + 623,308-case machine check, 0 mismatches): W(S) = D(S) iff S contains an axis-parallel corner pair {p,q} — H-kind (y_p=y_q, p attains BOTH max-u and max-v, q attains BOTH min-u and min-v, gap = x_p−x_q) or V-kind (x_p=x_q, p attains min-u & max-v, q attains max-u & min-v, gap = y_p−y_q); then W(S)=D(S)=gap and S lies in the (u,v)-box of the pair. Per-subset W(S) <= D(S) always, hence W <= D globally; at a failure every D-winner is an equality subset.
- THEOREM EQ (k-ladder, rational t>1, hand proof + full 5-subset enumeration at 65 spots, 5,862 equality subsets all classified, 0 violations): equality 5-subsets are exactly (H) corner pair = same-rung same-side horizontal pair@R; its (u,v)-box contains exactly the pair, the same-side rung-0 point (ALWAYS inside: |x_R|+|H_R| >= H_0), and both points of same-side pairs of partner rungs r with (T1) g_r <= g_R; the subset takes the pair plus ANY 3 of those (rung-0 optional — with >=2 partner rungs, rung-0-free compositions exist; with exactly 1 partner rung it is forced to be the TT cluster {rung-0, pair@r, pair@R}); value 2|x_R|; or (V) corner pair = same-rung vertical pair@R; the box contains only partner points (x_c, +-H_c) with sign(x_c)=sign(x_R) and |x_c| >= max(|x_R|,|H_R|) (Proposition VP: equivalent to f_c >= f_R and g_c <= g_R); rung-0 points never inside; needs >= 2 distinct partner rungs; value 2|H_R|.
- PROPOSITION T2V (proved): K2669's (T2) 2x_R + min(h_R,h_{r'}) >= H_0 is VACUOUS for every |x|-labeled rung pair (min(h_R,h_{r'}) = h_R by eps-order, and 2 sin eps + cos eps >= 1 on [0,pi/2], min 1 at eps=0); the tie condition reduces to (T1) alone and W(same-side structure) = 2x_R unconditionally. K2669's 8,832-case certificate unaffected.
- THEOREM RED (proved): if a failure's D-winner is H-type, then W = D = minTT and the TT cluster is a simultaneous W- and D-winner (tt_winner). Machine: at all 518 census failures every win-tie cluster has direct spans W(S)=D(S)=W=D (RED certificate, 518/518) and dpair/wpair are same-rung same-side H-corners (518/518).
- COROLLARY k2 (proved): at k=2 vertical configs are impossible (need 2 partner rungs besides R), so every failure's D-winner is H-type and winner-is-TT holds UNCONDITIONALLY at k=2 (structural proof consistent with K2671's exact map).
- OPEN V-EXCL (sharp form, conjecture + machine data): for every spot and every vertical config, 2|H_R| > D. If proved, winner-is-TT follows (failure => D-winner is an equality subset by PC1; V-type value would be <= D; so H-type; RED applies). Machine: minV > D at all 572/897 grid spots with vcfg (k<=24, t<=40), closest approach minV/D = 1.0005 at (23,28) and (24,28); at the 22 sparse failures minV/W in [1.61, 16.7]; no vcfg at the 496 k=2 failures; the only no-tie spots in the grid ((2,2),(2,3),(3,3)) are non-failures.
---

# 補題 PC・定理 EQ・定理 RED: 等号部分集合の完全分類と winner-is-TT への還元

## 命題

k-ladder integer-failure スレッドの「非 TT failure の不可能性 (D 側窓
理論)」(K2673/K2674 open) について、次を証明した (手証明 + 全数機械
検証、proof.md):

1. **補題 PC**: 任意有限点集合で W(S) = D(S) ⟺ コーナーペア存在。
   常時 W(S) ≤ D(S)、大域 W ≤ D、failure の任意 D-winner は等号部分集合。
2. **定理 EQ**: モデル (有理 t > 1) の等号部分集合は H 型・V 型に
   完全分類される (上記 aliases 参照)。K2669 の「値 2x 以外のタイの
   全称否定」ギャップを解消し、census の value_ids における 2|H_r|
   チェックの理論的意味 (V 型) を特定した。
3. **命題 T2V**: (T2) は恒真。K2669 のタイ条件は (T1) のみ。
4. **定理 RED**: H 型 D-winner の failure は TT 同時勝者。
   **winner-is-TT ⟺ V 型 failure の不在**。k = 2 では無条件成立。
5. **V-EXCL**: 垂直値が D を達成しない、という有限命題に帰着。
   grid 572 vcfg スポットで minV > D (最接近 1.0005 @ (23,28))。

## 根拠

- 手証明 (`proof.md` §2–9): 等号チェーン xs ≤ (us+vs)/2 ≤ D から
  us = vs と極値同時達成を強制しコーナーペアを導出。モデルでは
  φ/π 無理性 (Conway–Jones) で cross-rung ペアを排除し、f 単調増加・
  g 単峰のみで各箱の内容を確定。H 型 partner 条件は f_r ≤ f_R ∧
  g_r ≤ g_R で、f 側は |x| ラベルから自動、g 側が K2669 (T1)。
  V 型 partner は命題 VP で |x_c| ≥ max(|x_R|, |H_R|) と同値。
- 機械検証: `outputs/*.json` (全数・厳密整数・決定性 2 回バイト一致)。
  定理 EQ の初回手解析 (H 型は rung-0 点を必ず含む) は検証器の
  反例で訂正された (rung-0 なし 3 partner 点組成) — 検証器が分類を
  完全にする前に手解析の過剰な主張を捉えた好例。

## 限界

- V 型 failure の完全排除 (V-EXCL) は open のまま。本項は「V 型が
  発火すればどこで起きるか」を (23,28) 型の最接近帯として特定した
  だけで、排除の証明を含まない。
- 分類は有理 t > 1 (φ/π 無理性) に限る。φ/π 有理の実数 t では
  cross-rung 一致が起こり得る (K2669 の実数 t 全称とは別枠)。
- census 範囲外 (k > 60, t > 500) の failure は未検証 (V-EXCL の
  検証レンジ拡張は次課題)。

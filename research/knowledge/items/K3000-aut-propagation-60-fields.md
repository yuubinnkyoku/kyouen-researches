---
id: K3000
title: "Aut 完全決定 (60 体タワー): F2 類 66880 (F4 で Fermat に合流) について、**d 偶数 30 体すべてで |Aut_{F_{2^d}}(66880)| = 25920** (F4 ⊆ F_{2^d}, sandwich) かつ **d 奇数 30 体すべてで = 720** (G=Aut_geom の 25920 元はすべて F4 係数、F2 係数はちょうど 720 元 = Aut_F2; 奇数 d では F4∩F_{2^d}=F2)。したがって **全 60 体で |Aut_F(66880)| が確定**: d 偶数 → 25920, d 奇数 → 720。"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "Aut is fully determined for class 66880 over all 60 tower fields: 25920 for even degree d, 720 for odd d"
- "for even d: |Aut_F(66880)| = 25920 by sandwich (Aut_F4=Aut_geom=25920)"
- "for odd d: |Aut_F(66880)| = 720 because G=Aut_geom lies in PGL4(F4) and only Aut_F2 (720) is F2-rational"
relations:
- type: extends
  target: K2953
  note: "|Aut_F4(66880)| = 25920 (F4 で 66880 は Fermat に合流, mass / PSU4(2)) が even d の下界"
- type: extends
  target: K2968
  note: "|Aut_F16(66880)| = 25920 = |PSU4(2)| = 幾何自己同型群の位数; 25920 ヒットはすべて F4 係数"
- type: extends
  target: K2971
  note: "|Aut_F64(66880)| = 25920 (d=6 の実測; F4 係数ヒット) — odd d の F4-rationality 議論の入力"
- type: extends
  target: K2969
  note: "|Aut_F32(66880)| = 720 (d=5 の実測; F2 係数 720 ヒット = Aut_F2)"
- type: extends
  target: K2988
  note: "|Aut_F8(66880)| = 720 (d=3 の実測; hit set = Aut_F2)"
- type: extends
  target: K2950
  note: "|Aut_F2(66880)| = 720 (d=1); 奇数 d の exact 値"
- type: related
  target: K2977
  note: "60 体タワーの aut フィールドに F8=720 を追加 (既知 aut は d=1..6)。本命題で全 60 体が exact"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/aut_propagation.py
  role: solver
  note: "60 体 (d=1..60) の exact 予測 25920/720、bounds、実測 aut、整合チェックを output/aut_propagation.json に出力"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/aut_propagation.json
  role: data
  note: "rows 60 (degree, q, f4_subfield, aut_lower, aut_upper, aut_exact_predicted, aut_observed, status), computed_aut_by_degree, strengthening, checks 全 True, proof"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/aut_propagation.log
  role: log
  note: "実行ログ: even 30, odd 30, computed aut d1..6, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/tower_summary.json
  role: data
  note: "aut フィールド: d=1:720, 2:25920, 3:720, 4:25920, 5:720, 6:25920 (F8=720 を追加); notes に伝播を記載"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "AUTPROP/* 2 ゲート + VERIFYAUTPROP/* 2"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_aut_propagation.json
  role: verifier
  note: "subagent verifyautprop の独立検証: 60 チェック全通過, AGREES (アンカー確認, 60 行再計算, 偶数 sandwich, 奇数 d の F4-rationality 強化)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_aut_propagation.py
  role: verifier
  note: "subagent の独立検証スクリプト (アンカー確認, 60 行再計算, 群包含・上界の論理監査, odd-d 強化)"
---

## 設定

60 体タワー q = 2^d (d = 1..60) の、F2 類 **66880** (F4 で Fermat 66881 に合流する類,
F16 合流クラス [66880,66881,66882,66891]) の自己同型群 `Aut_F(66880)` を、
F の拡大に沿って決定する。

**計算済みアンカー** (すべて 66880 のクラス):
- |Aut_F2(66880)| = 720 (K2950; Aut ≅ S6)
- |Aut_F4(66880)| = 25920 (K2953; F4 で Fermat に合流, mass 1/25920 / PSU4(2))
- |Aut_F8(66880)| = 720 (K2988)
- |Aut_F16(66880)| = 25920 (K2968)
- |Aut_F32(66880)| = 720 (K2969)
- |Aut_F64(66880)| = 25920 (K2971)

**幾何上界**: G = |Aut_geom(66880)| = 25920 = |PSU4(2)| (この幾何クラスの自己同型群;
K2968・K2969・K2971 で 25920 に到達)。K2968/K2971 の 25920 ヒットは**すべて F4 係数**
(canonical matrix の entries ⊆ F4); そのうち **F2 係数のものはちょうど 720** (= Aut_F2 の hit set)。

## 命題 (K3000)

**すべての d = 1..60 について**:
- d 偶数 → **|Aut_{F_{2^d}}(66880)| = 25920**
- d 奇数 → **|Aut_{F_{2^d}}(66880)| = 720**

## 証明: d 偶数 (30 体)

- d 偶数 ⇒ 2|d ⇒ **F4 = F_{2^2} ⊆ F_{2^d}**。
- F4 上の自己同型は係数 F4 ⊆ F の射影変換で X を X に写す → **Aut_F4 ⊆ Aut_F ⊆ G**。
- |Aut_F4(66880)| = 25920 (K2953)、|G| = 25920。
- **25920 ≤ |Aut_F| ≤ 25920 → = 25920**。□

## 証明: d 奇数 (30 体)

- d 奇数 ⇒ 2∤d ⇒ **F4 ∩ F_{2^d} = F2**。
- G = Aut_geom(66880) の 25920 元はすべて F4 係数の canonical matrix を持つ (K2968/K2971)。
  よって Aut_F = G ∩ PGL4(F_{2^d})。G の元が F_{2^d}-有理であるためには
  その canonical matrix の係数が F4 ∩ F_{2^d} = F2 にあれば十分 (かつ必要)。
- G の元のうち F2 係数はちょうど **720** (= Aut_F2 の hit set; K2950/K2988/K2969 の 720 と一致)。
- Aut_F2 ⊆ Aut_F ⊆ G ∩ PGL4(F_{2^d}) = G ∩ PGL4(F2) = Aut_F2
  → **|Aut_F| = 720**。□

## 整合チェック

- 実測 6 値 (d=1..6): 720, 25920, 720, 25920, 720, 25920 — 命題 (偶数→25920, 奇数→720) と一致。
- 30 偶数 d / 30 奇数 d; 25920 = 36·720; |PSU4(2)|=25920, |W(E6)|=51840=2·25920。
- 全 60 体で |Aut_F(66880)| が exact に決まった (d≥8 は新規に確定; 以前は 720..25920 の幅のみ)。

## 独立検証 (subagent verifyautprop)

`verify_aut_propagation.py` → `output/verify_aut_propagation.json`: **60 チェック全通過, AGREES**。
- アンカー 6 値を knowledge item / 計算 JSON から再確認。
- 60 行を tower_summary から独立に再計算。
- 偶数 d: sandwich の論理を監査。奇数 d: 「G ⊆ PGL4(F4) (25920 元すべて F4 係数)」
  「G の F2 係数元はちょうど 720 (= Aut_F2)」「F4∩F_{2^d}=F2 (odd d)」→ |Aut_F|=720 を確認
  (strengthen.* 5 チェック)。
- 指摘: K2953 の |Aut_F4|=25920 は F4 単独の全列挙ではなく (F4 合流 + Vikulova Thm 1.2) に依拠。
  検証側で「F16 の 25920 ヒットがすべて F4 係数 (0,1,6,7)」を確認し |Aut_F4| ≥ 25920 を独立補強。
- 幾何上界 25920 はこの幾何クラス (66880 ≅ Fermat / PSU4(2)) に対する上界であり、
  一般の三次曲面の上界 (|W(E6)|=51840) ではない。本命題の範囲では正しい。

## 検証

- ゲート `AUTPROP/*` 2 個 + `VERIFYAUTPROP/*` 2 個、テスト AutPropagationTests 2 個。

## 限界

- 66880 の F2 類のみ (他の 35 類の Aut は未計算)。
- 奇数 d の exact 720 は「G の全 25920 元が F4 係数」「F2 係数は 720 元」の計算事実に依拠。
- 上界 25920 は「66880 が F4 で Fermat に合流し Aut_geom = PSU4(2)」に依拠 (K2953, K2968)。


## 追記 (round 57, K3006): 全 d≥1 への拡張

- 本項目の証明は d の大きさに依らない: d 偶数 → F4 ⊆ F_{2^d} → 25920;
  d 奇数 → Aut_geom ⊂ PGL4(F4), F4 ∩ F_{2^d} = F2 → 720。
  よって **|Aut_{F_{2^d}}(66880)| = 25920 (d 偶数) / 720 (d 奇数) が全 d≥1 で成立**。
- 2 | gcd(d,360) ⇔ 2 | d なので、Aut は 24 個の gcd 型の偶奇で決まる
  (18 型 → 25920, 6 型 gcd=1,3,5,9,15,45 → 720; K3006)。
- 系: d=72,90,120,180,360 (K3004) の 66880 の Aut も 25920。

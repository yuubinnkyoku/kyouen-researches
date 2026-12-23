---
id: K3008
title: "64 体タワー / Frobenius gcd 構造の統合監査と未解決問題: K3003–K3007 の 24 型構造 (blocks, n27, Aut, 細分束, 合成モノイド) は 7 つの core JSON (checks 57 個) と 6 つの独立検証 JSON がすべて一致 (tower_audit.py)。残る問い: (Q1) 他 35 クラスの Aut (66880 のみ確定), (Q2) 64 体 + 5 体の bounds 改善 (F90 は 4..20, F120/180/360 は 2..18 と広い), (Q3) twist/descent, (Q4) d>64 の非同型類・d=72..360 の型の実現, (Q5) gcd(d,exp) 依存性の W(E6) 以外への一般化。"
kind: question
status: open
topics: [geometry, verification]
aliases:
- "open questions after the 64-field tower / gcd-type structure (K3003-K3007)"
- "integrated audit of tower periodicity, missing types, refinement lattice, invariants and monoid"
relations:
- type: extends
  target: K3007
  note: "合成モノイドまでの 5 項目 (K3003–K3007) を横断監査し、残る問いを列挙"
- type: related
  target: K3000
  note: "Aut は 66880 のみ全 d で確定; 他 35 クラスは未計算 (Q1)"
- type: related
  target: K2977
  note: "64 体タワーの現状と未解決の幅 (bounds)"
- type: related
  target: K3004
  note: "24 型の実現は完了; 実現した 5 体 (72,90,120,180,360) の細かい非同型類数は未確定 (Q2/Q4)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/tower_audit.py
  role: solver
  note: "K3003–K3007 の全 JSON (checks 57 個) と verify-* 6 個を横断監査; 24 型の blocks/n27/aut を class map から再計算し tower 64 行・refinement・invariants・monoid と突合"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/tower_audit.json
  role: data
  note: "core_checks_counts 57, verify_check_counts, verify_flags 6 個 all True, checks 16 個 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/tower_audit.log
  role: log
  note: "実行ログ: core check counts, verify flags, checks all true"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "AUDIT/* 2 ゲート"
---

## 統合監査 (tower_audit.py)

K3003–K3007 の全 core JSON と独立検証 JSON を 1 本のスクリプトで横断検査した:

- **core JSON 6 個・checks 計 57 個がすべて True**:
  tower_periodicity 11, gcd_missing_types 6, tower_refinement_poset 11,
  gcd_invariants_table 9, gcd_map_monoid 8, aut_propagation 12 (計 57)。
- **独立検証 JSON 6 個がすべて agree**:
  verify_aut_propagation (60/60), verify_tower_periodicity (7 claims),
  verify_gcd_missing_types (5 fields agree), verify_tower_refinement_poset (49),
  verify_gcd_invariants_table (36), verify_gcd_map_monoid (28)。
- **再計算**: 25 クラスの power map から 24 gcd 型の class map を作り、
  blocks (36 軌道の行き先クラス数), n27 (C1 ブロックサイズ), aut (偶奇) を再計算 →
  refinement の block_count, invariants の表, tower 64 行の n_frobenius_classes と
  n_27_line_orbits に全一致。
- 集計: 64 タワー行 + 5 補完体 = 69 体; 24 gcd 型 (d=1..64 で 19 型); 11 groups + 8 singleton;
  **被覆 46**, 階層 1,3,5,6,5,3,1; **べき等元 8**, 生成元 2,3,5; 24 写像。
- 容量: `__pycache__` (1.25 MB) を削除。作業ディレクトリ 30.8 MB (tracked 中心)。

## 確定した構造 (要約)

1. K3003: class map は gcd(d,360) のみに依存; 24 型; d=1..64 で 19 型。
2. K3004: 未出現 5 型 (d=72,90,120,180,360) を計算し 24 型完成。
3. K3005: 細分順序は 360 の約数束 (P_d refines P_e ⇔ d|e; 46 covers; levels 1,3,5,6,5,3,1)。
4. K3006: n27 と |Aut| は gcd 型の関数 (n27=C1 ブロックサイズ; Aut は d 偶奇で 25920/720)。
5. K3007: 合成 map_d∘map_e = map_{gcd(de,360)}; 360 の約数の乗法モノイド; idempotents 8。

## 未解決問題

- **Q1. 他の 35 クラスの Aut**: 66880 のみ |Aut_F(66880)| が全 d で確定 (K3000/K3006)。
  残り 35 の F2 クラス、および F4 以上の拡大での Aut は未計算。
  (F2 の Aut 位数分布は既存; F4 は Fermat 類のみ 25920。)
- **Q2. bounds 改善**: q≥128 の #同型類は上下界のみ。特に d=90 は 4..20,
  d=120/180/360 は 2..18 と幅が広い (F256/F512 の iso クラス未計算のため closure union が粗い)。
  64 体タワーでも F63 は 11..30, F60 は 3..18 など。
- **Q3. twist / descent**: タワーは F2 から上への底変換のみ。ツイスト・下降 (descent)・
  Galois コホモロジー的な分類は未整備。
- **Q4. d>64 の非同型類と 5 型の実現**: d=72..360 の 5 型は class map/partition のみ計算
  (非同型類数は bounds のみ)。また d=1..360 は 24 型で尽きるが、d>360 も同じ 24 型
  (period 360) で新規型はない。
- **Q5. gcd(d, exp) 依存性の一般化**: W(E6) の 18 (または 25) クラスで class(g^d) が
  gcd(d, n) のみに依存することを計算で確認 (d≤720)。一般の有限群・他の Weyl 群で
  どこまで成立するかは未調査 (S_n では成立; 一般には成立しない例があるはず)。

## 検証

- ゲート `AUDIT/*` 2 個、テスト TowerAuditTests 2 個; checks 16 個 all True。
- 独立検証は既存の 6 つの verify-* JSON を再利用 (新規 subagent は今回なし)。


## 追記 (round 60, K3009): Q5 への部分回答

- gcd(d,exp) 依存性 = rationality。小群テストで S_n, W(B_2..4), W(D_4) は成立、
  A_n と D_5 (=W(I_2(5)), Weyl 群), D_7..D_12 は不成立 (反例あり)。
  「Weyl 群だから成り立つ」は偽。残り: W(E7), W(E8), W(F4), W(H_3) 等の判定。


## 追記 (round 61, K3010): Q5 の進展

- W(F4), W(B5), W(B6), W(D5), W(D6) は rational; W(H3)≅A5×C2 は非 rational。
- 結晶的 Weyl 群 rational 予想 (E7,E8,H4 未判定)。


## 追記 (round 62, K3011): Q5 は H4 まで

- W(H4) 非 rational → 非結晶的 Weyl 群 H2,H3,H4 すべて非 rational。結晶的は E7,E8 未判定。


## 追記 (round 63, K3012): Q5 残りは E8 のみ

- W(E7) rational, W(B7), W(D7) rational。結晶的 Weyl 群で未判定は W(E8) のみ。


## 追記 (round 66, K3015): 直線数も gcd 型不変量

- F_q 有理直線数も gcd(d,360) 型不変量 (n_blocks, n27, Aut に追加)。


## 追記 (round 67, K3016): クラス関数の gcd 型性

- 任意の W(E6) クラス関数が gcd 型不変量 (K3016); trace 分布表 24 型。


## 追記 (round 68, K3017): 非 rational 側の対照

- W(H4) は gcd 型性が壊れる (18 型 vs τ(60)=12; d=1 vs 7)。rational W(E6) の 24 型=τ(360) と対照。


## 追記 (round 69, K3018): gcd 型 signature 統計 (small groups)

- rational 12 群: gcd 型性成立・#sigs=τ(exp); 非 rational 12 群: 失敗。K3009 の対応の統計的裏付け。


## 追記 (round 71, K3019): W(E8) rationality は文献で決着

- 文献定理「(結晶的) Weyl 群はすべて rational」(MO 134581 / Humphreys §8.10 引用) により
  **W(E8) は rational**。我々の全数計算 (結晶的は全て rational, 非結晶的 H2,H3,H4 は非 rational) と整合。
- 残る未解決: 他 35 クラスの Aut、bounds 改善、twist/descent。


## 追記 (round 72, K3020): F_q-twist 数 (初データ)

- q=2..64 の F_q 同型類を Frobenius 類ごとに集計 (twist 数分布):
  q=2 {1:7,2:8,3:1,4:1,6:1}, q=4 {1:2,2:4,3:2,4:1,5:1}, q=8 {1:1,2:8,3:1,4:1,6:1},
  q=16 {2:3,3:1,4:2,5:1}, q=32 {1:6,2:8,3:1,4:1,6:1}, q=64 {2:1,3:2,4:2,5:1}。
- Q3 (twist) の入口データ。H^1 記述・Aut との関係は未整備。


## 追記 (round 74, K3021): mass 公式 q=2 全 18 類検証

- Σ 1/|Aut_F2| = |C|P_C(2)/51840 (18/18); 全 mass 16=q^4; 全 F2 形数 322560。

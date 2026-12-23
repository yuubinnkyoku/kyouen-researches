---
id: K3087
title: "**incidence operators の Smith normal form と cokernel torsion**: K3086 の 11 maps の整数 SNF を計算。**非自明な torsion は 4 maps のみ**: L→DS は (Z/2)^14⊕Z/4, S→L は (Z/3)^5⊕Z/18, S→P は同じ torsion (+free Z^24), P→DS は (Z/2)^15⊕(Z/6)^5⊕Z/36。他の 7 maps (L→P, I135→P, F135→P/L, SF432→P/L/S) は全て invariant factor 1 (torsion-free)。cokernel free rank と kernel rank も計算 (L→P: coker free24, kernel6; L→DS: free15, kernel6; S→P: free24, kernel51; P→DS: free15, kernel24)。同じ rank21/image 1⊕χ20 でも L→P は torsion-free、L→DS は 2-torsion を持つ。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "Smith normal forms of 11 W(E6) incidence operators; cokernel torsion (Z/2)^14+Z/4 for lines->double sixes, (Z/3)^5+Z/18 for sixers->lines and sixers->planes, (Z/2)^15+(Z/6)^5+Z/36 for planes->double sixes"
- "only 4 of 11 natural incidence operators have cokernel torsion; the other 7 have invariant factors all 1"
- "lines->planes incidence is torsion-free while lines->double sixes has 2-primary torsion despite both rank 21 and image 1+chi20"
relations:
- type: extends
  target: K3086
  note: "同じ 11 incidence matrices の rank/spectrum に加えて整数 SNF / cokernel torsion を計算"
- type: related
  target: K3069
  note: "kernel/image の rank は K3069 の既約分解の次元と整合"
- type: related
  target: K3070
  note: "W-equivariant operators の Haar 相関 (Hom 次元) の枠組みと同じ対象"
- type: related
  target: K3064
  note: "36 DS (partner sixer pairs), 72 sixers の同定を使用"
- type: related
  target: K3085
  note: "統計分布とは別の integral lattice 方向"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/incidence_snf.py
  role: solver
  note: "11 maps の整数 matrix を構成し pure Python Smith normal form (pivot/remainder 法; exact.py から adapted) で invariant factors を計算; torsion/coker free/kernel rank"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/incidence_snf.json
  role: data
  note: "maps 11 (rank, invariant_factors, torsion_factors, torsion_primary, torsion_order, cokernel_free_rank, kernel_rank, ranks_mod_p, invariants_divisible_by_p, all_entries_even), checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/incidence_snf.log
  role: log
  note: "実行ログ: 11 maps の rank/coker_free/torsion"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "SNF/* 4 ゲート (実装済み)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_incidence_snf.py
  role: verifier
  note: "DSH subagent snf-verifier の独立再計算 script (sympy invariant_factors; SMT unimodular check)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_snf_verify_results.json
  role: verifier
  note: "snf-verifier の独立検証: PASS, 206/206 checks true; all invariant factors/dimensions match"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_snf_verify_report.md
  role: verifier
  note: "snf-verifier 最終レポート: PASS; S·M·T=D unimodular for 8 maps; ranks mod p; equivariance"
---

## 設定

K3086 と同じ 11 個の W(E6)-同変 incidence / overlap 行列
(行=domain, 列=target; 0/1 incidence または交わり overlap) の整数 **Smith normal form**
を計算する。M: Z^rows → Z^cols の SNF が diag(d_1,...,d_r,0...) (d_1|...|d_r) のとき

    coker(M) ≅ Z^{cols−r} ⊕ Z/d_1 ⊕ ... ⊕ Z/d_r,   ker(M) ≅ Z^{rows−r}.

pure Python の pivot/remainder 法 (`exact.py` の実装を adapted) で invariant factors を
計算し、期待値と照合。p-primary 分解と torsion order も記録。

## 結果 (incidence_snf.py)

| map | domain→target | rank | coker free | invariant factors (nonzero) | torsion |
|---|---|---:|---:|---|---|
| L→P | 27→45 | 21 | 24 | 1²¹ | **なし** |
| L→DS | 27→36 | 21 | 15 | 1⁶, 2¹⁴, 4 | **(Z/2)¹⁴ ⊕ Z/4** |
| S→L | 72→27 | 27 | 0 | 1²¹, 3⁵, 18 | **(Z/3)⁵ ⊕ Z/18** |
| S→P (overlap) | 72→45 | 21 | 24 | 1¹⁵, 3⁵, 18 | **(Z/3)⁵ ⊕ Z/18** |
| P→DS (overlap) | 45→36 | 21 | 15 | 2¹⁵, 6⁵, 36 | **(Z/2)¹⁵ ⊕ (Z/6)⁵ ⊕ Z/36** |
| I135→P | 135→45 | 45 | 0 | 1⁴⁵ | なし |
| F135→P | 135→45 | 21 | 24 | 1²¹ | なし |
| F135→L | 135→27 | 27 | 0 | 1²⁷ | なし |
| SF432→P | 432→45 | 21 | 24 | 1²¹ | なし |
| SF432→L | 432→27 | 27 | 0 | 1²⁷ | なし |
| SF432→S | 432→72 | 72 | 0 | 1⁷² | なし |

- **非自明 torsion は 4 maps のみ**:
  - L→DS: 2-primary `(Z/2)^14 ⊕ Z/4` (torsion order 2^16)。
  - S→L: `(Z/3)^5 ⊕ Z/18` = 2-primary Z/2, 3-primary `(Z/3)^5 ⊕ Z/9`
    (torsion order 2·3^7 = 4374)。
  - S→P: 同じ torsion `(Z/3)^5 ⊕ Z/18` に free Z^24 が追加。
  - P→DS: `(Z/2)^15 ⊕ (Z/6)^5 ⊕ Z/36`; 2-primary `(Z/2)^20 ⊕ Z/4`,
    3-primary `(Z/3)^5 ⊕ Z/9`。
  - 他の 7 maps は全て invariant factor 1 (torsion-free)。
- **同じ rank21 & image 1⊕χ20 でも**: L→P は torsion-free なのに L→DS は
  `(Z/2)^14⊕Z/4` の 2-torsion を持つ。S→L / S→P は 3-torsion; P→DS は 2 と 3 の
  両方。integer lattice の差が torsion として現れる。
- **cokernel free rank / kernel rank** は K3086 の rank と整合
  (L→P: free24, kernel6; L→DS: free15, kernel6; S→L: free0, kernel45;
  S→P: free24, kernel51; P→DS: free15, kernel24; I135→P: free0, kernel90;
  F135→P: free24, kernel114; F135→L: free0, kernel108; SF432→P: free24, kernel411;
  SF432→L: free0, kernel405; SF432→S: free0, kernel360)。
- 検証: 全 11 maps で invariant factors が期待値と一致; divisibility d_i|d_{i+1};
  pure Python SNF (sympy の invariant_factors と exploratory に一致)。
- **独立 DSH subagent snf-verifier が再計算** (`verify_incidence_snf.py`,
  `output/subagent_snf_verify_results.json`,
  `output/subagent_snf_verify_report.md`): **PASS — 206/206 checks true, no
  discrepancies**。sympy 1.14 `invariant_factors` で全 11 maps の invariant factors
  を独立再現; 全 rank/coker free/kernel rank/torsion order/p-primary 一致;
  8 maps で unimodular S·M·T=D を確認; ranks over Q and mod p (2,3,5,7,1000003);
  pure Python 実装も一致; W(E6)-equivariance on 6 generators。

### modular ranks (rank mod p, p=2,3,5,7,11,13)

| map | r2 | r3 | r5 | r7 | r11 | r13 |
|---|---:|---:|---:|---:|---:|---:|
| L→P | 21 | 21 | 21 | 21 | 21 | 21 |
| L→DS | **6** | 21 | 21 | 21 | 21 | 21 |
| S→L | **26** | **21** | 27 | 27 | 27 | 27 |
| S→P | **20** | **15** | 21 | 21 | 21 | 21 |
| P→DS | **0** | **15** | 21 | 21 | 21 | 21 |
| I135→P | 45 | 45 | 45 | 45 | 45 | 45 |
| F135→P | 21 | 21 | 21 | 21 | 21 | 21 |
| F135→L | 27 | 27 | 27 | 27 | 27 | 27 |
| SF432→P | 21 | 21 | 21 | 21 | 21 | 21 |
| SF432→L | 27 | 27 | 27 | 27 | 27 | 27 |
| SF432→S | 72 | 72 | 72 | 72 | 72 | 72 |

- **P→DS overlap は全エントリ偶数** (`all_entries_even=True`) なので **rank mod2 = 0**;
  SNF の非零 invariant factors 21 個すべてが偶数 (2¹⁵,6⁵,36) と整合。
- rank drop `rank_Q − rank_Fp` は **p で割り切れる invariant factors の個数**と
  全 11 maps・p=2,3,5,7,11,13 で一致 (`rank_drop_equals_p_divisible`)。
- p=5,7,11,13 では全 map で rank_Q と同じ (torsion は 2 と 3 のみ)。
- 例: L→DS は mod2 で rank6 (15 invariant factors が even → drop15);
  S→L は mod2 rank26・mod3 rank21 (18 が even 1 個、3 で割れるもの6 個);
  S→P は mod2 20・mod3 15。

## 検証

- ゲート `SNF/*` (4; run.py)、テスト `IncidenceSnfTests`。
- 期待 invariant factors・rank・cokernel free rank・kernel rank・torsion primary を check。
- pure Python SNF は exact integer arithmetic; 独立 subagent が sympy で再計算・確認済み。
- modular ranks (2,3,5,7,11,13) と even-entry check も script 内で検証。

## 限界

- 11 maps のうち 4 maps にのみ torsion; 全 W-同変 map の SNF ではない。
- torsion の表現論的・幾何的解釈 (E6 lattice discriminant 3 との関係など) は未着手。
- invariant factors は独立 subagent (sympy) が 206/206 checks で確認済み。

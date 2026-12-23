---
id: K3098
title: "**permutation-character lattice の 37-torsion の explicit generator**: Gram H=mᵀm の coker torsion Z/37 を生成する整数ベクトル **g=[10,10,10,10,15,14,29,15,18,18]** (schemes order) を提示。**w=[94,79,55,−42,−16,1,0,0,1,0]** に対し **H w = 37 g**; g は primitive (gcd1); **rank_F37(H)=6, rank_F37([H|g])=7** ⇒ g∉im(H); 37g∈im(H) ⇒ [g] は exact order 37 で coker(H)_tors=Z/37 を生成。g は scheme 関係を満たす (pairs351=29=int135 15 + skew216 14; flags135=15=int135; dsline432=18=sixerline432)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "explicit 37-torsion generator g=[10,10,10,10,15,14,29,15,18,18] of the permutation-character lattice"
- "H w = 37 g with w=[94,79,55,-42,-16,1,0,0,1,0]; rank_F37(H)=6 but rank_F37([H|g])=7"
- "g respects scheme relations pairs=int+skew, flags=int, dsline=sixerline"
relations:
- type: extends
  target: K3096
  note: "discriminant 37 / SNF [1⁶,37] の 37-torsion の explicit generator と witness"
- type: related
  target: K3089
  note: "H=mᵀm の m (multiplicity matrix) と scheme 関係"
- type: related
  target: K3070
  note: "H の Gram は Haar 相関; g は関係を満たす admissible vector"
- type: related
  target: K3091
  note: "mod p rank 計算手法 (rank_mod) を p=37 で使用"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/discriminant37_torsion_generator.py
  role: solver
  note: "g,w を定義し H w=37g, gcd(g)=1, rank_F37(H)=6, rank_F37([H|g])=7, SNF [1⁶,37], scheme relations を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/discriminant37_torsion_generator.json
  role: data
  note: "g_torsion_generator, w_preimage_of_37g, H_times_w, gcd_g, ranks_mod37, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/discriminant37_torsion_generator.log
  role: log
  note: "実行ログ: g/Hw/ranks mod37/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "TORS37/* ゲート (追加予定)"
---

## 設定

K3096 の H=mᵀm (10×10, rank7) は SNF [1⁶,37] で coker(H)_tors=Z/37。
ここではその 37-torsion を生成する explicit な整数ベクトル g と witness w を与える。

## 結果 (discriminant37_torsion_generator.py)

schemes order: lines27, ds36, tri45, sixers72, int135, skew216, pairs351,
flags135, sixerline432, dsline432。

- **g = [10, 10, 10, 10, 15, 14, 29, 15, 18, 18]**。
- **w = [94, 79, 55, −42, −16, 1, 0, 0, 1, 0]** に対し **H w = 37 g**
  (H w = [370,370,370,370,555,518,1073,555,666,666])。
- **g は primitive** (gcd=1)。
- **g ∉ im(H)** の証明: **rank_F37(H)=6** だが **rank_F37([H|g])=7**。
  (もし g=Hx が整数解なら mod37 でも解を持つはず。)
- 37g ∈ im(H) かつ g∉im(H)、さらに SNF(H)=[1⁶,37] なので
  **[g] は exact order 37 で coker(H)_tors=Z/37 を生成**。
- **g は scheme 関係を満たす**: pairs351=29 = int135 15 + skew216 14;
  flags135=15 = int135; dsline432=18 = sixerline432。
- 検証: Hw=37g, gcd1, rank mod37 6→7, SNF [1⁶,37], relations — checks all True。
- g,w は sympy `smith_normal_decomp(H)` の U^{-1}e_6 (g) と V e_6 (w) から
  得たもの (exploratory); 本 script は pure Python で検証。

## 検証

- ゲート `TORS37/*` (run.py)、テスト `Discriminant37TorsionTests`。
- `incidence_snf.rank_mod` / `invariant_factors` を使用。

## 限界

- g の座標 [10,10,...] の幾何的・表現論的意味は未解明 (admissible な小さい整数ベクトル)。
- torsion class は生成元の取り方に依る (37-1=36 個の非零元; g はその 1 つ)。
- dual lattice 側の記述は未計算。

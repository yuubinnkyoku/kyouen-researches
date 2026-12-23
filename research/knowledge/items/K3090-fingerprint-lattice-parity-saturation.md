---
id: K3090
title: "**fingerprint lattice の parity と saturation**: K3089 の 25×10 M の (Z/2)² torsion を説明。**rank_F2(M)=5** (pivot columns lines27, ds36, tri45, int135, skew216); **sixers72, sixerline432, dsline432 は全固定点数が偶数** なので mod2 で 0; pairs351≡int135+skew216, flags135≡int135 mod2。全偶数 column はちょうどこの 3 本。`w1=π_sixers/2`, `w2=π_sixerline/2` は整数ベクトルで、basis B=(lines,ds,tri,sixers,int,skew,sixerline) 座標がそれぞれ (1/2) のみ → w1,w2∉L、2w1,2w2∈L; SNF torsion order4 より [w1],[w2] が (Z/2)² を生成。**saturated lattice の整数 basis = (lines,ds,tri,int,skew,sixers/2,sixerline/2)** は SNF 1⁷、index [Sat:L]=4。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "mod-2 rank of the 25x10 fingerprint matrix is 5; sixers72 and sixerline432 columns are even (zero mod 2)"
- "explicit torsion generators of the fingerprint lattice: pi_sixers/2 and pi_sixerline/2"
- "saturated lattice basis lines, ds, tri, int, skew, sixers/2, sixerline/2; SNF 1^7; index 4"
relations:
- type: extends
  target: K3089
  note: "fingerprint matrix の rank7/SNF [1⁵,2²] の (Z/2)² torsion を parity と明示的 saturation で説明"
- type: related
  target: K3069
  note: "10 集合の π_S(C) (偶数性を決める固定点数) を使用"
- type: related
  target: K3087
  note: "SNF invariant factors / torsion の別例 (incidence operators の (Z/2)^14⊕Z/4 等)"
- type: related
  target: K3088
  note: "同 round の TV 漸近とは別方向; 整数格子の saturation"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/fingerprint_saturation.py
  role: solver
  note: "M mod2 の rank/pivots/nullspace, all-even columns, w1,w2 の B 座標, saturated basis の SNF, columns の整数結合を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/fingerprint_saturation.json
  role: data
  note: "rank_F2 5, pivot_columns, all_even_columns, w1_sixers_half, w2_sixerline_half, snf_B, snf_saturated_basis, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/fingerprint_saturation.log
  role: log
  note: "実行ログ: rank_F2/pivots/all even/SNF/check"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "SATUR/* ゲート (追加予定)"
---

## 設定

K3089 の 25×10 fingerprint matrix M (行=classes, 列=10 schemes) は rank7, SNF
[1⁵,2²], coker torsion (Z/2)² だった。本項目はその torsion の **parity 構造**と
**explicit な saturation** を与える。

- `L = Z-span(columns of M)` (rank7); `Sat(L)={x∈Q^25: m x∈L}`。
- SNF [1⁵,2²] ⇒ [Sat(L):L]=4, torsion (Z/2)²。

## 結果 (fingerprint_saturation.py)

### 1. mod 2 の構造

- **rank_F2(M) = 5**; pivot columns = **lines27, ds36, tri45, int135, skew216**。
- **全固定点数が偶数** (mod2 = 0) の column はちょうど
  **sixers72, sixerline432, dsline432** の 3 本:
  sixers の値 {0,2,4,6,12,30,72}; sixerline の値 {0,2,6,8,24,36,120,432}。
- mod2 relations: `sixers72 ≡ 0`, `sixerline432 ≡ 0` (and dsline=sixerline),
  `pairs351 ≡ int135+skew216`, `flags135 ≡ int135`。
  これらで rank 5 (= 10−5) が説明される。
- 整数関係 (K3089) 3 本に加えて、mod2 だけの独立関係 2 本が
  **sixers72 ≡ 0**, **sixerline432 ≡ 0** — これが (Z/2)² の源。

### 2. explicit torsion generators / saturation

- `w1 = π_sixers/2`, `w2 = π_sixerline/2` は整数ベクトル
  (上記 all-even 性)。
- B = (lines, ds, tri, sixers, int, skew, sixerline) は L の Z-basis (SNF 1⁵2²)。
  B 座標で
  - `w1 = (0,0,0, 1/2, 0,0,0)`
  - `w2 = (0,0,0, 0, 0,0, 1/2)`
  ⇒ w1,w2 ∉ L だが 2w1,2w2 ∈ L; 別々の basis column の半分なので独立。
  SNF torsion order = 4 なので **[w1],[w2] が (Z/2)² を生成**。
- **saturated lattice Sat(L)** の整数 basis:
  `(lines27, ds36, tri45, int135, skew216, sixers72/2, sixerline432/2)`
  — 7 本; SNF は **1⁷** (torsion-free)。
- 元の 10 columns はすべてこの saturated basis の整数結合
  (basis 列は自分自身/2倍; pairs=int+skew, flags=int, dsline=sixerline)。
- [Sat:L]=4 (= SNF [1⁵,2²] の積) と整合。
- 検証: mod2 pivot/zero/relations, all-even columns, w_i integral & not in L &
  independent, SNF B 1⁵2², saturated basis SNF 1⁷, columns combos — checks all True。

## 検証

- ゲート `SATUR/*` (run.py)、テスト `FingerprintSaturationTests`。
- `invariant_factors` は K3087 の pure Python 実装。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3089 は
  fingerprint-verifier が検証済み)。

## 限界

- 25×10 fingerprint matrix (K3069 の 10 集合) のみ。
- parity の幾何的意味 (なぜ sixers/sixerline の固定点数が常に偶数か) は未証明;
  偶数性は K3085 の support 値から直接確認。
- saturation の basis は明示したが、他の saturation の取り方・torsion の
  W-加群構造は未調査。

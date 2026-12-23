---
id: K3097
title: "**W(E6) representation ring の基本データ**: 25 既約指標すべて **FS indicator +1** (orthogonal/real)。全 325 対 (i≤j) の tensor product を計算 (nonzero entries 3352; dimension/symmetry 検証)。**tensor product が既約になる対は 51 個**で、49 個は 1 または sign との自明な積、**非自明は 2 個のみ: χ6⊗χ10=χ60 (2 つの 6 次元既約 × 10 次元既約)**。例: **χ6⊗χ6=1+15+20, Sym²6=1+20, Λ²6=15**; χ15⊗χ15=1+15+15'+20+24+60+90; χ20⊗χ20=1+6+15+15'+2·20+24+30+60+2·64+81。Sym²/Λ² は全 25 既約で計算 (dim 検証)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "W(E6) representation ring: all 25 irreps have Frobenius-Schur indicator +1"
- "51 irreducible tensor products of W(E6) irreps: 49 with trivial/sign, plus chi6 x chi10 = chi60 (both 6-dim times 10-dim)"
- "chi6 tensor chi6 = 1+15+20; Sym^2 chi6 = 1+20, Alt^2 chi6 = 15"
- "full tensor product table (325 unordered pairs, 3352 nonzero multiplicities) and Sym^2/Alt^2 decompositions"
relations:
- type: related
  target: K3054
  note: "25 既約指標・character table を使用"
- type: related
  target: K3070
  note: "character inner product ⟨π_S,π_T⟩ = Hom 次元 = tensor multiplicity の計算と同じ内積"
- type: related
  target: K3095
  note: "同じ character table の整数線形代数 (SNF) と表現環の計算"
- type: related
  target: K3089
  note: "multiplicity vectors m_S; π_S=Σm_iχ_i の表現環的見方"
- type: related
  target: K3096
  note: "10 π_S の Gram (discriminant37) は m の内積; 表現環データと整合"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/representation_ring.py
  role: solver
  note: "FS indicators, 全 tensor product (i≤j) の multiplicity、Sym²/Λ² 分解、既約 tensor pair 数、selected identities を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/representation_ring.json
  role: data
  note: "fs_indicators, tensor_products (325 pairs), sym2, alt2, irreducible_tensor_pairs (51), nontrivial (2), checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/representation_ring.log
  role: log
  note: "実行ログ: FS/irr tensor pairs/nonzero/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "REPRING/* ゲート (追加予定)"
---

## 設定

W(E6) の 25×25 character table から、表現環の基本演算を計算:
- Frobenius–Schur indicator ν(χ_i)=(1/|W|)Σ_g χ_i(g²) (classpow C² を使用);
- tensor product χ_i⊗χ_j の既約分解 (i≤j; 325 対);
- Sym²/Λ²: χ_{Sym²}(g)=(χ(g)²+χ(g²))/2, χ_{Λ²}=(χ(g)²−χ(g²))/2。

## 結果 (representation_ring.py)

- **FS indicators: 全 25 既約で +1** (orthogonal/real; negative 0)。
- **tensor table**: 325 対 (i≤j), 非零 multiplicity entry 3352;
  全対で次元 check Σ m·deg = deg_i deg_j、対称性 check 通過。
- **tensor product が既約 (1 既約成分) の対 = 51 個**:
  - 49 個は 1 または sign との自明な積 (sign⊗χ=χ̃ 等)。
  - **非自明はちょうど 2 個**: **χ6⊗χ10=χ60** (2 つの 6 次元既約 × 10 次元既約;
    i=2,4 と i=3,4; どちらも60次元既約 row18)。
- 代表例:
  - **χ6⊗χ6 = 1+15+20**; **Sym²6=1+20**, **Λ²6=15** (6×6=36=21+15)。
  - **χ6⊗χ10 = χ60** (既約, 60=6·10)。
  - χ15⊗χ15 = 1+15+15'+20+24+60+90 (dim225)。
  - χ20⊗χ20 = 1+6+15+15'+2·20+24+30+60+2·64+81 (dim400)。
  - χ10⊗χ10 = 1+1'+15+15'+20+24+24' (dim100; 1'=sign)。
- **Sym²/Λ²**: 全 25 既約で計算; dim 検証 (d(d±1)/2) と χ²=Sym²+Λ²。
- 検証: FS all+1, tensor dims/symmetry, nonzero3352, irr pairs51, nontrivial2,
  χ6²=1+15+20, χ6⊗χ10=60, Sym²6/Λ²6 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3054/K3070 と整合)。

## 検証

- ゲート `REPRING/*` (run.py)、テスト `RepresentationRingTests`。
- classpow は trace_word + cycle type (K3073 等と同じ)。

## 限界

- 表現環の全構造 (associativity, fusion ring, decomposition matrix 等) は未検証;
  tensor table は i≤j の325対のみ。
- Sym²/Λ² は character formula で計算; 具体的な W-加群の同定はしていない。
- FS indicator は全 +1 なので全既約が real; その他の Schur index 等は未計算。

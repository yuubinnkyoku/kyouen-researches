---
id: K3170
title: "**36 GQ(3,3) spreads ↔ 36 double sixes の explicit W(E6)-equivariant bijection**: base spread S0, base ds D0=ds_pairs[0]。H_S=Stab(S0), H_D=Stab(D0) はともに order **1440**; g0∈W(E6) で **g0 H_D g0^{-1}=H_S** なるものを列挙中に発見。φ(xS0)=x g0 D0 で全36 spreads を36 ds に写し、**bijection (36→36)** と **6 generators に対する equivariance** を検証。g0 permutation と φ mapping を JSON に保存。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "explicit W(E6)-equivariant bijection between the 36 GQ(3,3) spreads and the 36 double sixes via g0 H_D g0^{-1}=H_S"
- "g0 in W(E6) conjugates the double-six stabilizer (order1440) to the spread stabilizer (order1440)"
- "phi(x S0)=x g0 D0 gives a bijection of 36 spreads to 36 double sixes equivariant under the six e6 generators"
- "explicit phi mapping for 36 spreads and g0 permutation stored"
relations:
- type: extends
  target: K3169
  note: "permutation character 一致による W-isomorphism の存在証明を、explicit equivariant bijection の構成に強化"
- type: extends
  target: K3168
  note: "36 spreads の stabilizer H_S (order1440) を計算"
- type: extends
  target: K3069
  note: "36 double sixes とその stabilizer H_D (order1440)"
- type: related
  target: K3167
  note: "GQ(3,3) line system / spread の explicit 対応"
- type: related
  target: K3166
  note: "parallel class graph の spread"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/gq33_spreads_double_sixes_bijection.py
  role: solver
  note: "H_S,H_D を G から列挙; H_D generators の共役で g0 を探索; phi を構成し bijection と 6 generators equivariance を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gq33_spreads_double_sixes_bijection.json
  role: data
  note: "g0_permutation, phi_spread_to_ds (36 mapping), checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gq33_spreads_double_sixes_bijection.log
  role: log
  note: "実行ログ: HS/HD/gens/g0/reps/phi/bijection/equiv/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GQ33DSBIJ/* ゲート (追加予定)"
---

## 設定

K3169 は permutation character 一致から36 spreads と36 double sixes の
W(E6)-同型を示した。ここでは **explicit equivariant bijection** を構成する。

- S0 = base spread (36 spreads の先頭) ; D0 = ds_pairs[0] (base double six)。
- H_S=Stab(S0), H_D=Stab(D0) を W(E6) の全元から列挙。
- g0∈W(E6) で `g0 H_D g0^{-1} = H_S` なるものを探索。
- φ(x S0)=x g0 D0 を36 spreads 上で構成。

## 結果 (gq33_spreads_double_sixes_bijection.py)

- **|H_S| = 1440**, **|H_D| = 1440**。
- **g0 が存在** (H_D の6 generators の共役が全て H_S に属すことで確認;
  |g0 H_D g0^{-1}|=|H_S|=1440)。
- 全36 spreads に representative w (wS0=spread) が取れ、**φ は36→36 の bijection**。
- **6 generators (e6.generators()) に対して φ(g S)=g φ(S) が成立**
  (全36 spreads で検証) → W(E6)-equivariant。
- g0 permutation と φ mapping を JSON に保存。
- 検証: HS/HD1440, g0 exists, reps36, phi bijection36, equiv6 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3169 と整合)。

## 検証

- ゲート `GQ33DSBIJ/*` (run.py)、テスト `ExplicitSpreadDoubleSixBijectionTests`。

## 限界

- g0 は探索で見つけた1つ (他に同様の g0 は複数あり得る); 幾何的な意味は未解明。
- 独立検証は未依頼。


---
id: K8537
title: 整数中心の全格子円の無向弦方向数はr₂(N²)であり各方向の多重度と二乗和も素因数指数で決まる
kind: proposition
status: proved
topics: [geometry, statistics, verification]
aliases: []
relations:
- type: related
  target: K8480
  note: 同一円の差ベクトルの重複との対照。本項は長さを捨てた平行方向の多重度なので別の量。
- type: related
  target: K8460
  note: 格子円の算術という接点。ここでは接線ではなく二点を結ぶ弦方向。
artifacts:
- path: research/experiments/lattice-circle-chord-directions-20270102/proof.md
  role: proof
  note: ガウス整数積と無向方向の同値、一意分解から多重度・極値・二乗和を証明。
- path: research/experiments/lattice-circle-chord-directions-20270102/check.py
  role: verifier
  note: 独立した整数gcd方向の全弦計数と公式の比較。
- path: research/experiments/lattice-circle-chord-directions-20270102/output.txt
  role: data
  note: 5004の正整数N、1447非空円、103404弦、50の全積集合直接照合でPASS。
scope: Nが正整数かつ平方和で表現可能、整数中心の円の全格子点。弦は相異なる二点の非順序対、方向は平行性で同一視。
evidence: ガウス整数の一意分解による全称証明、独立有限計数。
---

N=2^a∏p_i^{e_i}∏q_j^{2f_j} (p_i≡1 mod4, q_j≡3 mod4), M=∏(e_i+1) とする。円周の全格子点は4M個。方向数は **4∏(2e_i+1)=r₂(N²)**。

任意の相異なる点 z,w∈Z[i] では (w−z)/conj(w−z)=−zw/N であり、方向に対して積は完全不変量。分裂素数の指数和 s_i (0≤s_i≤2e_i) と単元 U を持つ積の多重度は 2T(s)−δ、T(s)=∏(1+min(s_i,2e_i−s_i))、δ=1_{全s_i偶数かつU=±1}。全積が弦として実現する。

奇数多重度2M方向、唯一の弦を持つ方向2^(k+1)本（kは相異なる分裂素数数）、最大多重度2M（全e_i偶数なら2方向、他なら4方向）。多重度の二乗和は 16∏A(e_i)−8∏B(e_i)+2M、A(e)=(e+1)(2e²+4e+3)/3、B(e)=(floor(e/2)+1)²+floor((e+1)/2)²。例えば N=25 は12点・20方向、二乗和270。

独立有限検算：親1447非空円・103404弦、Astra 761非空円・45302弦。不一致0。非整数中心・部分集合・空円への拡張、学術的初出・ゲームの勝敗や探索改善は主張しない。

[証明と検算](../../experiments/lattice-circle-chord-directions-20270102/proof.md)

---
id: K3732
title: "固定空円直積ゲームの容量と偶偶極値配置の閾値転送行列"
kind: proposition
status: proved
topics: [geometry, variants, rectangles, maximum-safe, statistics, verification]
aliases: []
relations:
- type: related
  target: K3706
  note: "標準の直積盤では全長方形と同一行列が禁止だが、固定空円変種では隣接長方形だけになる。"
artifacts:
- path: research/experiments/empty-circle-cartesian-extremal-20261229/README.md
  role: proof
  note: "最近点分離、容量、閾値の必要十分条件、4行閉形式。"
- path: research/experiments/empty-circle-cartesian-extremal-20261229/scripts/verify.py
  role: verifier
  note: "有理空円判定、全安全部分集合、全ブロック配置、転送行列。"
- path: research/experiments/empty-circle-cartesian-extremal-20261229/output/audit.json
  role: data
  note: "固定種の再現監査と低幅極値配置数。"
scope: "固定された任意m×n実座標直積盤、盤B内点を円内部に含まない真円の四点のみ禁止。標準共円共線ゲームではない。極値全分類は両寸法偶数。"
evidence: "最近点の座標分離、互いに素な2×2ブロック被覆、ブロック境界の完全論理分類、転送行列・漸化式。厳密有理演算による独立監査。"
---

固定盤 B の内部点を持たない円のみで共円四点を禁止する変種では、直積盤の禁止族は隣接長方形だけ。容量は mn−floor(m/2)floor(n/2)。

偶偶盤2a×2b の極値集合は2×2ブロックごとに1点を除く。水平による削除位置閾値 h_i∈[0,b]、垂直閾値 v_j∈[0,a] で一意に復号でき、必要十分条件は全内部境界 i,j で次の二つを避けること：
- h_i>j>h_{i+1} かつ v_j<i<v_{j+1}
- h_i<j<h_{i+1} かつ v_j>i>v_{j+1}

従って固定hごとの転送行列で極値配置数が得られる。2×2b は(b+1)2^b。4×2b は (b+1)3^b+2 Σ_{d=1}^b (b+1−d)3^{b−d} f_{d−1}、f_0=3,f_1=8,f_{j+2}=3f_{j+1}−f_j。

[証明・独立監査](../../experiments/empty-circle-cartesian-extremal-20261229/README.md)

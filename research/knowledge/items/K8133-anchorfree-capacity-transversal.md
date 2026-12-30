---
id: K8133
title: 非unitアンカー容量木の在庫統合と境界transversalによる厳密SG
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification]
aliases: []
relations:
- type: related
  target: K8131
  note: 全footprintのunitアンカー条件を外し、内部履歴を横断集合で抑える。
- type: related
  target: K8120
  note: 複数容量制約を逐次SGとして計算し、終局parityを仮定しない。
artifacts:
- path: research/experiments/anchorfree-capacity-tree-20261230/README.md
  role: proof
  note: 非拘束在庫の消去、二種のキー上界、transversal証明、混合rank族。
- path: research/experiments/anchorfree-capacity-tree-20261230/verify.py
  role: verifier
  note: 独立rawラベルmexと履歴DP、長さDP、横断集合の全数検証。
- path: research/experiments/anchorfree-capacity-tree-20261230/audit.json
  role: data
  note: 小規模全列挙、乱数資源木、混合rank族、退化例。
- path: research/experiments/anchorfree-capacity-tree-20261230/gate.py
  role: verifier
  note: 十分なbag認識証明書と全マスクの合法性・SG照合。
- path: research/experiments/anchorfree-capacity-tree-20261230/gate.json
  role: data
  note: 凍結63根の認識率と認識できた各根の監査。
- path: research/experiments/anchorfree-capacity-tree-20261230/integration.txt
  role: data
  note: 親の独立監査・byte同一再現。
- path: research/experiments/anchorfree-capacity-tree-20261230/MANIFEST.sha256
  role: manifest
  note: 検証成果物のSHA-256。
scope: 通常プレイ、正容量の木上の非空連結footprint単位消費、ラベル一回使用、検証済み表現が与えられる条件。固定葉数L・最大容量c・非unit着手の横断数kまたは非unitサイト数HのXP。認識の効率、一般FPT、実時間優越、格子実現・11×11全盤勝敗は未証明。
evidence: 在庫非拘束性と余容量下降、境界・内部履歴の全称証明。8142小模型101380状態、450木模型16950状態、横断数の全数照合、独立原始mex一致。72着手抽象族でSG3、独立長さDPと一致。認識根10/63の全マスク合法性と全260合法状態の厳密SG、親byte同一再実行。
---

同一footprintのq個の着手を在庫として統合する。残り在庫がfootprint内の最小余容量以上であれば、それ以降も非拘束なので記録不要。満杯siteを除いた連結成分ごとに負荷と拘束在庫を保持し、余容量の和が厳密に減る再帰で正確なSGを得る。非unit site数H、初期不足在庫type数U≤2^H−1、B(M,L)=Σ_{i=1}^{min(M,L)} binom(M,i) とするとキー数≤B(M,L)c^(H+U)。

さらに非unit着手（初期容量1siteを含まない全footprint）の横断集合X（|X|=k）を取る。成分Rに触れる選択済みラベルのうち外部と交差するものは境界飽和siteの数≤Lから≤Lc。全てR内にあるものはX上の未飽和siteを消費しているため≤k(c−1)。よって履歴キーとその像である負荷・在庫キーは B(M,L)·Σ_{j=0}^{min(n,Lc+k(c−1))} binom(n,j) 以下。kは既知の木部分木横断/packing min-max（深いtop順の貪欲）で計算できる。k=0でK8131を再現、Hが無制限でも固定L,c,kでXP。二容量2siteの例で負荷のみは誤り（SG0と1）。

非冗長混合rank path族t18、H18、L2,c2,k1で72着手、合法集合7,571,590,399（計数式、全数照合はt≤3）、6043履歴→4442在庫キー、SG3を独立長さDPで照合。実盤の十分条件認識根4/63→10/63は高rank bag統合が原因で、追加6根はunitアンカーあり。旧holdout index3の不要私的unit siteを除くと7→5 site、根キー34→24（k=1、全68安全状態一致）。実時間効果は未検証。

[証明と再現](../../experiments/anchorfree-capacity-tree-20261230/README.md)

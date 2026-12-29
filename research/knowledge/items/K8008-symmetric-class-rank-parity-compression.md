---
id: K8008
title: 置換対称な共円残余点クラスは禁止辺内最大重複数以上の同偶奇個へ厳密圧縮できる
kind: proposition
status: proved
topics: [variants, residual-games, grundy, verification, search-methods]
aliases: []
relations:
- type: extends
  target: K0336
  note: "独立双子点のr=1圧縮を、同一禁止辺内に複数点が入る対称クラスへ拡張する。"
- type: extends
  target: K8005
  note: "misère直和文脈の補助mex保存を任意の対称クラス内rankに拡張する。"
- type: depends_on
  target: K0704
  note: "自由一回手の終局1補助mex xor1則。"
artifacts:
- path: research/experiments/symmetric-class-rank-parity-20261229/README.md
  role: proof
  note: "閾値ごとの同型的遷移、自由手偶奇、任意文脈、鋭い反例族。"
- path: research/experiments/symmetric-class-rank-parity-20261229/verify.js
  role: verifier
  note: "展開した全ラベル禁止辺による直接通常・misère補助mex、整数共円行列式。"
- path: research/experiments/symmetric-class-rank-parity-20261229/output/audit.json
  role: data
  note: "580小型型族・16文脈と鋭い反例、8点整数盤の監査。"
scope: "有限下方閉禁止集合ゲーム・任意の置換対称クラス、任意有限非巡回不偏直和文脈。共円適用は残余rank<=4。"
evidence: "最大クラス内rankまでの遷移保存と自由手偶奇による全称帰納、独立直接ラベル付きmex有限監査。"
---

禁止超グラフ中のクラスXの任意置換が自己同型であるとする。禁止辺中のX点数の最大をrとし、|X|=k、r≤k'≤kかつk'≡k mod2のとき、Xをk'点へ減らしても任意不偏直和文脈における通常Grundy値と終局1のmisère補助mexが保存される。標準q=4の残余rankは高々4なので、各非孤立対称クラスは最大5点まで圧縮可能。r=1は独立双子圧縮。r−1までの削減は一般には不正であり、任意r≥2に対する鋭い反例を与える。

[証明・監査](../../experiments/symmetric-class-rank-parity-20261229/README.md)

---
id: K8448
title: 6頂点swap例外169型の初期配置の空でない任意有限misère直和はすべてPである
kind: proposition
status: proved
topics: [variants, residual-games, grundy]
aliases: []
relations:
- type: related
  target: K0309
  note: 命題の成分はこの項目が分類した6頂点swap例外169型の初期空配置である。
- type: related
  target: K0319
  note: 既存の直和定理は全後続でswap則を満たす部品を仮定しており、例外型へ自動適用できない。
- type: related
  target: K8005
  note: 任意文脈でhを保存する圧縮定理とは別の、例外型のみの直和命題である。
artifacts:
- path: research/experiments/misere-exception-direct-sums-20270101/README.md
  role: source
  note: 有限計算とその範囲の明示。証明本体ではなく補強証拠である。
- path: research/experiments/misere-exception-direct-sums-20270101/output/results.json
  role: data
  note: 全ペア・同型三つ組・固定seed標本の計算結果とscope。
- path: research/experiments/misere-exception-direct-sums-20270101/output/verification.json
  role: data
  note: 元の独立実装検査結果。
- path: research/experiments/misere-exception-direct-sums-20270101/output/mixed_verification.json
  role: data
  note: 二型混合三つ組28,392件の完全計算と独立標本検査。
- path: research/experiments/misere-exception-signature-quotient-20270101/README.md
  role: proof
  note: 15再帰behaviorによる有限商帰納法と、根だけの空でない直和への特殊化。
- path: research/experiments/misere-exception-signature-quotient-20270101/output/quotient_verification.json
  role: certificate
  note: 132,840 contextと各2代表witnessの検査、不一致0の機械検査結果。
scope: "169例外型から選んだ初期空配置を1個以上もつ有限disjunctive sum。空直和は終端でh=1なので除外し、各成分の任意後続局面や他の盤・禁止族は含まない。"
evidence: "K8479の15再帰behaviorによる有限商帰納法から導かれる。各根はA=(0,0)なので、空でない根だけの直和ではX=0、big=false、hasA=true、したがってh=F=0である。K8447の有限計算は補強証拠であり証明本体ではない。"
---

# 空でない例外型有限直和のP定理

成分を、6頂点swap例外169同型クラスの**初期空配置**から選ぶ。
そのような空でない任意有限直和は、終端1補助mex `h` で `h=0`、すなわちmisère Pである。

空直和は合法手がない終端なので `h=1` であり、命題から明示的に除外する。
また、各成分を任意の安全後続局面に置き換えた直和や、6頂点以外のゲームへの拡張も主張しない。

証明はK8479の有限商帰納法からの直接の系である。各根は `(g,h)=(0,0)` のA behaviorなので、
空でない根だけの直和では `X=0`、`big=false`、`hasA=true` であり、公式から `h=F=X=0` となる。
K8447に記録した全14,365ペア、全169同型三つ組、全28,392二型混合三つ組と高次の指定ケースは、
この結論を補強する有限計算であり、証明の代わりではない。

証明の入力はSHA-256 `0f80e0af49da7f2fba3792e8a3109fce0f89bf4ff80f0c1dc047262bec19c47e` で
固定した169型のcensusと、そこから再構成した安全族・合法手である。Lean形式化ではなく、
この固定入力上の機械検査済み有限証明書と数学的帰納法による証明である。

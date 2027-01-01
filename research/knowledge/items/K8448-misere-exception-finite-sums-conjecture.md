---
id: K8448
title: 6頂点swap例外169型の初期配置の空でない任意有限misère直和はすべてPである
kind: proposition
status: conjectured
topics: [variants, residual-games, grundy]
aliases: []
relations:
- type: related
  target: K0309
  note: 予想の成分はこの項目が分類した6頂点swap例外169型の初期空配置である。
- type: related
  target: K0319
  note: 既存の直和定理は全後続でswap則を満たす部品を仮定しており、例外型へ自動適用できない。
- type: related
  target: K8005
  note: 任意文脈でhを保存する圧縮定理とは別の、例外型のみの直和予想である。
artifacts:
- path: research/experiments/misere-exception-direct-sums-20270101/README.md
  role: source
  note: 予想を支持する有限計算と、その範囲の明示。
- path: research/experiments/misere-exception-direct-sums-20270101/output/results.json
  role: data
  note: 全ペア・同型三つ組・固定seed標本の計算結果とscope。
- path: research/experiments/misere-exception-direct-sums-20270101/output/verification.json
  role: data
  note: 元の独立実装検査結果。
- path: research/experiments/misere-exception-direct-sums-20270101/output/mixed_verification.json
  role: data
  note: 二型混合三つ組28,392件の完全計算と独立標本検査。
scope: "169例外型から選んだ初期空配置を1個以上もつ有限disjunctive sum。空直和は終端でh=1なので除外し、各成分の任意後続局面や他の盤・禁止族は含まない。"
evidence: "K8447の全ペア・同型及び二型混合三つ組完全計算と、C6コピー列・固定seed高次標本のみ。相異なる3型の全数と任意成分数をカバーする帰納不変量や数学的証明は未確立。"
---

# 空でない例外型有限直和のP予想

成分を、6頂点swap例外169同型クラスの**初期空配置**から選ぶ。
そのような空でない任意有限直和は、終端1補助mex `h` で `h=0`、すなわちmisère Pである、という予想。

空直和は合法手がない終端なので `h=1` であり、予想から明示的に除外する。
また、各成分を任意の安全後続局面に置き換えた直和や、6頂点以外のゲームへの拡張も主張しない。

現状の根拠はK8447に記録した有限計算である。全14,365ペア、全169同型三つ組、全28,392二型混合三つ組、
さらにC6の1〜5コピーと指定四つ組がすべて `h=0` である。しかし相異なる3型の全 `C(169,3)` 個と
任意成分数をカバーする証明はない。したがってstatusは `conjectured` であり、
`proved` や無制限の `computed` にしない。

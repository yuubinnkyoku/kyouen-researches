---
id: K8447
title: 6頂点swap例外169型の初期配置の全ペアと同型三つ組のmisère直和はP
kind: computation
status: computed
topics: [variants, residual-games, grundy, verification]
aliases: []
relations:
- type: extends
  target: K0309
  note: 6頂点で初めて現れる169例外型について、単一ゲームを超える直和を有限完全計算する。
- type: related
  target: K0319
  note: swap則が全後続で成り立つ部品への既存定理とは別に、例外型そのものの根だけを計算する。
- type: related
  target: K8005
  note: 任意文脈を保存する双子圧縮とは異なる、例外型直和の有限計算である。
- type: supports
  target: K8448
  note: 全ペア・同型三つ組と高次の指定ケースが空でない有限直和予想を支持するが証明しない。
artifacts:
- path: research/experiments/misere-exception-direct-sums-20270101/README.md
  role: source
  note: 定義・結果・再現手順・主張の範囲。
- path: research/experiments/misere-exception-direct-sums-20270101/scripts/compute.py
  role: solver
  note: 安全族の再構成と反復DPによる完全計算。
- path: research/experiments/misere-exception-direct-sums-20270101/scripts/sum_dp.cpp
  role: verifier
  note: 6ビット/成分のキーを使う独立再帰DP。
- path: research/experiments/misere-exception-direct-sums-20270101/scripts/verify.py
  role: verifier
  note: 逆index・minimal_forbidden直接再帰・全積状態被覆の独立検査。
- path: research/experiments/misere-exception-direct-sums-20270101/output/results.json
  role: data
  note: 全ペア・同型三つ組・固定seed標本の値と状態数。
- path: research/experiments/misere-exception-direct-sums-20270101/output/cpp_results.txt
  role: data
  note: C++指定33ケースの根hと全状態数。
- path: research/experiments/misere-exception-direct-sums-20270101/output/verification.json
  role: data
  note: 独立検証のチェック数と不一致の有無。
scope: "K0309の6頂点swap例外169同型クラスそれぞれの初期空配置を成分とする直和。完全列挙は順序を同一視した2成分14,365個と同型3成分169個。各成分の任意後続局面への量化ではない。"
evidence: "minimal_forbiddenから安全族を再構成してsafe_maskと一致を確認したうえで、Python反復DP、C++再帰DP、逆indexおよび最小禁止辺からのPython再帰の3経路で有限計算・全安全積状態被覆を検査。"
---

# 例外型のmisère直和：完全計算した有限範囲

終端を `h=1`、非終端を子 `h` のmexとする補助値を使い、`h=0` をmisère Pとする。
169クラス全てで単一初期配置は `(g,h)=(0,0)` であり、`child_normal_values` も再計算と一致した。

完全に列挙した直和は次の二族である。

- 順序を同一視した2成分 `(i,j)`（`i<=j`）の全 **14,365個**：根 `h` は全て0。訪問状態の総数は **11,469,267**。
- 同型3成分 `(i,i,i)` の全 **169個**：根 `h` は全て0。訪問状態の総数は **4,063,067**。

さらに、seed 20270101で選んだ相異なる3型の200標本、C6（class index 8）の1〜5コピー、
同型・ランダム四つ組を含むC++指定33ケースも全て `h=0` で、訪問状態数は安全積状態数と一致した。
これらは記録した有限ケースの結果であり、全三つ組・全四つ組への完全列挙ではない。

独立検証の詳細は [実験記録](../../experiments/misere-exception-direct-sums-20270101/README.md)
と `output/verification.json` にある。空でない任意有限直和へ拡張する全称命題は
K8448の**予想**であり、本項目の `computed` は上の明示された有限範囲だけに適用する。

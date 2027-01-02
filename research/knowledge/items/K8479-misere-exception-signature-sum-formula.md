---
id: K8479
title: 6頂点swap例外169型の安全局面の任意有限misère直和に対するsignature公式
kind: proposition
status: proved
topics: [variants, residual-games, grundy, verification]
aliases: []
relations:
- type: generalizes
  target: K8448
  note: 任意安全局面への公式を根だけに特殊化すると、空でない根直和でX=0、big=false、hasA=trueとなりK8448のh=0を導く。
- type: related
  target: K8447
  note: 既存のペア・三つ組有限計算は根のみの系を補強するが、このより広い全称公式を証明するものではない。
- type: related
  target: K0309
  note: 公式の成分はこの項目が分類した6頂点swap例外169型とその安全局面である。
artifacts:
- path: research/experiments/misere-exception-signature-quotient-20270101/README.md
  role: proof
  note: 15再帰behavior、有限商、context-key lemma、well-foundednessと終端を含む帰納法の本体。
- path: research/experiments/misere-exception-signature-quotient-20270101/output/behavior_table.json
  role: certificate
  note: source hashで固定した4,775安全局面から構成した15 behavior、子・depth・witness・position_count。
- path: research/experiments/misere-exception-signature-quotient-20270101/scripts/verify_quotient.py
  role: verifier
  note: configuration・possible-X closure・context被覆・各contextの2代表witnessを再計算し、審査済みtable hashのpinと失敗を明示する証明書検査器。
- path: research/experiments/misere-exception-signature-quotient-20270101/scripts/verify_abstract_dp.py
  role: verifier
  note: 未知行を拒否し、LF canonical hashを必須、raw hashを審査済みCRLF/LFのいずれかにpinして補強計算を検査する。
- path: research/experiments/misere-exception-signature-quotient-20270101/output/quotient_verification.json
  role: certificate
  note: 132,840 context、primary/alternative witnessを各132,840件、不一致0の結果。
- path: research/experiments/misere-exception-signature-quotient-20270101/output/abstract_verification.json
  role: data
  note: size 1〜10の3,268,759 abstract multisetを照合した補強計算。証明本体は有限商帰納法である。
scope: "SHA-256 0f80e0af49da7f2fba3792e8a3109fce0f89bf4ff80f0c1dc047262bec19c47e で固定した169例外型の任意の安全局面を成分とする任意有限disjunctive sum（空直和を含む）。他のゲーム・盤・禁止族は含まない。"
evidence: "正準再帰behavior B(s)=(g,h,frozenset(B(t))) が15型に有限化されること、135/37/8 configurationsと132,840の実現可能なlocal contextの全被覆、各contextの2代表witnessでのcontext・現在値・子F集合の不一致0、depthの厳密減少と2つの終端baseを機械検査し、総残りdepthの帰納法でh=Fを閉じる。独立abstract DPの3,268,759 states・不一致0は補強証拠である。tableと抽象出力は審査済みhashでpinし、未知の出力行は拒否する。実装の独立性はゲームモデルの独立性を意味しない。"
---

# 例外型安全局面の有限直和に対するsignature公式

固定したsource hashの6頂点swap例外169型について、それぞれの**任意の安全局面**を成分とする
任意有限misère disjunctive sumを考える。空直和も含める。

各成分の通常Grundy値を `g`、終端1・非終端は子のmexとするmisère補助値を `h` とし、

- `X` = 成分の `g` のxor、
- `big` = `g >= 2` の成分が存在、
- `hasA` = `(g,h)=(0,0)` の成分が存在、

と定義する。このとき

```text
F = X                 (big または hasA)
F = tau(X)            (それ以外)
tau(0)=1, tau(1)=0, tau(2)=2, tau(3)=3
```

に対して `h=F` である。`h=0` がmisère P、`h>0` がNである。

## 証明の構造

各安全局面 `s` に正準再帰behavior
`B(s)=(g(s),h(s),frozenset(B(t) : t は s の合法子))` を割り当てると、全4,775局面で15型に有限化される。
A/BIG/OTHERのpresence、singleton flags、`X` をlocal contextとして全132,840通りを列挙し、
possible-Xのparity closure、context-key lemma、子 `F` 集合の完全一致を検査する。
各contextについて最小個数witnessと、fixed singleton以外の個数に2を加えた第2witnessの両方で、
context・現在値・直接の子 `F` 集合が一致することを確認した。不一致はすべて0である。

全てのbehavior遷移でdepthが厳密に減るので、総残りdepthに関する強帰納法がwell-foundedである。
子を持たないlocal contextは空直和と全成分が終端behavior ID 7の場合の2通りだけで、どちらも `F=h=1` である。
したがって帰納法のstepとbaseが閉じ、成分数に上限のない全称公式が得られる。

空直和では `X=0`、`big=false`、`hasA=false` なので `F=tau(0)=1=h` である。
空でない根だけの直和では全ての成分がAなので `X=0`、`big=false`、`hasA=true` であり、
`h=F=0` となる。これがK8448の根のみの命題である。

## 根拠の性格と限界

証明本体は、固定入力上の有限証明書と数学的帰納法であり、有限個の盤面を調べた観測ではない。
size 1〜10の全behavior multiset、合計3,268,759 statesで独立abstract DPが `h=F` を再現したことは補強証拠である。
Lean形式化ではなく、source census・安全族・合法手・`g`/`h` の定義は実装間で共有する。
他の例外族、任意のplacement game、11×11空盤の勝敗には何も主張しない。

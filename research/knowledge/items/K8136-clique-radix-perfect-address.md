---
id: K8136
title: 禁止クリーク・局所禁止ブロックの混合基数完全memoアドレス
kind: proposition
status: proved
topics: [residual-games, search-methods, grundy, verification]
aliases: []
relations:
- type: related
  target: K8105
  note: ownerを切り替える安全集合slabとは異なる固定アドレス。
- type: related
  target: K8125
  note: 同じ固定着手順を使う。
artifacts:
- path: research/experiments/clique-radix-memo-20261230/README.md
  role: proof
  note: 完全アドレスと局所差分の証明、計算量と限界。
- path: research/experiments/clique-radix-memo-20261230/coalesce.py
  role: verifier
  note: 全積領域アドレス、全遷移差分、原始mexの独立照合。
- path: research/experiments/clique-radix-memo-20261230/coalesce.json
  role: data
  note: 小clutter・実盤・混合rank族の有限結果。
- path: research/experiments/clique-radix-memo-20261230/clique.cpp
  role: verifier
  note: 基本クリークアドレスの全域全合法状態監査。
- path: research/experiments/clique-radix-memo-20261230/integration.txt
  role: data
  note: 親再実行の結果。
- path: research/experiments/clique-radix-memo-20261230/MANIFEST.sha256
  role: manifest
  note: 成果物のSHA-256。
scope: 有限通常プレイ、禁止clutterと互いに素な局所ブロック。クリーク分割数k固定でXP。n≤20は実装範囲、任意大盤への適用・格子実現・速度優越は未証明。
evidence: 全称の混合基数一意性と局所差分。基本および追加圧縮を7020小clutter、135実盤残余、独立mexと全積領域遷移で監査。親再実行。
---

禁止pairグラフのクリーク分割C_jでは合法集合は各C_jから高々1点を選ぶ。基数r_j=|C_j|+1とstride a_j=∏_{i<j}r_i、各点のdigitを1..|C_j|とするとアドレスf(S)=Σ_{v∈S}a_j digit(v) は全クリーク適合集合上の全単射。合法着手は加算、直前局面は減算。M=∏r_j≤(1+n/k)^kでクリーク分割数k固定ならXP。全禁止辺は別途検査し、異なる合法集合を同一視しない。

二つのクリークを同一ブロックとする場合、空・単点・許可された跨ぎpairのみの基数(|C|+1)(|D|+1)−|E(C,D)|を持つ。選択済みの反対クリークの点を1回参照して局所digit差分を加減算できる（metadataに二次空間を要し得る）。互いに素な高rank eを単点ブロックからまとめる場合は全1のみを除いた基数2^|e|−1、差分は通常binary place。連結な純rank3構成で8^m→7^m枠、実盤での追加圧縮は未計時。

新seed46の36盤の総枠94,801→37,602 paired、固定27盤81,286→40,286。ただしK8105の固定27 owner方式22,031枠より多く、全方式への優越は主張しない。

[証明・再現](../../experiments/clique-radix-memo-20261230/README.md)

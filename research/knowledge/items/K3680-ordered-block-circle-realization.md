---
id: K3680
title: 先行共有高々3点の順序を持つ交差高々2点の円ブロック禁止族は整数部分盤に完全実現できる
kind: proposition
status: proved
topics: [geometry, variants, verification, grundy]
aliases: []
relations:
- type: related
  target: K0683
  note: rank3残余普遍実現とrank4共有三点障害に対し、錨点なしのブロック構造で十分条件を与える
- type: related
  target: K3665
  note: 双曲線上の零和実現では余剰辺が強制される三辺の対パスを、一般円を許して完全実現する
artifacts:
- path: research/experiments/ordered-block-circle-realization-20261229/README.md
  role: proof
  note: 順序付き帰納構成、有限除外、双曲線型との差異を示す具体的証人
- path: research/experiments/ordered-block-circle-realization-20261229/scripts/verify.py
  role: verifier
  note: 決定的有理配置構成と独立整数行列式
- path: research/experiments/ordered-block-circle-realization-20261229/output/audit.json
  role: data
  note: 83盤14900四点組の完全照合と座標
scope: "有限頂点集合V、各4点以上のブロックB_i。ブロック同士の交差高々2点。各ブロックが先行ブロック総和と高々3頂点しか共有しない順序の存在。標準q=4の整数部分点盤。"
evidence: "有理円の有限交点除外と整数拡大による全称構成。全4〜6頂点条件適合族69個および追加14例の幾何監査。"
---

# 順序付き円ブロックの完全実現

各ブロック内の全四点組のみを禁止辺とする有限頂点族を考える。ブロック同士の共通点が高々2であり、各ブロックの先行ブロックとの共有点が高々3となる順序があれば、目標禁止族をそのまま整数平面の有限部分点盤で実現できる。三点共線すら必要ない。全安全局面のゲーム同型が従う。

順序に沿って、必要なら自由な有理点を追加してブロック内3点を先に選び、三点円に残りの新点を置く。既存別円・直線との有限交点を除き、余計な禁止四点を作らない。最後に整数へ相似拡大する。順序条件も他ブロックとの共有点が高々3のものから逆順に貪欲除去すれば厳密判定できる。

とくに素な四頂点対A,B,C,Dの禁止辺A∪B,B∪C,C∪Dだけという指定はK3665の双曲線正枝では余剰辺A∪Dが強制されるが、一般整数平面では完全実現可能である。整数証人・証明・有限監査は実験記録を参照。

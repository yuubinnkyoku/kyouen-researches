---
id: K8124
title: 一方向危険度鎖の最大rank占有端点と自由点parityによる厳密Grundy圧縮
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification]
aliases: []
relations:
- type: related
  target: K8082
  note: 安全比較半順序の区間分割と異なり、禁止辺の一方向置換から危険度鎖を得る。
- type: related
  target: K8030
  note: 独立部分の境界情報を要しない別の状態圧縮。
artifacts:
- path: research/experiments/risk-chain-compression-20261230/README.md
  role: proof
  note: 危険度前順序、鎖別上限、同時自由化、mex漸化式、鋭さと混合rank構成。
- path: research/experiments/risk-chain-compression-20261230/verify.py
  role: verifier
  note: 独立raw mexと全小clutter及び実盤監査。
- path: research/experiments/risk-chain-compression-20261230/audit.json
  role: data
  note: 全局面の正確な有限監査結果。
- path: research/experiments/risk-chain-compression-20261230/integration.txt
  role: data
  note: 親による証明監査とbyte同一再実行。
- path: research/experiments/risk-chain-compression-20261230/MANIFEST.sha256
  role: manifest
  note: 入力・コード・有限検証記録のSHA-256。
scope: 単点禁手と冗長辺を除いた有限通常プレイ禁止clutter。固定rank r・危険度鎖幅wのXP。misère・一般FPT・11×11全盤勝敗・実時間改善は主張しない。
evidence: 一方向置換と自由点xorによる全称証明、r−2保持反例。全5点以下7020clutter・116416合法状態と凍結実27盤6367合法状態、raw SGおよび自由性が一致。親再実行JSON byte一致。
---

uの禁止辺をvへ置換すると禁止辺を含むとき u≼v とする。この前順序の同値類にID順を与えた半順序の鎖Cごと、t(C)=max_e min(|e∩C|,|e|−1)（空max=0）を定める。合法Sから各鎖で最も危険なt(C)点を保持したDを取ると、捨てた石はD後の残余ゲームで全て同時に自由点になる。従ってSG(S)=SG(D) xor (|S−D| mod 2)。置換すべき禁止辺にS外の石が最低1つあることから、保持点の少なくとも1つが辺外に存在し、任意の合法D拡張を禁じられない。

D後の自由点を分離したmexを計算し、子の圧縮parityと同じ自由点群のxorを補正する。非自由着手は鎖の保持順位和を厳密に上げるため循環しない。状態数上界は鎖ごとの Σ_{j=0}^{t(C)} C(|C|,j) の積、各状態多項式処理。固定r,wなら多項式時間（XP）。一般r−2ではSGを保存しない例を構成。

五部円環の混合rank3族は固定5鎖、上界O(poly(input)·k^6)、2^{2k}以上の合法状態を持つ。k=6（30点）の合法集合145792に対し圧縮DP4987キー（合法集合数は独立組合せ計数、SGの全列挙比較はk≤4のみ）。抽象clutterで格子実現未証明。実27盤の根SG memoは6367→自由点分離6291→本圧縮6121、16/27で自由点分離のみより減少。実時間は未計測。

[証明と再現](../../experiments/risk-chain-compression-20261230/README.md)

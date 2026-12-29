---
id: K3742
title: 2局所整数係数の任意三次グラフは5点共円を持たない：係数比較とmod4完全障害
kind: proposition
status: proved
topics: [geometry, variants, maximum-safe, verification]
aliases: []
relations:
- type: related
  target: K3707
  note: 特定三次整数係数の四点禁止排除から、任意三次2局所整数係数の五点禁止排除へ別閾値の一般化
- type: related
  target: K0333
  note: 有限体剰余多項式盤の次数上界とは異なる実三次グラフの算術障害
artifacts:
- path: research/experiments/integer-cubic-five-point-obstruction-20261229/README.md
  role: proof
  note: 五根係数比較、奇偶2場合のmod4障害と鋭い四点円証人
- path: research/experiments/integer-cubic-five-point-obstruction-20261229/scripts/verify.py
  role: verifier
  note: mod4有限全列挙と直接整数行列式盤監査
- path: research/experiments/integer-cubic-five-point-obstruction-20261229/output/audit.json
  role: data
  note: 84剰余多重集合、2232整数三次盤の照合結果
scope: "R=Z_(2)={奇分母の有理数}、a,b,c,d∈R,a≠0、相異なるx∈Rの三次グラフ。任意実円・実直線。整数係数・整数xは特殊例。"
evidence: "五根を含む六次円多項式の完全係数比較、2局所環の奇偶分岐、mod4の対称係数表による全称証明。有限直接格子盤監査。"
---

任意のR=Z_(2)係数三次グラフはR入力の点について一円に高々4点、一直線に高々3点を持つ。五点共円を仮定すると円制限六次多項式の第6根が明示でき、偶数首係数では係数比較によりc²+1≡0 mod4、奇数首係数では六根の剰余基本対称式のmod4有限表に矛盾。整数グラフf=x³−11xの入力−4,0,2,3は同一円上にあるので上界は鋭い。

閾値5以上の共円共線ゲームではこのグラフ上の任意有限R入力盤の全点が安全。四点禁止版、一般実数入力、偶分母係数には拡張しない。

[証明と再現監査](../../experiments/integer-cubic-five-point-obstruction-20261229/README.md)

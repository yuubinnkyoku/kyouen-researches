---
id: K8047
title: 二重2捩れ零和箱の最大安全容量とFarey傾きによる全最大配置の分類
kind: proposition
status: proved
topics: [geometry, variants, maximum-safe, statistics, verification]
aliases: []
relations:
- type: extends
  target: K8044
  note: 二自由生成元有理円形三次の有限箱に対して最大安全容量と全最大配置を決定
- type: related
  target: K8015
  note: 二重2捩れの四項零和辞書を極値論へ適用
artifacts:
- path: research/experiments/torsion-box-farey-maximum-safe-20261230/README.md
  role: proof
  note: 対向ファイバー上界とStern-Brocot分割による全称極値分類
- path: research/experiments/torsion-box-farey-maximum-safe-20261230/scripts/verify.js
  role: verifier
  note: 独立BigInt有理群法、直接整数共円、向き全列挙、Farey候補照合
- path: research/experiments/torsion-box-farey-maximum-safe-20261230/output/audit.json
  role: data
  note: 有限監査
- path: research/experiments/torsion-box-farey-maximum-safe-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "四点零和禁止、有限中心対称D⊂Z^dから作る(D×F2²)＼{0}。d=2の整数箱はK8044の整数共円部分盤として実現。"
evidence: "対向対・捩れ差上界、半方向の安全性、Stern-Brocot基本区間分割の全称証明。有限BigInt監査。"
---

中心対称有限集合D⊂Z^d、0∈Dに対し、(D×F2²)＼{0} の四点零和禁止ゲームの最大安全容量は2|D|+1。全最大安全集合は全3個の非零純捩れ点と各対向自由座標から一方の4点ファイバー全体を含み、その自由座標向き集合が重複を許す3項・4項零和を持たないものに正確に一致する。

d=2、D=[−m,m]²∩Z² (m≥1) の場合は全最大安全集合が原点を通る一般位置直線の一方の開半平面で指定され、個数は8∑_{j=1}^m φ(j)。容量は2(2m+1)²+1。K8044から有限整数共円部分盤に実現できる。

[証明・監査](../../experiments/torsion-box-farey-maximum-safe-20261230/README.md)

---
id: K3706
title: "一般直積整数盤の全禁止族・多項式座標実現と容量3min(m,n)"
kind: proposition
status: proved
topics: [geometry, rectangles, variants, maximum-safe, verification]
aliases: []
relations:
- type: related
  target: K0474
  note: "固定幅・等間隔行の場合の余剰共円と対比。両軸を独立に選んで全余剰禁止を排除する。"
artifacts:
- path: research/experiments/generic-cartesian-capacity-20261229/README.md
  role: proof
  note: "全称命題の証明と成立条件。"
- path: research/experiments/generic-cartesian-capacity-20261229/scripts/verify.py
  role: verifier
  note: "整数演算を使う再現可能な独立検査。"
- path: research/experiments/generic-cartesian-capacity-20261229/output/audit.json
  role: data
  note: "有限監査の対象範囲と検査結果。"
scope: "任意正整数m,n、両軸非等間隔の直積整数部分盤。容量公式はmin(m,n)≥7の標準共円共線四点禁止版のみ。"
evidence: "形式変数の行列式非零性、多項式格子回避、巡回差集合構成。整数行列式全四点監査と差集合独立検査。"
---

任意m,nについて、座標を [0,D]（D=4 C(mn,4)+C(m,2)+C(n,2)）から選び、直積整数盤の禁止四点組を同一行・同一列・長方形四隅に完全限定できる。特殊配置以外の一般化円行列式は非零多項式であり、その積の次数に基づき同時に避ける整数代入が存在する。

安全集合は二部グラフ K_{m,n} の次数3以下かつ C4 を含まない辺集合に一致。k=min(m,n)≥7 のとき、巡回差 {0,1,3} の六つの順序対差がすべて相異なることから3正則C4非含二部グラフが構成でき、最大安全サイズは3kである。真円のみ版は長方形禁止のみとなり別問題である。

[証明と独立監査](../../experiments/generic-cartesian-capacity-20261229/README.md)

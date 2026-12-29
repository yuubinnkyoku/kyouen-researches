---
id: K8014
title: 共円Arc Kayles木盤の乱貪欲終局手数全分布を計算する厳密cavity多項式
kind: proposition
status: proved
topics: [statistics, variants, strategy-length, verification, geometry]
aliases: []
relations:
- type: depends_on
  target: K3681
  note: "一般木のArc Kayles残余を初期占有付き整数共円部分盤として実現する。"
- type: extends
  target: K8011
  note: "パスの終局全分布を任意の木へ拡張する。閉形式モーメントは主張しない。"
artifacts:
- path: research/experiments/random-arc-kayles-tree-cavity-20261229/README.md
  role: proof
  note: "独立優先度と境界条件付き母関数の分割による全称証明。"
- path: research/experiments/random-arc-kayles-tree-cavity-20261229/scripts/verify.py
  role: verifier
  note: "有理数二変数多項式DPと直接合法辺再帰の独立比較。"
- path: research/experiments/random-arc-kayles-tree-cavity-20261229/output/audit.json
  role: data
  note: "8526根・3891直接DP状態での有限監査。"
scope: "任意の有限単純森、逐次合法辺一様のArc Kayles。K3681型整数共円部分盤に適用。"
evidence: "独立連続優先度、被覆時刻による排反分割の全称証明、厳密有理数DP比較。"
---

# 木・森の乱貪欲終局分布

根付き木における頂点vの通常操作の終局選択数をM_v、最初の被覆時刻をT_v（未被覆なら∞）として
B_v(t,z)=E[z^(M_v) 1{T_v>t}] とする。
F_v(t,z) を v 使用禁止下で時刻t以前にvを被覆する合法辺が現れない条件付き重みとすると、子cについて

```
G_c(t,z) = B_c(0,z) - integral_0^t B_c(s,z) ds
F_v(t,z) = product_c G_c(t,z)
S_v(t,z) = z sum_c F_c(t,z) product_{d != c} G_d(t,z)
B_v(t,z) = F_v(1,z) + integral_t^1 S_v(s,z) ds
```

葉ではF=B=1、根rのB_r(0,z)が求める確率母関数である。
各関数は有理係数の二変数多項式で、素朴な実装でもn頂点に対しO(n^6)有理数算術演算で計算可能。森では成分ごとの母関数の積となる。
これは終局集合一様の計数とは異なり、逐次合法辺一様のランダム操作の確率分布である。閉路一般や最適対戦、全格子空盤には拡張しない。

[証明・監査](../../experiments/random-arc-kayles-tree-cavity-20261229/README.md)

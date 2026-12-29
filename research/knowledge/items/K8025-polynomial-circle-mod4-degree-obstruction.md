---
id: K8025
title: 奇数分母の多項式グラフにおける2進合同・Artin–Schreier型の共円次数障害
kind: proposition
status: proved
topics: [geometry, variants, maximum-safe, verification]
aliases: []
relations: []
artifacts:
- path: research/experiments/polynomial-circle-mod4-degree-obstruction-20261229/README.md
  role: proof
  note: 全根のmod4係数比較とArtin–Schreier線形像の次数障害。
- path: research/experiments/polynomial-circle-mod4-degree-obstruction-20261229/scripts/verify.py
  role: verifier
  note: 有限剰余多項式全列挙と最高次数検査。
- path: research/experiments/polynomial-circle-mod4-degree-obstruction-20261229/output/audit.json
  role: data
  note: d4..40の合同監査。
scope: "R=Z_(2)、f∈R[X]の次数d≥4、最高係数a∈Rの単元。dが2の冪でないか、(f/a)' mod2が非定数。R入力点と任意実円。"
evidence: "2d−1根仮定の残り根、mod2平方分割、mod4最高次数、Artin–Schreier像の次数による全称証明と有限合同監査。"
---

上記条件の多項式グラフは異なる2d−1個のR入力点で一つの実円と交わらない。したがって最大円交点数は2d−2以下。奇次数d≥5はすべて対象。直線は高々d点なのでq≥2d−1版の有限部分盤は全点安全。2の冪次数かつ導関数がmod2定数の場合、偶数最高係数、整数等号の存在は主張しない。

[証明・監査](../../experiments/polynomial-circle-mod4-degree-obstruction-20261229/README.md)

---
id: K3707
title: 整数三次曲線の四点共円を排除するmod3係数の鋭い分類と高次多項式への拡張
kind: proposition
status: proved
topics: [geometry, variants, maximum-safe, verification]
aliases: []
relations:
- type: related
  target: K2189
  note: 放物線では零和になる一方、三次曲線では合同障害により四点禁止が消滅する
artifacts:
- path: research/experiments/cubic-mod3-circle-obstruction-20261229/README.md
  role: proof
  note: モニック根多項式剰余による全称証明と鋭い例
- path: research/experiments/cubic-mod3-circle-obstruction-20261229/scripts/verify.py
  role: verifier
  note: "整数演算を使う再現可能な独立検査。"
- path: research/experiments/cubic-mod3-circle-obstruction-20261229/output/audit.json
  role: data
  note: "有限監査の対象範囲と検査結果。"
scope: "a,b,d整数、a非零の曲線 y=a x³+b x+d の整数x点集合、および特定mod3剰余の高次整数多項式グラフ。"
evidence: "全称剰余環証明、15多重集合検査、鋭い実円例、有限直接行列式監査。"
---

整数三次曲線 y=a x³+b x+d で a≠0 かつ a≡b≠0 mod3 でない係数剰余類について、任意の異なる4整数x点が共円・共線とならない。例外2類には実円例があるので係数mod3だけによる一様保証として鋭い。さらに a がmod3の単元、b≡0又は−aなら、F≡aX³+bX+d mod (3,(X³−X)^4) の高次多項式でも成立。有限部分盤では全点が安全となるが固定全格子盤への一般化ではない。

[証明・監査](../../experiments/cubic-mod3-circle-obstruction-20261229/README.md)

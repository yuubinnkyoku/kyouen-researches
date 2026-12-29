---
id: K8037
title: 自己同型なしの任意ペアリングによる厳密Grundy消去と互換候補の反復棄却証明
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification, certificates]
aliases: []
relations:
- type: extends
  target: K8031
  note: 自己同型制約を除去した厳密証明。
- type: related
  target: K8033
  note: 自己同型群が自明でも別のペアリングが可能。
- type: depends_on
  target: K0683
  note: 二点禁止構成族の整数共円残余実現。
artifacts:
- path: research/experiments/nonautomorphic-pairing-certificates-20261229/README.md
  role: proof
  note: 任意対合の静的証明と候補棄却の全称証明。
- path: research/experiments/nonautomorphic-pairing-certificates-20261229/scripts/verify.py
  role: verifier
  note: 閉局面直接SG・実5×5・11×11候補ゲート。
- path: research/experiments/nonautomorphic-pairing-certificates-20261229/output/audit.json
  role: data
  note: 980乱数構造、132実5×5局面、3難局面。
- path: research/experiments/nonautomorphic-pairing-certificates-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: "通常プレイ有限残余禁止clutter、単点除去済み。任意対合の静的Pair/Fixedと固定予算の棄却ゲート。"
evidence: "閉局面鏡像応答・固定手対応の必要十分性、mex帰納、実局面監査と互換支持消去。"
---

任意対合は自己同型でなくても、両向き静的Pair/Fixed証明書が成立すれば閉安全局面のSGは固定点部分ゲームの値と一致する。5×5後期7局面で同じ固定予算の自己同型による証明が不存在なのに非自己同型ペアリング証明が成立。11×11 {60,27} は固定高々1点の互換候補6871を反復棄却して0となりこの型の証明は存在しない。他の2難局面はUNKNOWN。全て独立監査、一般の勝敗や早期高速化は未主張。

[証明・再現](../../experiments/nonautomorphic-pairing-certificates-20261229/README.md)

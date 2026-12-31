---
id: K8279
title: "3xM q=4 comp2: mult=40 の初出は 64,888,833（K8269 census_9e7 で確定済み）— K8277 の 1.46e12 上界と {4,1,1,1,1} ウォーク・ブロッカーは不要、記録修正"
kind: corrigendum
status: verified
date: 2026-12-31
lanes: [fast-lane]
topics: [three-row-q4, comp2, mult-distribution, first-occurrence, corrigendum]
aliases: [mult40 corrigendum, mult40 first occurrence]
relations:
  - {type: corrects, target: K8277, note: "mult=40 ≤1.46e12 は正しいが既知事実より弱い上界。初出確定のブロッカー（{4,1,1,1,1} ウォーク）は不要"}
  - {type: depends_on, target: K8269, note: "census_9e7 の完全列挙が初出 64,888,833 を既に確定済み"}
  - {type: related, target: K8270, note: "search6 候補 s=1464545488713 は実在する mult=40 span だが初出ではない"}
artifacts:
  - {path: research/experiments/three-row-q4-absence-ladder-20261231/output/mult40_corrigendum.txt, role: corrigendum-full-text}
  - {path: research/experiments/three-row-q4-absence-ladder-20261231/output/first_occurrences_verified.txt, role: re-verification-log}
---

# K8279: mult=40 初出コリジェンダム（0510z fast lane、commit 96580bad で宣言済み）

## 主張

mult=40 の exact 初出は **s\* = 64,888,833** であり、これは K8269 の
census_9e7（≤9e7 完全列挙）で既に確定済みだった。

- s = 64,888,833: s²+8 = 17⁴·41·113·857·12697（積検証 OK、
  split 素数は全て 1 mod 8）
- 閉形式: 指数 {4,1,1,1,1} → D = 5·2·2·2·2 = 80、S = 0、mult = 40
- 構造検証: combos=80、hits=40、selfConj=0、正準方程式全解検証 PASS

## 修正対象

- K8277 の「mult=40 ≤ 1.46e12」は正しい上界だが、初出ではない
  （64,888,833 < 1.46e12）。上界リストとしては既知事実より弱い。
- K8277 の limits に記載の {4,1,1,1,1} 網羅ウォーク（~6.2e7 steps）は
  不要: ≤9e7 は census が既に網羅しており、初出の定義上 (9e7, s\*] は空。
- 0500z fast-lane ログの「mult=40 初出確定」ブロッカーも同様に不要。

## 限界・開示

- mult=40 は forced mult ではない（指数 {4,1,1,1,1} は全て ≤5）ので
  不在ラダー（K8278）の対象外。本項目は記録修正のみで定理の変更はない。
- K8277 の他の Pell 上界（121/364/1093/9841）には影響しない。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。

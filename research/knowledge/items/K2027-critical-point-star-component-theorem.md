---
id: K2027
title: 臨界点定理: 臨界点（ブロック三つ組がちょうど1つの空点）を持つ極大(k+1)集合はG_kのスター成分の中心にはなり得ない。stranded全数はminBlock≥2（n=6: 296/296、n=7: 428/428）
kind: proposition
status: proved
topics:
- maximal-safe
- reconfiguration
aliases:
- critical point theorem
- star centers have no critical points
- stranded minBlock at least two
relations:
- type: depends_on
  target: K2024
  note: n=7の428 stranded・極大11石全数の文脈
- type: related
  target: K2026
  note: stranded・極大成分の構造分類。minBlock対比のベースライン計算
artifacts:
- path: research/experiments/small-board-g-census-20261209/output/minblock-baseline.json
  role: data
  note: stranded全数とベースライン抽出のminBlock分布
- path: research/experiments/small-board-g-census-20261209/README.md
  role: source
  note: 定理・観察・限界の記述
---

# 臨界点定理

## 定義

極大安全集合 S（|S|=k+1）の空点 q に対し、S の三つ組 {a,b,c} で {a,b,c,q} が禁止四点組になるものの
個数を block(q) とし、minBlock(S) = min_q block(q) とする。minBlock(S)=1 のとき S は**臨界点**を持つ
（q をブロックする三つ組がただ一つ）。

## 定理（盤面に依らない証明）

臨界点を持つ極大(k+1)集合 S の G_k 成分はスター（K_{1,k+1}）ではあり得ない。

### 証明

q を臨界点、{a,b,c} をその唯一のブロック三つ組とする。T = S − {a} + {q}（a と q の交換）を考える。
T 内の禁止四点組 Q について:
- q ∉ Q なら Q ⊂ S − {a} ⊂ S なので S の安全性に矛盾。
- q ∈ Q なら Q = {q,x,y,z}（{x,y,z} ⊂ S−{a}）で、{x,y,z} は S の中で q をブロックする三つ組となるが、
  唯一のブロック三つ組 {a,b,c} は a を含むため S−{a} には含まれない。一意性に矛盾。

よって T は安全。T ≠ S であり、両者は共通の k 点部分集合 S−{a} を含む。G_k で S ∼ (S−{a}) ∼ T と
繋がり、T の残り k 個の k 点部分集合も安全性の遺伝性で全て頂点として加わる。成分サイズは
1+1+1+k = k+3 > k+2（スターのサイズ）となる。∎

### 系

スター成分の中心（stranded極大配置の大半）は臨界点を持たない、すなわち minBlock ≥ 2。

## 観察（計算、K2026のデータ）

- stranded 全数が minBlock ≥ 2: n=7 の 428/428（minBlock=2: 372、=3: 56）、n=6 の 296/296（2: 256、3: 40）。
  定理はスター中心のみを除外するが、n=6/n=7 ではダブルスター・トリプルスターのメンバーも minBlock ≥ 2
  （定理の範囲外の観察）。
- 通常の極大との対比（系統抽出）: n=7 極大11石 2,131,684個のうち千分の1抽出 2,131個では
  minBlock=1 が 2,019個（94.7%）。n=6 極大10石 30,492個の十分の1抽出 3,000個では 2,110個（70.3%）。
  stranded群は minBlock≥2 母集団のごく一部（n=7 では約5.3%・11万個の minBlock≥2 母集団中の 428個）で、
  minBlock≥2 は stranded の必要条件であって十分条件ではない。

## 限界

- 定理は「スター中心不成立」のみを言う。ダブルスター以降の除外は含まない（経験的には成立）。
- minBlock≥2 が stranded を含意する機構（なぜ臨界なしが残るのか）は未解明。次の課題:
  minBlock≥2 の極大11石 約11万個のうち何個が stranding に至る G_10 構造を持つかの分類。